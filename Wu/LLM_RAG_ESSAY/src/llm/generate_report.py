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


def _latex_escape_text(text: str) -> str:
    if not text:
        return ""
    escaped = text
    replacements = [
        ("\\", r"\textbackslash{}"),
        ("&", r"\&"),
        ("%", r"\%"),
        ("$", r"\$"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("{", r"\{"),
        ("}", r"\}"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
    ]
    for a, b in replacements:
        escaped = escaped.replace(a, b)
    accent_replacements = [
        ("\u00e1", r"{\'a}"),
        ("\u00e0", r"{\`a}"),
        ("\u00e2", r"{\^a}"),
        ("\u00e3", r"{\~a}"),
        ("\u00e9", r"{\'e}"),
        ("\u00e8", r"{\`e}"),
        ("\u00ea", r"{\^e}"),
        ("\u00ed", r"{\'\i}"),
        ("\u00ec", r"{\`\i}"),
        ("\u00ee", r"{\^\i}"),
        ("\u00f3", r"{\'o}"),
        ("\u00f2", r"{\`o}"),
        ("\u00f4", r"{\^o}"),
        ("\u00f5", r"{\~o}"),
        ("\u00fa", r"{\'u}"),
        ("\u00f9", r"{\`u}"),
        ("\u00fb", r"{\^u}"),
        ("\u00e7", r"{\c{c}}"),
        ("\u00f1", r"{\~n}"),
        ("\u00c1", r"{\'A}"),
        ("\u00c0", r"{\`A}"),
        ("\u00c2", r"{\^A}"),
        ("\u00c3", r"{\~A}"),
        ("\u00c9", r"{\'E}"),
        ("\u00c8", r"{\`E}"),
        ("\u00ca", r"{\^E}"),
        ("\u00cd", r"{\'I}"),
        ("\u00cc", r"{\`I}"),
        ("\u00ce", r"{\^I}"),
        ("\u00d3", r"{\'O}"),
        ("\u00d2", r"{\`O}"),
        ("\u00d4", r"{\^O}"),
        ("\u00d5", r"{\~O}"),
        ("\u00da", r"{\'U}"),
        ("\u00d9", r"{\`U}"),
        ("\u00db", r"{\^U}"),
        ("\u00c7", r"{\c{C}}"),
        ("\u00d1", r"{\~N}"),
    ]
    for a, b in accent_replacements:
        escaped = escaped.replace(a, b)
    return escaped


def _strip_outer_punctuation(text: str) -> str:
    cleaned = (text or "").strip().strip(" ,.;")
    lowered = cleaned.lower()
    placeholders = [
        "not specified",
        "not specified in provided text",
        "not specified in provided summaries",
        "not specified in chunks",
        "evidence incomplete",
        "evidence incomplete (not specified in body text)",
    ]
    if any(lowered.startswith(item) for item in placeholders):
        return ""
    return cleaned


def _format_ieee_authors(authors: str) -> str:
    raw = [part.strip() for part in (authors or "").split(",") if part.strip()]
    if not raw:
        return ""

    formatted: List[str] = []
    for name in raw:
        tokens = [tok for tok in re.split(r"\s+", name) if tok]
        if len(tokens) == 1:
            formatted.append(tokens[0])
            continue
        family = tokens[-1]
        initials = []
        for tok in tokens[:-1]:
            clean = tok.strip(". ")
            if clean:
                initials.append(f"{clean[0]}.")
        if initials:
            formatted.append(" ".join(initials + [family]))
        else:
            formatted.append(family)

    if len(formatted) == 1:
        return formatted[0]
    if len(formatted) == 2:
        return f"{formatted[0]} and {formatted[1]}"
    return ", ".join(formatted[:-1]) + f", and {formatted[-1]}"


def _first_nonempty(*values: str) -> str:
    for value in values:
        text = _strip_outer_punctuation(str(value or ""))
        if text:
            return text
    return ""


def _build_ieee_reference_entry(meta: Dict, ref_id: int) -> str:
    authors = _format_ieee_authors(str(meta.get("authors") or "").strip())
    title = _strip_outer_punctuation(str(meta.get("title") or "").strip())
    year = _strip_outer_punctuation(str(meta.get("year") or "").strip())
    doi = _strip_outer_punctuation(str(meta.get("doi") or "").strip())
    arnumber = _strip_outer_punctuation(str(meta.get("arnumber") or "").strip())
    document_url = _strip_outer_punctuation(str(meta.get("document_url") or "").strip())
    venue = _first_nonempty(
        str(meta.get("publication_title") or ""),
        str(meta.get("journal") or ""),
        str(meta.get("booktitle") or ""),
    )
    publisher = _strip_outer_punctuation(str(meta.get("publisher") or "").strip())
    volume = _strip_outer_punctuation(str(meta.get("volume") or "").strip())
    issue = _strip_outer_punctuation(str(meta.get("issue") or "").strip())
    pages = _strip_outer_punctuation(str(meta.get("pages") or "").strip())
    content_type = str(meta.get("content_type") or "").strip().lower()
    pages = pages.replace("-", "--")

    item_parts: List[str] = []
    if authors:
        item_parts.append(_latex_escape_text(authors) + ",")
    if title:
        item_parts.append("``" + _latex_escape_text(title) + ",''")
    if venue:
        if "conference" in content_type or "proceeding" in content_type:
            item_parts.append("in " + r"\textit{" + _latex_escape_text(venue) + "},")
        else:
            item_parts.append(r"\textit{" + _latex_escape_text(venue) + "},")
    if volume:
        item_parts.append("vol. " + _latex_escape_text(volume) + ",")
    if issue:
        item_parts.append("no. " + _latex_escape_text(issue) + ",")
    if pages:
        item_parts.append("pp. " + _latex_escape_text(pages) + ",")
    if year:
        item_parts.append(_latex_escape_text(year) + ",")
    elif publisher:
        item_parts.append(_latex_escape_text(publisher) + ".")
    if doi:
        item_parts.append("doi: " + _latex_escape_text(doi) + ".")
    elif arnumber:
        item_parts.append("Art. no. " + _latex_escape_text(arnumber) + ".")

    return " ".join(item_parts)


def _build_reference_query(
    section_title: str,
    skeleton_brief: str,
    previous_summary: str,
) -> Tuple[str, Dict[int, str], Dict[str, Dict]]:
    brief = skeleton_brief.replace("\n", " ").strip()
    if len(brief) > 450:
        brief = brief[:450]

    summary = previous_summary.replace("\n", " ").strip()
    if len(summary) > 220:
        summary = summary[:220]

    focus = " ".join(_infer_section_focus(section_title, skeleton_brief))
    return (
        f"{section_title}\n"
        f"{brief}\n"
        f"{summary}\n"
        f"{focus}\n"
        "reference citation related work source paper"
    ).strip()


def _normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


def _canonicalize_reference_key(
    *,
    arnumber: str = "",
    doi: str = "",
    title: str = "",
) -> str:
    arnumber = _normalize_whitespace(str(arnumber)).lower()
    doi = _normalize_whitespace(str(doi)).lower()
    title = _normalize_whitespace(str(title)).lower()
    if arnumber:
        return f"arnumber:{arnumber}"
    if doi:
        return f"doi:{doi}"
    if title:
        return f"title:{title}"
    return ""


def _make_reference_key(hit: Dict) -> str:
    canonical = _canonicalize_reference_key(
        arnumber=str(hit.get("ref_arnumber") or "").strip(),
        doi=str(hit.get("ref_doi") or "").strip(),
        title=str(hit.get("ref_title") or hit.get("title") or "").strip(),
    )
    if canonical:
        return canonical

    parts = [
        _normalize_whitespace(str(hit.get("source_filename") or "")).lower(),
        _normalize_whitespace(str(hit.get("source") or "")).lower(),
        _normalize_whitespace(str(hit.get("title") or "")).lower(),
    ]
    return "|".join(parts)


def _canonicalize_reference_registry(
    key_to_global_id: Dict[str, int],
    key_to_meta: Dict[str, Dict],
) -> Tuple[Dict[str, int], Dict[str, Dict]]:
    entries: List[Tuple[int, str, Dict]] = []
    for key, ref_id in key_to_global_id.items():
        meta = dict(key_to_meta.get(key, {}))
        canonical = _canonicalize_reference_key(
            arnumber=str(meta.get("arnumber") or "").strip(),
            doi=str(meta.get("doi") or "").strip(),
            title=str(meta.get("title") or "").strip(),
        ) or str(key)
        entries.append((int(ref_id), canonical, meta))

    entries.sort(key=lambda item: item[0])

    canonical_to_id: Dict[str, int] = {}
    canonical_to_meta: Dict[str, Dict] = {}
    next_id = 1

    for _, canonical, meta in entries:
        if canonical not in canonical_to_id:
            canonical_to_id[canonical] = next_id
            next_id += 1
        if canonical not in canonical_to_meta:
            canonical_to_meta[canonical] = meta
        else:
            existing = canonical_to_meta[canonical]
            for field, value in meta.items():
                if value and not existing.get(field):
                    existing[field] = value

    return canonical_to_id, canonical_to_meta


def _format_reference_context(
    chunks: List[Dict],
    max_chars: int = 5000,
) -> Tuple[str, Dict[int, str], Dict[str, Dict]]:
    if not chunks:
        return "", {}, {}

    parts: List[str] = []
    total = 0
    local_to_key: Dict[int, str] = {}
    key_to_meta: Dict[str, Dict] = {}
    local_idx = 1

    for c in chunks:
        key = _make_reference_key(c)
        if key in key_to_meta:
            continue

        local_to_key[local_idx] = key
        key_to_meta[key] = {
            "title": str(c.get("ref_title") or c.get("title") or "").strip(),
            "authors": str(c.get("ref_authors") or "").strip(),
            "year": str(c.get("ref_year") or "").strip(),
            "doi": str(c.get("ref_doi") or "").strip(),
            "arnumber": str(c.get("ref_arnumber") or "").strip(),
            "document_url": str(c.get("ref_document_url") or "").strip(),
            "publication_title": str(c.get("ref_publication_title") or "").strip(),
            "journal": str(c.get("ref_journal") or "").strip(),
            "booktitle": str(c.get("ref_booktitle") or "").strip(),
            "publisher": str(c.get("ref_publisher") or "").strip(),
            "volume": str(c.get("ref_volume") or "").strip(),
            "issue": str(c.get("ref_issue") or "").strip(),
            "pages": str(c.get("ref_pages") or "").strip(),
            "content_type": str(c.get("ref_content_type") or "").strip(),
            "source_filename": str(c.get("source_filename") or "").strip(),
            "source": str(c.get("source") or "").strip(),
            "score": float(c.get("score", 0.0)),
        }

        meta = [
            f"ref_tag=[REF_{local_idx}]",
            f"title={c.get('ref_title') or c.get('title')}",
            f"authors={c.get('ref_authors') or ''}",
            f"year={c.get('ref_year') or ''}",
            f"venue={c.get('ref_publication_title') or c.get('ref_journal') or c.get('ref_booktitle') or ''}",
            f"doi={c.get('ref_doi') or ''}",
            f"arnumber={c.get('ref_arnumber') or ''}",
            f"file={c.get('source_filename')}",
            f"score={c.get('score', 0.0):.4f}",
        ]
        block = f"[REF_{local_idx}] {' '.join(meta)}\n{c.get('text')}\n"
        if total + len(block) > max_chars:
            del local_to_key[local_idx]
            del key_to_meta[key]
            break

        parts.append(block)
        total += len(block)
        local_idx += 1

    return "\n---\n".join(parts).strip(), local_to_key, key_to_meta


def _normalize_reference_citations(
    section_text: str,
    local_to_key: Dict[int, str],
    key_to_global_id: Dict[str, int],
    key_to_meta: Dict[str, Dict],
) -> str:
    if not section_text.strip() or not local_to_key:
        return section_text

    def _replace(match: re.Match) -> str:
        local_idx = int(match.group(1))
        key = local_to_key.get(local_idx)
        if not key:
            return ""

        if key not in key_to_global_id:
            key_to_global_id[key] = len(key_to_global_id) + 1
        if key not in key_to_meta:
            key_to_meta[key] = {}
        return rf"\cite{{ref{key_to_global_id[key]}}}"

    text = re.sub(r"\[\s*REF[_\-\s]*(\d+)\s*\]", _replace, section_text, flags=re.I)
    text = re.sub(r"(\\cite\{ref\d+\})\s*\1+", r"\1", text)
    return text


def _extract_local_ref_ids(text: str) -> List[int]:
    ids = []
    for m in re.finditer(r"\[\s*REF[_\-\s]*(\d+)\s*\]", text or "", flags=re.I):
        try:
            ids.append(int(m.group(1)))
        except Exception:
            continue
    return ids


def _has_manual_numeric_citations(text: str) -> bool:
    if not text.strip():
        return False
    return bool(re.search(r"(?<!REF_)\[\s*\d+\s*\]", text))


def _has_valid_local_references(text: str, local_to_key: Dict[int, str]) -> bool:
    if not text.strip() or not local_to_key:
        return False
    return any(idx in local_to_key for idx in _extract_local_ref_ids(text))


def _repair_section_references(
    s: Settings,
    client: SiliconFlowClient,
    *,
    section_title: str,
    section_text: str,
    reference_context: str,
    local_to_key: Dict[int, str],
) -> str:
    if not section_text.strip() or not reference_context.strip() or not local_to_key:
        return section_text

    if _has_valid_local_references(section_text, local_to_key) and not _has_manual_numeric_citations(section_text):
        return section_text

    allowed_refs = ", ".join([f"[REF_{i}]" for i in sorted(local_to_key.keys())])
    repair_prompt = (
        "你是论文引文修订助手。"
        "请只修订当前章节中的引文标记，不要改变章节结构、主题、公式和主要论证。"
        "必须在恰当的句末加入提供的局部引文标记 [REF_n]。"
        "禁止编造未提供的引文标记，禁止输出解释。"
        "如果已有引文不足，请补足；如果完全没有引文，至少加入 2 处有效引文。"
        "输出完整 LaTeX 正文。"
    )
    user_content = (
        f"章节标题：{section_title}\n\n"
        f"允许使用的局部引文标记：{allowed_refs}\n\n"
        "可用参考文献片段：\n"
        f"{reference_context}\n\n"
        "当前章节正文：\n"
        f"{section_text}"
    )
    repaired = _call_llm(
        client=client,
        system_prompt=repair_prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_section,
        temperature=0.1,
    )
    repaired = _strip_fences(repaired)
    if _has_valid_local_references(repaired, local_to_key):
        return repaired
    return section_text


def _repair_section_references_v2(
    s: Settings,
    client: SiliconFlowClient,
    *,
    section_title: str,
    section_text: str,
    reference_context: str,
    local_to_key: Dict[int, str],
) -> str:
    if not section_text.strip() or not reference_context.strip() or not local_to_key:
        return section_text

    if _has_valid_local_references(section_text, local_to_key) and not _has_manual_numeric_citations(section_text):
        return section_text

    allowed_refs = ", ".join([f"[REF_{i}]" for i in sorted(local_to_key.keys())])
    repair_prompt = (
        "你是论文引用修订助手。\n"
        "你只修正当前章节中的引用标记，不改动章节结构、公式、段落组织和核心论证。\n"
        "引用规则必须严格遵守：\n"
        "1. 只能使用已提供的局部引用占位符，格式必须是 [REF_n]。\n"
        "2. 严禁手写 [1]、[2] 这类数字引用，严禁编造未提供的编号。\n"
        "3. 如果同一来源在本节多次引用，必须重复使用同一个 [REF_n]。\n"
        "4. 引用尽量放在相关句末，不要单独成句，不要输出参考文献列表。\n"
        "5. 如果当前文本完全缺少有效引用，请至少补入 2 处有效 [REF_n]。\n"
        "只输出修正后的完整 LaTeX 正文，不要解释。"
    )
    user_content = (
        f"章节标题：{section_title}\n\n"
        f"允许使用的局部引用占位符：{allowed_refs}\n\n"
        "可用参考文献片段：\n"
        f"{reference_context}\n\n"
        "当前章节正文：\n"
        f"{section_text}"
    )
    repaired = _call_llm(
        client=client,
        system_prompt=repair_prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_section,
        temperature=0.1,
    )
    repaired = _strip_fences(repaired)
    if _has_valid_local_references(repaired, local_to_key) and not _has_manual_numeric_citations(repaired):
        return repaired
    return section_text


def _build_reference_section_latex(
    key_to_global_id: Dict[str, int],
    key_to_meta: Dict[str, Dict],
) -> str:
    if not key_to_global_id:
        return ""

    id_to_key = {v: k for k, v in key_to_global_id.items()}
    lines = [
        r"\section*{References}",
        r"\addcontentsline{toc}{section}{References}",
        r"\begin{thebibliography}{99}",
    ]

    for i in sorted(id_to_key.keys()):
        key = id_to_key[i]
        meta = key_to_meta.get(key, {})
        lines.append(rf"\bibitem{{ref{i}}} " + _build_ieee_reference_entry(meta, i))

    lines.append(r"\end{thebibliography}")
    return "\n".join(lines)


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
    path.parent.mkdir(parents=True, exist_ok=True)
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


def _sync_latex_section_cache(
    out_dir: Path,
    skeleton_specs: List[Dict[str, str]],
) -> None:
    sec_dir = out_dir / "sections"
    sum_dir = out_dir / "summaries"
    sec_dir.mkdir(parents=True, exist_ok=True)
    sum_dir.mkdir(parents=True, exist_ok=True)

    expected_names = {
        f"{idx:02d}_{_safe_filename(spec['title'])}.tex"
        for idx, spec in enumerate(skeleton_specs, 1)
    }
    expected_summaries = {
        f"{idx:02d}_{_safe_filename(spec['title'])}.txt"
        for idx, spec in enumerate(skeleton_specs, 1)
    }

    existing_names = {p.name for p in sec_dir.glob("*.tex")}
    has_stale_sections = bool(existing_names - expected_names)

    if has_stale_sections:
        shutil.rmtree(out_dir, ignore_errors=True)
        sec_dir.mkdir(parents=True, exist_ok=True)
        sum_dir.mkdir(parents=True, exist_ok=True)
        return

    for p in sec_dir.glob("*.tex"):
        if p.name not in expected_names:
            p.unlink(missing_ok=True)

    for p in sum_dir.glob("*.txt"):
        if p.name not in expected_summaries:
            p.unlink(missing_ok=True)


def _find_first_text_file(folder: Path) -> Path | None:
    if not folder.exists():
        return None
    candidates = sorted(
        [p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in {".md", ".txt"}]
    )
    return candidates[0] if candidates else None


def _collect_style_material_text(example_dir: Path, max_chars: int = 12000) -> str:
    return _collect_material_text(
        example_dir,
        max_chars=max_chars,
        truncate_refs=False,
        label="风格文件",
    )


def _extract_first_heading(text: str) -> str:
    for line in text.splitlines():
        candidate = line.strip()
        if not candidate:
            continue
        candidate = re.sub(r"^#+\s*", "", candidate)
        candidate = re.sub(r"^[\-\*\d一二三四五六七八九十]+[\.、\)]\s*", "", candidate)
        if candidate.startswith(("证据文件：", "实验文件：", "风格文件：", "结构文件：", "[")):
            continue
        if 6 <= len(candidate) <= 48:
            return candidate
    return ""


def _sanitize_generated_title(text: str) -> str:
    title = _strip_fences(text).replace("\r", "\n")
    title = next((line.strip() for line in title.splitlines() if line.strip()), "")
    title = re.sub(r"^#+\s*", "", title)
    title = re.sub(r"^\d+\s*[\.、]\s*", "", title)
    title = re.sub(r"^[-*]\s*", "", title)
    title = title.replace("《", "").replace("》", "")
    title = title.strip().strip("`").strip("“”\"'")
    title = re.sub(r"\s+", " ", title)
    title = re.sub(r"[。；;，,]+$", "", title)
    return title[:80].strip()


def _fallback_report_title(raw_text: str, literature_overview_md: str, derivation_md: str = "") -> str:
    for candidate in [
        _extract_first_heading(literature_overview_md),
        _extract_first_heading(derivation_md),
        _extract_first_heading(raw_text),
    ]:
        title = _sanitize_generated_title(candidate)
        if len(title) >= 6:
            return title
    return "基于多源支撑材料的建模与分析"


def _sanitize_abstract_text(text: str) -> str:
    abstract = _strip_fences(text).replace("\r", "\n")
    abstract = re.sub(r"^\s*摘要[:：]?\s*", "", abstract)
    abstract = re.sub(r"\n{2,}", "\n", abstract)
    abstract = " ".join(line.strip() for line in abstract.splitlines() if line.strip())
    abstract = re.sub(r"\s+", " ", abstract).strip()
    return abstract


def _fallback_abstract(report_title: str, literature_overview_md: str, body_text: str) -> str:
    snippets: List[str] = []
    if report_title.strip():
        snippets.append(f"本文围绕“{report_title.strip()}”展开研究。")
    if literature_overview_md.strip():
        snippets.append(_sanitize_abstract_text(literature_overview_md)[:180])
    if body_text.strip():
        plain_body = re.sub(r"\\[a-zA-Z]+\{.*?\}", "", body_text)
        plain_body = re.sub(r"\\[a-zA-Z]+", "", plain_body)
        plain_body = re.sub(r"\s+", " ", plain_body).strip()
        if plain_body:
            snippets.append(plain_body[:220])
    return _sanitize_abstract_text(" ".join(snippets))[:420]


def _sanitize_keywords(text: str) -> List[str]:
    raw = _strip_fences(text).strip()
    raw = re.sub(r"^\s*关键词[:：]?\s*", "", raw)
    parts = re.split(r"[；;,，\n]+", raw)
    keywords: List[str] = []
    seen = set()
    for part in parts:
        item = re.sub(r"^\d+\s*[\.、]\s*", "", part).strip()
        item = item.strip("`'\"[]()（）")
        if not item:
            continue
        if item not in seen:
            seen.add(item)
            keywords.append(item)
    return keywords[:5]


def _fallback_keywords(report_title: str, abstract_text: str) -> List[str]:
    source = f"{report_title}\n{abstract_text}"
    candidates = re.findall(r"[A-Za-z][A-Za-z0-9\\-_+/.]{1,}|[\u4e00-\u9fff]{2,8}", source)
    stop = {"本文", "研究", "分析", "方法", "系统", "模型", "结果", "摘要", "关键词"}
    keywords: List[str] = []
    seen = set()
    for item in candidates:
        cleaned = item.strip()
        if cleaned in stop or len(cleaned) < 2:
            continue
        if cleaned not in seen:
            seen.add(cleaned)
            keywords.append(cleaned)
        if len(keywords) >= 5:
            break
    return keywords[:5]


def _extract_json_object(text: str) -> Dict:
    cleaned = _strip_fences(text).strip()
    try:
        data = json.loads(cleaned)
        if isinstance(data, dict):
            return data
    except Exception:
        pass

    match = re.search(r"\{.*\}", cleaned, flags=re.S)
    if match:
        try:
            data = json.loads(match.group(0))
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {}


def _section_control_paths(outputs_dir: Path, index: int, title: str) -> Dict[str, Path]:
    stem = f"{index:02d}_{_safe_filename(title)}"
    root = outputs_dir / "section_controls"
    return {
        "claim_ledger": root / "claim_ledgers" / f"{stem}.md",
        "citation_screen": root / "citation_screens" / f"{stem}.md",
    }


def _render_reference_candidates_for_screening(chunks: List[Dict], max_chars: int = 7000) -> str:
    if not chunks:
        return ""

    parts: List[str] = []
    total = 0
    for idx, chunk in enumerate(chunks, 1):
        snippet = re.sub(r"\s+", " ", str(chunk.get("text") or "")).strip()
        if len(snippet) > 500:
            snippet = snippet[:500]
        block = (
            f"[CAND_{idx}]"
            f" title={str(chunk.get('ref_title') or chunk.get('title') or '').strip()};"
            f" authors={str(chunk.get('ref_authors') or '').strip()};"
            f" year={str(chunk.get('ref_year') or '').strip()};"
            f" venue={str(chunk.get('ref_publication_title') or chunk.get('ref_journal') or chunk.get('ref_booktitle') or '').strip()};"
            f" score={float(chunk.get('score', 0.0)):.4f}\n"
            f"{snippet}\n"
        )
        if total + len(block) > max_chars:
            break
        parts.append(block)
        total += len(block)
    return "\n---\n".join(parts).strip()


def _fallback_reference_screen(chunks: List[Dict]) -> Dict:
    keep_count = min(max(2, min(len(chunks), 4)), len(chunks))
    keep_ids = list(range(1, keep_count + 1))
    drop_ids = list(range(keep_count + 1, len(chunks) + 1))
    return {
        "keep_ids": keep_ids,
        "suspect_ids": [],
        "drop_ids": drop_ids,
        "rationale": [
            "Fallback screening kept the top-ranked candidates.",
            "No structured screening result was parsed, so lower-ranked references were excluded.",
        ],
        "keep_notes": [
            {"id": idx, "reason": "Retained by retrieval rank fallback."}
            for idx in keep_ids
        ],
    }


def _screen_reference_hits(
    s: Settings,
    client: SiliconFlowClient,
    *,
    section_title: str,
    skeleton_brief: str,
    previous_summary: str,
    reference_hits: List[Dict],
) -> Tuple[List[Dict], Dict]:
    if not reference_hits:
        return [], {
            "keep_ids": [],
            "suspect_ids": [],
            "drop_ids": [],
            "rationale": ["No candidate references were retrieved for this section."],
            "keep_notes": [],
        }

    prompt = (s.prompts_dir / "citation_screen_prompt.txt").read_text(encoding="utf-8")
    candidate_text = _render_reference_candidates_for_screening(reference_hits)
    user_content = (
        f"Section Title:\n{section_title}\n\n"
        f"Skeleton Brief:\n{skeleton_brief[:3000]}\n\n"
        f"Previous Summary:\n{previous_summary[:1200]}\n\n"
        "Candidate References:\n"
        f"{candidate_text}\n"
    )
    raw = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_reference_screen,
        temperature=0.1,
    )
    review = _extract_json_object(raw) or _fallback_reference_screen(reference_hits)

    keep_ids_raw = review.get("keep_ids", [])
    keep_ids: List[int] = []
    for item in keep_ids_raw if isinstance(keep_ids_raw, list) else []:
        try:
            idx = int(item)
        except Exception:
            continue
        if 1 <= idx <= len(reference_hits) and idx not in keep_ids:
            keep_ids.append(idx)

    if len(keep_ids) < min(2, len(reference_hits)):
        fallback = _fallback_reference_screen(reference_hits)
        review = fallback
        keep_ids = fallback["keep_ids"]

    kept_hits = [reference_hits[idx - 1] for idx in keep_ids]
    return kept_hits, review


def _build_citation_screen_markdown(
    review: Dict,
    kept_hits: List[Dict],
    original_hits: List[Dict],
) -> Tuple[str, Dict[int, str], Dict[str, Dict], str]:
    lines = [
        "# Citation Screening",
        "",
        f"- Candidates: {len(original_hits)}",
        f"- Kept: {len(kept_hits)}",
        f"- Keep IDs: {', '.join([str(x) for x in review.get('keep_ids', [])])}",
        f"- Suspect IDs: {', '.join([str(x) for x in review.get('suspect_ids', [])])}",
        f"- Drop IDs: {', '.join([str(x) for x in review.get('drop_ids', [])])}",
        "",
        "## Rationale",
    ]
    for item in review.get("rationale", []):
        if str(item).strip():
            lines.append(f"- {item}")

    lines.extend(["", "## Kept References"])
    for idx, hit in enumerate(kept_hits, 1):
        title = str(hit.get("ref_title") or hit.get("title") or "").strip()
        year = str(hit.get("ref_year") or "").strip()
        venue = str(hit.get("ref_publication_title") or hit.get("ref_journal") or hit.get("ref_booktitle") or "").strip()
        lines.append(f"- {idx}. {title} ({year}) {venue}".strip())

    return "\n".join(lines).strip() + "\n"


def _fallback_claim_ledger(
    section_title: str,
    skeleton_brief: str,
    reference_context: str,
) -> str:
    refs = ", ".join(sorted(set(re.findall(r"\[REF_\d+\]", reference_context)))) or "none"
    brief = re.sub(r"\s+", " ", skeleton_brief).strip()
    if len(brief) > 220:
        brief = brief[:220] + "..."
    return (
        "## Section Claim Ledger\n\n"
        "### Claim 1\n"
        f"- Claim: This section should focus on {section_title} and stay within the provided skeleton.\n"
        f"- Evidence Basis: {brief or 'Use the supplied skeleton and evidence snippets only.'}\n"
        f"- Allowed References: {refs}\n"
        "- Tone Constraint: Use cautious academic wording and avoid unsupported strong conclusions.\n"
        "- Forbidden Expansion: Do not introduce unsupported experiments, metrics, or conclusions beyond the supplied evidence.\n"
    )


def _generate_claim_ledger(
    s: Settings,
    client: SiliconFlowClient,
    *,
    section_title: str,
    skeleton_brief: str,
    previous_summary: str,
    definitions: Dict,
    literature_overview_context: str,
    evidence_context: str,
    experiment_context: str,
    derivation_context: str,
    reference_context: str,
) -> str:
    prompt = (s.prompts_dir / "claim_plan_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        f"Section Title:\n{section_title}\n\n"
        f"Skeleton Brief:\n{skeleton_brief[:5000]}\n\n"
        f"Previous Summary:\n{previous_summary[:1500]}\n\n"
        "Defined Terms and Rules:\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)[:2500]}\n\n"
        f"Literature Overview Context:\n{literature_overview_context[:4000]}\n\n"
        f"Evidence Context:\n{evidence_context[:4500]}\n\n"
        f"Experiment Context:\n{experiment_context[:3500]}\n\n"
        f"Derivation Context:\n{derivation_context[:3500]}\n\n"
        f"Allowed Reference Context:\n{reference_context[:3000]}\n"
    )
    raw = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_claim_plan,
        temperature=0.2,
    )
    ledger = _strip_fences(raw).strip()
    if not ledger or "Claim" not in ledger:
        ledger = _fallback_claim_ledger(
            section_title=section_title,
            skeleton_brief=skeleton_brief,
            reference_context=reference_context,
        )
    return ledger.strip() + "\n"


def _build_cited_reference_digest(
    body_text: str,
    key_to_global_id: Dict[str, int],
    key_to_meta: Dict[str, Dict],
    max_items: int = 12,
) -> str:
    ref_ids = sorted(
        {
            int(m.group(1))
            for m in re.finditer(r"\\cite\{ref(\d+)\}", body_text or "")
        }
    )
    if not ref_ids:
        return ""

    id_to_key = {v: k for k, v in key_to_global_id.items()}
    parts: List[str] = []
    for ref_id in ref_ids[:max_items]:
        key = id_to_key.get(ref_id)
        meta = key_to_meta.get(key or "", {})
        title = str(meta.get("title") or "").strip()
        venue = _first_nonempty(
            str(meta.get("publication_title") or ""),
            str(meta.get("journal") or ""),
            str(meta.get("booktitle") or ""),
        )
        year = str(meta.get("year") or "").strip()
        parts.append(
            f"[ref{ref_id}] title={title}; venue={venue}; year={year}"
        )
    return "\n".join(parts).strip()


def _collect_material_text(
    folder: Path,
    *,
    max_chars: int = 24000,
    truncate_refs: bool = False,
    label: str = "文件",
) -> str:
    raw_items = load_raw_texts(folder)
    if not raw_items:
        return ""

    parts: List[str] = []
    total = 0

    for path, text in raw_items:
        cleaned = basic_clean(text)
        if truncate_refs:
            cleaned = truncate_references(cleaned)

        block = f"{label}：{path.name}\n{cleaned}\n"
        if total + len(block) > max_chars:
            remain = max_chars - total
            if remain > 0:
                parts.append(block[:remain])
            break

        parts.append(block)
        total += len(block)

    return "\n\n".join(parts).strip()


def _collect_raw_material_text(raw_dir: Path, max_chars: int = 24000) -> str:
    return _collect_material_text(
        raw_dir,
        max_chars=max_chars,
        truncate_refs=True,
        label="证据文件",
    )


def _collect_experiment_material_text(exp_dir: Path, max_chars: int = 26000) -> str:
    return _collect_material_text(
        exp_dir,
        max_chars=max_chars,
        truncate_refs=False,
        label="实验文件",
    )


def _infer_section_focus(section_title: str, skeleton_brief: str = "") -> List[str]:
    hay = f"{section_title}\n{skeleton_brief}".lower()
    tags: List[str] = []

    if any(k in hay for k in ["背景", "引言", "综述", "相关", "现状", "问题", "background", "introduction", "related"]):
        tags.extend(["research background", "literature synthesis", "research gap"])
    if any(
        k in hay
        for k in [
            "建模",
            "形式化",
            "问题定义",
            "任务定义",
            "任务描述",
            "系统模型",
            "模型建立",
            "模型表达",
            "研究对象",
            "模型假设",
            "符号说明",
            "变量",
            "约束",
            "目标函数",
            "model",
            "formulation",
        ]
    ):
        tags.extend(["problem formulation", "variables", "objective", "constraints"])
    if any(k in hay for k in ["方法", "框架", "机制", "策略", "算法", "设计", "method", "framework", "algorithm"]):
        tags.extend(["method design", "core mechanism", "pipeline"])
    if any(k in hay for k in ["实验", "仿真", "结果", "评估", "验证", "消融", "experiment", "simulation", "result", "evaluation"]):
        tags.extend(["experiment", "simulation", "metrics", "results comparison"])
    if any(k in hay for k in ["结论", "讨论", "展望", "conclusion", "discussion"]):
        tags.extend(["main findings", "limitations", "future work"])

    if not tags:
        tags.append("general synthesis")

    ordered: List[str] = []
    seen = set()
    for tag in tags:
        if tag not in seen:
            seen.add(tag)
            ordered.append(tag)
    return ordered


def _simple_tokens(text: str) -> List[str]:
    text = text.lower()
    tokens = re.findall(r"[a-zA-Z_][a-zA-Z0-9_]*|[0-9]+(?:\.[0-9]+)?|[\u4e00-\u9fff]{1,4}", text)
    stop = {
        "本节", "本章", "本文", "以及", "进行", "对于", "通过", "根据", "为了", "其中",
        "section", "subsection", "latex", "markdown", "研究", "分析", "模型", "方法",
        "系统", "结果", "实验", "推导", "公式",
    }
    return [t for t in tokens if t not in stop and len(t.strip()) > 0]


def _split_markdown_units(md_text: str) -> List[Dict[str, str]]:
    md_text = md_text.strip()
    if not md_text:
        return []

    units: List[Dict[str, str]] = []
    current_title = "Untitled"
    current_buf: List[str] = []

    for line in md_text.splitlines():
        if line.startswith("## "):
            if current_buf:
                units.append(
                    {
                        "title": current_title,
                        "text": "\n".join(current_buf).strip(),
                    }
                )
            current_title = line[3:].strip()
            current_buf = [line]
        else:
            current_buf.append(line)

    if current_buf:
        units.append(
            {
                "title": current_title,
                "text": "\n".join(current_buf).strip(),
            }
        )

    if units:
        return units

    paras = [p.strip() for p in re.split(r"\n\s*\n", md_text) if p.strip()]
    return [{"title": f"unit_{i+1}", "text": p} for i, p in enumerate(paras)]


def _select_markdown_context(
    markdown_text: str,
    section_title: str,
    skeleton_brief: str,
    max_chars: int,
    block_label: str,
) -> str:
    units = _split_markdown_units(markdown_text)
    if not units:
        return ""

    query = f"{section_title}\n{skeleton_brief}"
    q_tokens = set(_simple_tokens(query))
    if not q_tokens:
        return markdown_text[:max_chars]

    scored = []
    for i, unit in enumerate(units, 1):
        text = unit["text"]
        title = unit["title"]
        u_tokens = set(_simple_tokens(f"{title}\n{text}"))
        overlap = len(q_tokens & u_tokens)

        bonus = 0
        if any(tok in title.lower() for tok in q_tokens):
            bonus += 2
        if "\\begin{equation}" in text or "$" in text:
            bonus += 1

        score = overlap + bonus
        if score > 0:
            scored.append((score, i, title, text))

    if not scored:
        return markdown_text[:max_chars]

    scored.sort(key=lambda x: (-x[0], x[1]))

    parts: List[str] = []
    total = 0
    for rank, (_, _, title, text) in enumerate(scored, 1):
        block = f"[{block_label}{rank}] title={title}\n{text}\n"
        if total + len(block) > max_chars:
            break
        parts.append(block)
        total += len(block)

    return "\n---\n".join(parts).strip()


def _select_derivation_context(
    derivation_md: str,
    section_title: str,
    skeleton_brief: str,
    max_chars: int,
) -> str:
    return _select_markdown_context(
        markdown_text=derivation_md,
        section_title=section_title,
        skeleton_brief=skeleton_brief,
        max_chars=max_chars,
        block_label="推导片段",
    )


def _select_literature_overview_context(
    overview_md: str,
    section_title: str,
    skeleton_brief: str,
    max_chars: int,
) -> str:
    return _select_markdown_context(
        markdown_text=overview_md,
        section_title=section_title,
        skeleton_brief=skeleton_brief,
        max_chars=max_chars,
        block_label="综述片段",
    )


def _generate_literature_overview(
    s: Settings,
    client: SiliconFlowClient,
    *,
    raw_text: str,
    exp_text: str,
    derivation_md: str,
    style_text: str = "",
) -> str:
    if not raw_text and not exp_text and not derivation_md:
        s.literature_overview_path.parent.mkdir(parents=True, exist_ok=True)
        s.literature_overview_path.write_text("", encoding="utf-8")
        return ""

    prompt = (s.prompts_dir / "literature_overview_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        "data/raw 写作支撑材料：\n"
        f"{raw_text}\n\n"
        "实验/建模支撑材料（若为空则忽略）：\n"
        f"{exp_text}\n\n"
        "数学与建模推导材料（若为空则忽略）：\n"
        f"{derivation_md[:12000]}\n\n"
        "风格参考材料（仅用于组织方式与表达偏好，不作为事实来源；若为空则忽略）：\n"
        f"{style_text[:6000]}\n"
    )
    text = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_literature_overview,
        temperature=0.2,
    )
    text = _strip_fences(text)
    s.literature_overview_path.parent.mkdir(parents=True, exist_ok=True)
    s.literature_overview_path.write_text(text.strip() + "\n", encoding="utf-8")
    return text


def _generate_report_title(
    s: Settings,
    client: SiliconFlowClient,
    *,
    raw_text: str,
    exp_text: str,
    derivation_md: str,
    literature_overview_md: str,
    style_text: str = "",
) -> str:
    prompt = (s.prompts_dir / "report_title_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        "data/raw 写作支撑材料：\n"
        f"{raw_text[:12000]}\n\n"
        "论文写作综合概览：\n"
        f"{literature_overview_md[:8000]}\n\n"
        "实验/建模支撑材料：\n"
        f"{exp_text[:8000]}\n\n"
        "数学与建模推导材料：\n"
        f"{derivation_md[:8000]}\n\n"
        "风格参考材料（仅用于题目措辞风格与学术表达偏好，不作为事实来源）：\n"
        f"{style_text[:4000]}\n"
    )
    raw_title = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_title,
        temperature=0.2,
    )
    title = _sanitize_generated_title(raw_title)
    if not title:
        title = _fallback_report_title(
            raw_text=raw_text,
            literature_overview_md=literature_overview_md,
            derivation_md=derivation_md,
        )

    s.report_title_path.parent.mkdir(parents=True, exist_ok=True)
    s.report_title_path.write_text(title + "\n", encoding="utf-8")
    return title


def _generate_abstract(
    s: Settings,
    client: SiliconFlowClient,
    *,
    report_title: str,
    raw_text: str,
    exp_text: str,
    derivation_md: str,
    literature_overview_md: str,
    body_text: str,
) -> str:
    prompt = (s.prompts_dir / "abstract_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        f"论文标题：\n{report_title}\n\n"
        "data/raw 写作支撑材料：\n"
        f"{raw_text[:12000]}\n\n"
        "实验/建模支撑材料：\n"
        f"{exp_text[:8000]}\n\n"
        "文献综合概览：\n"
        f"{literature_overview_md[:8000]}\n\n"
        "建模与推导材料：\n"
        f"{derivation_md[:8000]}\n\n"
        "已生成正文：\n"
        f"{body_text[:16000]}\n"
    )
    raw_abstract = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_abstract,
        temperature=0.2,
    )
    abstract = _sanitize_abstract_text(raw_abstract)
    if not abstract:
        abstract = _fallback_abstract(
            report_title=report_title,
            literature_overview_md=literature_overview_md,
            body_text=body_text,
        )

    s.abstract_path.parent.mkdir(parents=True, exist_ok=True)
    s.abstract_path.write_text(abstract + "\n", encoding="utf-8")
    return abstract


def _generate_keywords(
    s: Settings,
    client: SiliconFlowClient,
    *,
    report_title: str,
    abstract_text: str,
    body_text: str,
) -> List[str]:
    prompt = (s.prompts_dir / "keywords_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        f"论文标题：\n{report_title}\n\n"
        f"摘要：\n{abstract_text}\n\n"
        f"正文：\n{body_text[:12000]}\n"
    )
    raw_keywords = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_keywords,
        temperature=0.2,
    )
    keywords = _sanitize_keywords(raw_keywords)
    if not keywords:
        keywords = _fallback_keywords(report_title=report_title, abstract_text=abstract_text)

    s.keywords_path.parent.mkdir(parents=True, exist_ok=True)
    s.keywords_path.write_text("；".join(keywords) + "\n", encoding="utf-8")
    return keywords


def _run_self_review_and_revision(
    s: Settings,
    client: SiliconFlowClient,
    *,
    report_title: str,
    abstract_text: str,
    keywords: List[str],
    body_text: str,
    key_to_global_id: Dict[str, int],
    key_to_meta: Dict[str, Dict],
) -> Tuple[str, List[str], Dict]:
    prompt = (s.prompts_dir / "self_review_prompt.txt").read_text(encoding="utf-8")
    reference_digest = _build_cited_reference_digest(
        body_text=body_text,
        key_to_global_id=key_to_global_id,
        key_to_meta=key_to_meta,
    )
    user_content = (
        f"论文标题：\n{report_title}\n\n"
        f"摘要：\n{abstract_text}\n\n"
        f"关键词：\n{'；'.join(keywords)}\n\n"
        f"正文：\n{body_text[:18000]}\n\n"
        "正文已用参考文献摘要：\n"
        f"{reference_digest}\n"
    )
    raw_review = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_self_review,
        temperature=0.1,
    )
    review = _extract_json_object(raw_review)
    if not review:
        review = {
            "abstract_review": {
                "score": 0,
                "decision": "keep",
                "strengths": [],
                "issues": ["self review parse failed"],
                "revised_text": "",
            },
            "keywords_review": {
                "score": 0,
                "decision": "keep",
                "strengths": [],
                "issues": ["self review parse failed"],
                "revised_keywords": [],
            },
            "citation_review": {
                "score": 0,
                "overall_assessment": "self review parse failed",
                "strengths": [],
                "issues": [],
                "suspect_references": [],
            },
            "overall_summary": {
                "risk_level": "medium",
                "top_findings": ["self review parse failed"],
            },
        }

    abstract_review = review.get("abstract_review", {})
    if str(abstract_review.get("decision", "")).strip().lower() == "revise":
        revised_text = _sanitize_abstract_text(str(abstract_review.get("revised_text") or ""))
        if revised_text:
            abstract_text = revised_text
            s.abstract_path.parent.mkdir(parents=True, exist_ok=True)
            s.abstract_path.write_text(abstract_text + "\n", encoding="utf-8")

    keywords_review = review.get("keywords_review", {})
    if str(keywords_review.get("decision", "")).strip().lower() == "revise":
        revised_keywords_raw = keywords_review.get("revised_keywords", [])
        revised_keywords: List[str] = []
        if isinstance(revised_keywords_raw, list):
            for item in revised_keywords_raw:
                if isinstance(item, str) and item.strip():
                    revised_keywords.append(item.strip())
        if revised_keywords:
            keywords = revised_keywords[:5]
            s.keywords_path.parent.mkdir(parents=True, exist_ok=True)
            s.keywords_path.write_text("；".join(keywords) + "\n", encoding="utf-8")

    review_md_lines = [
        "# 自动审稿与自检报告",
        "",
        f"- 题目：{report_title}",
        f"- 摘要评分：{abstract_review.get('score', '')}",
        f"- 关键词评分：{keywords_review.get('score', '')}",
        f"- 引用贴题评分：{review.get('citation_review', {}).get('score', '')}",
        f"- 总体风险：{review.get('overall_summary', {}).get('risk_level', '')}",
        "",
        "## 摘要审查",
        f"- 决策：{abstract_review.get('decision', '')}",
        f"- 优点：{'; '.join([str(x) for x in abstract_review.get('strengths', []) if str(x).strip()])}",
        f"- 问题：{'; '.join([str(x) for x in abstract_review.get('issues', []) if str(x).strip()])}",
        "",
        "## 关键词审查",
        f"- 决策：{keywords_review.get('decision', '')}",
        f"- 优点：{'; '.join([str(x) for x in keywords_review.get('strengths', []) if str(x).strip()])}",
        f"- 问题：{'; '.join([str(x) for x in keywords_review.get('issues', []) if str(x).strip()])}",
        "",
        "## 引用贴题审查",
        f"- 总评：{review.get('citation_review', {}).get('overall_assessment', '')}",
        f"- 优点：{'; '.join([str(x) for x in review.get('citation_review', {}).get('strengths', []) if str(x).strip()])}",
        f"- 问题：{'; '.join([str(x) for x in review.get('citation_review', {}).get('issues', []) if str(x).strip()])}",
        f"- 可疑引用：{'; '.join([str(x) for x in review.get('citation_review', {}).get('suspect_references', []) if str(x).strip()])}",
        "",
        "## 总结",
        f"- 主要发现：{'; '.join([str(x) for x in review.get('overall_summary', {}).get('top_findings', []) if str(x).strip()])}",
    ]
    s.self_review_path.parent.mkdir(parents=True, exist_ok=True)
    s.self_review_path.write_text("\n".join(review_md_lines).strip() + "\n", encoding="utf-8")
    return abstract_text, keywords, review


# =========================
# 结构文件与骨架解析
# =========================

def _parse_markdown_document_into_sections(md_text: str) -> List[Dict[str, str]]:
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
# 数学推导文档生成
# =========================

def _generate_math_derivation_document(
    s: Settings,
    client: SiliconFlowClient,
    literature_overview_md: str,
) -> Path | None:
    exp_text = _collect_experiment_material_text(s.experiments_dir, max_chars=30000)
    raw_text = _collect_raw_material_text(s.raw_dir, max_chars=18000)
    if not exp_text and not raw_text:
        print("⚠️ data/experiments 和 data/raw 均为空，跳过数学推导文档生成。")
        return None

    primary_support = exp_text if exp_text else raw_text
    supplementary_support = raw_text[:12000] if exp_text else ""
    literature_overview_context = (
        _select_literature_overview_context(
            overview_md=literature_overview_md,
            section_title="数学建模与推导",
            skeleton_brief="变量定义 目标函数 约束条件 评价指标 关键公式",
            max_chars=s.literature_overview_max_chars,
        )
        if literature_overview_md.strip()
        else ""
    )

    prompt = (s.prompts_dir / "math_derivation_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        "实验/建模主支撑材料：\n"
        f"{primary_support}\n\n"
        "补充证据材料（若为空则忽略）：\n"
        f"{supplementary_support}\n\n"
        "多篇文献综合概览（若为空则忽略）：\n"
        f"{literature_overview_context}\n"
    )

    text = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_derivation,
        temperature=0.2,
    )
    text = _strip_fences(text)

    s.derivations_dir.mkdir(parents=True, exist_ok=True)
    out_path = s.derivations_dir / "math_derivation.md"
    out_path.write_text(text.strip() + "\n", encoding="utf-8")
    print(f"✅ 数学推导文档已保存：{out_path.resolve()}")
    return out_path


def _generate_modeling_derivation_document(
    s: Settings,
    client: SiliconFlowClient,
    literature_overview_md: str,
) -> Path | None:
    raw_text = _collect_raw_material_text(s.raw_dir, max_chars=26000)
    exp_text = _collect_experiment_material_text(s.experiments_dir, max_chars=22000)
    if not raw_text and not exp_text:
        print("⚠️ data/raw 与 data/experiments 均为空，跳过建模推导文档生成。")
        return None

    prompt = (s.prompts_dir / "modeling_derivation_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        "写作证据摘要（来自 data/raw，可直接支撑正文写作）：\n"
        f"{raw_text}\n\n"
        "实验与建模补充材料（若为空则忽略）：\n"
        f"{exp_text}\n\n"
        "原始摘要综合概览（若为空则忽略）：\n"
        f"{literature_overview_md[:10000]}\n\n"
        "说明：data/refs 中的原始参考论文不直接参与本轮正文写作，只作为后续引用来源预留。"
    )

    text = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_derivation,
        temperature=0.2,
    )
    text = _strip_fences(text)

    s.derivations_dir.mkdir(parents=True, exist_ok=True)
    out_path = s.derivations_dir / "modeling_derivation.md"
    out_path.write_text(text.strip() + "\n", encoding="utf-8")
    print(f"✅ 建模方案推导文档已保存：{out_path.resolve()}")
    return out_path


# =========================
# 骨架阶段
# =========================

def _build_skeleton_query(section_title: str, previous_summary: str, definitions: Dict) -> str:
    summary = previous_summary.replace("\n", " ").strip()
    if len(summary) > 220:
        summary = summary[:220]

    focus = " ".join(_infer_section_focus(section_title))
    terms = definitions.get("defined_terms", [])[:8]
    symbols = definitions.get("defined_symbols", [])[:5]

    return f"{section_title}\n{summary}\n{focus}\n{' '.join(terms)}\n{' '.join(symbols)}".strip()


def _build_skeleton_math_query(
    section_title: str,
    previous_summary: str,
    definitions: Dict,
) -> str:
    summary = previous_summary.replace("\n", " ").strip()
    if len(summary) > 220:
        summary = summary[:220]

    focus = " ".join(_infer_section_focus(section_title))
    terms = definitions.get("defined_terms", [])[:8]
    symbols = definitions.get("defined_symbols", [])[:8]

    return (
        f"{section_title}\n"
        f"{summary}\n"
        f"{focus}\n"
        f"{' '.join(terms)}\n"
        f"{' '.join(symbols)}\n"
        "数学建模 公式推导 变量定义 约束条件 指标定义 目标函数 实验结果"
    ).strip()


def _generate_outline_from_raw(
    s: Settings,
    client: SiliconFlowClient,
    raw_text: str,
    exp_text: str,
    derivation_md: str,
    literature_overview_md: str,
    style_text: str,
) -> List[str]:
    prompt = (s.prompts_dir / "outline_prompt.txt").read_text(encoding="utf-8")
    user_content = (
        "证据材料：\n"
        f"{raw_text}\n\n"
        "多篇文献综合概览：\n"
        f"{literature_overview_md[:8000]}\n\n"
        "实验/建模支撑材料：\n"
        f"{exp_text}\n\n"
        "数学推导参考材料：\n"
        f"{derivation_md[:8000]}\n\n"
        "风格参考材料（仅用于标题命名风格、章节组织与过渡写法，不作为事实来源）：\n"
        f"{style_text[:6000]}\n"
    )
    resp = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_outline,
        temperature=0.2,
    )
    titles = _parse_outline_lines(resp)
    if len(titles) < 5:
        raise RuntimeError("❌ 基于 raw/experiments 材料生成的大纲过短，请检查 outline_prompt.txt 或原始材料。")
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
    derivation_md: str,
    literature_overview_md: str,
) -> str:
    query = _build_skeleton_query(section_title, previous_summary, definitions)
    math_query = _build_skeleton_math_query(section_title, previous_summary, definitions)
    style_query = _build_style_query(section_title, section_title)
    reference_query = _build_reference_query(
        section_title=section_title,
        skeleton_brief=section_title,
        previous_summary=previous_summary,
    )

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

    reference_hits = retrieve(
        query=reference_query,
        index_dir=s.refs_index_dir,
        emb_model_name=s.emb_model_name,
        top_k=s.top_k,
        emb_device=s.emb_device,
        emb_batch_size=s.emb_batch_size,
        emb_normalize_embeddings=s.emb_normalize_embeddings,
        emb_use_fp16=s.emb_use_fp16,
        faiss_use_gpu=s.faiss_use_gpu,
    )
    reference_context, _, _ = _format_reference_context(
        reference_hits,
        max_chars=s.literature_overview_max_chars,
    ) if reference_hits else ("", {}, {})

    experiment_context = ""
    if s.experiment_index_dir.exists():
        experiment_hits = retrieve(
            query=math_query,
            index_dir=s.experiment_index_dir,
            emb_model_name=s.emb_model_name,
            top_k=s.experiment_top_k,
            emb_device=s.emb_device,
            emb_batch_size=s.emb_batch_size,
            emb_normalize_embeddings=s.emb_normalize_embeddings,
            emb_use_fp16=s.emb_use_fp16,
            faiss_use_gpu=s.faiss_use_gpu,
        )
        experiment_context = (
            format_context(experiment_hits, max_chars=s.experiment_context_max_chars)
            if experiment_hits else ""
        )

    derivation_context = _select_derivation_context(
        derivation_md=derivation_md,
        section_title=section_title,
        skeleton_brief=section_title,
        max_chars=s.derivation_context_max_chars,
    ) if derivation_md.strip() else ""
    literature_overview_context = (
        _select_literature_overview_context(
            overview_md=literature_overview_md,
            section_title=section_title,
            skeleton_brief=section_title,
            max_chars=s.literature_overview_max_chars,
        )
        if literature_overview_md.strip()
        else ""
    )

    prompt = (s.prompts_dir / "skeleton_section_prompt.txt").read_text(encoding="utf-8")
    prompt = prompt.replace("{section_title}", section_title)
    user_content = (
        "前文章节骨架摘要（用于保证章节衔接与逻辑连续）：\n"
        f"{previous_summary}\n\n"
        "已定义内容表（这些内容后文不得重复完整定义）：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "多篇文献综合概览（用于识别共性主题、研究缺口与对比维度）：\n"
        f"{literature_overview_context}\n\n"
        "证据材料：\n"
        f"{evidence_context}\n\n"
        "实验/建模支撑材料：\n"
        f"{experiment_context}\n\n"
        "数学推导参考材料：\n"
        f"{derivation_context}\n\n"
        "风格参考材料（仅用于章节组织、过渡表达与公式讲解写法，不作为事实来源）：\n"
        f"{style_context}\n\n"
        "参考文献库检索结果（用于添加引用）：\n"
        f"{reference_context}\n\n"
        "引用规则（必须遵守）：\n"
        "- 只有使用到参考文献库内容时才添加引用标记。\n"
        "- 引用标记只能使用提供的 [REF_n]，例如 [REF_1]。\n"
        "- 引用标记放在相关句末，不得编造不存在的 [REF_n]。\n"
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


def _generate_skeleton_sections_from_raw(
    s: Settings,
    client: SiliconFlowClient,
    derivation_md: str,
    literature_overview_md: str,
) -> List[Dict[str, str]]:
    raw_text = _collect_raw_material_text(s.raw_dir)
    if not raw_text:
        raise RuntimeError("❌ from_raw 模式下，data/raw 为空，无法从证据材料生成骨架。")

    exp_text = _collect_experiment_material_text(s.experiments_dir, max_chars=20000)
    style_text = _collect_style_material_text(s.example_dir, max_chars=12000)

    titles = _generate_outline_from_raw(
        s=s,
        client=client,
        raw_text=raw_text,
        exp_text=exp_text,
        derivation_md=derivation_md,
        literature_overview_md=literature_overview_md,
        style_text=style_text,
    )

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
            derivation_md=derivation_md,
            literature_overview_md=literature_overview_md,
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


def _prepare_skeleton_sections(
    s: Settings,
    client: SiliconFlowClient,
    derivation_md: str,
    literature_overview_md: str,
) -> List[Dict[str, str]]:
    existing_sections_dir = s.outputs_dir / "skeleton_sections" / "sections"
    if existing_sections_dir.exists() and any(existing_sections_dir.glob("*.md")):
        return _load_skeleton_sections_from_outputs(s)

    mode = s.skeleton_mode

    if mode == "direct":
        _save_direct_skeleton_sections(s)
    elif mode == "from_raw":
        raw_text = _collect_raw_material_text(s.raw_dir)
        if raw_text:
            _generate_skeleton_sections_from_raw(
                s,
                client,
                derivation_md=derivation_md,
                literature_overview_md=literature_overview_md,
            )
        else:
            _save_direct_skeleton_sections(s)
    else:
        raise RuntimeError(f"❌ 未知 skeleton.mode：{mode}，应为 direct 或 from_raw。")

    return _load_skeleton_sections_from_outputs(s)


# =========================
# 正文阶段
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

    focus = " ".join(_infer_section_focus(section_title, skeleton_brief))
    terms = definitions.get("defined_terms", [])[:8]
    symbols = definitions.get("defined_symbols", [])[:5]

    return f"{section_title}\n{brief}\n{summary}\n{focus}\n{' '.join(terms)}\n{' '.join(symbols)}".strip()


def _build_style_query(section_title: str, skeleton_brief: str) -> str:
    brief = skeleton_brief.replace("\n", " ").strip()
    if len(brief) > 350:
        brief = brief[:350]
    focus = " ".join(_infer_section_focus(section_title, skeleton_brief))
    return f"{section_title}\n{brief}\n{focus}\n学术论文写法 章节组织 公式解释 段落衔接".strip()


def _build_math_query(
    section_title: str,
    skeleton_brief: str,
    previous_summary: str,
    definitions: Dict,
) -> str:
    brief = skeleton_brief.replace("\n", " ").strip()
    if len(brief) > 450:
        brief = brief[:450]

    summary = previous_summary.replace("\n", " ").strip()
    if len(summary) > 220:
        summary = summary[:220]

    focus = " ".join(_infer_section_focus(section_title, skeleton_brief))
    terms = definitions.get("defined_terms", [])[:8]
    symbols = definitions.get("defined_symbols", [])[:8]

    return (
        f"{section_title}\n"
        f"{brief}\n"
        f"{summary}\n"
        f"{focus}\n"
        f"{' '.join(terms)}\n"
        f"{' '.join(symbols)}\n"
        "数学建模 公式推导 变量关系 指标定义 目标函数 约束条件 实验结果"
    ).strip()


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
    section_index: int,
    section_title: str,
    skeleton_brief: str,
    previous_summary: str,
    definitions: Dict,
    derivation_md: str,
    literature_overview_md: str,
) -> str:
    evidence_query = _build_evidence_query(
        section_title=section_title,
        skeleton_brief=skeleton_brief,
        previous_summary=previous_summary,
        definitions=definitions,
    )
    style_query = _build_style_query(section_title, skeleton_brief)
    reference_query = _build_reference_query(
        section_title=section_title,
        skeleton_brief=skeleton_brief,
        previous_summary=previous_summary,
    )
    math_query = _build_math_query(
        section_title=section_title,
        skeleton_brief=skeleton_brief,
        previous_summary=previous_summary,
        definitions=definitions,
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

    raw_reference_hits = retrieve(
        query=reference_query,
        index_dir=s.refs_index_dir,
        emb_model_name=s.emb_model_name,
        top_k=s.top_k,
        emb_device=s.emb_device,
        emb_batch_size=s.emb_batch_size,
        emb_normalize_embeddings=s.emb_normalize_embeddings,
        emb_use_fp16=s.emb_use_fp16,
        faiss_use_gpu=s.faiss_use_gpu,
    )
    filtered_reference_hits, citation_screen = _screen_reference_hits(
        s=s,
        client=client,
        section_title=section_title,
        skeleton_brief=skeleton_brief,
        previous_summary=previous_summary,
        reference_hits=raw_reference_hits,
    )
    ref_local_to_key: Dict[int, str]
    ref_key_to_meta: Dict[str, Dict]
    reference_context, ref_local_to_key, ref_key_to_meta = _format_reference_context(
        filtered_reference_hits,
        max_chars=s.literature_overview_max_chars,
    ) if filtered_reference_hits else ("", {}, {})

    experiment_context = ""
    if s.experiment_index_dir.exists():
        experiment_hits = retrieve(
            query=math_query,
            index_dir=s.experiment_index_dir,
            emb_model_name=s.emb_model_name,
            top_k=s.experiment_top_k,
            emb_device=s.emb_device,
            emb_batch_size=s.emb_batch_size,
            emb_normalize_embeddings=s.emb_normalize_embeddings,
            emb_use_fp16=s.emb_use_fp16,
            faiss_use_gpu=s.faiss_use_gpu,
        )
        experiment_context = (
            format_context(experiment_hits, max_chars=s.experiment_context_max_chars)
            if experiment_hits else ""
        )

    derivation_context = _select_derivation_context(
        derivation_md=derivation_md,
        section_title=section_title,
        skeleton_brief=skeleton_brief,
        max_chars=s.derivation_context_max_chars,
    ) if derivation_md.strip() else ""
    literature_overview_context = (
        _select_literature_overview_context(
            overview_md=literature_overview_md,
            section_title=section_title,
            skeleton_brief=skeleton_brief,
            max_chars=s.literature_overview_max_chars,
        )
        if literature_overview_md.strip()
        else ""
    )
    claim_ledger = _generate_claim_ledger(
        s=s,
        client=client,
        section_title=section_title,
        skeleton_brief=skeleton_brief,
        previous_summary=previous_summary,
        definitions=definitions,
        literature_overview_context=literature_overview_context,
        evidence_context=evidence_context,
        experiment_context=experiment_context,
        derivation_context=derivation_context,
        reference_context=reference_context,
    )
    control_paths = _section_control_paths(s.outputs_dir, section_index, section_title)
    control_paths["citation_screen"].parent.mkdir(parents=True, exist_ok=True)
    control_paths["claim_ledger"].parent.mkdir(parents=True, exist_ok=True)
    control_paths["citation_screen"].write_text(
        _build_citation_screen_markdown(
            review=citation_screen,
            kept_hits=filtered_reference_hits,
            original_hits=raw_reference_hits,
        ),
        encoding="utf-8",
    )
    control_paths["claim_ledger"].write_text(claim_ledger, encoding="utf-8")

    prompt = (s.prompts_dir / "section_prompt.txt").read_text(encoding="utf-8")
    prompt = prompt.replace("{section_title}", section_title)

    user_content = (
        "当前章节骨架（这是本节必须遵循的写作蓝图，不是证据本身）：\n"
        f"{skeleton_brief}\n\n"
        "本节论点-证据清单（必须严格遵守，只能围绕清单中的论点写作）：\n"
        f"{claim_ledger}\n\n"
        "前文摘要（仅用于术语和逻辑一致，不是新的证据）：\n"
        f"{previous_summary}\n\n"
        "已定义内容表（这些内容后文不得再次完整定义）：\n"
        f"{json.dumps(definitions, ensure_ascii=False, indent=2)}\n\n"
        "多篇文献综合概览（用于归纳共性问题、方法谱系、评价维度与研究缺口）：\n"
        f"{literature_overview_context}\n\n"
        "证据材料（若为空，表示当前未提供 raw 支撑材料，本节应主要依据骨架进行受控展开，不得虚构实验数据或骨架之外的新结论）：\n"
        f"{evidence_context}\n\n"
        "实验/建模支撑材料（用于变量关系、指标定义、目标函数、约束条件、实验结果与公式推导依据）：\n"
        f"{experiment_context}\n\n"
        "数学推导参考材料（这是已生成的推导说明文档，只能用于本节相关公式与逻辑展开，不可机械照抄整段）：\n"
        f"{derivation_context}\n\n"
        "风格参考材料（仅可借鉴写法、段落组织、过渡方式和公式解释方式，不能作为事实来源，不能照抄）：\n"
        "风格参考材料（仅可借鉴写法、段落组织、过渡方式和公式解释方式，不能作为事实来源，不能照抄）：\n"
        f"{style_context}\n\n"
        "可用参考文献片段（如需引用，只能使用 [REF_n] 标记）：\n"
        f"{reference_context}\n\n"
        "引用预筛结论（优先使用被保留的贴题文献，不得引用已剔除候选项）：\n"
        f"{'; '.join([str(x) for x in citation_screen.get('rationale', []) if str(x).strip()])}\n\n"
        "引用规则（必须严格遵守）：\n"
        "- 如需引用，只能使用上面提供的局部占位符 [REF_n]。\n"
        "- 严禁手写 [1]、[2]、[3] 这类数字引用。\n"
        "- 严禁编造未提供的引用编号。\n"
        "- 同一篇文献在本节多次出现时，必须重复使用同一个 [REF_n]。\n"
        "- 只在相关句末添加引用，不要在文末额外生成参考文献列表。\n"
    )
    text = _call_llm(
        client=client,
        system_prompt=prompt,
        user_content=user_content,
        max_tokens=s.max_tokens_section,
        temperature=s.temperature,
    )
    text = _strip_fences(text)
    text = _repair_section_references_v2(
        s,
        client,
        section_title=section_title,
        section_text=text,
        reference_context=reference_context,
        local_to_key=ref_local_to_key,
    )
    return text, ref_local_to_key, ref_key_to_meta, reference_context


def build_body_tex(section_texts: List[str], reference_section: str = "") -> str:
    parts = [x.strip() for x in section_texts if x.strip()]
    if reference_section.strip():
        parts.append(reference_section.strip())
    return "\n\n".join(parts).strip() + "\n"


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

    raw_text = _collect_raw_material_text(s.raw_dir)
    exp_text = _collect_experiment_material_text(s.experiments_dir, max_chars=20000)
    style_text = _collect_style_material_text(s.example_dir, max_chars=12000)

    base_literature_overview_md = _generate_literature_overview(
        s,
        client,
        raw_text=raw_text,
        exp_text=exp_text,
        derivation_md="",
        style_text=style_text,
    )

    derivation_parts: List[str] = []

    derivation_path = _generate_math_derivation_document(
        s,
        client,
        literature_overview_md=base_literature_overview_md,
    )
    if derivation_path is not None and derivation_path.exists():
        derivation_parts.append(derivation_path.read_text(encoding="utf-8").strip())

    modeling_derivation_path = _generate_modeling_derivation_document(
        s,
        client,
        literature_overview_md=base_literature_overview_md,
    )
    if modeling_derivation_path is not None and modeling_derivation_path.exists():
        derivation_parts.append(modeling_derivation_path.read_text(encoding="utf-8").strip())

    derivation_md = "\n\n".join([part for part in derivation_parts if part]).strip()
    literature_overview_md = _generate_literature_overview(
        s,
        client,
        raw_text=raw_text,
        exp_text=exp_text,
        derivation_md=derivation_md,
        style_text=style_text,
    )
    report_title = _generate_report_title(
        s,
        client,
        raw_text=raw_text,
        exp_text=exp_text,
        derivation_md=derivation_md,
        literature_overview_md=literature_overview_md,
        style_text=style_text,
    )
    print(f"✅ 论文标题已保存：{s.report_title_path.resolve()} -> {report_title}")

    skeleton_specs = _prepare_skeleton_sections(
        s,
        client,
        derivation_md=derivation_md,
        literature_overview_md=literature_overview_md,
    )

    out_dir = s.outputs_dir / "latex_sections"
    sec_dir = out_dir / "sections"
    sum_dir = out_dir / "summaries"
    sec_dir.mkdir(parents=True, exist_ok=True)
    sum_dir.mkdir(parents=True, exist_ok=True)
    _sync_latex_section_cache(out_dir, skeleton_specs)
    sec_dir = out_dir / "sections"
    sum_dir = out_dir / "summaries"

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
    reference_registry_path = out_dir / "reference_registry.json"
    reference_catalog_path = out_dir / "reference_catalog.json"
    raw_reference_registry = _load_json(reference_registry_path, {})
    reference_key_to_id = {str(k): int(v) for k, v in raw_reference_registry.items()}
    reference_key_to_meta = _load_json(reference_catalog_path, {})
    reference_key_to_id, reference_key_to_meta = _canonicalize_reference_registry(
        reference_key_to_id,
        reference_key_to_meta,
    )

    for idx, spec in enumerate(skeleton_specs, 1):
        title = spec["title"]
        sec_path = sec_dir / f"{idx:02d}_{_safe_filename(title)}.tex"
        sum_path = sum_dir / f"{idx:02d}_{_safe_filename(title)}.txt"
        control_paths = _section_control_paths(s.outputs_dir, idx, title)

        if (
            sec_path.exists()
            and control_paths["claim_ledger"].exists()
            and control_paths["citation_screen"].exists()
        ):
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
            sec_text, ref_local_to_key, ref_key_to_meta, screened_reference_context = generate_one_section(
                s=s,
                client=client,
                section_index=idx + 1,
                section_title=title,
                skeleton_brief=brief,
                previous_summary=previous_summary,
                definitions=definitions,
                derivation_md=derivation_md,
                literature_overview_md=literature_overview_md,
            )
            reference_key_to_meta.update(ref_key_to_meta)

            sec_text = repeat_check_section(
                s=s,
                client=client,
                section_text=sec_text,
                definitions=definitions,
            )
            sec_text = _repair_section_references_v2(
                s,
                client,
                section_title=title,
                section_text=sec_text,
                reference_context=screened_reference_context if ref_local_to_key else "",
                local_to_key=ref_local_to_key,
            )
            sec_text = _normalize_reference_citations(
                section_text=sec_text,
                local_to_key=ref_local_to_key,
                key_to_global_id=reference_key_to_id,
                key_to_meta=reference_key_to_meta,
            )
            reference_key_to_id, reference_key_to_meta = _canonicalize_reference_registry(
                reference_key_to_id,
                reference_key_to_meta,
            )

            sec_path.write_text(sec_text, encoding="utf-8")
            print(f"✅ 章节已保存：{sec_path.resolve()}")

            previous_summary = summarize_previous(s, client, sec_text)
            sum_path.write_text(previous_summary, encoding="utf-8")

            new_defs = extract_definitions(s, client, sec_text)
            definitions = _merge_definitions(definitions, new_defs)
            _save_json(definitions_path, definitions)
            _save_json(reference_registry_path, reference_key_to_id)
            _save_json(reference_catalog_path, reference_key_to_meta)

            sections.append(sec_text)

        except Exception as e:
            print(f"❌ 第 {idx+1} 节生成失败：{title}")
            print(f"错误信息：{e}")
            print("⚠️ 已完成章节已保存，下次运行会断点续跑。")
            raise

    reference_section = _build_reference_section_latex(reference_key_to_id, reference_key_to_meta)
    if reference_section:
        (out_dir / "references.tex").write_text(reference_section + "\n", encoding="utf-8")

    body_text = build_body_tex(sections, reference_section=reference_section)
    abstract_text = _generate_abstract(
        s,
        client,
        report_title=report_title,
        raw_text=raw_text,
        exp_text=exp_text,
        derivation_md=derivation_md,
        literature_overview_md=literature_overview_md,
        body_text=body_text,
    )
    keywords = _generate_keywords(
        s,
        client,
        report_title=report_title,
        abstract_text=abstract_text,
        body_text=body_text,
    )
    abstract_text, keywords, review = _run_self_review_and_revision(
        s,
        client,
        report_title=report_title,
        abstract_text=abstract_text,
        keywords=keywords,
        body_text=body_text,
        key_to_global_id=reference_key_to_id,
        key_to_meta=reference_key_to_meta,
    )
    body_path = out_dir / "body.tex"
    body_path.write_text(body_text, encoding="utf-8")
    print(f"✅ LaTeX 正文已保存：{body_path.resolve()}")

    print(f"摘要已保存：{s.abstract_path.resolve()}")
    print(f"关键词已保存：{s.keywords_path.resolve()} -> {'；'.join(keywords)}")
    print(f"摘要已保存：{s.abstract_path.resolve()}")
    print(f"关键词已保存：{s.keywords_path.resolve()} -> {'；'.join(keywords)}")
    print(
        "自动审稿已保存："
        f"{s.self_review_path.resolve()} -> "
        f"risk={review.get('overall_summary', {}).get('risk_level', '')}"
    )
    return body_path
