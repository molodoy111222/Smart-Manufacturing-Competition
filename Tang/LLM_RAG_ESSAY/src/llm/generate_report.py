from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Dict, List, Tuple

from ..ingest.clean import basic_clean, truncate_references
from ..ingest.load_texts import load_raw_texts
from ..rag.format_context import format_context
from ..rag.retrieve import retrieve
from ..settings import Settings
from .client import SiliconFlowClient


# =========================
# 基础工具
# =========================

def _call_llm(
    client: SiliconFlowClient,
    system_prompt: str,
    user_content: str,
    max_tokens: int,
    temperature: float,
) -> str:
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_content},
    ]
    return client.chat(
        messages=messages,
        max_tokens=max_tokens,
        temperature=temperature,
        max_retries=3,
        retry_wait_s=8,
    )


def _strip_fences(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^```(?:latex|markdown|md|json|txt)?\s*", "", text, flags=re.I)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def _safe_filename(name: str) -> str:
    return re.sub(r'[\\/:*?"<>|]+', "_", name).strip()


def _normalize_section_title(title: str) -> str:
    title = title.strip()
    title = re.sub(r"^\d+(\.\d+)*\s*", "", title)
    return title.strip()


def _load_json(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def _save_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def _merge_definitions(old: Dict, new: Dict) -> Dict:
    merged = {
        "defined_terms": [],
        "defined_symbols": [],
        "defined_rules": [],
    }
    for key in merged.keys():
        seen = set()
        items = []
        for src in [old.get(key, []), new.get(key, [])]:
            for x in src:
                if not isinstance(x, str):
                    continue
                xx = x.strip()
                if xx and xx not in seen:
                    seen.add(xx)
                    items.append(xx)
        merged[key] = items
    return merged


def _reset_dir(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


# =========================
# 结构文件与骨架解析
# =========================

def _find_first_text_file(folder: Path) -> Path | None:
    if not folder.exists():
        return None
    candidates = sorted(
        [p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in {".md", ".txt"}]
    )
    return candidates[0] if candidates else None


def _parse_markdown_document_into_sections(md_text: str) -> List[Dict[str, str]]:
    """
    将完整骨架文档按 `## ` 一级章节拆分。
    每个 section 的 body 包含从该 `## ` 开始直到下一个 `## ` 前的全部内容。
    """
    lines = md_text.splitlines()
    sections: List[Dict[str, str]] = []

    current_title = None
    current_buf: List[str] = []

    for line in lines:
        if line.startswith("## "):
            if current_title is not None:
                body = "\n".join(current_buf).strip()
                sections.append(
                    {
                        "title": _normalize_section_title(current_title),
                        "body": body,
                    }
                )
            current_title = line[3:].strip()
            current_buf = [line]
        else:
            if current_title is not None:
                current_buf.append(line)

    if current_title is not None:
        body = "\n".join(current_buf).strip()
        sections.append(
            {
                "title": _normalize_section_title(current_title),
                "body": body,
            }
        )

    return [x for x in sections if x["title"] and x["body"].strip()]


def _parse_outline_lines(text: str) -> List[str]:
    titles = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        s = re.sub(r"^\d+\s*[\.、]\s*", "", s)
        s = re.sub(r"^[-*]\s*", "", s)
        s = s.strip()
        if s:
            titles.append(_normalize_section_title(s))
    return titles


def _extract_title_from_section_markdown(text: str, fallback: str = "") -> str:
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("## "):
            return _normalize_section_title(s[3:].strip())
    return fallback


# =========================
# raw 材料
# =========================

def _collect_raw_material_text(raw_dir: Path, max_chars: int = 24000) -> str:
    raw_items = load_raw_texts(raw_dir)
    if not raw_items:
        return ""

    parts: List[str] = []
    total = 0
    for path, text in raw_items:
        cleaned = truncate_references(basic_clean(text))
        block = f"文件：{path.name}\n{cleaned}\n"
        if total + len(block) > max_chars:
            remain = max_chars - total
            if remain > 0:
                parts.append(block[:remain])
            break
        parts.append(block)
        total += len(block)

    return "\n\n".join(parts).strip()


# =========================
# 骨架阶段：outline / skeleton section / summary / def / repeat
# =========================

def _build_skeleton_query(section_title: str, previous_summary: str, definitions: Dict) -> str:
    summary = previous_summary.replace("\n", " ").strip()
    if len(summary) > 220:
        summary = summary[:220]

    terms = definitions.get("defined_terms", [])[:8]
    symbols = definitions.get("defined_symbols", [])[:5]

    return f"{section_title}\n{summary}\n{' '.join(terms)}\n{' '.join(symbols)}".strip()


def _generate_outline_from_raw(s: Settings, client: SiliconFlowClient, raw_text: str) -> List[str]:
    prompt = (s.prompts_dir / "outline_prompt.txt").read_text(encoding="utf-8")
    resp = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=raw_text,
        max_tokens=s.max_tokens_outline,
        temperature=0.2,
    )
    titles = _parse_outline_lines(resp)
    if len(titles) < 5:
        raise RuntimeError("❌ 基于 raw 材料生成的大纲过短，请检查 outline_prompt.txt 或原始材料。")
    return titles


def _summarize_skeleton_section(s: Settings, client: SiliconFlowClient, skeleton_md: str) -> str:
    prompt = (s.prompts_dir / "skeleton_summary_prompt.txt").read_text(encoding="utf-8")
    return _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=skeleton_md,
        max_tokens=s.max_tokens_skeleton_summary,
        temperature=0.2,
    )


def _extract_skeleton_definitions(s: Settings, client: SiliconFlowClient, skeleton_md: str) -> Dict:
    prompt = (s.prompts_dir / "skeleton_definition_extract_prompt.txt").read_text(encoding="utf-8")
    raw = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=skeleton_md,
        max_tokens=800,
        temperature=0.1,
    ).strip()

    raw = raw.strip("` \n")
    try:
        data = json.loads(raw)
    except Exception:
        data = {
            "defined_terms": [],
            "defined_symbols": [],
            "defined_rules": [],
        }

    for k in ["defined_terms", "defined_symbols", "defined_rules"]:
        if k not in data or not isinstance(data[k], list):
            data[k] = []

    return data


def _repeat_check_skeleton_section(
    s: Settings,
    client: SiliconFlowClient,
    skeleton_md: str,
    definitions: Dict,
) -> str:
    prompt = (s.prompts_dir / "skeleton_repeat_check_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        "已定义内容表：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "当前章节骨架 Markdown：\n"
        f"{skeleton_md}"
    )
    checked = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_skeleton_section,
        temperature=0.1,
    )
    return _strip_fences(checked)


def _generate_one_skeleton_section(
    s: Settings,
    client: SiliconFlowClient,
    section_title: str,
    previous_summary: str,
    definitions: Dict,
) -> str:
    query = _build_skeleton_query(section_title, previous_summary, definitions)
    evidence_hits = retrieve(
        query=query,
        index_dir=s.index_dir,
        emb_model_name=s.emb_model_name,
        top_k=s.top_k,
        emb_device=s.emb_device,
        emb_batch_size=s.emb_batch_size,
        emb_normalize_embeddings=s.emb_normalize_embeddings,
        emb_use_fp16=s.emb_use_fp16,
        faiss_use_gpu=s.faiss_use_gpu,
    )
    evidence_context = format_context(evidence_hits, max_chars=s.context_max_chars) if evidence_hits else ""

    prompt = (s.prompts_dir / "skeleton_section_prompt.txt").read_text(encoding="utf-8")
    prompt = prompt.replace("{section_title}", section_title)

    user_content = (
        "前文章节骨架摘要（用于保证章节衔接与逻辑连续）：\n"
        f"{previous_summary}\n\n"
        "已定义内容表（这些内容后文不得重复完整定义）：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "证据材料：\n"
        f"{evidence_context}\n"
    )

    text = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_skeleton_section,
        temperature=0.3,
    )
    return _strip_fences(text)


def _save_direct_skeleton_sections(s: Settings) -> List[Dict[str, str]]:
    structure_file = _find_first_text_file(s.structure_dir)
    if structure_file is None:
        raise RuntimeError("❌ direct 模式下，data/structure 中未找到完整骨架文件（.md / .txt）。")

    structure_text = structure_file.read_text(encoding="utf-8")
    sections = _parse_markdown_document_into_sections(structure_text)
    if not sections:
        raise RuntimeError("❌ 现有完整骨架未解析到任何 `## ` 一级章节。")

    out_root = s.outputs_dir / "skeleton_sections"
    sections_dir = out_root / "sections"
    _reset_dir(out_root)
    sections_dir.mkdir(parents=True, exist_ok=True)

    outline_path = out_root / "outline.txt"
    outline_path.write_text("\n".join([x["title"] for x in sections]), encoding="utf-8")

    for idx, sec in enumerate(sections, 1):
        p = sections_dir / f"{idx:02d}_{_safe_filename(sec['title'])}.md"
        p.write_text(sec["body"].strip() + "\n", encoding="utf-8")

    combined = "\n\n".join([x["body"].strip() for x in sections]).strip() + "\n"
    (out_root / "writing_skeleton.md").write_text(combined, encoding="utf-8")
    s.skeleton_path.write_text(combined, encoding="utf-8")

    return sections


def _generate_skeleton_sections_from_raw(s: Settings, client: SiliconFlowClient) -> List[Dict[str, str]]:
    raw_text = _collect_raw_material_text(s.raw_dir)
    if not raw_text:
        raise RuntimeError("❌ from_raw 模式下，data/raw 为空，无法从证据材料生成骨架。")

    titles = _generate_outline_from_raw(s, client, raw_text)

    out_root = s.outputs_dir / "skeleton_sections"
    sections_dir = out_root / "sections"
    summaries_dir = out_root / "summaries"
    _reset_dir(out_root)
    sections_dir.mkdir(parents=True, exist_ok=True)
    summaries_dir.mkdir(parents=True, exist_ok=True)

    (out_root / "outline.txt").write_text("\n".join(titles), encoding="utf-8")

    definitions_path = out_root / "definitions.json"
    definitions = {
        "defined_terms": [],
        "defined_symbols": [],
        "defined_rules": [],
    }
    _save_json(definitions_path, definitions)

    previous_summary = ""
    section_specs: List[Dict[str, str]] = []

    for idx, title in enumerate(titles, 1):
        sec_md = _generate_one_skeleton_section(
            s=s,
            client=client,
            section_title=title,
            previous_summary=previous_summary,
            definitions=definitions,
        )

        sec_md = _repeat_check_skeleton_section(
            s=s,
            client=client,
            skeleton_md=sec_md,
            definitions=definitions,
        )

        actual_title = _extract_title_from_section_markdown(sec_md, fallback=title)
        sec_path = sections_dir / f"{idx:02d}_{_safe_filename(actual_title)}.md"
        sec_path.write_text(sec_md.strip() + "\n", encoding="utf-8")

        sum_text = _summarize_skeleton_section(s, client, sec_md)
        sum_path = summaries_dir / f"{idx:02d}_{_safe_filename(actual_title)}.txt"
        sum_path.write_text(sum_text, encoding="utf-8")

        new_defs = _extract_skeleton_definitions(s, client, sec_md)
        definitions = _merge_definitions(definitions, new_defs)
        _save_json(definitions_path, definitions)

        previous_summary = sum_text

        section_specs.append(
            {
                "title": actual_title,
                "body": sec_md.strip(),
            }
        )

    combined = "\n\n".join([x["body"] for x in section_specs]).strip() + "\n"
    (out_root / "writing_skeleton.md").write_text(combined, encoding="utf-8")
    s.skeleton_path.write_text(combined, encoding="utf-8")

    return section_specs


def _load_skeleton_sections_from_outputs(s: Settings) -> List[Dict[str, str]]:
    sections_dir = s.outputs_dir / "skeleton_sections" / "sections"
    if not sections_dir.exists():
        raise RuntimeError("❌ 未找到 outputs/skeleton_sections/sections，无法读取分章节骨架。")

    files = sorted(sections_dir.glob("*.md"))
    if not files:
        raise RuntimeError("❌ skeleton_sections/sections 目录为空。")

    specs: List[Dict[str, str]] = []
    for p in files:
        text = p.read_text(encoding="utf-8")
        title = _extract_title_from_section_markdown(
            text,
            fallback=re.sub(r"^\d+_", "", p.stem),
        )
        specs.append(
            {
                "title": title,
                "brief": text.strip(),
                "path": str(p),
            }
        )
    return specs


def _prepare_skeleton_sections(s: Settings, client: SiliconFlowClient) -> List[Dict[str, str]]:
    mode = s.skeleton_mode

    if mode == "direct":
        _save_direct_skeleton_sections(s)
    elif mode == "from_raw":
        raw_text = _collect_raw_material_text(s.raw_dir)
        if raw_text:
            _generate_skeleton_sections_from_raw(s, client)
        else:
            # 无证据材料时自动回退 direct，便于快速测试
            _save_direct_skeleton_sections(s)
    else:
        raise RuntimeError(f"❌ 未知 skeleton.mode：{mode}，应为 direct 或 from_raw。")

    return _load_skeleton_sections_from_outputs(s)


# =========================
# 正文阶段：summary / def / repeat / section generation
# =========================

def _build_evidence_query(
    section_title: str,
    skeleton_brief: str,
    previous_summary: str,
    definitions: Dict,
) -> str:
    brief = skeleton_brief.replace("\n", " ").strip()
    if len(brief) > 450:
        brief = brief[:450]

    summary = previous_summary.replace("\n", " ").strip()
    if len(summary) > 240:
        summary = summary[:240]

    terms = definitions.get("defined_terms", [])[:8]
    symbols = definitions.get("defined_symbols", [])[:5]

    return f"{section_title}\n{brief}\n{summary}\n{' '.join(terms)}\n{' '.join(symbols)}".strip()


def _build_style_query(section_title: str, skeleton_brief: str) -> str:
    brief = skeleton_brief.replace("\n", " ").strip()
    if len(brief) > 350:
        brief = brief[:350]
    return f"{section_title}\n{brief}\n学术论文写法 章节组织 公式解释 段落衔接".strip()


def summarize_previous(s: Settings, client: SiliconFlowClient, section_text: str) -> str:
    prompt = (s.prompts_dir / "summary_prompt.txt").read_text(encoding="utf-8")
    return _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=section_text,
        max_tokens=s.max_tokens_summary,
        temperature=0.2,
    )


def extract_definitions(s: Settings, client: SiliconFlowClient, section_text: str) -> Dict:
    prompt = (s.prompts_dir / "definition_extract_prompt.txt").read_text(encoding="utf-8")
    raw = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=section_text,
        max_tokens=900,
        temperature=0.1,
    ).strip()

    raw = raw.strip("` \n")
    try:
        data = json.loads(raw)
    except Exception:
        data = {
            "defined_terms": [],
            "defined_symbols": [],
            "defined_rules": [],
        }

    for k in ["defined_terms", "defined_symbols", "defined_rules"]:
        if k not in data or not isinstance(data[k], list):
            data[k] = []

    return data


def repeat_check_section(
    s: Settings,
    client: SiliconFlowClient,
    section_text: str,
    definitions: Dict,
) -> str:
    prompt = (s.prompts_dir / "repeat_check_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        "已定义内容表：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "当前节 LaTeX 正文：\n"
        f"{section_text}"
    )
    checked = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_section,
        temperature=0.1,
    )
    return _strip_fences(checked)


def generate_one_section(
    s: Settings,
    client: SiliconFlowClient,
    section_title: str,
    skeleton_brief: str,
    previous_summary: str,
    definitions: Dict,
) -> str:
    evidence_query = _build_evidence_query(
        section_title=section_title,
        skeleton_brief=skeleton_brief,
        previous_summary=previous_summary,
        definitions=definitions,
    )
    style_query = _build_style_query(section_title, skeleton_brief)

    evidence_hits = retrieve(
        query=evidence_query,
        index_dir=s.index_dir,
        emb_model_name=s.emb_model_name,
        top_k=s.top_k,
        emb_device=s.emb_device,
        emb_batch_size=s.emb_batch_size,
        emb_normalize_embeddings=s.emb_normalize_embeddings,
        emb_use_fp16=s.emb_use_fp16,
        faiss_use_gpu=s.faiss_use_gpu,
    )
    evidence_context = format_context(evidence_hits, max_chars=s.context_max_chars) if evidence_hits else ""

    style_hits = retrieve(
        query=style_query,
        index_dir=s.style_index_dir,
        emb_model_name=s.emb_model_name,
        top_k=s.style_top_k,
        emb_device=s.emb_device,
        emb_batch_size=s.emb_batch_size,
        emb_normalize_embeddings=s.emb_normalize_embeddings,
        emb_use_fp16=s.emb_use_fp16,
        faiss_use_gpu=s.faiss_use_gpu,
    )
    style_context = format_context(style_hits, max_chars=s.style_context_max_chars) if style_hits else ""

    prompt = (s.prompts_dir / "section_prompt.txt").read_text(encoding="utf-8")
    prompt = prompt.replace("{section_title}", section_title)

    user_content = (
        "当前章节骨架（这是本节必须遵循的写作蓝图，不是证据本身）：\n"
        f"{skeleton_brief}\n\n"
        "前文摘要（仅用于术语和逻辑一致，不是新的证据）：\n"
        f"{previous_summary}\n\n"
        "已定义内容表（这些内容后文不得再次完整定义）：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "证据材料（若为空，表示当前未提供 raw 支撑材料，本节应主要依据骨架进行受控展开，不得虚构实验数据或骨架之外的新结论）：\n"
        f"{evidence_context}\n\n"
        "风格参考材料（仅可借鉴写法、段落组织、过渡方式和公式解释方式，不能作为事实来源，不能照抄）：\n"
        f"{style_context}\n"
    )

    text = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_section,
        temperature=s.temperature,
    )
    return _strip_fences(text)


def build_body_tex(section_texts: List[str]) -> str:
    return "\n\n".join(section_texts).strip() + "\n"


# =========================
# 主流程
# =========================

def generate_full_report(s: Settings) -> Path:
    client = SiliconFlowClient(
        api_key=s.api_key,
        base_url=s.base_url,
        model=s.model,
        timeout_s=max(s.timeout_s, 240),
    )

    skeleton_specs = _prepare_skeleton_sections(s, client)

    out_dir = s.outputs_dir / "latex_sections"
    sec_dir = out_dir / "sections"
    sum_dir = out_dir / "summaries"
    sec_dir.mkdir(parents=True, exist_ok=True)
    sum_dir.mkdir(parents=True, exist_ok=True)

    definitions_path = out_dir / "definitions.json"
    definitions = _load_json(
        definitions_path,
        {
            "defined_terms": [],
            "defined_symbols": [],
            "defined_rules": [],
        },
    )

    sections: List[str] = []
    previous_summary = ""

    # 断点续跑：按正文章节文件恢复
    for idx, spec in enumerate(skeleton_specs, 1):
        title = spec["title"]
        sec_path = sec_dir / f"{idx:02d}_{_safe_filename(title)}.tex"
        sum_path = sum_dir / f"{idx:02d}_{_safe_filename(title)}.txt"

        if sec_path.exists():
            sec_text = sec_path.read_text(encoding="utf-8")
            sections.append(sec_text)

            if sum_path.exists():
                previous_summary = sum_path.read_text(encoding="utf-8")
            else:
                previous_summary = summarize_previous(s, client, sec_text)
                sum_path.write_text(previous_summary, encoding="utf-8")
            continue
        else:
            break

    start_idx = len(sections)

    for idx in range(start_idx, len(skeleton_specs)):
        spec = skeleton_specs[idx]
        title = spec["title"]
        brief = spec["brief"]

        sec_path = sec_dir / f"{idx+1:02d}_{_safe_filename(title)}.tex"
        sum_path = sum_dir / f"{idx+1:02d}_{_safe_filename(title)}.txt"

        print(f"==> Generating section {idx+1}/{len(skeleton_specs)}: {title}")

        try:
            sec_text = generate_one_section(
                s=s,
                client=client,
                section_title=title,
                skeleton_brief=brief,
                previous_summary=previous_summary,
                definitions=definitions,
            )

            sec_text = repeat_check_section(
                s=s,
                client=client,
                section_text=sec_text,
                definitions=definitions,
            )

            sec_path.write_text(sec_text, encoding="utf-8")
            print(f"✅ 章节已保存：{sec_path.resolve()}")

            previous_summary = summarize_previous(s, client, sec_text)
            sum_path.write_text(previous_summary, encoding="utf-8")

            new_defs = extract_definitions(s, client, sec_text)
            definitions = _merge_definitions(definitions, new_defs)
            _save_json(definitions_path, definitions)

            sections.append(sec_text)

        except Exception as e:
            print(f"❌ 第 {idx+1} 节生成失败：{title}")
            print(f"错误信息：{e}")
            print("⚠️ 已完成章节已保存，下次运行会断点续跑。")
            raise

    body_text = build_body_tex(sections)
    body_path = out_dir / "body.tex"
    body_path.write_text(body_text, encoding="utf-8")
    print(f"✅ LaTeX 正文已保存：{body_path.resolve()}")

    return body_path