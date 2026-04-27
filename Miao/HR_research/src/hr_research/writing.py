from __future__ import annotations

import re
from pathlib import Path

from .codegen import code_blueprint_status
from .io_utils import write_text
from .llm_client import OpenAICompatClient
from .papers import _note_card_entries, _scored_note_card_entries
from .project import load_project_manifest


WRITING_PACKET_NAME = "writing_packet.md"
STAGE_DIALOGUE_PATHS = [
    ("Scope Framing", "01_scoping/live_scope_dialogue.md", True),
    ("Search Refinement", "02_search/live_search_refinement.md", False),
    ("Assessment Decisions", "05_synthesis/live_assessment_dialogue.md", False),
    ("Ideation Decisions", "06_ideation/live_ideation_dialogue.md", False),
    ("Code Decisions", "07_code/live_code_dialogue.md", False),
    ("Writing Notes", "08_writing/live_writing_dialogue.md", False),
]
REQUIRED_WRITING_SECTIONS = [
    "## Use This Packet",
    "## Frozen Research Decisions",
    "## One-Page Storyline",
    "## Claim-Evidence Map For Downstream Writing",
    "## Section-by-Section Writing Inputs",
    "## Closest Prior Routes To Cite",
    "## Evidence Shortlist",
    "## Writing-Ready Experiment Contract",
    "## Method And Experiment Snapshot",
    "## Open Blanks Before Final Draft",
]


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _safe_rel(project_dir: Path, path: Path) -> str:
    try:
        return path.relative_to(project_dir).as_posix()
    except Exception:
        return str(path)


def _count_files(folder: Path, suffixes: set[str], skip_prefix: str = "") -> int:
    if not folder.exists():
        return 0
    count = 0
    for path in folder.rglob("*"):
        if not path.is_file():
            continue
        if skip_prefix and path.name.startswith(skip_prefix):
            continue
        if path.suffix.lower() not in suffixes:
            continue
        count += 1
    return count


def _project_snapshot(project_dir: Path) -> dict[str, int | bool]:
    return {
        "pdf_count": _count_files(project_dir / "03_papers" / "pdfs", {".pdf"}),
        "parsed_count": _count_files(project_dir / "03_papers" / "parsed_markdown", {".md", ".txt"}),
        "card_count": _count_files(project_dir / "04_reading" / "cards", {".md"}, skip_prefix="_template"),
        "assessment_ready": (project_dir / "05_synthesis" / "paper_grounded_assessment.md").exists(),
    }


def _file_excerpt(path: Path, limit: int = 2400, mode: str = "head") -> str:
    if not path.exists() or limit <= 0:
        return ""
    text = _read_text(path).strip()
    if not text:
        return ""
    if len(text) <= limit:
        return text
    if mode == "tail":
        return "...[earlier content omitted]...\n" + text[-limit:].strip()
    if mode == "middle":
        start = max(0, (len(text) - limit) // 2)
        end = min(len(text), start + limit)
        return "...[earlier content omitted]...\n" + text[start:end].strip() + "\n...[later content omitted]..."
    return text[:limit].rstrip() + "\n...[later content omitted]..."


def _markdown_dialogue_blocks(text: str) -> list[dict[str, str]]:
    matches = list(re.finditer(r"(?m)^##\s+(.+?)\s+\|\s+(.+)$", text))
    blocks: list[dict[str, str]] = []
    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        if not body:
            continue
        blocks.append(
            {
                "speaker": match.group(1).strip(),
                "timestamp": match.group(2).strip(),
                "body": body,
            }
        )
    return blocks


def _select_dialogue_blocks(
    blocks: list[dict[str, str]],
    max_blocks: int = 3,
    keep_first: bool = False,
) -> list[dict[str, str]]:
    if not blocks:
        return []

    selected: list[dict[str, str]] = []
    if keep_first:
        selected.append(blocks[0])

    tail_need = max(1, max_blocks - len(selected))
    for block in blocks[-tail_need:]:
        if block not in selected:
            selected.append(block)
    return selected


def _dialogue_snapshot(
    path: Path,
    label: str,
    max_blocks: int = 3,
    max_chars_per_block: int = 950,
    keep_first: bool = False,
) -> str:
    if not path.exists():
        return ""

    text = _read_text(path)
    blocks = _markdown_dialogue_blocks(text)
    if not blocks:
        excerpt = _file_excerpt(path, limit=max_blocks * max_chars_per_block, mode="tail")
        if not excerpt:
            return ""
        return f"### {label}\n\n{excerpt}".strip()

    selected = _select_dialogue_blocks(blocks, max_blocks=max_blocks, keep_first=keep_first)
    lines = [f"### {label}", ""]
    for block in selected:
        body = block["body"].strip()
        if len(body) > max_chars_per_block:
            body = body[:max_chars_per_block].rstrip() + "\n...[truncated]..."
        lines.append(f"- {block['speaker']} | {block['timestamp']}")
        lines.append("")
        lines.append(body)
        lines.append("")
    return "\n".join(lines).strip()


def _session_milestones(project_dir: Path) -> str:
    path = project_dir / "09_session" / "session_log.md"
    if not path.exists():
        return ""

    early = _file_excerpt(path, limit=1500, mode="head")
    recent = _file_excerpt(path, limit=2200, mode="tail")
    lines = ["## Session Milestones", ""]
    if early:
        lines.extend(["### Early Framing", "", early, ""])
    if recent:
        lines.extend(["### Recent State", "", recent, ""])
    return "\n".join(lines).strip()


def _support_query(project_dir: Path, brief: dict) -> str:
    parts = [
        str(brief.get("project_name", "") or "").strip(),
        str(brief.get("domain", "") or "").strip(),
        str(brief.get("problem_statement", "") or "").strip(),
        str(brief.get("initial_idea", "") or "").strip(),
        str(brief.get("writing_goal", "") or "").strip(),
        _file_excerpt(project_dir / "06_ideation" / "route_refinement.md", limit=900, mode="tail"),
    ]
    return "\n".join(piece for piece in parts if piece)


def _dialogue_trace(project_dir: Path) -> str:
    sections = ["## Core Dialogue Trace", ""]
    for label, relative_path, keep_first in STAGE_DIALOGUE_PATHS:
        snapshot = _dialogue_snapshot(
            project_dir / relative_path,
            label=label,
            max_blocks=3 if keep_first else 2,
            max_chars_per_block=950,
            keep_first=keep_first,
        )
        if snapshot:
            sections.extend([snapshot, ""])
    session_section = _session_milestones(project_dir)
    if session_section:
        sections.extend([session_section, ""])
    return "\n".join(sections).strip()


def _writing_packet_dependency_paths(project_dir: Path) -> list[Path]:
    candidates = [
        project_dir / "project_manifest.json",
        project_dir / "00_intake" / "normalized_brief.md",
        project_dir / "01_scoping" / "live_scope_dialogue.md",
        project_dir / "02_search" / "search_queries.md",
        project_dir / "02_search" / "live_search_refinement.md",
        project_dir / "04_reading" / "reading_digest.md",
        project_dir / "05_synthesis" / "paper_grounded_assessment.md",
        project_dir / "05_synthesis" / "live_assessment_dialogue.md",
        project_dir / "06_ideation" / "route_refinement.md",
        project_dir / "06_ideation" / "live_ideation_dialogue.md",
        project_dir / "07_code" / "code_blueprint.md",
        project_dir / "07_code" / "live_code_dialogue.md",
        project_dir / "08_writing" / "live_writing_dialogue.md",
        project_dir / "09_session" / "session_log.md",
    ]

    cards_dir = project_dir / "04_reading" / "cards"
    if cards_dir.exists():
        candidates.extend(
            sorted(
                path for path in cards_dir.glob("*.md")
                if path.is_file() and not path.name.startswith("_template")
            )
        )

    code_root = project_dir / "07_code"
    if code_root.exists():
        candidates.extend(
            sorted(
                path for path in code_root.rglob("*")
                if path.is_file()
                and path.name not in {"code_blueprint.md", "code_blueprint_template.md", WRITING_PACKET_NAME}
                and "__pycache__" not in path.parts
            )
        )

    unique: list[Path] = []
    seen: set[str] = set()
    for path in candidates:
        if not path.exists():
            continue
        key = str(path.resolve())
        if key in seen:
            continue
        seen.add(key)
        unique.append(path)
    return unique


def _blueprint_issue_text(blueprint_status: dict[str, object]) -> str:
    issues: list[str] = []
    seen: set[str] = set()
    for group in ["missing_sections", "incomplete_sections"]:
        for item in blueprint_status.get(group, []) or []:
            label = str(item).replace("## ", "").strip()
            if not label or label in seen:
                continue
            seen.add(label)
            issues.append(label)
    return ", ".join(issues) or "unknown missing sections"


def writing_packet_status(project_dir: Path) -> dict[str, object]:
    path = project_dir / "08_writing" / WRITING_PACKET_NAME
    blueprint_status = code_blueprint_status(project_dir)
    blocked_by_blueprint = not bool(blueprint_status.get("ready"))
    exists = path.exists()
    dependencies = _writing_packet_dependency_paths(project_dir)
    latest_source = ""
    stale = not exists
    legacy_format = False

    if exists:
        text = _read_text(path).lstrip()
        legacy_format = text.startswith("# Writing Packet")
        stale = legacy_format

    if dependencies:
        latest = max(dependencies, key=lambda item: item.stat().st_mtime)
        latest_source = _safe_rel(project_dir, latest)
        if exists:
            target_mtime = path.stat().st_mtime
            stale = stale or any(dep.stat().st_mtime > target_mtime for dep in dependencies)

    stale = stale or blocked_by_blueprint

    return {
        "path": path,
        "exists": exists,
        "stale": stale,
        "legacy_format": legacy_format,
        "latest_source": latest_source,
        "dependency_count": len(dependencies),
        "blocked_by_blueprint": blocked_by_blueprint,
        "code_blueprint_ready": bool(blueprint_status.get("ready")),
    }


def _artifact_inventory_lines(project_dir: Path, blueprint_status: dict[str, object]) -> list[str]:
    snapshot = _project_snapshot(project_dir)
    packet_status = writing_packet_status(project_dir)
    lines = [
        "## Local Asset Inventory",
        "",
        f"- pdf_count: {snapshot['pdf_count']}",
        f"- parsed_count: {snapshot['parsed_count']}",
        f"- note_card_count: {snapshot['card_count']}",
        f"- assessment_ready: {snapshot['assessment_ready']}",
        f"- code_blueprint_ready: {blueprint_status.get('ready')}",
        f"- writing_packet_exists: {packet_status.get('exists')}",
        f"- writing_packet_stale_before_refresh: {packet_status.get('stale')}",
        f"- writing_packet_blocked_by_blueprint: {packet_status.get('blocked_by_blueprint')}",
        f"- latest_upstream_source: {packet_status.get('latest_source') or '(none)'}",
        "",
    ]
    return lines


def _markdown_h2_sections(text: str) -> dict[str, str]:
    matches = list(re.finditer(r"(?m)^##\s+(.+?)\s*$", text))
    sections: dict[str, str] = {}
    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        sections[match.group(1).strip()] = text[start:end].strip()
    return sections


def _strip_markdown(text: str) -> str:
    clean = str(text or "")
    clean = re.sub(r"```.*?```", " ", clean, flags=re.S)
    clean = clean.replace("**", "").replace("*", "")
    clean = clean.replace("`", "")
    clean = re.sub(r"^\s*>+\s*", "", clean, flags=re.M)
    clean = re.sub(r"\s+", " ", clean)
    return clean.strip()


def _compact_text(text: str, max_chars: int = 420) -> str:
    clean = _strip_markdown(text)
    if not clean:
        return ""
    if len(clean) <= max_chars:
        return clean
    clipped = clean[:max_chars].rstrip()
    if " " in clipped:
        clipped = clipped.rsplit(" ", 1)[0]
    return clipped.rstrip(",;:") + "..."


def _strip_wrapping_fence(text: str) -> str:
    stripped = str(text or "").strip()
    if not stripped.startswith("```"):
        return stripped
    lines = stripped.splitlines()
    if lines and lines[0].startswith("```"):
        lines = lines[1:]
    if lines and lines[-1].strip() == "```":
        lines = lines[:-1]
    return "\n".join(lines).strip()


def _markdown_list_items(
    text: str,
    max_items: int = 4,
    max_chars_per_item: int = 220,
) -> list[str]:
    items: list[str] = []
    in_fence = False
    for raw in str(text or "").splitlines():
        stripped = raw.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not stripped:
            continue
        if re.match(r"^(?:[-*]|\d+\.)\s+", stripped):
            item = re.sub(r"^(?:[-*]|\d+\.)\s+", "", stripped)
            compact = _compact_text(item, max_chars=max_chars_per_item)
            if compact and compact not in items:
                items.append(compact)
    if not items:
        compact = _compact_text(text, max_chars=max_chars_per_item)
        if compact:
            items.append(compact)
    return items[:max_items]


def _quantitative_anchor(text: str) -> str:
    for item in _markdown_list_items(text, max_items=8, max_chars_per_item=260):
        lowered = item.lower()
        if re.search(r"\b\d+(\.\d+)?%|\b\d+(\.\d+)?\b", item) and any(
            token in lowered
            for token in ["accuracy", "f1", "auc", "shot", "improv", "outperform", "task", "result"]
        ):
            return item
        if any(token in lowered for token in ["accuracy", "f1", "auc", "shot", "outperform"]):
            return item
    return _compact_text(text, max_chars=220)


def _keyword_hit_count(text: str, keywords: list[str]) -> int:
    lowered = str(text or "").lower()
    return sum(1 for keyword in keywords if keyword in lowered)


def _note_role(
    title: str,
    problem: str,
    method: str,
    contributions: str,
    useful_ideas: str = "",
) -> str:
    title_lower = str(title or "").lower()
    core_text = " ".join([title, problem, method, contributions])
    core_lower = core_text.lower()
    useful_lower = str(useful_ideas or "").lower()

    survey_terms = ["review", "survey", "overview", "state of the art"]
    strong_generation_terms = [
        "style transfer",
        "image translation",
        "domain translation",
        "cyclegan",
        "stargan",
        "generative adversarial",
        "gan-based",
        "generator",
        "synthetic sample",
        "generated sample",
        "vae",
        "diffusion",
    ]
    weak_generation_terms = ["data augmentation", "augmentation", "simulation", "simulated", "synthetic data"]
    few_shot_terms = [
        "few-shot",
        "few shot",
        "small-sample",
        "small sample",
        "zero-shot",
        "zero shot",
        "meta-learning",
        "siamese",
    ]
    adaptation_terms = [
        "domain adaptation",
        "transfer learning",
        "cross-domain",
        "cross domain",
        "adversarial transfer",
        "domain adversarial",
        "domain invariant",
        "domain alignment",
        "transfer network",
        "mmd",
        "lmmd",
        "pseudolabel",
        "pseudo-label",
    ]

    if _keyword_hit_count(title_lower, survey_terms) > 0 or _keyword_hit_count(core_lower, survey_terms) > 1:
        return "survey"

    generation_score = (
        4 * _keyword_hit_count(title_lower, strong_generation_terms)
        + 3 * _keyword_hit_count(core_lower, strong_generation_terms)
        + _keyword_hit_count(useful_lower, strong_generation_terms)
        + _keyword_hit_count(title_lower, weak_generation_terms)
        + _keyword_hit_count(core_lower, weak_generation_terms)
    )
    few_shot_score = (
        4 * _keyword_hit_count(title_lower, few_shot_terms)
        + 3 * _keyword_hit_count(core_lower, few_shot_terms)
        + _keyword_hit_count(useful_lower, few_shot_terms)
    )
    adaptation_score = (
        4 * _keyword_hit_count(title_lower, adaptation_terms)
        + 3 * _keyword_hit_count(core_lower, adaptation_terms)
        + _keyword_hit_count(useful_lower, adaptation_terms)
    )

    if few_shot_score > 0 and few_shot_score >= max(generation_score, adaptation_score):
        return "few_shot"
    if generation_score >= 4 and generation_score > adaptation_score:
        return "generation"
    if adaptation_score > 0:
        return "adaptation"
    if generation_score > 0:
        return "generation"
    return "related"


def _note_card_records(project_dir: Path) -> list[dict[str, object]]:
    cards_dir = project_dir / "04_reading" / "cards"
    entries = _note_card_entries(project_dir, limit_cards=None, limit_chars_per_card=260)
    records: list[dict[str, object]] = []
    for entry in entries:
        path = cards_dir / entry["path"]
        text = _read_text(path)
        sections = _markdown_h2_sections(text)
        support_text = " ".join(
            [
                entry["title"],
                sections.get("Problem", ""),
                sections.get("Method", ""),
                sections.get("Useful Ideas For Our Project", ""),
                sections.get("Limitations", ""),
            ]
        )
        contributions_text = sections.get("Key Contributions", "")
        useful_ideas_text = sections.get("Useful Ideas For Our Project", "")
        useful_items = _markdown_list_items(sections.get("Useful Ideas For Our Project", ""), max_items=2)
        contribution_items = _markdown_list_items(sections.get("Key Contributions", ""), max_items=2)
        records.append(
            {
                "label": entry["label"],
                "title": entry["title"],
                "path": entry["path"],
                "card_path": _safe_rel(project_dir, path),
                "source_file": entry["source_file"],
                "venue": entry["venue"],
                "year": entry["year"],
                "problem": _compact_text(sections.get("Problem", ""), max_chars=260),
                "method": _compact_text(sections.get("Method", ""), max_chars=280),
                "project_link": useful_items[0] if useful_items else _compact_text(sections.get("Problem", ""), max_chars=220),
                "contribution": contribution_items[0] if contribution_items else _compact_text(sections.get("Method", ""), max_chars=220),
                "quantitative": _quantitative_anchor(sections.get("Data / Experimental Setup", "")),
                "limitation": _compact_text(sections.get("Limitations", ""), max_chars=220),
                "role": _note_role(
                    entry["title"],
                    sections.get("Problem", ""),
                    sections.get("Method", ""),
                    contributions_text,
                    useful_ideas_text,
                ),
            }
        )
    return records


def _writing_evidence_query(project_dir: Path, brief: dict, assessment_sections: dict[str, str]) -> str:
    parts = [
        str(brief.get("project_name", "") or "").strip(),
        str(brief.get("domain", "") or "").strip(),
        str(brief.get("problem_statement", "") or "").strip(),
        str(brief.get("initial_idea", "") or "").strip(),
        str(brief.get("writing_goal", "") or "").strip(),
        assessment_sections.get("Potential Gap", ""),
        assessment_sections.get("Recommended Narrowing", ""),
        assessment_sections.get("Closest Prior Routes", ""),
        _file_excerpt(project_dir / "06_ideation" / "route_refinement.md", limit=900, mode="tail"),
    ]
    return "\n".join(piece for piece in parts if piece)


def _select_evidence_records(project_dir: Path, query: str, max_total: int = 10) -> list[dict[str, object]]:
    ranking_entries = _note_card_entries(project_dir, limit_cards=None, limit_chars_per_card=260)
    ranked = _scored_note_card_entries(ranking_entries, query)
    records_by_label = {record["label"]: record for record in _note_card_records(project_dir)}
    ranked_records = [records_by_label[entry["label"]] for entry, _ in ranked if entry["label"] in records_by_label]

    role_limits = [
        ("survey", 1),
        ("adaptation", 3),
        ("generation", 1),
        ("few_shot", 1),
        ("related", 1),
    ]
    selected: list[dict[str, object]] = []
    seen: set[str] = set()

    for role, limit in role_limits:
        role_records = [record for record in ranked_records if str(record.get("role")) == role]
        for record in role_records[:limit]:
            label = str(record["label"])
            if label in seen:
                continue
            seen.add(label)
            selected.append(record)
            if len(selected) >= max_total:
                return selected

    for record in ranked_records:
        label = str(record["label"])
        if label in seen:
            continue
        seen.add(label)
        selected.append(record)
        if len(selected) >= max_total:
            break
    return selected


def _labels_text(records: list[dict[str, object]]) -> str:
    labels = [str(record["label"]) for record in records if record.get("label")]
    return ", ".join(f"[{label}]" for label in labels) if labels else "(none)"


def _records_for_roles(records: list[dict[str, object]], roles: set[str], limit: int | None = None) -> list[dict[str, object]]:
    filtered = [record for record in records if str(record.get("role")) in roles]
    return filtered[:limit] if limit is not None else filtered


def _paper_use_in_writing(record: dict[str, object]) -> str:
    title = str(record.get("title", "") or "").lower()
    role = str(record.get("role", "") or "")
    if role == "survey":
        return "用于引言/相关工作里的领域全景与方法分类，不作为直接创新性证据。"
    if "wavelet" in title or "feature reconstruction" in title:
        return "用于方法章节说明为何先把一维信号转换成二维时频图，也可作为迁移学习路线对比。"
    if role == "adaptation":
        return "用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。"
    if role == "generation":
        return "用于相关工作里的数据生成/增强路线，并作为“生成但非风格迁移”对比。"
    if role == "few_shot":
        return "用于实验设定里说明目标域标签极少的合理性，并作为少样本对比路线。"
    return "用于补充说明当前路线与已有工作的边界。"


def _paper_key_difference(record: dict[str, object]) -> str:
    title = str(record.get("title", "") or "").lower()
    role = str(record.get("role", "") or "")
    if role == "survey":
        return "它给出的是领域方法分类，不提供可直接复现的生成式方案，也不能证明我们的方法已经被做过。"
    if "wavelet" in title or "feature reconstruction" in title:
        return "它解决的是时频表征与迁移学习，不是显式地把源域故障样本翻译成目标域风格。"
    if role == "adaptation":
        return "它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。"
    if role == "generation":
        return "它依赖物理/规则驱动的数据增强，而不是学习式的内容-风格解耦与跨域翻译。"
    if role == "few_shot":
        return "它说明少标签场景成立，但没有通过生成器先补齐目标域风格故障数据。"
    return "它与当前路线相邻，但还不是“生成式风格迁移 + 目标域故障样本合成”的同一路径。"


def _record_detail_line(record: dict[str, object], max_chars: int = 180) -> str:
    parts = [
        _compact_text(str(record.get("contribution", "") or ""), max_chars=max_chars),
        _compact_text(str(record.get("quantitative", "") or ""), max_chars=max_chars),
    ]
    merged = " | ".join(part for part in parts if part)
    return merged or _compact_text(str(record.get("project_link", "") or ""), max_chars=max_chars)


def _merge_section_inputs_body(generated_body: str, fallback_body: str) -> str:
    generated = str(generated_body or "").strip()
    fallback = str(fallback_body or "").strip()
    if not generated:
        return fallback
    required_subheads = ["### Introduction", "### Related Work", "### Method", "### Experiments"]
    for subhead in required_subheads:
        if subhead not in generated and subhead in fallback:
            marker = fallback.index(subhead)
            next_positions = [fallback.find(candidate, marker + len(subhead)) for candidate in required_subheads if fallback.find(candidate, marker + len(subhead)) >= 0]
            end = min(next_positions) if next_positions else len(fallback)
            generated = generated.rstrip() + "\n\n" + fallback[marker:end].strip()
    return generated.strip()


def _frozen_research_decisions_section(
    brief: dict,
    assessment_sections: dict[str, str],
    blueprint_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
) -> str:
    adaptation_labels = _labels_text(_records_for_roles(evidence_records, {"adaptation"}, limit=4))
    generation_labels = _labels_text(_records_for_roles(evidence_records, {"generation"}, limit=2))
    few_shot_labels = _labels_text(_records_for_roles(evidence_records, {"few_shot"}, limit=2))
    method_scope = _compact_text(
        assessment_sections.get("Recommended Narrowing", "") or brief.get("initial_idea", ""),
        max_chars=320,
    )
    training_anchor = _compact_text(blueprint_sections.get("Training Workflow", ""), max_chars=220)

    lines = [
        "## Frozen Research Decisions",
        "",
        "- decision: 论文问题设置收口为工况变化下的跨域故障诊断，不扩写成所有工业异常检测或所有生成式诊断任务。",
        "  status: frozen",
        "  basis: Scope Framing + project_manifest.json + paper_grounded_assessment.md",
        "  why_this_matters_for_paper: 下游写作应围绕“跨域故障诊断”展开问题、数据和实验，不要再扩域。",
        "- decision: 当前保留的核心技术路线是“先生成目标域风格的故障样本，再训练目标域诊断器”，而不是仅做特征对齐。",
        "  status: frozen",
        "  basis: Ideation Decisions + route_refinement.md + paper_grounded_assessment.md",
        "  why_this_matters_for_paper: 方法章节要写成 generation-plus-diagnosis pipeline，而不是通用迁移学习框架。",
        f"- decision: 文献对比必须至少覆盖域适应基线 {adaptation_labels or '(none)'}、生成/增强路线 {generation_labels or '(none)'}，以及少样本设定锚点 {few_shot_labels or '(none)'}。",
        "  status: frozen",
        "  basis: Assessment Decisions + paper_grounded_assessment.md + code_blueprint.md",
        "  why_this_matters_for_paper: 相关工作与实验比较都要围绕这三类路线组织，而不是只挑一类基线。",
        "- decision: 目标域数据假设仍按“零样本或极端少样本”来写，但 zero-shot 与 1/3/5-shot 的最终版本还未锁死。",
        "  status: working_hypothesis",
        f"  basis: Assessment Decisions + Writing Notes + paper_grounded_assessment.md + {few_shot_labels or '[P24]'}",
        "  why_this_matters_for_paper: 引言、方法、实验都可以先按极端少样本写，但必须保留最终协议待定的边界。",
        "- decision: 输入表征当前按“原始信号 -> 切片/归一化 -> STFT/CWT 时频图”冻结，后续风格迁移和分类都围绕这一表示。",
        "  status: frozen",
        f"  basis: Code Decisions + code_blueprint.md + {adaptation_labels or '[P29]'}",
        "  why_this_matters_for_paper: 方法实现、图示和实验输入说明要保持同一口径。",
        f"- decision: 当前允许写入论文主线的方法收口是：{method_scope or '待从 route_refinement.md 与 paper_grounded_assessment.md 继续提炼。'}",
        "  status: frozen",
        "  basis: Ideation Decisions + route_refinement.md + paper_grounded_assessment.md",
        "  why_this_matters_for_paper: 下游写作应继承这条收口路线，不要重新发散到多条备选方案。",
        f"- decision: 训练与评估流程以代码蓝图为唯一实现锚点，当前最直接的执行抓手是：{training_anchor or '见 code_blueprint.md。'}",
        "  status: frozen",
        "  basis: Code Decisions + code_blueprint.md",
        "  why_this_matters_for_paper: 方法与实验部分都必须与代码蓝图一致，避免写出脱离实现计划的描述。",
    ]
    return "\n".join(lines).strip()


def _claim_evidence_map_section(
    assessment_sections: dict[str, str],
    blueprint_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
) -> str:
    survey_labels = _labels_text(_records_for_roles(evidence_records, {"survey"}, limit=2))
    adaptation_labels = _labels_text(_records_for_roles(evidence_records, {"adaptation"}, limit=4))
    generation_labels = _labels_text(_records_for_roles(evidence_records, {"generation"}, limit=2))
    few_shot_labels = _labels_text(_records_for_roles(evidence_records, {"few_shot"}, limit=2))
    problem_text = _compact_text(assessment_sections.get("Idea Under Review", ""), max_chars=220)
    gap_text = _compact_text(assessment_sections.get("Potential Gap", ""), max_chars=240)
    route_text = _compact_text(assessment_sections.get("Recommended Narrowing", ""), max_chars=240)
    eval_anchor = _compact_text(blueprint_sections.get("Evaluation Script Checklist", ""), max_chars=220)

    lines = [
        "## Claim-Evidence Map For Downstream Writing",
        "",
        f"- downstream_claim: {problem_text or '工况变化导致跨域故障诊断存在明显分布偏移，目标域标签稀缺时常规监督诊断难以直接迁移。'}",
        "  use_in_sections: Introduction",
        f"  basis: Scope Framing + paper_grounded_assessment.md + {survey_labels or '[P37]'}",
        "  do_not_overclaim: 不要把这个问题写成所有工业场景下都统一成立，也不要提前写出已被完全解决的口吻。",
        f"- downstream_claim: {gap_text or '本地语料尚未直接覆盖“生成式风格迁移用于目标域故障样本合成并服务跨域诊断”的明确路线。'}",
        "  use_in_sections: Introduction, Related Work",
        f"  basis: Assessment Decisions + paper_grounded_assessment.md + {adaptation_labels or '(none)'} + {generation_labels or '(none)'}",
        "  do_not_overclaim: 只能写成“当前本地语料未直接看到”，不能写成“全球首次”或“文献中不存在”。",
        f"- downstream_claim: {route_text or '当前方法路线是把源域故障内容转换成目标域风格，再用生成样本训练目标域分类器。'}",
        "  use_in_sections: Method, Introduction",
        "  basis: Ideation Decisions + route_refinement.md + code_blueprint.md",
        "  do_not_overclaim: 不要把备选模块、未实现的损失项或未确认结构写成已经定稿的最终系统。",
        "- downstream_claim: 论文实验必须同时覆盖域适应基线、生成/增强基线、少样本设定和 source-only 对照，才能证明这条路线的独特价值。",
        "  use_in_sections: Experiments",
        f"  basis: Assessment Decisions + Code Decisions + code_blueprint.md + {adaptation_labels or '(none)'} + {generation_labels or '(none)'} + {few_shot_labels or '(none)'}",
        "  do_not_overclaim: 不要只挑对自己有利的对比线，也不要把计划中的实验写成已经完成。",
        f"- downstream_claim: 当前实验报告口径要围绕 target-domain Accuracy、macro-F1、few-shot 协议和关键消融组织。{eval_anchor or ''}",
        "  use_in_sections: Experiments, Discussion",
        "  basis: Code Decisions + code_blueprint.md + Writing Notes",
        "  do_not_overclaim: 在本地没有可执行结果前，不能写任何最终性能提升、显著性结论或稳定性结论。",
    ]
    return "\n".join(lines).strip()


def _storyline_section(
    project_dir: Path,
    brief: dict,
    assessment_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
) -> str:
    snapshot = _project_snapshot(project_dir)
    storyline_records = _records_for_roles(evidence_records, {"survey", "adaptation", "generation"}, limit=5)
    problem_text = assessment_sections.get("Idea Under Review") or brief.get("problem_statement", "")
    literature_status = assessment_sections.get("Whether The Idea Seems Already Done") or assessment_sections.get("What Local Papers Already Cover", "")
    gap_text = assessment_sections.get("Potential Gap", "")
    route_text = assessment_sections.get("Recommended Narrowing") or _file_excerpt(
        project_dir / "06_ideation" / "route_refinement.md",
        limit=1200,
        mode="tail",
    )
    assessment_text = assessment_sections.get("Potential Assessment", "")

    contribution_candidates = [
        "Reframe cross-domain fault diagnosis from pure feature alignment toward explicit target-domain fault sample generation under working-condition shift.",
        "Present a writeable method story that links style-transfer-based sample generation to downstream target-domain diagnosis rather than treating generation and diagnosis as separate ideas.",
        "Benchmark the route against domain adaptation, data augmentation, and few-shot baselines under limited target-domain data rather than only reporting one family of baselines.",
    ]

    lines = [
        "## One-Page Storyline",
        "",
        f"- local_evidence_scope: pdf_count={snapshot['pdf_count']}, parsed_count={snapshot['parsed_count']}, note_card_count={snapshot['card_count']}, assessment_ready={snapshot['assessment_ready']}",
        f"- research_target: {_compact_text(problem_text, max_chars=520)}",
        f"- literature_status: {_compact_text(literature_status, max_chars=520)}",
        f"- gap_to_claim: {_compact_text(gap_text, max_chars=520)}",
        f"- proposed_route: {_compact_text(route_text, max_chars=560)}",
        f"- value_if_validated: {_compact_text(assessment_text, max_chars=420)}",
        f"- primary_evidence_labels: {_labels_text(storyline_records)}",
        "",
        "### Contribution Candidates",
        "",
    ]
    for item in contribution_candidates:
        lines.append(f"- {item}")
    return "\n".join(lines).strip()


def _section_inputs_section(
    assessment_sections: dict[str, str],
    blueprint_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
) -> str:
    intro_records = _records_for_roles(evidence_records, {"survey", "adaptation", "generation"}, limit=6)
    related_adaptation = _records_for_roles(evidence_records, {"survey", "adaptation"}, limit=4)
    related_generation = _records_for_roles(evidence_records, {"generation"}, limit=3)
    related_few_shot = _records_for_roles(evidence_records, {"few_shot"}, limit=3)

    training_items = _markdown_list_items(blueprint_sections.get("Training Workflow", ""), max_items=4, max_chars_per_item=240)
    eval_items = _markdown_list_items(blueprint_sections.get("Evaluation Script Checklist", ""), max_items=5, max_chars_per_item=220)

    lines = [
        "## Section-by-Section Writing Inputs",
        "",
        "### Introduction",
        "",
        f"- write: 先把工况变化导致的跨域故障诊断难题写清楚，再明确目标域标签极少时传统监督诊断难以直接迁移。"
        f"\n  basis: paper_grounded_assessment.md + {_labels_text(intro_records)}"
        f"\n  boundary: 不要把问题泛化成所有工业异常检测，也不要提前引入未锁定的数据集细节。",
        f"- write: 用本地文献梳理现有两条主路线，指出它们分别是“特征对齐的域适应”和“规则/仿真式增强”，并由此引出本地语料中的方法缺口。"
        f"\n  basis: paper_grounded_assessment.md + {_labels_text(related_adaptation)} + {_labels_text(related_generation)}"
        f"\n  boundary: 只能写成“当前本地语料未直接看到”，不能写成全球首次或绝对空白。",
        f"- write: 用一小段话收口到我们的研究主张，即通过生成式风格迁移显式合成目标域风格故障数据，以服务极端少样本跨域诊断。"
        f"\n  basis: route_refinement.md + paper_grounded_assessment.md + code_blueprint.md"
        f"\n  boundary: 不要把贡献写成新的通用理论，重点写成方法路线和场景价值。",
        "",
        "### Related Work",
        "",
        f"- write: 单列一段综述域适应路线，强调其主要在特征空间对齐源域与目标域，而不显式生成目标域故障样本。"
        f"\n  basis: {_labels_text(related_adaptation)}"
        f"\n  boundary: 不要把域映射或对抗迁移误写成数据生成方法。",
        f"- write: 单列一段综述数据增强/仿真路线，说明其能增加样本但通常不等于“保留故障内容、改变目标域风格”的跨域翻译。"
        f"\n  basis: {_labels_text(related_generation)}"
        f"\n  boundary: 不能忽略这类方法的价值，应写成与我们路线不同而不是更低级。",
        f"- write: 用少样本文献作为场景锚点，说明目标域标签稀缺是合理设定，但它们并未自动填补显式生成路线的缺口。"
        f"\n  basis: {_labels_text(related_few_shot)} + paper_grounded_assessment.md"
        f"\n  boundary: 不要把 few-shot 文献直接写成我们方法的先行工作。",
        "",
        "### Method",
        "",
        f"- write: 先用一段总览把方法写成“时频表征 -> 风格迁移生成 -> 目标域诊断器训练”的整体管道。"
        f"\n  basis: code_blueprint.md + {_compact_text(assessment_sections.get('Recommended Narrowing', ''), max_chars=220)}"
        f"\n  boundary: 不要写成泛化的迁移学习框架，要突出显式生成目标域故障样本。",
        f"- write: 解释为什么先把一维振动/电流信号变成 STFT/CWT 等时频图，再进行图像式风格迁移与分类。"
        f"\n  basis: code_blueprint.md + {_labels_text(_records_for_roles(evidence_records, {'adaptation', 'related'}, limit=3))}"
        f"\n  boundary: 不要把输入表示写成已经最终锁死的唯一版本，除非代码蓝图已明确。",
        "- write: 把损失函数和训练约束写成“为保持故障语义、实现风格迁移、服务下游诊断”三层目标，并解释分类器如何使用生成样本。",
        "\n  basis: code_blueprint.md + paper_grounded_assessment.md",
        "  boundary: 未在代码蓝图或重要会话中出现的模块、损失项、架构细节不要自行补写。",
    ]
    if training_items:
        lines.append("- writing_anchor:")
        for item in training_items:
            lines.append(f"  {item}")
    else:
        lines.append("- writing_anchor: see `07_code/code_blueprint.md` for the current implementation plan.")

    lines.extend(
        [
            "",
            "### Experiments",
            "",
            "- write: 先把实验场景写成跨工况的极端少样本诊断协议，明确源域标签充足、目标域标签极少，并写清 source-target task 的组织方式。",
            f"  basis: code_blueprint.md + paper_grounded_assessment.md + {_labels_text(_records_for_roles(evidence_records, {'few_shot'}, limit=2))}",
            "  boundary: zero-shot 与 1/3/5-shot 的最终协议若未锁死，应写成当前计划而非最终定稿。",
            "- write: 明确比较三类基线：域适应、数据增强/仿真、few-shot/少样本路线，并补一个 source-only 无适配基线。",
            f"  basis: {_labels_text(_records_for_roles(evidence_records, {'adaptation'}, limit=4))} + {_labels_text(_records_for_roles(evidence_records, {'generation'}, limit=2))} + {_labels_text(_records_for_roles(evidence_records, {'few_shot'}, limit=2))}",
            "  boundary: 不要只写对自己有利的对比对象，也不要虚构本地未出现的强基线。",
            "- write: 把指标、消融、可视化和 few-shot 敏感性分析写成必须完成的实验合同，而不是已经得到的结果描述。",
            "  basis: code_blueprint.md + paper_grounded_assessment.md",
            "  boundary: 在本地没有可执行实验结果前，不要写任何最终性能结论。",
        ]
    )
    if eval_items:
        lines.append("- writing_anchor:")
        for item in eval_items:
            lines.append(f"  {item}")
    else:
        lines.append("- writing_anchor: see `07_code/code_blueprint.md` for the full checklist.")
    return "\n".join(lines).strip()


def _evidence_shortlist_section(evidence_records: list[dict[str, object]]) -> str:
    role_titles = [
        ("survey", "Field Framing"),
        ("adaptation", "Strong Adaptation Baselines"),
        ("generation", "Generation / Augmentation Route"),
        ("few_shot", "Few-Shot Setting Anchor"),
        ("related", "Other Relevant Evidence"),
    ]
    lines = ["## Evidence Shortlist", ""]
    for role, title in role_titles:
        records = _records_for_roles(evidence_records, {role})
        if not records:
            continue
        lines.extend([f"### {title}", ""])
        for record in records:
            lines.append(f"- [{record['label']}] {record['title']}")
            lines.append(f"  supports: {_paper_use_in_writing(record)}")
            lines.append(f"  carry_over_detail: {_record_detail_line(record, max_chars=170)}")
            lines.append(f"  not_the_same_as_our_route: {_paper_key_difference(record)}")
        lines.append("")
    return "\n".join(lines).strip()


def _closest_prior_routes_section(assessment_sections: dict[str, str], evidence_records: list[dict[str, object]]) -> str:
    lines = ["## Closest Prior Routes To Cite", ""]
    closest_text = _compact_text(assessment_sections.get("Closest Prior Routes", ""), max_chars=420)
    if closest_text:
        lines.append(f"- route_summary: {closest_text}")
    route_records = _records_for_roles(evidence_records, {"adaptation"}, limit=4)
    route_records += _records_for_roles(evidence_records, {"generation"}, limit=1)
    route_records += _records_for_roles(evidence_records, {"few_shot"}, limit=1)
    seen: set[str] = set()
    for record in route_records:
        label = str(record.get("label", "") or "")
        if not label or label in seen:
            continue
        seen.add(label)
        lines.append(f"- [{label}] {record['title']}")
        lines.append(f"  overlap_with_our_problem: {_compact_text(str(record.get('project_link', '') or ''), max_chars=180)}")
        lines.append(f"  why_it_is_not_the_same_route: {_paper_key_difference(record)}")
        lines.append(f"  use_position: {_paper_use_in_writing(record)}")
    return "\n".join(lines).strip()


def _writing_ready_experiment_contract_section(
    assessment_sections: dict[str, str],
    blueprint_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
) -> str:
    adaptation_labels = _labels_text(_records_for_roles(evidence_records, {"adaptation"}, limit=4))
    generation_labels = _labels_text(_records_for_roles(evidence_records, {"generation"}, limit=2))
    few_shot_labels = _labels_text(_records_for_roles(evidence_records, {"few_shot"}, limit=2))
    lines = [
        "## Writing-Ready Experiment Contract",
        "",
        "- target_setting: 按当前评估收口到“零样本/极端少样本跨域故障诊断”，默认假设是源域标签充足，目标域只有极少量故障标签，甚至只有正常数据。",
        "- first_benchmark_to_write: 代码蓝图当前把首个基准写成 `CWRU 0hp -> 1hp` 一类的跨工况任务；论文里可以先把它写成起始验证场景，而不是最终唯一数据集承诺。",
        f"- baseline_families_to_lock: 域适应基线={adaptation_labels or '(none)'}；生成/增强基线={generation_labels or '(none)'}；少样本基线={few_shot_labels or '(none)'}；另外保留 source-only 无适配基线。",
        "- input_representation_to_lock: 先把一维振动/电流信号切片、归一化，再转成 STFT/CWT 时频图；这是当前代码蓝图与 [P29] 共同支持的写法。",
        "- reporting_contract: 每个 transfer task 都报告 target-domain Accuracy 和 macro-F1，不只报单一平均值；few-shot 协议按 1-shot / 3-shot / 5-shot 分开写。",
        "- ablation_contract: 至少要写“无生成器”“去掉 cycle consistency / content-preserving 约束 / task 约束”的消融，并交代生成样本可视化或特征分布图的用途。",
    ]
    narrowing = _compact_text(assessment_sections.get("Recommended Narrowing", ""), max_chars=260)
    if narrowing:
        lines.append(f"- scope_boundary: {narrowing}")
    return "\n".join(lines).strip()


def _blueprint_snapshot_section(project_dir: Path, blueprint_sections: dict[str, str]) -> str:
    training_items = _markdown_list_items(blueprint_sections.get("Training Workflow", ""), max_items=6, max_chars_per_item=240)
    eval_items = _markdown_list_items(blueprint_sections.get("Evaluation Script Checklist", ""), max_items=5, max_chars_per_item=220)
    file_tree_excerpt = _compact_text(blueprint_sections.get("Prototype File Tree", ""), max_chars=360)

    lines = [
        "## Method And Experiment Snapshot",
        "",
        "- source_of_truth: `07_code/code_blueprint.md` 是当前方法与实验实现层面的唯一准绳；论文写作时方法描述应尽量跟它对齐。",
    ]
    if file_tree_excerpt:
        lines.append(f"- prototype_scope_excerpt: {file_tree_excerpt}")
    lines.extend(["", "### Training Workflow", ""])
    if training_items:
        lines.append("- workflow_core: 当前蓝图把流程拆成“数据预处理 -> 风格迁移训练 -> 目标域故障数据生成 -> 目标域分类器训练”。")
        for item in training_items[:4]:
            lines.append(f"- anchor: {item}")
    else:
        lines.append("- 当前没有抽取到可用的训练流程锚点，请直接回看 `07_code/code_blueprint.md`。")
    lines.extend(["", "### Evaluation Checklist", ""])
    if eval_items:
        lines.append("- evaluation_core: 论文实验部分至少要对应训练入口、核心指标、消融脚本和 few-shot 协议四类工件。")
        for item in eval_items:
            lines.append(f"- anchor: {item}")
    else:
        lines.append("- 当前没有抽取到可用的评估清单锚点，请直接回看 `07_code/code_blueprint.md`。")
    return "\n".join(lines).strip()


def _open_blanks_section(
    project_dir: Path,
    assessment_sections: dict[str, str],
    blueprint_status: dict[str, object],
) -> str:
    snapshot = _project_snapshot(project_dir)
    risk_items = _markdown_list_items(assessment_sections.get("Main Risks", ""), max_items=4, max_chars_per_item=240)
    lines = ["## Open Blanks Before Final Draft", ""]
    if snapshot["card_count"] <= 0:
        lines.append("- 还缺本地笔记卡片，现阶段无法把文献论断追溯到具体证据标签。")
    if not snapshot["assessment_ready"]:
        lines.append("- `05_synthesis/paper_grounded_assessment.md` 还不存在，缺口与新颖性判断还没冻结。")
    if not blueprint_status.get("ready"):
        lines.append("- `07_code/code_blueprint.md` 还没完成，因此方法实现和实验协议都不能视为稳定版本。")
    lines.append("- 目标域设定还要最后锁死：是完全 zero-shot，还是允许每类 1/3/5 个故障样本；这会直接改变方法定位和实验表述。")
    lines.append("- 第一批 benchmark 还要最后锁死：当前蓝图用 CWRU 跨负载只是起始场景，是否扩到 JNU / PoliTO 还没决定。")
    lines.append("- 生成器与约束项的最终组合还没锁死：CycleGAN 式双向结构、identity/content-preserving 约束、分类约束各写到什么程度，必须以后续实现为准。")
    lines.append("- 在本地可执行实验结果出现前，不能写任何最终性能提升、显著优于基线或确定性新颖性结论。")
    if risk_items:
        for item in risk_items:
            lines.append(f"- keep_visible_risk: {item}")
    return "\n".join(lines).strip()


def _source_artifact_section(project_dir: Path, evidence_records: list[dict[str, object]]) -> str:
    artifact_paths = [
        project_dir / "project_manifest.json",
        project_dir / "02_search" / "search_queries.md",
        project_dir / "04_reading" / "reading_digest.md",
        project_dir / "05_synthesis" / "paper_grounded_assessment.md",
        project_dir / "06_ideation" / "route_refinement.md",
        project_dir / "07_code" / "code_blueprint.md",
        project_dir / "08_writing" / WRITING_PACKET_NAME,
    ]
    dialogue_paths = [
        project_dir / "01_scoping" / "live_scope_dialogue.md",
        project_dir / "02_search" / "live_search_refinement.md",
        project_dir / "05_synthesis" / "live_assessment_dialogue.md",
        project_dir / "06_ideation" / "live_ideation_dialogue.md",
        project_dir / "07_code" / "live_code_dialogue.md",
        project_dir / "08_writing" / "live_writing_dialogue.md",
        project_dir / "09_session" / "session_log.md",
    ]
    lines = ["## Source Artifact Paths", ""]
    for path in artifact_paths:
        if path.exists():
            lines.append(f"- {_safe_rel(project_dir, path)}")
    dialogue_items = [_safe_rel(project_dir, path) for path in dialogue_paths if path.exists()]
    if dialogue_items:
        lines.extend(["", "### Important Conversation Records", ""])
        for item in dialogue_items:
            lines.append(f"- {item}")
    if evidence_records:
        lines.extend(["", "### Evidence Cards Referenced", ""])
        for record in evidence_records:
            lines.append(f"- [{record['label']}] {record['card_path']}")
    return "\n".join(lines).strip()


def _excerpt_block(title: str, text: str, max_chars: int = 1200) -> str:
    body = str(text or "").strip()
    if not body:
        return ""
    if len(body) > max_chars:
        body = body[:max_chars].rstrip() + "\n...[truncated]..."
    return f"### {title}\n\n{body}".strip()


def _writing_dialogue_context(project_dir: Path) -> str:
    sections: list[str] = []
    focus_specs = [
        ("Scope Framing", project_dir / "01_scoping" / "live_scope_dialogue.md", True, 2, 420),
        ("Assessment Decisions", project_dir / "05_synthesis" / "live_assessment_dialogue.md", False, 2, 520),
        ("Ideation Decisions", project_dir / "06_ideation" / "live_ideation_dialogue.md", False, 2, 520),
        ("Code Decisions", project_dir / "07_code" / "live_code_dialogue.md", False, 2, 520),
        ("Writing Notes", project_dir / "08_writing" / "live_writing_dialogue.md", False, 2, 420),
    ]
    for label, path, keep_first, max_blocks, max_chars in focus_specs:
        snapshot = _dialogue_snapshot(
            path,
            label=label,
            max_blocks=max_blocks,
            max_chars_per_block=max_chars,
            keep_first=keep_first,
        )
        if snapshot:
            sections.append(snapshot)
    return "\n\n".join(sections).strip()


def _writing_evidence_prompt(evidence_records: list[dict[str, object]]) -> str:
    lines = ["## Selected Evidence Cards", ""]
    for record in evidence_records:
        lines.extend(
            [
                f"### [{record['label']}] {record['title']}",
                f"- role: {record['role']}",
                f"- why_it_matters: {record['project_link']}",
                f"- method_or_contribution: {record['contribution']}",
                f"- problem_anchor: {record['problem']}",
                f"- quantitative_anchor: {record.get('quantitative', '') or '(not captured)'}",
                f"- limitation_anchor: {record.get('limitation', '') or '(not captured)'}",
                f"- card_path: {record['card_path']}",
                "",
            ]
        )
    return "\n".join(lines).strip()


def _writing_packet_context(
    project_dir: Path,
    brief: dict,
    search_plan: dict,
    packet_status: dict[str, object],
    assessment_sections: dict[str, str],
    blueprint_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
) -> str:
    snapshot = _project_snapshot(project_dir)
    route_excerpt = _file_excerpt(project_dir / "06_ideation" / "route_refinement.md", limit=900, mode="tail")
    dialogue_context = _dialogue_trace(project_dir)

    lines = [
        "## Project Brief",
        "",
        f"- project_name: {brief.get('project_name', '')}",
        f"- domain: {brief.get('domain', '')}",
        f"- problem_statement: {brief.get('problem_statement', '')}",
        f"- initial_idea: {brief.get('initial_idea', '')}",
        f"- writing_goal: {brief.get('writing_goal', '')}",
        "",
        "## Search Focus",
        "",
        f"- topic_terms: {', '.join(search_plan.get('topic_terms', []))}",
        f"- task_terms: {', '.join(search_plan.get('task_terms', []))}",
        f"- method_terms: {', '.join(search_plan.get('method_terms', []))}",
        f"- latest_upstream_source: {packet_status.get('latest_source') or '(none)'}",
        "",
        "## Current Local Evidence Scope",
        "",
        f"- pdf_count: {snapshot['pdf_count']}",
        f"- parsed_count: {snapshot['parsed_count']}",
        f"- note_card_count: {snapshot['card_count']}",
        f"- assessment_ready: {snapshot['assessment_ready']}",
        "",
        "## Assessment Anchors",
        "",
    ]

    assessment_blocks = [
        _excerpt_block("Idea Under Review", assessment_sections.get("Idea Under Review", ""), max_chars=900),
        _excerpt_block("What Local Papers Already Cover", assessment_sections.get("What Local Papers Already Cover", ""), max_chars=1200),
        _excerpt_block("Closest Prior Routes", assessment_sections.get("Closest Prior Routes", ""), max_chars=900),
        _excerpt_block("Potential Gap", assessment_sections.get("Potential Gap", ""), max_chars=1000),
        _excerpt_block("Whether The Idea Seems Already Done", assessment_sections.get("Whether The Idea Seems Already Done", ""), max_chars=900),
        _excerpt_block("Potential Assessment", assessment_sections.get("Potential Assessment", ""), max_chars=900),
        _excerpt_block("Main Risks", assessment_sections.get("Main Risks", ""), max_chars=900),
        _excerpt_block("Recommended Narrowing", assessment_sections.get("Recommended Narrowing", ""), max_chars=1000),
    ]
    lines.extend(block for block in assessment_blocks if block)

    if route_excerpt:
        lines.extend(["", "## Route Refinement Excerpt", "", route_excerpt])
    blueprint_blocks = [
        _excerpt_block("Module Graph", blueprint_sections.get("Module Graph", ""), max_chars=1000),
        _excerpt_block("Prototype File Tree", blueprint_sections.get("Prototype File Tree", ""), max_chars=900),
        _excerpt_block("Training Workflow", blueprint_sections.get("Training Workflow", ""), max_chars=1200),
        _excerpt_block("Evaluation Script Checklist", blueprint_sections.get("Evaluation Script Checklist", ""), max_chars=900),
    ]
    if any(block for block in blueprint_blocks):
        lines.extend(["", "## Code Blueprint Anchors", ""])
        lines.extend(block for block in blueprint_blocks if block)

    if dialogue_context:
        lines.extend(["", "## Core Dialogue Decisions", "", dialogue_context])

    evidence_prompt = _writing_evidence_prompt(evidence_records)
    if evidence_prompt:
        lines.extend(["", evidence_prompt])
    return "\n".join(lines).strip()


def _fallback_writing_packet_text(
    project_dir: Path,
    brief: dict,
    search_plan: dict,
    packet_status: dict[str, object],
    assessment_sections: dict[str, str],
    blueprint_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
    blueprint_status: dict[str, object],
) -> str:
    packet = [
        "# Paper Writing Input Packet",
        "",
        "## Use This Packet",
        "",
        "- 这份材料包是下游论文写作的主输入，不是论文草稿；应先按这里冻结的问题定义、方法路线、实验合同和证据边界写，再回看源文件补细节。",
        "- 当前已经可以直接写的问题包括：研究背景、现有路线、方法缺口、拟议技术路线、实验设计合同与不能过度声称的边界。",
        "- 当前仍需回看源文件确认的内容包括：最终 few-shot 协议、首批 benchmark 组合、具体网络/损失配置、以及尚未补齐的风格迁移相关检索盲区。",
        "- 在没有本地可执行结果前，不能把任何计划中的实验、性能提升或新颖性结论写成既成事实。",
        f"- packet_meta: target=08_writing/{WRITING_PACKET_NAME}; dependencies={packet_status.get('dependency_count')}; latest_upstream_source={packet_status.get('latest_source') or '(none)'}",
        f"- project_meta: project={brief.get('project_name', '')}; domain={brief.get('domain', '')}; writing_goal={brief.get('writing_goal', '')}",
        f"- search_meta: topic_terms={', '.join(search_plan.get('topic_terms', []))}; task_terms={', '.join(search_plan.get('task_terms', []))}; method_terms={', '.join(search_plan.get('method_terms', []))}",
        "",
        _frozen_research_decisions_section(brief, assessment_sections, blueprint_sections, evidence_records),
        "",
        _storyline_section(project_dir, brief, assessment_sections, evidence_records),
        "",
        _claim_evidence_map_section(assessment_sections, blueprint_sections, evidence_records),
        "",
        _section_inputs_section(assessment_sections, blueprint_sections, evidence_records),
        "",
        _closest_prior_routes_section(assessment_sections, evidence_records),
        "",
        _evidence_shortlist_section(evidence_records),
        "",
        _writing_ready_experiment_contract_section(assessment_sections, blueprint_sections, evidence_records),
        "",
        _blueprint_snapshot_section(project_dir, blueprint_sections),
        "",
        _open_blanks_section(project_dir, assessment_sections, blueprint_status),
        "",
        _source_artifact_section(project_dir, evidence_records),
        "",
    ]
    return "\n".join(packet).strip() + "\n"


def _section_body(section_map: dict[str, str], label: str) -> str:
    direct = section_map.get(label, "")
    if direct:
        return direct
    for key, body in section_map.items():
        if key == label:
            return body
        if key.startswith(label + " ") or key.startswith(label + "("):
            return body
    return ""


def _normalize_generated_sections(text: str) -> str:
    normalized = _strip_wrapping_fence(text).strip()
    if not normalized:
        return ""
    notice_marker = normalized.find("[HR Notice]")
    if notice_marker >= 0:
        normalized = normalized[:notice_marker].rstrip()
    for marker in ["# Paper Writing Input Packet", "## "]:
        idx = normalized.find(marker)
        if idx >= 0:
            normalized = normalized[idx:].strip()
            break
    return normalized


def _validated_generated_section(section_map: dict[str, str], label: str) -> str:
    body = _section_body(section_map, label)
    if not body:
        return ""

    if label == "Use This Packet":
        return body if len(re.findall(r"(?m)^-\s+", body)) >= 4 and body.count("basis:") >= 4 else ""
    if label == "Frozen Research Decisions":
        return body if body.count("- decision:") >= 6 and body.count("status:") >= 6 and body.count("basis:") >= 6 else ""
    if label == "One-Page Storyline":
        return body if body.count("- point:") >= 5 and body.count("basis:") >= 5 and body.count("boundary:") >= 5 else ""
    if label == "Claim-Evidence Map For Downstream Writing":
        return (
            body
            if body.count("- downstream_claim:") >= 5
            and body.count("use_in_sections:") >= 5
            and body.count("basis:") >= 5
            and body.count("do_not_overclaim:") >= 5
            else ""
        )
    if label == "Section-by-Section Writing Inputs":
        required_subheads = ["### Introduction", "### Related Work", "### Method", "### Experiments"]
        return (
            body
            if all(subhead in body for subhead in required_subheads)
            and body.count("- write:") >= 12
            and body.count("basis:") >= 12
            and body.count("boundary:") >= 12
            else ""
        )
    return body


def _writing_main_context(
    project_dir: Path,
    brief: dict,
    search_plan: dict,
    packet_status: dict[str, object],
    assessment_sections: dict[str, str],
    blueprint_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
) -> str:
    snapshot = _project_snapshot(project_dir)
    route_excerpt = _file_excerpt(project_dir / "06_ideation" / "route_refinement.md", limit=700, mode="tail")
    dialogue_context = _dialogue_trace(project_dir)
    training_anchor = _compact_text(blueprint_sections.get("Training Workflow", ""), max_chars=420)
    eval_anchor = _compact_text(blueprint_sections.get("Evaluation Script Checklist", ""), max_chars=320)

    lines = [
        "## Project Brief",
        "",
        f"- project_name: {brief.get('project_name', '')}",
        f"- domain: {brief.get('domain', '')}",
        f"- problem_statement: {brief.get('problem_statement', '')}",
        f"- initial_idea: {brief.get('initial_idea', '')}",
        f"- writing_goal: {brief.get('writing_goal', '')}",
        "",
        "## Search Focus",
        "",
        f"- topic_terms: {', '.join(search_plan.get('topic_terms', []))}",
        f"- task_terms: {', '.join(search_plan.get('task_terms', []))}",
        f"- method_terms: {', '.join(search_plan.get('method_terms', []))}",
        f"- latest_upstream_source: {packet_status.get('latest_source') or '(none)'}",
        "",
        "## Evidence Scope",
        "",
        f"- pdf_count: {snapshot['pdf_count']}",
        f"- parsed_count: {snapshot['parsed_count']}",
        f"- note_card_count: {snapshot['card_count']}",
        f"- evidence_labels: {_labels_text(evidence_records)}",
        "",
        "## Assessment Anchors",
        "",
    ]

    anchor_blocks = [
        _excerpt_block("Idea Under Review", assessment_sections.get("Idea Under Review", ""), max_chars=700),
        _excerpt_block("What Local Papers Already Cover", assessment_sections.get("What Local Papers Already Cover", ""), max_chars=900),
        _excerpt_block("Potential Gap", assessment_sections.get("Potential Gap", ""), max_chars=850),
        _excerpt_block("Whether The Idea Seems Already Done", assessment_sections.get("Whether The Idea Seems Already Done", ""), max_chars=700),
        _excerpt_block("Recommended Narrowing", assessment_sections.get("Recommended Narrowing", ""), max_chars=850),
        _excerpt_block("Main Risks", assessment_sections.get("Main Risks", ""), max_chars=650),
    ]
    lines.extend(block for block in anchor_blocks if block)

    if route_excerpt:
        lines.extend(["", "## Route Refinement Excerpt", "", route_excerpt])
    if evidence_records:
        lines.extend(["", "## Key Prior Records", ""])
        for record in evidence_records:
            lines.append(
                f"- [{record['label']}] {record['title']} | use={_paper_use_in_writing(record)} | difference={_paper_key_difference(record)}"
            )
    if training_anchor or eval_anchor:
        lines.extend(["", "## Blueprint Summary", ""])
        if training_anchor:
            lines.append("- training_workflow_anchor: " + training_anchor)
        if eval_anchor:
            lines.append("- evaluation_anchor: " + eval_anchor)
    if dialogue_context:
        lines.extend(["", "## Core Dialogue Decisions", "", dialogue_context])
    return "\n".join(lines).strip()


def _writing_evidence_method_context(
    assessment_sections: dict[str, str],
    blueprint_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
) -> str:
    lines: list[str] = []
    assessment_blocks = [
        _excerpt_block("Closest Prior Routes", assessment_sections.get("Closest Prior Routes", ""), max_chars=700),
        _excerpt_block("Potential Gap", assessment_sections.get("Potential Gap", ""), max_chars=700),
        _excerpt_block("Recommended Narrowing", assessment_sections.get("Recommended Narrowing", ""), max_chars=700),
    ]
    if any(block for block in assessment_blocks):
        lines.extend(["## Assessment Route Anchors", ""])
        lines.extend(block for block in assessment_blocks if block)
        lines.append("")

    lines.extend([_writing_evidence_prompt(evidence_records), ""])
    blueprint_blocks = [
        _excerpt_block("Module Graph", blueprint_sections.get("Module Graph", ""), max_chars=700),
        _excerpt_block("Prototype File Tree", blueprint_sections.get("Prototype File Tree", ""), max_chars=650),
        _excerpt_block("Training Workflow", blueprint_sections.get("Training Workflow", ""), max_chars=850),
        _excerpt_block("Evaluation Script Checklist", blueprint_sections.get("Evaluation Script Checklist", ""), max_chars=650),
    ]
    if any(block for block in blueprint_blocks):
        lines.extend(["## Code Blueprint Anchors", ""])
        lines.extend(block for block in blueprint_blocks if block)
    return "\n".join(lines).strip()


def _llm_writing_packet_text(
    client: OpenAICompatClient,
    project_dir: Path,
    brief: dict,
    search_plan: dict,
    packet_status: dict[str, object],
    assessment_sections: dict[str, str],
    blueprint_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
    fallback_text: str,
) -> str:
    prompt_client = OpenAICompatClient(
        api_key=client.api_key,
        base_url=client.base_url,
        model=client.model,
        timeout_s=min(client.timeout_s, 60),
        max_retries=0,
        retry_backoff_s=client.retry_backoff_s,
    )
    fallback_sections = _markdown_h2_sections(fallback_text)
    generated_sections: dict[str, str] = {}

    main_context = _writing_main_context(
        project_dir,
        brief,
        search_plan,
        packet_status,
        assessment_sections,
        blueprint_sections,
        evidence_records,
    )
    try:
        main_response = prompt_client.chat(
            system_prompt=(
                "你负责生成论文写作输入包中的叙事与结构部分。"
                "请用中文 Markdown 输出，只做总结、压缩和取舍，不要机械拼接。"
                "关键文献判断尽量标注本地证据标签，如 [P19]。"
                "不得编造实验结果或确定性新颖性结论。"
            ),
            user_prompt=(
                "不要写任何开场白。只输出以下四个二级标题，并保持标题完全一致：\n"
                "## Use This Packet\n"
                "3条，说明这份材料怎么用、能写什么、不能写什么。\n"
                "## One-Page Storyline\n"
                "4条，写清研究问题、现有路线、缺口、拟议路线与贡献边界。\n"
                "## Section-by-Section Writing Inputs\n"
                "在其下使用四个三级标题：### Introduction、### Related Work、### Method、### Experiments。"
                "每个小节2-3条，只给写作要点，不写成论文成文段落。\n"
                "## Open Blanks Before Final Draft\n"
                "4条，明确还不能下结论的地方。\n\n"
                "下面是本地材料：\n\n"
                + main_context
            ),
            temperature=0.15,
            max_tokens=950,
        ).strip()
        generated_sections.update(_markdown_h2_sections(_normalize_generated_sections(main_response)))
    except Exception:
        pass

    evidence_context = _writing_evidence_method_context(assessment_sections, blueprint_sections, evidence_records)
    try:
        evidence_response = prompt_client.chat(
            system_prompt=(
                "你负责生成论文写作输入包中的证据清单与方法实验快照。"
                "请用中文 Markdown 输出，只做高密度总结。"
                "所有证据条目都要带本地证据标签，如 [P19]。"
                "不要扩写成长段落，不要编造实验结果。"
            ),
            user_prompt=(
                "不要写任何开场白。只输出以下两个二级标题，并保持标题完全一致：\n"
                "## Evidence Shortlist\n"
                "按主题分组列出最多6条最关键证据，每条一句话说明为什么对后续论文写作重要。\n"
                "## Method And Experiment Snapshot\n"
                "在其下使用两个三级标题：### Training Workflow、### Evaluation Checklist。"
                "每个小节2条，提炼后续写作必须知道的锚点。\n\n"
                "下面是本地材料：\n\n"
                + evidence_context
            ),
            temperature=0.1,
            max_tokens=700,
        ).strip()
        generated_sections.update(_markdown_h2_sections(_normalize_generated_sections(evidence_response)))
    except Exception:
        pass

    if not generated_sections:
        return fallback_text

    lines = ["# Paper Writing Input Packet", ""]
    for heading in REQUIRED_WRITING_SECTIONS:
        label = heading.replace("## ", "", 1)
        body = _section_body(generated_sections, label) or _section_body(fallback_sections, label) or "- (pending)"
        lines.extend([heading, "", body, ""])

    source_body = _section_body(fallback_sections, "Source Artifact Paths")
    if source_body:
        lines.extend(["## Source Artifact Paths", "", source_body, ""])
    return "\n".join(lines).strip() + "\n"


def _grounded_llm_writing_packet_text(
    client: OpenAICompatClient,
    project_dir: Path,
    brief: dict,
    search_plan: dict,
    packet_status: dict[str, object],
    assessment_sections: dict[str, str],
    blueprint_sections: dict[str, str],
    evidence_records: list[dict[str, object]],
    fallback_text: str,
) -> str:
    prompt_client = OpenAICompatClient(
        api_key=client.api_key,
        base_url=client.base_url,
        model=client.model,
        timeout_s=min(client.timeout_s, 60),
        max_retries=0,
        retry_backoff_s=client.retry_backoff_s,
    )
    fallback_sections = _markdown_h2_sections(fallback_text)
    generated_sections: dict[str, str] = {}

    main_context = _writing_main_context(
        project_dir,
        brief,
        search_plan,
        packet_status,
        assessment_sections,
        blueprint_sections,
        evidence_records,
    )
    try:
        decision_response = prompt_client.chat(
            system_prompt=(
                "You are preparing a downstream paper-writing support packet for the same research project. "
                "Your job is not to draft the paper. Your job is to freeze this project's own research decisions, writing claims, "
                "and writing boundaries from the provided local records. "
                "Hard rules: "
                "1) use only facts that are explicitly present in the provided conversations, assessment notes, route notes, code blueprint, and evidence cards; "
                "2) when summarizing the project's own method route, experiment setting, contribution boundary, and writing priorities, prefer important project conversations over generic literature restatement; "
                "3) every bullet must include a `basis:` line that cites only the allowed anchors: Scope Framing, Search Refinement, Assessment Decisions, Ideation Decisions, Code Decisions, Writing Notes, Session Milestones, project_manifest.json, paper_grounded_assessment.md, route_refinement.md, code_blueprint.md, and [Pxx]; "
                "4) if a detail is not frozen, mark it as pending or working_hypothesis instead of guessing; "
                "5) do not invent experiment results, novelty conclusions, baselines, datasets, implementation details, or literature coverage that are absent from the records; "
                "6) keep the output in Chinese Markdown."
            ),
            user_prompt=(
                "Only output the following H2 sections with exactly these headings:\n"
                "## Use This Packet\n"
                "Write exactly 4 bullets. Each bullet must explain how this packet should be used by downstream paper writing, what is already grounded, what must still be checked, and what must not be overclaimed.\n"
                "Each bullet must end with a `basis:` line.\n"
                "## Frozen Research Decisions\n"
                "Write exactly 6 bullets. Each bullet must use this 4-line format:\n"
                "- decision: ...\n"
                "  status: frozen | working_hypothesis | pending\n"
                "  basis: ...\n"
                "  why_this_matters_for_paper: ...\n"
                "## One-Page Storyline\n"
                "Write exactly 5 bullets covering research target, mainstream prior routes, locally supported gap, current proposed route, and contribution boundary.\n"
                "Each bullet must use this 3-line format:\n"
                "- point: ...\n"
                "  basis: ...\n"
                "  boundary: ...\n"
                "Do not output any other section.\n\n"
                "Local records:\n\n"
                + main_context
            ),
            temperature=0.05,
            max_tokens=1100,
        ).strip()
        generated_sections.update(_markdown_h2_sections(_normalize_generated_sections(decision_response)))
    except Exception:
        pass

    try:
        writing_response = prompt_client.chat(
            system_prompt=(
                "You are preparing a downstream paper-writing support packet for the same research project. "
                "Your job is to support downstream paper drafting by extracting only grounded writing claims and section instructions from local records. "
                "Hard rules: "
                "1) use only facts that are explicitly present in the provided conversations, assessment notes, route notes, code blueprint, and evidence cards; "
                "2) at least 3 bullets in the claim-evidence map must rely primarily on important project conversations rather than only literature summaries; "
                "3) every bullet must include a `basis:` line that cites only the allowed anchors: Scope Framing, Search Refinement, Assessment Decisions, Ideation Decisions, Code Decisions, Writing Notes, Session Milestones, project_manifest.json, paper_grounded_assessment.md, route_refinement.md, code_blueprint.md, and [Pxx]; "
                "4) every bullet must include a writing boundary and must not invent results, novelty, baselines, datasets, or implementation details; "
                "5) keep the output in Chinese Markdown."
            ),
            user_prompt=(
                "Only output the following H2 sections with exactly these headings:\n"
                "## Claim-Evidence Map For Downstream Writing\n"
                "Write exactly 5 bullets. Each bullet must use this 4-line format:\n"
                "- downstream_claim: ...\n"
                "  use_in_sections: ...\n"
                "  basis: ...\n"
                "  do_not_overclaim: ...\n"
                "## Section-by-Section Writing Inputs\n"
                "Under this H2, output exactly these four H3 subsections: ### Introduction, ### Related Work, ### Method, ### Experiments.\n"
                "Each H3 must contain exactly 3 bullets, and each bullet must use this 3-line format:\n"
                "- write: ...\n"
                "  basis: ...\n"
                "  boundary: ...\n"
                "These bullets must help a downstream paper-writing stage write our own paper, so emphasize our project decisions, method route, experiment contract, and claim boundary.\n"
                "Do not output any other section.\n\n"
                "Local records:\n\n"
                + main_context
            ),
            temperature=0.05,
            max_tokens=1400,
        ).strip()
        generated_sections.update(_markdown_h2_sections(_normalize_generated_sections(writing_response)))
    except Exception:
        pass

    if not generated_sections:
        return fallback_text

    section_bodies = {
        "Use This Packet": _section_body(fallback_sections, "Use This Packet")
        or _validated_generated_section(generated_sections, "Use This Packet")
        or "- (pending)",
        "Frozen Research Decisions": _section_body(fallback_sections, "Frozen Research Decisions")
        or _validated_generated_section(generated_sections, "Frozen Research Decisions")
        or "- (pending)",
        "One-Page Storyline": _section_body(fallback_sections, "One-Page Storyline")
        or _validated_generated_section(generated_sections, "One-Page Storyline")
        or "- (pending)",
        "Claim-Evidence Map For Downstream Writing": _validated_generated_section(generated_sections, "Claim-Evidence Map For Downstream Writing")
        or _section_body(fallback_sections, "Claim-Evidence Map For Downstream Writing")
        or "- (pending)",
        "Section-by-Section Writing Inputs": _section_body(fallback_sections, "Section-by-Section Writing Inputs")
        or _merge_section_inputs_body(
            _validated_generated_section(generated_sections, "Section-by-Section Writing Inputs"),
            _section_body(fallback_sections, "Section-by-Section Writing Inputs"),
        )
        or "- (pending)",
        "Closest Prior Routes To Cite": _section_body(fallback_sections, "Closest Prior Routes To Cite")
        or "- (pending)",
        "Evidence Shortlist": _section_body(fallback_sections, "Evidence Shortlist") or "- (pending)",
        "Writing-Ready Experiment Contract": _section_body(fallback_sections, "Writing-Ready Experiment Contract")
        or "- (pending)",
        "Method And Experiment Snapshot": _section_body(fallback_sections, "Method And Experiment Snapshot")
        or "- (pending)",
        "Open Blanks Before Final Draft": _section_body(fallback_sections, "Open Blanks Before Final Draft")
        or "- (pending)",
    }

    lines = ["# Paper Writing Input Packet", ""]
    for heading in REQUIRED_WRITING_SECTIONS:
        label = heading.replace("## ", "", 1)
        lines.extend([heading, "", section_bodies[label], ""])

    source_body = _section_body(fallback_sections, "Source Artifact Paths")
    if source_body:
        lines.extend(["## Source Artifact Paths", "", source_body, ""])
    return "\n".join(lines).strip() + "\n"


def _key_artifact_section(project_dir: Path) -> str:
    artifact_paths = [
        project_dir / "project_manifest.json",
        project_dir / "02_search" / "search_queries.md",
        project_dir / "04_reading" / "reading_digest.md",
        project_dir / "05_synthesis" / "paper_grounded_assessment.md",
        project_dir / "06_ideation" / "route_refinement.md",
        project_dir / "07_code" / "code_blueprint.md",
        project_dir / "08_writing" / WRITING_PACKET_NAME,
    ]
    lines = ["## Key Artifact Paths", ""]
    for path in artifact_paths:
        if path.exists():
            lines.append(f"- {_safe_rel(project_dir, path)}")
    return "\n".join(lines).strip()


def _downstream_materials_section(project_dir: Path) -> str:
    lines = [
        "## Materials Ready For Downstream Writing",
        "",
        "- problem framing, scope, and search rationale are frozen in `project_manifest.json` and the scope/search dialogue files.",
        "- local literature evidence is frozen in `04_reading/cards`, `04_reading/reading_digest.md`, and the focused note-card context below.",
        "- novelty/gap judgment is frozen in `05_synthesis/paper_grounded_assessment.md`.",
        "- chosen research route is frozen in `06_ideation/route_refinement.md`.",
        "- prototype and evaluation plan are frozen in `07_code/code_blueprint.md` plus any local code artifacts under `07_code`.",
        "- core decision trace is preserved in the cross-stage dialogue excerpts inside this packet.",
        "- this packet should be treated as a support-material handoff, not as a paper draft.",
    ]
    return "\n".join(lines).strip()


def _remaining_gaps_section(project_dir: Path, blueprint_status: dict[str, object]) -> str:
    snapshot = _project_snapshot(project_dir)
    gaps: list[str] = []
    if snapshot["card_count"] <= 0:
        gaps.append("Local paper note cards are still missing, so literature-backed claims cannot yet be traced to concrete evidence files.")
    if not snapshot["assessment_ready"]:
        gaps.append("`05_synthesis/paper_grounded_assessment.md` is still missing, so novelty/gap judgments are not frozen yet.")
    if not blueprint_status.get("ready"):
        gaps.append(
            "`07_code/code_blueprint.md` is not fully ready yet, so the downstream writing logic still lacks a stable implementation/evaluation plan."
        )

    gaps.extend(
        [
            "One-to-one comparison against the closest local papers should still be frozen into a claim-to-evidence table before final paper drafting.",
            "Datasets, domain splits, baselines, and metrics should be locked as executable experiment protocol artifacts rather than only conversational intent.",
            "Figures and tables should be derived from local evidence and prototype outputs, not drafted directly in prose.",
        ]
    )

    lines = ["## Remaining Evidence Gaps", ""]
    for item in gaps:
        lines.append(f"- {item}")
    return "\n".join(lines).strip()


def build_writing_packet(project_dir: Path, client: OpenAICompatClient | None = None) -> Path:
    manifest = load_project_manifest(project_dir) or {}
    brief = manifest.get("brief", {}) or {}
    search_plan = manifest.get("search_plan", {}) or {}
    blueprint_status = code_blueprint_status(project_dir)
    if not blueprint_status.get("ready"):
        raise RuntimeError(
            "Writing support packet generation is blocked until `07_code/code_blueprint.md` is complete. "
            f"Missing or incomplete sections: {_blueprint_issue_text(blueprint_status)}"
        )
    packet_status = writing_packet_status(project_dir)

    assessment_path = project_dir / "05_synthesis" / "paper_grounded_assessment.md"
    code_path = project_dir / "07_code" / "code_blueprint.md"

    assessment_text = assessment_path.read_text(encoding="utf-8") if assessment_path.exists() else ""
    code_text = code_path.read_text(encoding="utf-8") if code_path.exists() else ""
    assessment_sections = _markdown_h2_sections(assessment_text)
    blueprint_sections = _markdown_h2_sections(code_text)
    evidence_query = _writing_evidence_query(project_dir, brief, assessment_sections)
    evidence_records = _select_evidence_records(project_dir, evidence_query, max_total=8)
    fallback_text = _fallback_writing_packet_text(
        project_dir,
        brief,
        search_plan,
        packet_status,
        assessment_sections,
        blueprint_sections,
        evidence_records,
        blueprint_status,
    )

    if client and client.available:
        try:
            packet_text = _grounded_llm_writing_packet_text(
                client,
                project_dir,
                brief,
                search_plan,
                packet_status,
                assessment_sections,
                blueprint_sections,
                evidence_records,
                fallback_text,
            )
        except Exception:
            packet_text = fallback_text
    else:
        packet_text = fallback_text

    out_path = project_dir / "08_writing" / WRITING_PACKET_NAME
    write_text(out_path, packet_text)
    return out_path
