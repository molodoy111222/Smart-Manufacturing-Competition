from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List, Tuple

from ..rag.retrieve import retrieve
from ..rag.format_context import format_context
from .client import SiliconFlowClient
from ..settings import Settings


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


def _strip_latex_fences(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^```(?:latex)?\s*", "", text, flags=re.I)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def _safe_filename(name: str) -> str:
    return re.sub(r'[\\/:*?"<>|]+', "_", name).strip()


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


def _normalize_section_title(title: str) -> str:
    title = title.strip()
    title = re.sub(r"^\d+(\.\d+)*\s*", "", title)
    return title.strip()


def _parse_outline_lines(text: str) -> List[Tuple[str, str]]:
    items = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        s = re.sub(r"^\d+\s*[\.、]\s*", "", s)
        s = re.sub(r"^[-*]\s*", "", s)
        s = s.strip()
        if s:
            items.append((_normalize_section_title(s), ""))
    return items


def _parse_markdown_skeleton(md_text: str) -> List[Dict[str, str]]:
    lines = md_text.splitlines()
    sections: List[Dict[str, str]] = []

    current_title = None
    current_buf: List[str] = []

    for line in lines:
        if line.startswith("## "):
            if current_title is not None:
                sections.append(
                    {
                        "title": _normalize_section_title(current_title),
                        "brief": "\n".join(current_buf).strip(),
                    }
                )
            current_title = line[3:].strip()
            current_buf = []
        else:
            if current_title is not None:
                current_buf.append(line)

    if current_title is not None:
        sections.append(
            {
                "title": _normalize_section_title(current_title),
                "brief": "\n".join(current_buf).strip(),
            }
        )

    return [x for x in sections if x["title"]]


def _build_evidence_query(
    section_title: str,
    section_brief: str,
    previous_summary: str,
    definitions: Dict,
) -> str:
    brief = section_brief.replace("\n", " ").strip()
    if len(brief) > 450:
        brief = brief[:450]

    summary = previous_summary.replace("\n", " ").strip()
    if len(summary) > 240:
        summary = summary[:240]

    terms = definitions.get("defined_terms", [])[:8]
    symbols = definitions.get("defined_symbols", [])[:5]

    term_text = " ".join(terms)
    symbol_text = " ".join(symbols)

    return f"{section_title}\n{brief}\n{summary}\n{term_text}\n{symbol_text}".strip()


def _build_style_query(
    section_title: str,
    section_brief: str,
) -> str:
    brief = section_brief.replace("\n", " ").strip()
    if len(brief) > 350:
        brief = brief[:350]
    return f"{section_title}\n{brief}\n学术论文写法 章节组织 公式解释 段落衔接".strip()


def generate_outline_or_skeleton(s: Settings, client: SiliconFlowClient) -> List[Dict[str, str]]:
    out_dir = s.outputs_dir / "latex_sections"
    out_dir.mkdir(parents=True, exist_ok=True)

    if s.skeleton_path.exists():
        md_text = s.skeleton_path.read_text(encoding="utf-8")
        sections = _parse_markdown_skeleton(md_text)
        if not sections:
            raise RuntimeError("❌ writing_skeleton.md 存在，但未解析到任何 `## ` 一级章节。")
        outline_path = out_dir / "outline.txt"
        outline_path.write_text(
            "\n".join([x["title"] for x in sections]),
            encoding="utf-8",
        )
        skeleton_dump_path = out_dir / "parsed_skeleton.json"
        skeleton_dump_path.write_text(
            json.dumps(sections, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(f"✅ 已使用写作骨架：{s.skeleton_path.resolve()}")
        return sections

    outline_path = out_dir / "outline.txt"
    if outline_path.exists():
        existing = outline_path.read_text(encoding="utf-8")
        items = _parse_outline_lines(existing)
        if items:
            print("✅ 检测到已有 outline.txt，直接复用。")
            return [{"title": t, "brief": b} for t, b in items]

    prompt = (s.prompts_dir / "outline_prompt.txt").read_text(encoding="utf-8")
    resp = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content="请基于证据材料，为论文生成正文一级标题列表。",
        max_tokens=s.max_tokens_outline,
        temperature=s.temperature,
    )

    items = _parse_outline_lines(resp)
    if len(items) < 5:
        raise RuntimeError("❌ 生成的大纲过短，请检查 outline_prompt.txt 或模型输出。")

    outline_path.write_text("\n".join([t for t, _ in items]), encoding="utf-8")
    print(f"✅ 大纲已保存：{outline_path.resolve()}")
    return [{"title": t, "brief": b} for t, b in items]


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
    return _strip_latex_fences(checked)


def generate_one_section(
    s: Settings,
    client: SiliconFlowClient,
    section_title: str,
    section_brief: str,
    previous_summary: str,
    definitions: Dict,
) -> str:
    evidence_query = _build_evidence_query(
        section_title=section_title,
        section_brief=section_brief,
        previous_summary=previous_summary,
        definitions=definitions,
    )
    style_query = _build_style_query(
        section_title=section_title,
        section_brief=section_brief,
    )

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
    evidence_context = format_context(evidence_hits, max_chars=s.context_max_chars)

    style_context = ""
    if (s.style_index_dir / "faiss.index").exists():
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
        style_context = format_context(style_hits, max_chars=s.style_context_max_chars)

    prompt = (s.prompts_dir / "section_prompt.txt").read_text(encoding="utf-8")
    prompt = prompt.replace("{section_title}", section_title)

    user_content = (
        "当前章节骨架（这是本节必须遵循的写作蓝图，不是证据本身）：\n"
        f"{section_brief}\n\n"
        "前文摘要（仅用于术语和逻辑一致，不是新的证据）：\n"
        f"{previous_summary}\n\n"
        "已定义内容表（这些内容后文不得再次完整定义）：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "证据材料（可用于事实、定义、公式、推导和论证）：\n"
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

    return _strip_latex_fences(text)


def build_body_tex(section_texts: List[str]) -> str:
    return "\n\n".join(section_texts).strip() + "\n"


def generate_full_report(s: Settings) -> Path:
    client = SiliconFlowClient(
        api_key=s.api_key,
        base_url=s.base_url,
        model=s.model,
        timeout_s=max(s.timeout_s, 240),
    )

    section_specs = generate_outline_or_skeleton(s, client)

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

    for idx, spec in enumerate(section_specs, 1):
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

    for idx in range(start_idx, len(section_specs)):
        spec = section_specs[idx]
        title = spec["title"]
        brief = spec["brief"]

        sec_path = sec_dir / f"{idx+1:02d}_{_safe_filename(title)}.tex"
        sum_path = sum_dir / f"{idx+1:02d}_{_safe_filename(title)}.txt"

        print(f"==> Generating section {idx+1}/{len(section_specs)}: {title}")

        try:
            sec_text = generate_one_section(
                s=s,
                client=client,
                section_title=title,
                section_brief=brief,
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