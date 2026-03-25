"""
报告生成核心模块（带进度条、流式输出、断点续传、论文组装）
"""
from __future__ import annotations

import json
import re
import shutil
import os
from pathlib import Path
from typing import Dict, List, Optional
from tqdm import tqdm

from ..ingest.clean import basic_clean, truncate_references
from ..ingest.load_texts import load_raw_texts
from ..rag.format_context import format_context
from ..rag.retrieve import retrieve
from ..settings import Settings
from .client import MiniMaxClient, stream_chat


# =========================
# 基础工具
# =========================

def _call_llm(
    client: MiniMaxClient,
    system_prompt: str,
    user_content: str,
    max_tokens: int,
    temperature: float,
    stream: bool = False,
) -> str:
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_content},
    ]
    
    if stream:
        return stream_chat(
            client=client,
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
        )
    else:
        return client.chat(
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
            max_retries=3,
            retry_wait_s=8,
        )


def _strip_fences(text: str) -> str:
    """去除代码围栏"""
    text = text.strip()
    text = re.sub(r"^```(?:latex|markdown|md|json|txt)?\s*", "", text, flags=re.I)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def _strip_thinking_blocks(text: str) -> str:
    """去除 <thinking> 和<think>块等内部推理内容"""
    text = re.sub(r"<think>[\s\S]*?</think>", "", text)
    text = re.sub(r"<thinking>[\s\S]*?</thinking>", "", text, flags=re.IGNORECASE)
    return text.strip()


def _safe_filename(name: str) -> str:
    """安全文件名"""
    return re.sub(r'[\\/:*?"<>|]+', "_", name).strip()[:80]


def _normalize_section_title(title: str) -> str:
    """规范化章节标题"""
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
    """合并定义"""
    merged = {"defined_terms": [], "defined_symbols": [], "defined_rules": []}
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


def _safe_write(path: Path, content: str) -> None:
    """安全写入：先写临时文件，成功后再重命名"""
    temp_path = path.with_suffix(path.suffix + ".tmp")
    temp_path.write_text(content, encoding="utf-8")
    if os.path.getsize(temp_path) > 0:
        temp_path.replace(path)
    else:
        raise RuntimeError("写入失败，文件为空")


# =========================
# 解析工具
# =========================

def _parse_markdown_document_into_sections(md_text: str) -> List[Dict[str, str]]:
    """按二级章节（##）拆分 Markdown"""
    lines = md_text.splitlines()
    sections: List[Dict[str, str]] = []
    current_title = None
    current_buf: List[str] = []

    for line in lines:
        if line.startswith("## "):
            if current_title is not None:
                body = "\n".join(current_buf).strip()
                sections.append({
                    "title": _normalize_section_title(current_title),
                    "body": body,
                })
            current_title = line[3:].strip()
            current_buf = [line]
        else:
            if current_title is not None:
                current_buf.append(line)

    if current_title is not None:
        body = "\n".join(current_buf).strip()
        sections.append({
            "title": _normalize_section_title(current_title),
            "body": body,
        })

    return [x for x in sections if x["title"] and x["body"].strip()]


def _parse_outline_lines(text: str) -> List[str]:
    """解析大纲行"""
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
    """从 Markdown 中提取二级标题"""
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("## "):
            return _normalize_section_title(s[3:].strip())
    return fallback


def _collect_raw_material_text(raw_dir: Path, max_chars: int = 50000) -> str:
    """收集原始材料文本（增加默认上限）"""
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
# 大纲阶段
# =========================

def _is_valid_outline(titles: List[str]) -> bool:
    """检查大纲是否有效（不是系统 prompt 或乱码）"""
    if len(titles) < 3:
        return False
    # 如果超过一半的标题包含系统 prompt 关键词，说明 LLM 把 prompt 当回答了
    suspicious = sum(1 for t in titles if any(kw in t for kw in ["你是一", "你的任务", "## ", "输入", "输出", "## 你的", "请收", "markdown"]))
    if suspicious > len(titles) // 2:
        return False
    # 正常标题长度 4~20 字
    if not all(4 <= len(t) <= 30 for t in titles):
        return False
    return True


def _generate_outline_with_retry(s: Settings, client: MiniMaxClient, raw_text: str, max_attempts: int = 3) -> List[str]:
    """带重试的大纲生成，防止 LLM 输出 prompt 原文"""
    for attempt in range(max_attempts):
        titles = _generate_outline_from_raw(s, client, raw_text)
        if _is_valid_outline(titles):
            return titles
        print(f"\n⚠️ 第 {attempt+1} 次大纲生成无效（疑似输出 prompt 原文），正在重试...")
    print(f"\n⚠️ 大纲可能异常，建议人工检查后继续")
    return titles


def _generate_outline_from_raw(s: Settings, client: MiniMaxClient, raw_text: str) -> List[str]:
    """从原始材料生成大纲"""
    print("\n📋 正在生成论文大纲...")
    prompt = (s.prompts_dir / "outline_prompt.txt").read_text(encoding="utf-8")
    # 注入论文主题
    user_content = f"【论文主题】{s.paper_topic}\n\n【证据材料】\n{raw_text}"
    
    resp = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_outline,
        temperature=0.2,
        stream=True,
    )
    resp = _strip_thinking_blocks(resp)
    titles = _parse_outline_lines(resp)
    
    # 可配置的最小章节数检查
    min_required = s.min_outline_sections
    if min_required > 0 and len(titles) < min_required:
        raise RuntimeError(
            f"❌ 生成的大纲仅有 {len(titles)} 个章节，少于最低要求的 {min_required} 个章节。"
            f"\n生成的大纲：\n" + "\n".join(f"  {i+1}. {t}" for i, t in enumerate(titles))
        )
    
    print(f"\n✅ 大纲生成完成，共 {len(titles)} 个章节")
    for i, t in enumerate(titles, 1):
        print(f"  {i}. {t}")
    return titles


def _summarize_skeleton_section(s: Settings, client: MiniMaxClient, skeleton_md: str) -> str:
    """总结骨架章节"""
    prompt = (s.prompts_dir / "skeleton_summary_prompt.txt").read_text(encoding="utf-8")
    return _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=skeleton_md,
        max_tokens=s.max_tokens_skeleton_summary,
        temperature=0.2,
    )


def _extract_skeleton_definitions(s: Settings, client: MiniMaxClient, skeleton_md: str) -> Dict:
    """抽取骨架中的定义"""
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
        data = {"defined_terms": [], "defined_symbols": [], "defined_rules": []}
    for k in ["defined_terms", "defined_symbols", "defined_rules"]:
        if k not in data or not isinstance(data[k], list):
            data[k] = []
    return data


def _repeat_check_skeleton_section(
    s: Settings, client: MiniMaxClient, skeleton_md: str, definitions: Dict
) -> str:
    """骨架重复检查"""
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
    s: Settings, client: MiniMaxClient, section_title: str,
    previous_summary: str, definitions: Dict
) -> str:
    """生成单个骨架章节"""
    query = _build_skeleton_query(section_title, previous_summary, definitions)

    evidence_hits = retrieve(
        query=query,
        index_dir=s.index_dir,
        emb_api_key=s.qwen_api_key,
        emb_model=s.emb_model,
        emb_dimensions=s.emb_dimensions,
        emb_batch_size=s.emb_batch_size,
        top_k=s.top_k,
    )
    evidence_context = format_context(evidence_hits, max_chars=s.context_max_chars) if evidence_hits else ""

    prompt = (s.prompts_dir / "skeleton_section_prompt.txt").read_text(encoding="utf-8")
    prompt = prompt.replace("{section_title}", section_title)

    user_content = (
        f"【论文主题】{s.paper_topic}\n\n"
        "【前文章节骨架摘要】（用于保证章节衔接与逻辑连续）：\n"
        f"{previous_summary}\n\n"
        "【已定义内容表】（这些内容后文不得重复完整定义）：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "【证据材料】：\n"
        f"{evidence_context}\n"
    )

    text = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_skeleton_section,
        temperature=0.3,
        stream=True,
    )
    return _strip_thinking_blocks(_strip_fences(text))


def _generate_skeleton_sections_from_raw(s: Settings, client: MiniMaxClient) -> List[Dict[str, str]]:
    """从原始材料生成骨架章节"""
    raw_text = _collect_raw_material_text(s.raw_dir)
    if not raw_text:
        raise RuntimeError("❌ 证据材料为空，无法生成骨架。")

    titles = _generate_outline_with_retry(s, client, raw_text)

    # 根据配置筛选章节范围
    if s.generate_chapters:
        valid_indices = [i - 1 for i in s.generate_chapters if 1 <= i <= len(titles)]
        if not valid_indices:
            raise RuntimeError(
                f"❌ 配置的章节范围 {s.generate_chapters} 与大纲章节数 {len(titles)} 不匹配。"
            )
        titles = [titles[i] for i in valid_indices]
        print(f"\n🎯 仅生成指定章节（共 {len(titles)} 章）")

    out_root = s.outputs_dir / "skeleton_sections"
    sections_dir = out_root / "sections"
    summaries_dir = out_root / "summaries"
    _reset_dir(out_root)
    sections_dir.mkdir(parents=True, exist_ok=True)
    summaries_dir.mkdir(parents=True, exist_ok=True)

    (out_root / "outline.txt").write_text("\n".join(titles), encoding="utf-8")

    definitions_path = out_root / "definitions.json"
    definitions = {"defined_terms": [], "defined_symbols": [], "defined_rules": []}
    _save_json(definitions_path, definitions)

    previous_summary = ""
    section_specs: List[Dict[str, str]] = []

    print("\n📝 正在生成章节骨架...")
    for idx, title in enumerate(tqdm(titles, desc="骨架生成", unit="章"), 1):
        print(f"\n{'='*60}")
        print(f"📖 章节 {idx}/{len(titles)}: {title}")
        print(f"{'='*60}")

        sec_md = _generate_one_skeleton_section(
            s=s, client=client, section_title=title,
            previous_summary=previous_summary, definitions=definitions,
        )

        sec_md = _repeat_check_skeleton_section(
            s=s, client=client, skeleton_md=sec_md, definitions=definitions,
        )

        actual_title = _extract_title_from_section_markdown(sec_md, fallback=title)
        sec_path = sections_dir / f"{idx:02d}_{_safe_filename(actual_title)}.md"
        _safe_write(sec_path, sec_md.strip() + "\n")

        sum_text = _summarize_skeleton_section(s, client, sec_md)
        sum_path = summaries_dir / f"{idx:02d}_{_safe_filename(actual_title)}.txt"
        _safe_write(sum_path, sum_text)

        new_defs = _extract_skeleton_definitions(s, client, sec_md)
        definitions = _merge_definitions(definitions, new_defs)
        _save_json(definitions_path, definitions)

        previous_summary = sum_text

        section_specs.append({"title": actual_title, "body": sec_md.strip()})

    combined = "\n\n".join([x["body"] for x in section_specs]).strip() + "\n"
    (out_root / "writing_skeleton.md").write_text(combined, encoding="utf-8")
    s.skeleton_path.write_text(combined, encoding="utf-8")

    print(f"\n✅ 骨架生成完成！共 {len(section_specs)} 个章节")
    return section_specs


def _load_skeleton_sections_from_outputs(s: Settings) -> List[Dict[str, str]]:
    """从输出目录加载骨架章节"""
    sections_dir = s.outputs_dir / "skeleton_sections" / "sections"
    if not sections_dir.exists():
        raise RuntimeError("❌ 未找到骨架章节。")

    files = sorted(sections_dir.glob("*.md"), key=lambda p: int(re.match(r"(\d+)", p.name).group(1)) if re.match(r"\d+", p.name) else 0)
    if not files:
        raise RuntimeError("❌ 骨架章节目录为空。")

    specs: List[Dict[str, str]] = []
    for p in files:
        text = p.read_text(encoding="utf-8")
        title = _extract_title_from_section_markdown(
            text, fallback=re.sub(r"^\d+_", "", p.stem)
        )
        specs.append({"title": title, "brief": text.strip(), "path": str(p)})
    return specs


def _prepare_skeleton_sections(s: Settings, client: MiniMaxClient) -> List[Dict[str, str]]:
    """准备骨架章节"""
    if s.skeleton_mode == "from_raw":
        raw_text = _collect_raw_material_text(s.raw_dir)
        if raw_text:
            _generate_skeleton_sections_from_raw(s, client)
        else:
            raise RuntimeError("❌ 证据材料为空。")
    else:
        raise RuntimeError(f"❌ 仅支持 from_raw 模式。")

    return _load_skeleton_sections_from_outputs(s)


# =========================
# 正文阶段
# =========================

def _build_skeleton_query(section_title: str, previous_summary: str, definitions: Dict) -> str:
    summary = previous_summary.replace("\n", " ").strip()
    if len(summary) > 220:
        summary = summary[:220]
    terms = definitions.get("defined_terms", [])[:8]
    symbols = definitions.get("defined_symbols", [])[:5]
    return f"{section_title}\n{summary}\n{' '.join(terms)}\n{' '.join(symbols)}".strip()


def _build_evidence_query(section_title: str, skeleton_brief: str, previous_summary: str, definitions: Dict) -> str:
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


def summarize_previous(s: Settings, client: MiniMaxClient, section_text: str) -> str:
    """总结前文"""
    prompt = (s.prompts_dir / "summary_prompt.txt").read_text(encoding="utf-8")
    return _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=section_text,
        max_tokens=s.max_tokens_summary,
        temperature=0.2,
    )


def extract_definitions(s: Settings, client: MiniMaxClient, section_text: str) -> Dict:
    """抽取定义"""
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
        data = {"defined_terms": [], "defined_symbols": [], "defined_rules": []}
    for k in ["defined_terms", "defined_symbols", "defined_rules"]:
        if k not in data or not isinstance(data[k], list):
            data[k] = []
    return data


def repeat_check_section(s: Settings, client: MiniMaxClient, section_text: str, definitions: Dict) -> str:
    """正文重复检查"""
    prompt = (s.prompts_dir / "repeat_check_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        "已定义内容表：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "当前节 Markdown 正文：\n"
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
    s: Settings, client: MiniMaxClient, section_title: str,
    skeleton_brief: str, previous_summary: str, definitions: Dict
) -> str:
    """生成单个正文章节（带流式输出）"""
    evidence_query = _build_evidence_query(section_title, skeleton_brief, previous_summary, definitions)
    style_query = _build_style_query(section_title, skeleton_brief)

    print(f"   🔍 检索相关证据...")
    evidence_hits = retrieve(
        query=evidence_query,
        index_dir=s.index_dir,
        emb_api_key=s.qwen_api_key,
        emb_model=s.emb_model,
        emb_dimensions=s.emb_dimensions,
        emb_batch_size=s.emb_batch_size,
        top_k=s.top_k,
    )
    evidence_context = format_context(evidence_hits, max_chars=s.context_max_chars) if evidence_hits else ""

    print(f"   🔍 检索风格参考...")
    style_hits = retrieve(
        query=style_query,
        index_dir=s.style_index_dir,
        emb_api_key=s.qwen_api_key,
        emb_model=s.emb_model,
        emb_dimensions=s.emb_dimensions,
        emb_batch_size=s.emb_batch_size,
        top_k=s.style_top_k,
    )
    style_context = format_context(style_hits, max_chars=s.style_context_max_chars) if style_hits else ""

    prompt = (s.prompts_dir / "section_prompt.txt").read_text(encoding="utf-8")
    prompt = prompt.replace("{section_title}", section_title)
    prompt = prompt.replace("{paper_topic}", s.paper_topic)

    user_content = (
        f"【论文主题】{s.paper_topic}\n\n"
        "【当前章节骨架】（这是本节必须遵循的写作蓝图）：\n"
        f"{skeleton_brief}\n\n"
        "【前文摘要】（仅用于术语和逻辑一致）：\n"
        f"{previous_summary}\n\n"
        "【已定义内容表】（后文不得重复完整定义）：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "【证据材料】：\n"
        f"{evidence_context}\n\n"
        "【风格参考材料】（仅借鉴写法，不能照抄）：\n"
        f"{style_context}\n"
    )

    text = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_section,
        temperature=s.temperature,
        stream=True,
    )
    return _strip_thinking_blocks(_strip_fences(text))


# =========================
# 论文组装
# =========================

def _generate_abstract(s: Settings, client: MiniMaxClient, body_text: str) -> str:
    """根据正文生成摘要"""
    if s.paper_abstract:
        return s.paper_abstract

    print("\n📝 正在生成摘要...")
    prompt_text = f"""你是一名中文学术论文写作助手。

请根据提供的论文正文，撰写一篇学术论文摘要。

【论文主题】：{s.paper_topic}

要求：
1. 字数控制在 300~500 字
2. 涵盖研究背景、目的、方法、主要发现或贡献
3. 使用第三人称撰写
4. 语言严谨、学术化
5. 直接输出摘要正文，不要加"摘要"标题，不要加解释

论文正文：
"""
    abstract = _call_llm(
        client=client,
        system_prompt="你是一名中文学术论文写作助手。",
        user_content=prompt_text + body_text[:8000],
        max_tokens=s.max_tokens_front_matter,
        temperature=0.3,
    )
    abstract = _strip_fences(abstract).strip()
    if len(abstract) > s.abstract_max_chars:
        abstract = abstract[:s.abstract_max_chars]
        # 在句号处截断
        last_period = abstract.rfind("。")
        if last_period > 100:
            abstract = abstract[:last_period + 1]
    print(f"✅ 摘要生成完成（{len(abstract)} 字）")
    return abstract


def _build_paper_front_matter(s: Settings, client: Optional[MiniMaxClient] = None, body_text: str = "") -> str:
    """构建论文前置部分（标题、摘要、关键词、目录占位）"""
    lines = []
    
    # 标题
    lines.append(f"# {s.paper_title}")
    lines.append("")
    
    # 作者
    if s.paper_authors:
        lines.append(f"**作者：** {s.paper_authors}")
        lines.append("")
    
    # 摘要
    abstract = ""
    if s.auto_abstract and client and body_text:
        abstract = _generate_abstract(s, client, body_text)
    elif s.paper_abstract:
        abstract = s.paper_abstract
    if abstract:
        lines.append("## 摘要")
        lines.append("")
        lines.append(abstract)
        lines.append("")
    
    # 关键词
    if s.paper_keywords:
        lines.append(f"**关键词：** {s.paper_keywords}")
        lines.append("")
    
    # 目录占位
    lines.append("## 目录")
    lines.append("")
    lines.append("> （目录待排版软件自动生成）")
    lines.append("")
    
    lines.append("---")
    lines.append("")
    
    return "\n".join(lines)


def _assemble_paper(
    s: Settings,
    client: Optional[MiniMaxClient],
    sections: List[str],
    skeleton_specs: List[Dict[str, str]],
) -> str:
    """将所有章节组装成完整论文"""
    # 构建正文
    body_parts: List[str] = []
    for idx, (spec, sec_text) in enumerate(zip(skeleton_specs, sections), 1):
        title = spec["title"]
        body_parts.append(f"## {title}\n")
        # 去除章节内的 ## 标题（因为外层已经是 ## 了）
        lines = sec_text.splitlines()
        for line in lines:
            if line.startswith("## "):
                # 将子章节降一级
                body_parts.append("### " + line[3:] + "\n")
            else:
                body_parts.append(line + "\n")
        body_parts.append("\n")
    
    body_text = "".join(body_parts)
    
    # 构建前置部分
    front_matter = _build_paper_front_matter(s, client, body_text)
    
    # 组装完整论文
    paper = front_matter + body_text
    
    return paper


# =========================
# 主流程
# =========================

def generate_full_report(s: Settings) -> Path:
    """生成完整论文（Markdown 格式）"""
    client = MiniMaxClient(
        api_key=s.api_key,
        base_url=s.base_url,
        model=s.model,
        timeout_s=max(s.timeout_s, 240),
    )

    # ===== 每次运行前完全清空旧输出 =====
    out_dir = s.outputs_dir / "markdown_sections"
    _reset_dir(out_dir)  # 清空 markdown_sections（章节正文 + 摘要）
    _reset_dir(s.outputs_dir / "skeleton_sections")  # 清空骨架
    if (s.outputs_dir / "paper.md").exists():
        (s.outputs_dir / "paper.md").unlink()  # 删除旧论文
    print("🗑️  已清空上一次的生成结果，重新开始")

    skeleton_specs = _prepare_skeleton_sections(s, client)

    # 创建输出目录
    sec_dir = out_dir / "sections"
    sum_dir = out_dir / "summaries"
    sec_dir.mkdir(parents=True, exist_ok=True)
    sum_dir.mkdir(parents=True, exist_ok=True)

    definitions_path = out_dir / "definitions.json"
    definitions = _load_json(definitions_path, {"defined_terms": [], "defined_symbols": [], "defined_rules": []})

    sections: List[str] = []
    previous_summary = ""

    # 断点续跑 - 检查已完成章节
    print("\n📋 检查已完成的章节...")
    completed_count = 0
    for idx, spec in enumerate(skeleton_specs, 1):
        title = spec["title"]
        sec_path = sec_dir / f"{idx:02d}_{_safe_filename(title)}.md"
        sum_path = sum_dir / f"{idx:02d}_{_safe_filename(title)}.txt"

        if sec_path.exists() and sec_path.stat().st_size > 0:
            sec_text = sec_path.read_text(encoding="utf-8")
            sections.append(sec_text)
            if sum_path.exists():
                previous_summary = sum_path.read_text(encoding="utf-8")
            else:
                previous_summary = summarize_previous(s, client, sec_text)
                _safe_write(sum_path, previous_summary)
            completed_count += 1
        else:
            break

    if completed_count > 0:
        print(f"   ✅ 已跳过 {completed_count} 个已完成章节")
    else:
        print("   📝 从头开始生成")

    start_idx = len(sections)

    # 生成正文
    print("\n" + "=" * 60)
    print("✍️  开始生成论文正文...")
    print("=" * 60)

    for idx in range(start_idx, len(skeleton_specs)):
        spec = skeleton_specs[idx]
        title = spec["title"]
        brief = spec["brief"]

        sec_path = sec_dir / f"{idx+1:02d}_{_safe_filename(title)}.md"
        sum_path = sum_dir / f"{idx+1:02d}_{_safe_filename(title)}.txt"

        print(f"\n{'='*60}")
        print(f"📄 正文章节 {idx+1}/{len(skeleton_specs)}: {title}")
        print(f"{'='*60}")

        try:
            sec_text = generate_one_section(
                s=s, client=client, section_title=title,
                skeleton_brief=brief, previous_summary=previous_summary, definitions=definitions,
            )

            print(f"\n🔍 正在检查重复内容...")
            sec_text = repeat_check_section(
                s=s, client=client, section_text=sec_text, definitions=definitions,
            )

            _safe_write(sec_path, sec_text)
            print(f"✅ 章节已保存：{sec_path.resolve()}")

            previous_summary = summarize_previous(s, client, sec_text)
            _safe_write(sum_path, previous_summary)

            new_defs = extract_definitions(s, client, sec_text)
            definitions = _merge_definitions(definitions, new_defs)
            _save_json(definitions_path, definitions)

            sections.append(sec_text)

        except KeyboardInterrupt:
            print(f"\n⚠️ 用户中断，已保存 {len(sections)} 个章节")
            print("   下次运行将自动从断点继续")
            raise
        except Exception as e:
            print(f"\n❌ 第 {idx+1} 节生成失败：{title}")
            print(f"错误信息：{e}")
            print("⚠️ 已完成章节已保存，下次运行会断点续跑。")
            raise

    # ===== 新增：组装完整论文 =====
    print("\n" + "=" * 60)
    print("📖 正在组装完整论文...")
    print("=" * 60)
    
    # 保存散落的正文
    body_text = "\n\n".join(sections).strip() + "\n"
    body_path = out_dir / "body.md"
    body_path.write_text(body_text, encoding="utf-8")
    print(f"✅ 各章节正文已保存：{body_path.resolve()}")

    # 组装完整论文
    paper_text = _assemble_paper(s, client, sections, skeleton_specs)
    paper_path = s.outputs_dir / "paper.md"
    paper_path.write_text(paper_text, encoding="utf-8")
    print(f"✅ 完整论文已保存：{paper_path.resolve()}")

    return paper_path
