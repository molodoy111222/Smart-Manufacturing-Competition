from __future__ import annotations

import re
from pathlib import Path

from .codegen import code_blueprint_status, project_code_artifact_summary
from .io_utils import write_text
from .papers import collect_layered_note_card_context, collect_note_card_catalog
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


def build_writing_packet(project_dir: Path) -> Path:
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
    ideation_path = project_dir / "06_ideation" / "route_refinement.md"
    code_path = project_dir / "07_code" / "code_blueprint.md"
    digest_path = project_dir / "04_reading" / "reading_digest.md"

    assessment_text = assessment_path.read_text(encoding="utf-8") if assessment_path.exists() else "(pending)"
    ideation_text = ideation_path.read_text(encoding="utf-8") if ideation_path.exists() else "(pending)"
    code_text = code_path.read_text(encoding="utf-8") if code_path.exists() else "(pending)"
    digest_text = digest_path.read_text(encoding="utf-8") if digest_path.exists() else "(pending)"
    code_artifact_text = project_code_artifact_summary(project_dir)
    note_card_catalog = collect_note_card_catalog(project_dir, limit_cards=None) or "(pending)"
    support_query = _support_query(project_dir, brief)
    note_card_context = collect_layered_note_card_context(
        project_dir,
        query=support_query,
        focus_max_cards=18,
        focus_limit_chars_per_card=1200,
        supplemental_max_cards=40,
        supplemental_limit_chars_per_card=320,
        total_char_budget=22000,
    ) or "(pending)"
    dialogue_trace = _dialogue_trace(project_dir) or "## Core Dialogue Trace\n\n(pending)"

    packet = [
        "# Paper Support Packet",
        "",
        "## Handoff Intent",
        "",
        "- This file freezes local materials and evidence for a downstream paper-writing workflow.",
        "- It is not a paper draft and should not be treated as final prose.",
        f"- target_path: 08_writing/{WRITING_PACKET_NAME}",
        f"- upstream_dependency_count: {packet_status.get('dependency_count')}",
        f"- latest_upstream_source_before_refresh: {packet_status.get('latest_source') or '(none)'}",
        "",
        "## Project Snapshot",
        "",
        f"- project_name: {brief.get('project_name', '')}",
        f"- domain: {brief.get('domain', '')}",
        f"- problem_statement: {brief.get('problem_statement', '')}",
        f"- initial_idea: {brief.get('initial_idea', '')}",
        f"- writing_goal: {brief.get('writing_goal', '')}",
        "",
        "## Search Buckets",
        "",
        f"- topic_terms: {', '.join(search_plan.get('topic_terms', []))}",
        f"- task_terms: {', '.join(search_plan.get('task_terms', []))}",
        f"- method_terms: {', '.join(search_plan.get('method_terms', []))}",
        f"- exclusion_terms: {', '.join(search_plan.get('exclusion_terms', []))}",
        "",
    ]

    packet.extend(_artifact_inventory_lines(project_dir, blueprint_status))
    packet.extend(
        [
            dialogue_trace,
            "",
            "## Reading Digest",
            "",
            digest_text,
            "",
            "## Note Card Catalog",
            "",
            note_card_catalog,
            "",
            "## Focused Note Card Evidence",
            "",
            note_card_context,
            "",
            "## Paper-Grounded Assessment",
            "",
            assessment_text,
            "",
            "## Current Route Refinement",
            "",
            ideation_text,
            "",
            "## Current Code Blueprint",
            "",
            code_text,
            "",
            "## Code Stage Status",
            "",
            f"- blueprint_ready: {blueprint_status.get('ready')}",
            f"- missing_sections: {', '.join(blueprint_status.get('missing_sections', [])) or '(none)'}",
            f"- incomplete_sections: {', '.join(blueprint_status.get('incomplete_sections', [])) or '(none)'}",
            "",
            code_artifact_text,
            "",
            _downstream_materials_section(project_dir),
            "",
            _remaining_gaps_section(project_dir, blueprint_status),
            "",
            _key_artifact_section(project_dir),
            "",
        ]
    )

    out_path = project_dir / "08_writing" / WRITING_PACKET_NAME
    write_text(out_path, "\n".join(packet).strip() + "\n")
    return out_path
