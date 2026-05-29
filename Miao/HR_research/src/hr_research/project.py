from __future__ import annotations

import json
import shutil
from pathlib import Path

from .integrations.external_tools import write_runtime_files
from .io_utils import ensure_dir, read_yaml, slugify, timestamp_now, write_json, write_text, write_yaml
from .models import AgentSettings, ProjectManifest, ResearchBrief, SearchPlan
from .query_builder import compact_brief_keywords, render_search_queries_markdown
from .workflow import (
    build_interaction_contract_markdown,
    build_interaction_rounds,
    build_material_requirements_markdown,
    build_stage_status,
    render_rounds_markdown,
)


PROJECT_STAGE_DIRS = [
    "00_intake",
    "01_scoping",
    "02_search/runtime",
    "03_papers/pdfs",
    "03_papers/metadata",
    "03_papers/parsed_markdown",
    "03_papers/runtime",
    "04_reading/cards",
    "05_synthesis",
    "06_ideation",
    "07_code",
    "07_code/module_specs",
    "08_writing",
    "09_session",
]


def load_project_manifest(project_dir: Path) -> dict:
    json_path = project_dir / "project_manifest.json"
    yaml_path = project_dir / "project_manifest.yaml"

    if json_path.exists():
        return json.loads(json_path.read_text(encoding="utf-8"))
    if yaml_path.exists():
        return read_yaml(yaml_path) or {}
    return {}


def save_project_manifest(project_dir: Path, manifest: dict) -> None:
    write_json(project_dir / "project_manifest.json", manifest)
    write_yaml(project_dir / "project_manifest.yaml", manifest)


def render_brief_markdown(brief: ResearchBrief) -> str:
    lines = [f"# {brief.project_name}", ""]
    lines.append(f"- domain: {brief.domain}")
    lines.append(f"- problem_statement: {brief.problem_statement}")
    lines.append(f"- writing_goal: {brief.writing_goal or '(not set)'}")
    lines.append("")
    lines.append("## Initial Idea")
    lines.append("")
    lines.append(brief.initial_idea or "(empty)")
    lines.append("")

    for title, items in [
        ("Desired Outcomes", brief.desired_outcomes),
        ("Positive Keywords", brief.keywords_positive),
        ("Negative Keywords", brief.keywords_negative),
        ("Candidate Methods", brief.candidate_methods),
        ("Available Assets", brief.available_assets),
        ("Seed Papers", brief.seed_papers),
        ("Preferred Venues", brief.preferred_venues),
        ("Evaluation Targets", brief.evaluation_targets),
        ("Questions For Agent", brief.questions_for_agent),
    ]:
        lines.append(f"## {title}")
        lines.append("")
        if items:
            for item in items:
                lines.append(f"- {item}")
        else:
            lines.append("- (empty)")
        lines.append("")

    if brief.notes:
        lines.append("## Notes")
        lines.append("")
        lines.append(brief.notes)
        lines.append("")

    return "\n".join(lines)


def render_search_plan_seed(plan: SearchPlan) -> str:
    lines = ["# Search Plan Seed", ""]
    lines.append(f"- year_from: {plan.year_from}")
    lines.append(f"- year_to: {plan.year_to}")
    lines.append(f"- max_items: {plan.max_items}")
    lines.append("")
    lines.append("## Reading Questions")
    lines.append("")
    for item in plan.reading_questions:
        lines.append(f"- {item}")
    lines.append("")
    return "\n".join(lines)


def _copy_template(root: Path, template_rel_path: str, out_path: Path) -> None:
    src = root / template_rel_path
    if src.exists():
        ensure_dir(out_path.parent)
        shutil.copy2(src, out_path)


def _next_available_project_dir(projects_root: Path, base_slug: str) -> Path:
    candidate = projects_root / base_slug
    if not candidate.exists():
        return candidate

    suffix = 2
    while True:
        candidate = projects_root / f"{base_slug}-{suffix}"
        if not candidate.exists():
            return candidate
        suffix += 1


def bootstrap_project(
    root: Path,
    brief: ResearchBrief,
    search_plan: SearchPlan,
    settings: AgentSettings,
    source_brief_path: Path | None = None,
) -> Path:
    brief = compact_brief_keywords(brief)
    projects_root = root / settings.projects_dirname
    slug = slugify(brief.project_name)
    project_dir = _next_available_project_dir(projects_root, slug)
    slug = project_dir.name

    for rel_path in PROJECT_STAGE_DIRS:
        ensure_dir(project_dir / rel_path)

    if source_brief_path and source_brief_path.exists():
        shutil.copy2(source_brief_path, project_dir / "00_intake" / source_brief_path.name)

    brief_md = render_brief_markdown(brief)
    search_md = render_search_queries_markdown(search_plan)
    search_seed = render_search_plan_seed(search_plan)
    rounds_md = render_rounds_markdown(build_interaction_rounds(brief))
    material_md = build_material_requirements_markdown(brief)
    contract_md = build_interaction_contract_markdown(brief, search_plan)

    write_text(project_dir / "00_intake" / "normalized_brief.md", brief_md)
    write_json(project_dir / "00_intake" / "normalized_brief.json", brief.to_dict())
    write_text(project_dir / "01_scoping" / "material_requirements.md", material_md)
    write_text(project_dir / "01_scoping" / "interaction_contract.md", contract_md)
    write_text(project_dir / "01_scoping" / "planned_rounds.md", rounds_md)
    write_text(project_dir / "02_search" / "search_queries.md", search_md)
    write_text(project_dir / "02_search" / "search_plan_seed.md", search_seed)
    write_yaml(project_dir / "02_search" / "search_plan.yaml", search_plan.to_dict())

    _copy_template(root, "templates/paper_note.md", project_dir / "04_reading" / "cards" / "_template_paper_note.md")
    _copy_template(root, "templates/code_blueprint.md", project_dir / "07_code" / "code_blueprint_template.md")
    _copy_template(root, "templates/human_feedback_round.md", project_dir / "05_synthesis" / "human_feedback_round_template.md")

    write_text(
        project_dir / "08_writing" / "writing_packet_seed.md",
        (
            "# Writing Packet Seed\n\n"
            "This file should later be replaced by `writing_packet.md` after reading, synthesis, and code planning.\n\n"
            "## Project\n\n"
            f"- project_name: {brief.project_name}\n"
            f"- domain: {brief.domain}\n"
            f"- writing_goal: {brief.writing_goal or '(not set)'}\n"
        ),
    )

    write_runtime_files(project_dir=project_dir, brief=brief, plan=search_plan, settings=settings)

    manifest = ProjectManifest(
        project_slug=slug,
        project_dir=str(project_dir),
        created_at=timestamp_now(),
        brief=brief.to_dict(),
        search_plan=search_plan.to_dict(),
        stage_status=build_stage_status(),
        settings=settings.to_dict(),
    )
    save_project_manifest(project_dir, manifest.to_dict())

    return project_dir
