from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List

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
            titles.append(s)
    return titles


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


def generate_outline(s: Settings, client: SiliconFlowClient) -> List[str]:
    out_dir = s.outputs_dir / "latex_sections"
    out_dir.mkdir(parents=True, exist_ok=True)

    outline_path = out_dir / "outline.txt"
    if outline_path.exists():
        existing = outline_path.read_text(encoding="utf-8")
        titles = _parse_outline_lines(existing)
        if titles:
            print("✅ 检测到已有 outline.txt，直接复用。")
            return titles

    prompt = (s.prompts_dir / "outline_prompt.txt").read_text(encoding="utf-8")
    resp = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content="请给出报告大纲标题列表。",
        max_tokens=s.max_tokens_outline,
        temperature=s.temperature,
    )

    titles = _parse_outline_lines(resp)
    if len(titles) < 5:
        raise RuntimeError("❌ 生成的大纲过短，请检查 outline_prompt.txt 或模型输出。")

    outline_path.write_text("\n".join(titles), encoding="utf-8")
    print(f"✅ 大纲已保存：{outline_path.resolve()}")
    return titles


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
    previous_summary: str,
    definitions: Dict,
) -> str:
    query = (
        f"{section_title} discrete-event simulation wafer fab "
        f"lithography etching testing batch machine breakdown repair "
        f"WIP cycle time bottleneck"
    )

    hits = retrieve(
        query=query,
        index_dir=s.index_dir,
        emb_model_name=s.emb_model_name,
        top_k=s.top_k,
    )
    context = format_context(hits, max_chars=s.context_max_chars)

    prompt = (s.prompts_dir / "section_prompt.txt").read_text(encoding="utf-8")
    prompt = prompt.replace("{section_title}", section_title)

    user_content = (
        "前文摘要（仅用于术语和逻辑一致，不是新的证据）：\n"
        f"{previous_summary}\n\n"
        "已定义内容表（这些内容后文不得再次完整定义）：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "证据材料：\n"
        f"{context}\n"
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

    titles = generate_outline(s, client)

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

    # 断点恢复：如果已有章节，则顺序读入并恢复摘要、definitions
    for idx, title in enumerate(titles, 1):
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

    for idx in range(start_idx, len(titles)):
        title = titles[idx]
        sec_path = sec_dir / f"{idx+1:02d}_{_safe_filename(title)}.tex"
        sum_path = sum_dir / f"{idx+1:02d}_{_safe_filename(title)}.txt"

        print(f"==> Generating section {idx+1}/{len(titles)}: {title}")

        try:
            sec_text = generate_one_section(
                s=s,
                client=client,
                section_title=title,
                previous_summary=previous_summary,
                definitions=definitions,
            )

            # 重复检查
            sec_text = repeat_check_section(
                s=s,
                client=client,
                section_text=sec_text,
                definitions=definitions,
            )

            sec_path.write_text(sec_text, encoding="utf-8")
            print(f"✅ 章节已保存：{sec_path.resolve()}")

            # 摘要
            previous_summary = summarize_previous(s, client, sec_text)
            sum_path.write_text(previous_summary, encoding="utf-8")

            # 抽取并更新 definitions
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