from __future__ import annotations

import csv
import contextlib
import io
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from .config import load_settings
from .codegen import build_code_blueprint, code_blueprint_status, code_stage_gate_message, continue_code_blueprint
from .integrations.external_tools import write_runtime_files
from .intake import parse_research_brief
from .io_utils import dedupe_keep_order, ensure_dir, timestamp_now, write_json, write_text, write_yaml
from .llm_client import OpenAICompatClient
from .models import AgentSettings, ExternalToolPaths, ResearchBrief, SearchBucket, SearchPlan
from .papers import (
    build_paper_grounded_assessment,
    collect_layered_note_card_context,
    collect_note_card_catalog,
    parsed_paper_reading_progress,
    summarize_parsed_papers,
)
from .project import bootstrap_project, load_project_manifest, render_search_plan_seed, save_project_manifest
from .query_builder import build_search_plan, render_search_queries_markdown
from .writing import build_writing_packet, writing_packet_status


STAGE_ORDER = ["scope", "search", "acquisition", "reading", "assessment", "ideation", "code", "writing"]
STAGE_FILE_MAP = {
    "scope": ("01_scoping", "live_scope_dialogue.md"),
    "search": ("02_search", "live_search_refinement.md"),
    "acquisition": ("03_papers", "live_acquisition_notes.md"),
    "reading": ("04_reading", "live_reading_dialogue.md"),
    "assessment": ("05_synthesis", "live_assessment_dialogue.md"),
    "ideation": ("06_ideation", "live_ideation_dialogue.md"),
    "code": ("07_code", "live_code_dialogue.md"),
    "writing": ("08_writing", "live_writing_dialogue.md"),
}
FRESH_RESET_CLEAR_FILES = [
    "01_scoping/live_scope_dialogue.md",
    "01_scoping/user_scope_feedback.md",
    "02_search/live_search_refinement.md",
    "02_search/search_refinement_notes.md",
    "02_search/followup_search_requests.md",
    "03_papers/live_acquisition_notes.md",
    "04_reading/live_reading_dialogue.md",
    "05_synthesis/live_assessment_dialogue.md",
    "05_synthesis/assessment_feedback.md",
    "05_synthesis/paper_grounded_assessment.md",
    "06_ideation/live_ideation_dialogue.md",
    "06_ideation/ideation_feedback.md",
    "06_ideation/route_refinement.md",
    "07_code/live_code_dialogue.md",
    "07_code/code_refinement_notes.md",
    "07_code/code_blueprint.md",
    "08_writing/live_writing_dialogue.md",
    "08_writing/writing_packet.md",
    "09_session/session_log.md",
]
YES_ANSWERS = {
    "y",
    "yes",
    "\u662f",
    "\u597d",
    "\u597d\u7684",
    "\u53ef\u4ee5",
    "\u5f00\u59cb",
    "\u6267\u884c",
    "\u8fd0\u884c",
    "\u7ee7\u7eed",
}
CONTINUE_ANSWERS = {
    "\u7ee7\u7eed",
    "continue",
    "go on",
    "more",
    "\u63a5\u7740\u8bf4",
    "\u5f80\u4e0b",
    "\u5c55\u5f00",
}
TRUNCATION_NOTICE = (
    "[HR Notice] \u8fd9\u6761\u56de\u7b54\u56e0\u4e3a\u957f\u5ea6\u4e0a\u9650\u88ab\u622a\u65ad\u4e86\u3002"
    "\u4f60\u53ef\u4ee5\u76f4\u63a5\u56de\u590d\u201c\u7ee7\u7eed\u201d\uff0c"
    "\u6211\u4f1a\u4ece\u521a\u624d\u7684\u4f4d\u7f6e\u5f80\u4e0b\u63a5\u3002"
)


def _prompt(label: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    value = input(f"{label}{suffix}\n> ").strip()
    return value or default


def _prompt_list(label: str) -> list[str]:
    raw = input(f"{label} (use ; or , to separate)\n> ").strip()
    if not raw:
        return []
    parts = []
    normalized = raw.replace("；", ";").replace("，", ",")
    for piece in normalized.split(";"):
        for inner in piece.split(","):
            cleaned = inner.strip()
            if cleaned:
                parts.append(cleaned)
    return parts


def _append_markdown_block(path: Path, title: str, text: str, heading: str) -> None:
    if path.exists():
        current = path.read_text(encoding="utf-8")
    else:
        current = f"# {heading}\n\n"
    current += f"## {title} | {timestamp_now()}\n\n{text.strip()}\n\n"
    write_text(path, current)


def _append_session(project_dir: Path, speaker: str, text: str) -> None:
    _append_markdown_block(project_dir / "09_session" / "session_log.md", speaker, text, "Session Log")


def _stage_note_path(project_dir: Path, stage: str) -> Path:
    folder, filename = STAGE_FILE_MAP[stage]
    return project_dir / folder / filename


def _append_stage_note(project_dir: Path, stage: str, speaker: str, text: str) -> None:
    _append_markdown_block(_stage_note_path(project_dir, stage), speaker, text, f"{stage.title()} Dialogue")


def _append_named_note(path: Path, title: str, text: str, heading: str) -> None:
    _append_markdown_block(path, title, text, heading)


def _write_scope_notes(project_dir: Path, text: str) -> None:
    _append_named_note(project_dir / "01_scoping" / "user_scope_feedback.md", "User Update", text, "Scope Feedback")


def _write_search_notes(project_dir: Path, text: str) -> None:
    _append_named_note(
        project_dir / "02_search" / "search_refinement_notes.md",
        "User Update",
        text,
        "Search Refinement Notes",
    )


def _extract_feedback_terms(text: str, max_items: int = 8) -> list[str]:
    candidates = []
    normalized = text.replace("；", ";").replace("，", ",").replace("、", ",")
    for piece in re.split(r"[\n,;/]", normalized):
        cleaned = piece.strip(" -")
        cleaned = re.sub(
            r"^(优先|先看|重点关注|重点|聚焦|保留|先聚焦|先做|先偏|更偏|建议|考虑|希望|我想|我更想)\s*",
            "",
            cleaned,
        ).strip(" :：")
        lowered = cleaned.lower()
        if not cleaned:
            continue
        if re.fullmatch(r"20\d{2}年?[后起至]?", cleaned):
            continue
        if any(token in lowered for token in ["ieee", "arxiv", "springer", "elsevier", "论文库", "database"]):
            continue
        if re.search(r"[A-Za-z]", cleaned) and 2 <= len(cleaned) <= 80:
            candidates.append(cleaned)
    return dedupe_keep_order(candidates)[:max_items]


def _extract_exclusion_terms(text: str, max_items: int = 6) -> list[str]:
    exclusions = []
    for piece in re.split(r"[\n;；。]", text):
        cleaned = piece.strip(" -")
        if not cleaned:
            continue
        lowered = cleaned.lower()
        if any(flag in lowered for flag in ["排除", "不要", "不想", "exclude", "without", "avoid"]):
            cleaned = re.sub(r"^(排除|不要|不想|exclude|without|avoid)\s*", "", cleaned, flags=re.IGNORECASE)
            exclusions.append(cleaned[:80])
    return dedupe_keep_order(exclusions)[:max_items]


def _extract_method_terms(text: str, max_items: int = 6) -> list[str]:
    methods = []
    method_keywords = [
        "style transfer",
        "style",
        "transfer",
        "domain adaptation",
        "conditional generation",
        "diffusion",
        "gan",
        "film",
        "cross-attention",
        "cross attention",
        "physics-guided",
        "包络谱",
        "时频",
        "频谱",
        "条件生成",
        "风格迁移",
        "迁移",
        "机理约束",
        "扩散",
    ]
    for term in _extract_feedback_terms(text, max_items=10):
        lowered = term.lower()
        if any(keyword in lowered for keyword in method_keywords) or any(keyword in term for keyword in method_keywords):
            methods.append(term)
    return dedupe_keep_order(methods)[:max_items]


def _extract_year_from(text: str) -> int | None:
    matches = re.findall(r"(20\d{2})", text)
    years = [int(item) for item in matches if 2010 <= int(item) <= 2100]
    return min(years) if years else None


def _brief_from_dict(data: dict) -> ResearchBrief:
    return ResearchBrief(
        project_name=str(data.get("project_name", "")),
        domain=str(data.get("domain", "")),
        problem_statement=str(data.get("problem_statement", "")),
        initial_idea=str(data.get("initial_idea", "")),
        desired_outcomes=list(data.get("desired_outcomes", []) or []),
        keywords_positive=list(data.get("keywords_positive", []) or []),
        keywords_negative=list(data.get("keywords_negative", []) or []),
        candidate_methods=list(data.get("candidate_methods", []) or []),
        available_assets=list(data.get("available_assets", []) or []),
        seed_papers=list(data.get("seed_papers", []) or []),
        preferred_venues=list(data.get("preferred_venues", []) or []),
        evaluation_targets=list(data.get("evaluation_targets", []) or []),
        questions_for_agent=list(data.get("questions_for_agent", []) or []),
        writing_goal=str(data.get("writing_goal", "")),
        notes=str(data.get("notes", "")),
    )


def _settings_from_dict(data: dict) -> AgentSettings:
    external = ExternalToolPaths(**(data.get("external_tools", {}) or {}))
    kwargs = {
        key: value
        for key, value in data.items()
        if key in AgentSettings.__dataclass_fields__ and key != "external_tools"
    }
    kwargs["external_tools"] = external
    return AgentSettings(**kwargs)


def _merge_settings_with_runtime(stored: dict, runtime_settings: AgentSettings) -> dict:
    merged = runtime_settings.to_dict()
    stored = stored or {}

    for key, value in stored.items():
        if key in {"external_tools", "paper_dirs"}:
            continue
        if key == "default_sources":
            normalized = [str(item).strip().lower() for item in (value or []) if str(item).strip()]
            if normalized in ([], ["ieee"]):
                continue
        if value not in ("", None, [], {}):
            merged[key] = value

    external = dict(runtime_settings.external_tools.to_dict())
    for key, value in (stored.get("external_tools", {}) or {}).items():
        if value:
            external[key] = value
    merged["external_tools"] = external

    paper_dirs = dict(runtime_settings.paper_dirs)
    for key, value in (stored.get("paper_dirs", {}) or {}).items():
        if value:
            paper_dirs[key] = value
    merged["paper_dirs"] = paper_dirs
    return merged


def _recover_brief_dict(project_dir: Path, manifest: dict) -> dict:
    brief = dict(manifest.get("brief", {}) or {})
    if brief.get("project_name"):
        return brief

    search_plan = manifest.get("search_plan", {}) or {}
    topic_terms = list(search_plan.get("topic_terms", []) or [])
    task_terms = list(search_plan.get("task_terms", []) or [])
    method_terms = list(search_plan.get("method_terms", []) or [])
    exclusion_terms = list(search_plan.get("exclusion_terms", []) or [])

    recovered = ResearchBrief(
        project_name=project_dir.name,
        domain=", ".join(topic_terms[:3]) or "Recovered research domain",
        problem_statement="Recovered from an existing project manifest. Please refine the idea in the next dialogue round.",
        initial_idea=(
            "Recovered from existing search buckets: "
            + ", ".join(dedupe_keep_order(topic_terms[:3] + task_terms[:3] + method_terms[:2]))
        ).strip(),
        keywords_positive=dedupe_keep_order(topic_terms + task_terms)[:10],
        keywords_negative=exclusion_terms[:6],
        candidate_methods=method_terms[:8],
        questions_for_agent=[
            "Which search terms should be refined first?",
            "Which papers are truly relevant to this direction?",
            "What is the most credible code MVP after reading the literature?",
        ],
        writing_goal="Form a paper-ready research package after literature review and code planning.",
    )
    return recovered.to_dict()


def _search_plan_from_dict(data: dict) -> SearchPlan:
    source_queries = [SearchBucket(**item) for item in data.get("source_queries", []) or []]
    kwargs = {
        key: value
        for key, value in data.items()
        if key in SearchPlan.__dataclass_fields__ and key != "source_queries"
    }
    kwargs["source_queries"] = source_queries
    return SearchPlan(**kwargs)


def _extract_json_block(text: str) -> dict | None:
    fenced = re.search(r"```json\s*(\{.*?\})\s*```", text, flags=re.S)
    if fenced:
        try:
            return json.loads(fenced.group(1))
        except json.JSONDecodeError:
            return None

    direct = re.search(r"(\{.*\})", text, flags=re.S)
    if direct:
        try:
            return json.loads(direct.group(1))
        except json.JSONDecodeError:
            return None
    return None


def _llm_search_plan(
    client: OpenAICompatClient,
    project_dir: Path,
    feedback_text: str,
    current_plan: dict,
) -> dict | None:
    if not client.available:
        return None

    manifest = load_project_manifest(project_dir) or {}
    brief = manifest.get("brief", {}) or {}
    settings = manifest.get("settings", {}) or {}
    prompt = (
        "你要为学术检索生成英文关键词桶，目标数据库主要是 arXiv 和 Springer。"
        "请根据研究 brief、已有 search plan、以及最新用户反馈，输出紧凑、专业、适合布尔检索的英文术语。"
        "不要照搬整句中文，不要输出长句，不要输出数据库名字。"
        "请只返回 JSON，对应字段为: "
        'topic_terms, task_terms, method_terms, exclusion_terms, year_from, year_to。'
        "每个 term 应尽量是 1 到 5 个英文词。topic_terms 4-6 个，task_terms 2-4 个，method_terms 2-4 个，exclusion_terms 0-4 个。"
        "如果用户只给了方向性反馈，也要把它吸收进更合理的英文检索词。"
    )
    user = (
        f"brief={json.dumps(brief, ensure_ascii=False)}\n"
        f"current_search_plan={json.dumps(current_plan, ensure_ascii=False)}\n"
        f"user_feedback={feedback_text}\n"
        f"settings={json.dumps(settings, ensure_ascii=False)}"
    )
    try:
        raw = client.chat(prompt, user, temperature=0.1, max_tokens=600)
    except Exception:
        return None

    data = _extract_json_block(raw)
    if not isinstance(data, dict):
        return None

    cleaned: dict[str, object] = {}
    for key in ["topic_terms", "task_terms", "method_terms", "exclusion_terms"]:
        values = data.get(key, [])
        if isinstance(values, list):
            cleaned[key] = [str(item).strip() for item in values if str(item).strip()]
    for key in ["year_from", "year_to"]:
        value = data.get(key)
        if isinstance(value, int):
            cleaned[key] = value
        elif isinstance(value, str) and value.isdigit():
            cleaned[key] = int(value)
    return cleaned


def _refresh_search_runtime(
    project_dir: Path,
    manifest: dict,
    runtime_settings: AgentSettings | None = None,
) -> None:
    plan_obj = _search_plan_from_dict(manifest.get("search_plan", {}) or {})
    brief_obj = _brief_from_dict(manifest.get("brief", {}) or {})
    settings_obj = runtime_settings or _settings_from_dict(manifest.get("settings", {}) or {})

    write_text(project_dir / "02_search" / "search_queries.md", render_search_queries_markdown(plan_obj))
    write_text(project_dir / "02_search" / "search_plan_seed.md", render_search_plan_seed(plan_obj))
    write_yaml(project_dir / "02_search" / "search_plan.yaml", plan_obj.to_dict())
    write_runtime_files(project_dir=project_dir, brief=brief_obj, plan=plan_obj, settings=settings_obj)


def _sync_project_manifest(project_dir: Path, runtime_settings: AgentSettings) -> dict:
    manifest = load_project_manifest(project_dir) or {}
    changed = False

    merged_settings = _merge_settings_with_runtime(manifest.get("settings", {}) or {}, runtime_settings)
    if manifest.get("settings") != merged_settings:
        manifest["settings"] = merged_settings
        changed = True

    recovered_brief = _recover_brief_dict(project_dir, manifest)
    if manifest.get("brief") != recovered_brief:
        manifest["brief"] = recovered_brief
        changed = True

    if manifest.get("project_dir") != str(project_dir):
        manifest["project_dir"] = str(project_dir)
        changed = True
    if not manifest.get("project_slug"):
        manifest["project_slug"] = project_dir.name
        changed = True

    if changed:
        save_project_manifest(project_dir, manifest)
    _refresh_search_runtime(project_dir, manifest, runtime_settings=runtime_settings)
    return manifest


def _update_search_plan_from_feedback(
    project_dir: Path,
    text: str,
    stage: str,
    client: OpenAICompatClient | None = None,
) -> None:
    manifest = load_project_manifest(project_dir) or {}
    brief_obj = _brief_from_dict(manifest.get("brief", {}) or {})
    settings_obj = _settings_from_dict(manifest.get("settings", {}) or {})
    current_plan = _search_plan_from_dict(manifest.get("search_plan", {}) or {})
    feedback_bundle = f"stage={stage}\n{text}"
    next_plan = build_search_plan(
        brief_obj,
        settings_obj,
        client=client,
        feedback_text=feedback_bundle,
        current_plan=current_plan,
    )

    manifest["search_plan"] = next_plan.to_dict()
    save_project_manifest(project_dir, manifest)
    _refresh_search_runtime(project_dir, manifest)


def _write_assessment_feedback(project_dir: Path, text: str) -> None:
    _append_named_note(
        project_dir / "05_synthesis" / "assessment_feedback.md",
        "User Update",
        text,
        "Assessment Feedback",
    )


def _write_ideation_summary(project_dir: Path, text: str) -> None:
    _append_named_note(
        project_dir / "06_ideation" / "ideation_feedback.md",
        "User Feedback",
        text,
        "Ideation Feedback",
    )


def _write_code_notes(project_dir: Path, text: str) -> None:
    _append_named_note(
        project_dir / "07_code" / "code_refinement_notes.md",
        "Implementation Update",
        text,
        "Code Refinement Notes",
    )


def _update_stage(project_dir: Path, stage_key: str, status: str) -> None:
    manifest = load_project_manifest(project_dir)
    stage_status = manifest.get("stage_status", {}) or {}
    stage_map = {
        "scope": "01_scoping",
        "search": "02_search",
        "acquisition": "03_papers",
        "reading": "04_reading",
        "assessment": "05_synthesis",
        "ideation": "06_ideation",
        "code": "07_code",
        "writing": "08_writing",
    }
    manifest_key = stage_map.get(stage_key, stage_key)
    stage_status[manifest_key] = status
    manifest["stage_status"] = stage_status
    save_project_manifest(project_dir, manifest)


def _session_state_path(project_dir: Path) -> Path:
    return project_dir / "09_session" / "session_state.json"


def _default_session_state() -> dict:
    return {
        "current_stage": "scope",
        "total_rounds": 0,
        "stage_rounds": {stage: 0 for stage in STAGE_ORDER},
        "continuation_pending": False,
        "continuation_mode": "",
        "suppress_next_agent_turn": False,
        "last_agent_response": "",
        "last_agent_stage": "scope",
        "actions": {
            "ieee_run": False,
            "mineru_run": False,
            "papers_summarized": False,
            "assessment_generated": False,
            "route_adopted": False,
            "code_blueprint_generated": False,
            "writing_packet_generated": False,
        },
    }


def _load_session_state(project_dir: Path) -> dict:
    path = _session_state_path(project_dir)
    if not path.exists():
        return _default_session_state()
    data = json.loads(path.read_text(encoding="utf-8"))
    default = _default_session_state()
    for key, value in default.items():
        if key not in data:
            data[key] = value
    data["stage_rounds"] = {**default["stage_rounds"], **(data.get("stage_rounds", {}) or {})}
    data["actions"] = {**default["actions"], **(data.get("actions", {}) or {})}
    return data


def _save_session_state(project_dir: Path, state: dict) -> None:
    write_json(_session_state_path(project_dir), state)


def _route_refinement_path(project_dir: Path) -> Path:
    return project_dir / "06_ideation" / "route_refinement.md"


def _route_refinement_status(project_dir: Path) -> dict[str, object]:
    path = _route_refinement_path(project_dir)
    if not path.exists():
        return {"path": path, "exists": False, "adopted": False}

    text = path.read_text(encoding="utf-8", errors="ignore")
    adopted = bool(re.search(r"(?im)^-\s*status\s*:\s*adopted\s*$", text))
    return {"path": path, "exists": True, "adopted": adopted}


def _route_freeze_context(project_dir: Path, state: dict, adoption_note: str) -> str:
    manifest = load_project_manifest(project_dir) or {}
    brief = manifest.get("brief", {}) or {}
    previous_proposal = _strip_truncation_notice(str(state.get("last_agent_response", "") or ""))
    assessment_excerpt = _file_excerpt(project_dir / "05_synthesis" / "paper_grounded_assessment.md", limit=3800)
    ideation_feedback = _file_excerpt(project_dir / "06_ideation" / "ideation_feedback.md", limit=2200)
    ideation_dialogue = _file_excerpt(_stage_note_path(project_dir, "ideation"), limit=2600)
    note_card_context = collect_layered_note_card_context(
        project_dir,
        query="\n".join(part for part in [previous_proposal, adoption_note, brief.get("initial_idea", "")] if str(part).strip()),
        focus_max_cards=12,
        focus_limit_chars_per_card=1100,
        supplemental_max_cards=24,
        supplemental_limit_chars_per_card=280,
        total_char_budget=18000,
    )
    parts = [
        f"project_name={brief.get('project_name', project_dir.name)}",
        f"domain={brief.get('domain', '')}",
        f"problem_statement={brief.get('problem_statement', '')}",
        f"initial_idea={brief.get('initial_idea', '')}",
        f"user_adoption_note={adoption_note}",
    ]
    if assessment_excerpt:
        parts.append("paper_grounded_assessment_excerpt=\n" + assessment_excerpt)
    if ideation_feedback:
        parts.append("ideation_feedback_excerpt=\n" + ideation_feedback)
    if ideation_dialogue:
        parts.append("live_ideation_dialogue_excerpt=\n" + ideation_dialogue)
    if previous_proposal:
        parts.append("accepted_brainstorm_proposal=\n" + previous_proposal)
    if note_card_context:
        parts.append("brainstorm_note_card_context=\n" + note_card_context)
    return "\n\n".join(parts)


def _fallback_frozen_route(previous_proposal: str, adoption_note: str) -> str:
    proposal_excerpt = previous_proposal.strip()[:3800] if previous_proposal.strip() else "Evidence incomplete."
    return (
        "# Route Refinement\n\n"
        "## Adoption Status\n\n"
        "- status: adopted\n"
        f"- adoption_note: {adoption_note.strip() or 'User explicitly adopted the latest grounded brainstorming proposal.'}\n\n"
        "## Accepted Route Summary\n\n"
        "- The currently adopted route is frozen from the latest grounded brainstorming round recorded in the ideation dialogue.\n"
        "- Treat the proposal below as an evidence-grounded route seed rather than a proved result.\n\n"
        "## Combined Paper Ideas\n\n"
        "- The accepted route should be interpreted as a combination of reusable ideas drawn from multiple local papers when cited in the original brainstorming proposal.\n\n"
        "## Adaptation To Our Project\n\n"
        "- Preserve the accepted brainstorming logic and refine implementation details in the code stage.\n\n"
        "## Boundaries And Non-Adopted Parts\n\n"
        "- Do not claim experiment results, novelty conclusions, or implementation details beyond what the local records already contain.\n\n"
        "## Accepted Brainstorm Record\n\n"
        f"{proposal_excerpt}\n"
    ).strip() + "\n"


def _freeze_accepted_route(
    project_dir: Path,
    state: dict,
    client: OpenAICompatClient | None,
    adoption_note: str,
) -> Path:
    out_path = _route_refinement_path(project_dir)
    previous_proposal = _strip_truncation_notice(str(state.get("last_agent_response", "") or ""))
    text = ""

    if client and client.available:
        try:
            text = client.chat(
                system_prompt=(
                    "You are freezing an adopted research route from a grounded literature-brainstorming dialogue. "
                    "Respond in Chinese. Use only the supplied local records. "
                    "The accepted route must combine transferrable innovations, ideas, or methods from multiple local papers rather than copying a single paper. "
                    "Whenever the evidence supports it, every major bullet should cite at least two local paper labels like [P03] and [P11]; "
                    "if the local evidence for a bullet only supports one paper, say the evidence is thinner instead of inventing extra support. "
                    "Do not invent datasets, experiment results, novelty conclusions, or implementation details that are absent from the records. "
                    "Return markdown with exactly these headings: "
                    "# Route Refinement, ## Adoption Status, ## Accepted Route Summary, ## Combined Paper Ideas, "
                    "## Adaptation To Our Project, ## Boundaries And Non-Adopted Parts, ## Evidence Used. "
                    "In Adoption Status include bullets exactly `status` and `adoption_note`, and set `status` to `adopted`. "
                    "Summarize only what was actually proposed in the accepted brainstorming round and supported by the cited local evidence."
                ),
                user_prompt=_route_freeze_context(project_dir, state, adoption_note),
                temperature=0.1,
                max_tokens=1600,
            ).strip()
        except Exception:
            text = ""

    if not text:
        text = _fallback_frozen_route(previous_proposal, adoption_note)

    if not text.startswith("# "):
        text = "# Route Refinement\n\n" + text
    write_text(out_path, text.strip() + "\n")
    return out_path


def _code_blueprint_ready(project_dir: Path) -> bool:
    return bool(code_blueprint_status(project_dir).get("ready"))


def _interactive_max_tokens() -> int:
    raw = os.getenv("HR_INTERACTIVE_MAX_TOKENS", "").strip()
    if raw.isdigit():
        return max(8000, min(20000, int(raw)))
    return 12000


def _continue_max_tokens() -> int:
    raw = os.getenv("HR_INTERACTIVE_CONTINUE_MAX_TOKENS", "").strip()
    if raw.isdigit():
        return max(8000, min(20000, int(raw)))
    return 12000


def _strip_truncation_notice(text: str) -> str:
    return text.replace(TRUNCATION_NOTICE, "").strip()


def _is_continue_request(text: str) -> bool:
    normalized = text.strip().lower()
    if normalized in CONTINUE_ANSWERS:
        return True
    return any(marker in text for marker in ["继续", "接着", "往下", "展开"])


def _download_registry_path(project_dir: Path) -> Path:
    return project_dir / "03_papers" / "metadata" / "paper_download_registry.json"


def _download_batch_dir(project_dir: Path) -> Path:
    return project_dir / "03_papers" / "metadata" / "batches"


def _load_download_registry(project_dir: Path) -> dict[str, dict]:
    path = _download_registry_path(project_dir)
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def _save_download_registry(project_dir: Path, registry: dict[str, dict]) -> None:
    write_json(_download_registry_path(project_dir), registry)


def _normalize_title_key(text: str) -> str:
    return re.sub(r"\s+", " ", str(text or "").strip().lower())


def _paper_identity(row: dict) -> str:
    doi = str(row.get("doi", "") or "").strip().lower()
    if doi:
        return f"doi:{doi}"
    arnumber = str(row.get("arnumber", "") or "").strip()
    if arnumber:
        return f"arnumber:{arnumber}"
    source = str(row.get("source", "") or "").strip().lower()
    source_id = str(row.get("source_id", "") or row.get("paper_id", "") or "").strip()
    if source_id:
        return f"{source}:{source_id}" if source else source_id
    title_key = _normalize_title_key(row.get("title", ""))
    return f"{source}:title:{title_key}" if source else f"title:{title_key}"


def _read_literature_metadata_rows(project_dir: Path) -> list[dict[str, str]]:
    candidates = [
        project_dir / "03_papers" / "metadata" / "literature_metadata.csv",
        project_dir / "03_papers" / "metadata" / "ieee_metadata.csv",
    ]
    for csv_path in candidates:
        if not csv_path.exists():
            continue
        with csv_path.open("r", encoding="utf-8-sig", errors="ignore", newline="") as handle:
            reader = csv.DictReader(handle)
            return [dict(row) for row in reader]
    return []


def _seed_download_registry_from_existing_project(project_dir: Path) -> None:
    registry = _load_download_registry(project_dir)
    if registry:
        return

    rows = _read_literature_metadata_rows(project_dir)
    snapshot = _project_snapshot(project_dir)
    if not rows or snapshot["pdf_count"] <= 0:
        return

    seeded_at = timestamp_now()
    seeded_registry: dict[str, dict] = {}
    for row in rows:
        identity = _paper_identity(row)
        seeded_registry[identity] = {
            "identity": identity,
            "source": str(row.get("source", "") or "seeded_from_existing_project"),
            "title": str(row.get("title", "") or "").strip(),
            "arnumber": str(row.get("arnumber", "") or "").strip(),
            "source_id": str(row.get("source_id", "") or "").strip(),
            "doi": str(row.get("doi", "") or "").strip(),
            "year": str(row.get("year", "") or "").strip(),
            "document_url": str(row.get("document_url", "") or "").strip(),
            "pdf_url": str(row.get("pdf_url", "") or row.get("pdfLink", "") or "").strip(),
            "downloaded": True,
            "first_seen_at": seeded_at,
            "last_seen_at": seeded_at,
            "notes": "Seeded from existing local metadata and PDFs before follow-up re-search.",
        }
    _save_download_registry(project_dir, seeded_registry)


def _record_ieee_batch(project_dir: Path) -> dict[str, int | str]:
    latest_batch_path = project_dir / "03_papers" / "metadata" / "latest_literature_batch.json"
    if latest_batch_path.exists():
        try:
            payload = json.loads(latest_batch_path.read_text(encoding="utf-8"))
        except Exception:
            payload = {}
        if isinstance(payload, dict):
            return {
                "item_count": int(payload.get("item_count", 0) or 0),
                "new_entries": int(payload.get("new_entries", 0) or 0),
                "known_entries": int(payload.get("known_entries", 0) or 0),
                "downloaded_entries": int(payload.get("downloaded_entries", 0) or 0),
                "batch_path": str(latest_batch_path),
            }

    rows = _read_literature_metadata_rows(project_dir)
    registry = _load_download_registry(project_dir)
    batch_dir = _download_batch_dir(project_dir)
    ensure_dir(batch_dir)

    now = timestamp_now()
    new_entries = 0
    known_entries = 0
    downloaded_entries = 0
    batch_items: list[dict[str, str | bool]] = []

    for row in rows:
        identity = _paper_identity(row)
        existing = registry.get(identity, {})
        if existing:
            known_entries += 1
        else:
            new_entries += 1

        downloaded = bool(existing.get("downloaded"))
        entry = {
            "identity": identity,
            "source": str(row.get("source", "") or "literature").strip(),
            "title": str(row.get("title", "") or "").strip(),
            "arnumber": str(row.get("arnumber", "") or "").strip(),
            "source_id": str(row.get("source_id", "") or "").strip(),
            "doi": str(row.get("doi", "") or "").strip(),
            "year": str(row.get("year", "") or "").strip(),
            "document_url": str(row.get("document_url", "") or "").strip(),
            "pdf_url": str(row.get("pdf_url", "") or row.get("pdfLink", "") or "").strip(),
            "downloaded": downloaded,
            "first_seen_at": existing.get("first_seen_at") or now,
            "last_seen_at": now,
        }
        if downloaded:
            downloaded_entries += 1
        registry[identity] = entry
        batch_items.append(entry)

    batch_payload = {
        "created_at": now,
        "source": "literature",
        "item_count": len(batch_items),
        "new_entries": new_entries,
        "known_entries": known_entries,
        "downloaded_entries": downloaded_entries,
        "items": batch_items,
    }
    safe_stamp = re.sub(r"[^0-9T]", "-", now)
    write_json(batch_dir / f"literature_batch_{safe_stamp}.json", batch_payload)
    write_json(project_dir / "03_papers" / "metadata" / "latest_literature_batch.json", batch_payload)
    _save_download_registry(project_dir, registry)
    return {
        "item_count": len(batch_items),
        "new_entries": new_entries,
        "known_entries": known_entries,
        "downloaded_entries": downloaded_entries,
        "batch_path": str(project_dir / "03_papers" / "metadata" / "latest_literature_batch.json"),
    }


def _remove_relative_files(project_dir: Path, relative_paths: list[str]) -> list[str]:
    removed: list[str] = []
    for rel_path in relative_paths:
        path = project_dir / rel_path
        if not path.exists() or not path.is_file():
            continue
        path.unlink()
        removed.append(rel_path)
    return removed


def _fresh_restart_stage(project_dir: Path) -> str:
    snapshot = _project_snapshot(project_dir)
    if snapshot["assessment_ready"]:
        return "assessment"
    if snapshot["parsed_count"] > 0 or snapshot["pdf_count"] > 0:
        return "reading"
    if (project_dir / "02_search" / "search_plan.yaml").exists() or (project_dir / "02_search" / "search_queries.md").exists():
        return "acquisition"
    return "scope"


def _fresh_stage_status(project_dir: Path) -> dict[str, str]:
    snapshot = _project_snapshot(project_dir)
    status = {
        "00_intake": "ready",
        "01_scoping": "completed" if (project_dir / "00_intake" / "normalized_brief.md").exists() else "pending",
        "02_search": "completed" if (project_dir / "02_search" / "search_queries.md").exists() else "pending",
        "03_papers": "completed" if snapshot["pdf_count"] > 0 or snapshot["parsed_count"] > 0 else "pending",
        "04_reading": "pending",
        "05_synthesis": "pending",
        "06_ideation": "pending",
        "07_code": "pending",
        "08_writing": "pending",
    }
    if snapshot["card_count"] > 0 and snapshot["pending_read_count"] <= 0:
        status["04_reading"] = "completed"
    elif snapshot["card_count"] > 0:
        status["04_reading"] = "in_progress"
    elif snapshot["parsed_count"] > 0 or snapshot["pdf_count"] > 0:
        status["04_reading"] = "ready"
    if snapshot["assessment_ready"]:
        status["05_synthesis"] = "ready"
    return status


def _fresh_reset_project(project_dir: Path) -> dict[str, object]:
    removed_files = _remove_relative_files(project_dir, FRESH_RESET_CLEAR_FILES)
    snapshot = _project_snapshot(project_dir)
    start_stage = _fresh_restart_stage(project_dir)
    return {
        "removed_files": removed_files,
        "removed_count": len(removed_files),
        "snapshot": snapshot,
        "start_stage": start_stage,
        "stage_status": _fresh_stage_status(project_dir),
        "log_message": (
            "Fresh reset preserved downloaded papers and reading artifacts, "
            f"cleared {len(removed_files)} conversation or post-reading files, "
            f"and restarted from stage={start_stage}."
        ),
    }


def _reset_session_state(
    project_dir: Path,
    client: OpenAICompatClient | None = None,
    *,
    start_stage: str = "scope",
    stage_status_override: dict[str, str] | None = None,
    reset_note: str | None = None,
) -> dict:
    state = _default_session_state()
    state["current_stage"] = start_stage
    state["last_agent_stage"] = start_stage
    _save_session_state(project_dir, state)

    manifest = load_project_manifest(project_dir)
    brief_obj = _brief_from_dict(manifest.get("brief", {}) or {})
    settings_obj = _settings_from_dict(manifest.get("settings", {}) or {})
    manifest["search_plan"] = build_search_plan(brief_obj, settings_obj, client=client).to_dict()
    stage_status = dict(stage_status_override or manifest.get("stage_status", {}) or {})
    if stage_status_override is None:
        for key in list(stage_status.keys()):
            stage_status[key] = "ready" if key == "00_intake" else "pending"
    manifest["stage_status"] = stage_status
    save_project_manifest(project_dir, manifest)
    _refresh_search_runtime(project_dir, manifest)

    _append_session(project_dir, "System", reset_note or f"Session state reset to {start_stage} stage.")
    return state


def _count_files(folder: Path, suffixes: set[str]) -> int:
    if not folder.exists():
        return 0
    return sum(1 for path in folder.rglob("*") if path.is_file() and path.suffix.lower() in suffixes)


def _sample_files(folder: Path, suffixes: set[str], limit: int = 5) -> list[str]:
    if not folder.exists():
        return []
    items = sorted(
        [
            path.relative_to(folder).as_posix()
            for path in folder.rglob("*")
            if path.is_file() and path.suffix.lower() in suffixes
        ]
    )
    return items[:limit]


def _project_snapshot(project_dir: Path) -> dict[str, int | bool]:
    reading_progress = parsed_paper_reading_progress(project_dir)
    assessment_path = project_dir / "05_synthesis" / "paper_grounded_assessment.md"
    return {
        "pdf_count": _count_files(project_dir / "03_papers" / "pdfs", {".pdf"}),
        "parsed_count": _count_files(project_dir / "03_papers" / "parsed_markdown", {".md", ".txt"}),
        "primary_parsed_count": int(reading_progress["primary_parsed_count"]),
        "card_count": int(reading_progress["completed_primary_count"]),
        "pending_read_count": int(reading_progress["pending_primary_count"]),
        "assessment_ready": assessment_path.exists() and int(reading_progress["pending_primary_count"]) <= 0,
    }


def _sync_state_with_files(project_dir: Path, state: dict) -> None:
    actions = state.setdefault("actions", {})
    snapshot = _project_snapshot(project_dir)
    packet_status = writing_packet_status(project_dir)
    route_status = _route_refinement_status(project_dir)
    actions["ieee_run"] = bool(actions.get("ieee_run")) or snapshot["pdf_count"] > 0
    actions["mineru_run"] = bool(actions.get("mineru_run")) or snapshot["parsed_count"] > 0
    actions["papers_summarized"] = bool(actions.get("papers_summarized")) or snapshot["card_count"] > 0
    actions["assessment_generated"] = bool(snapshot["assessment_ready"])
    actions["route_adopted"] = bool(actions.get("route_adopted")) or bool(route_status.get("adopted"))
    actions["writing_packet_generated"] = (
        bool(packet_status.get("exists"))
        and not bool(packet_status.get("stale"))
        and not bool(packet_status.get("blocked_by_blueprint"))
    )
    if state.get("current_stage") == "assessment" and snapshot["pending_read_count"] > 0:
        state["current_stage"] = "reading"


def _advance_stage_if_ready(project_dir: Path, state: dict) -> None:
    _sync_state_with_files(project_dir, state)
    rounds = state.get("stage_rounds", {})

    while True:
        stage = state["current_stage"]
        snapshot = _project_snapshot(project_dir)
        changed = False

        if stage == "scope" and rounds.get("scope", 0) >= 1:
            state["current_stage"] = "search"
            changed = True
        elif stage == "search" and rounds.get("search", 0) >= 1:
            state["current_stage"] = "acquisition"
            changed = True
        elif stage == "acquisition" and (snapshot["pdf_count"] > 0 or snapshot["parsed_count"] > 0):
            state["current_stage"] = "reading"
            changed = True
        elif (
            stage == "reading"
            and snapshot["card_count"] > 0
            and snapshot["pending_read_count"] <= 0
            and state["actions"].get("assessment_generated")
        ):
            state["current_stage"] = "assessment"
            changed = True
        elif stage == "assessment" and rounds.get("assessment", 0) >= 1:
            state["current_stage"] = "ideation"
            changed = True
        elif stage == "ideation" and state["actions"].get("route_adopted"):
            state["current_stage"] = "code"
            changed = True

        if not changed:
            return


def _file_excerpt(path: Path, limit: int = 2400) -> str:
    if not path.exists():
        return ""
    text = path.read_text(encoding="utf-8", errors="ignore").strip()
    if not text:
        return ""
    return text[-limit:]


def _memory_focus_query(state: dict, brief: dict) -> str:
    pieces: list[str] = []
    user_text = str(state.get("last_user_text", "") or "").strip()
    if user_text and not user_text.startswith("/"):
        pieces.append(user_text)

    for key in ["project_name", "domain", "problem_statement", "initial_idea"]:
        value = str(brief.get(key, "") or "").strip()
        if value:
            pieces.append(value)

    current_stage = str(state.get("current_stage", "") or "").strip()
    if current_stage:
        pieces.append(current_stage)
    return "\n".join(dedupe_keep_order(pieces))


def _text_excerpt_window(text: str, limit: int, mode: str = "tail") -> str:
    clean = text.strip()
    if not clean or limit <= 0:
        return ""
    if len(clean) <= limit:
        return clean
    if mode == "head":
        return clean[:limit].rstrip() + "\n...[later content omitted]..."
    if mode == "middle":
        start = max(0, (len(clean) - limit) // 2)
        end = min(len(clean), start + limit)
        return (
            "...[earlier content omitted]...\n"
            + clean[start:end].strip()
            + "\n...[later content omitted]..."
        )
    return "...[earlier content omitted]...\n" + clean[-limit:].strip()


def _file_excerpt_windows(path: Path, windows: list[tuple[str, int, str]]) -> str:
    if not path.exists():
        return ""

    text = path.read_text(encoding="utf-8", errors="ignore").strip()
    if not text:
        return ""

    max_limit = max((limit for _, limit, _ in windows), default=0)
    if len(text) <= max_limit:
        return text

    sections: list[str] = []
    seen: set[str] = set()
    for label, limit, mode in windows:
        excerpt = _text_excerpt_window(text, limit=limit, mode=mode).strip()
        if not excerpt or excerpt in seen:
            continue
        seen.add(excerpt)
        sections.append(f"[{label}]\n{excerpt}")
    return "\n\n".join(sections)


def _fit_context_blocks(blocks: list[tuple[str, str]], total_char_budget: int) -> str:
    if total_char_budget <= 0:
        return ""

    sections: list[str] = []
    used = 0
    for label, content in blocks:
        clean = str(content or "").strip()
        if not clean:
            continue
        block = f"[{label}]\n{clean}"
        extra = len(block) + (2 if sections else 0)
        if sections and used + extra > total_char_budget:
            break
        if not sections and extra > total_char_budget:
            sections.append(block[:total_char_budget].rstrip())
            break
        sections.append(block)
        used += extra
    return "\n\n".join(sections)


def _conversation_memory_context(project_dir: Path, state: dict, total_char_budget: int = 14000) -> str:
    current_stage = str(state.get("current_stage", "") or "").strip()
    ordered_stages = [
        stage for stage in dedupe_keep_order(([current_stage] if current_stage else []) + STAGE_ORDER)
        if stage
    ]
    blocks: list[tuple[str, str]] = []

    session_windows = _file_excerpt_windows(
        project_dir / "09_session" / "session_log.md",
        [
            ("session_start", 1500, "head"),
            ("session_middle", 1500, "middle"),
            ("session_recent", 5000, "tail"),
        ],
    )
    if session_windows:
        blocks.append(("session_log_memory", session_windows))

    for stage in ordered_stages:
        excerpt = _file_excerpt(_stage_note_path(project_dir, stage), limit=900)
        if excerpt:
            blocks.append((f"{stage}_dialogue_recent", excerpt))

    return _fit_context_blocks(blocks, total_char_budget)


def _context_bundle(project_dir: Path, state: dict) -> str:
    manifest = load_project_manifest(project_dir) or {}
    brief = manifest.get("brief", {}) or {}
    snapshot = _project_snapshot(project_dir)
    latest_user_focus = str(state.get("last_user_text", "") or "")
    memory_focus = _memory_focus_query(state, brief)
    blueprint_status = code_blueprint_status(project_dir)
    packet_status = writing_packet_status(project_dir)
    route_status = _route_refinement_status(project_dir)
    writing_packet_usable = (
        bool(packet_status.get("exists"))
        and not bool(packet_status.get("stale"))
        and not bool(packet_status.get("blocked_by_blueprint"))
    )
    parts = [
        f"project_dir={project_dir}",
        f"current_stage={state.get('current_stage', 'scope')}",
        f"project_name={brief.get('project_name', project_dir.name)}",
        f"domain={brief.get('domain', '')}",
        f"problem_statement={brief.get('problem_statement', '')}",
        f"initial_idea={brief.get('initial_idea', '')}",
        f"pdf_count={snapshot['pdf_count']}",
        f"parsed_count={snapshot['parsed_count']}",
        f"primary_parsed_count={snapshot['primary_parsed_count']}",
        f"card_count={snapshot['card_count']}",
        f"pending_read_count={snapshot['pending_read_count']}",
        f"assessment_ready={snapshot['assessment_ready']}",
        f"route_refinement_exists={route_status.get('exists')}",
        f"route_refinement_adopted={route_status.get('adopted')}",
        f"code_blueprint_ready={blueprint_status.get('ready')}",
        f"code_blueprint_missing_sections={', '.join(blueprint_status.get('missing_sections', []))}",
        f"code_blueprint_incomplete_sections={', '.join(blueprint_status.get('incomplete_sections', []))}",
        f"writing_packet_exists={packet_status.get('exists')}",
        f"writing_packet_stale={packet_status.get('stale')}",
        f"writing_packet_blocked_by_blueprint={packet_status.get('blocked_by_blueprint')}",
        f"writing_packet_usable={writing_packet_usable}",
        f"writing_packet_latest_source={packet_status.get('latest_source', '')}",
        f"latest_user_focus={latest_user_focus}",
        f"memory_focus_query={memory_focus}",
        "runtime_capabilities=IEEE retrieval executable; MinerU parsing executable; summarization executable; assessment executable; writing support packet executable only after the code blueprint is ready; arXiv/Semantic Scholar/Crossref planning-only unless local artifacts explicitly show they were run.",
    ]

    search_queries = _file_excerpt(project_dir / "02_search" / "search_queries.md", limit=3000)
    if search_queries:
        parts.append("search_queries_excerpt=" + search_queries)

    digest_excerpt = _file_excerpt(project_dir / "04_reading" / "reading_digest.md", limit=3500)
    if digest_excerpt:
        parts.append("reading_digest_excerpt=" + digest_excerpt)

    assessment_excerpt = _file_excerpt(project_dir / "05_synthesis" / "paper_grounded_assessment.md", limit=4500)
    if assessment_excerpt:
        parts.append("paper_grounded_assessment_excerpt=" + assessment_excerpt)

    route_excerpt = _file_excerpt(project_dir / "06_ideation" / "route_refinement.md", limit=2800)
    if route_excerpt:
        parts.append("route_refinement_excerpt=" + route_excerpt)

    ideation_feedback_excerpt = _file_excerpt(project_dir / "06_ideation" / "ideation_feedback.md", limit=2200)
    if ideation_feedback_excerpt:
        parts.append("ideation_feedback_excerpt=" + ideation_feedback_excerpt)

    code_blueprint_excerpt = _file_excerpt(project_dir / "07_code" / "code_blueprint.md", limit=2800)
    if code_blueprint_excerpt:
        parts.append("code_blueprint_excerpt=" + code_blueprint_excerpt)

    writing_packet_excerpt = ""
    if writing_packet_usable:
        writing_packet_excerpt = _file_excerpt_windows(
            project_dir / "08_writing" / "writing_packet.md",
            [
                ("writing_packet_overview", 2200, "head"),
                ("writing_packet_recent", 2200, "tail"),
            ],
        )
    if writing_packet_excerpt:
        parts.append("writing_packet_excerpt=" + writing_packet_excerpt)

    note_card_catalog = collect_note_card_catalog(project_dir, limit_cards=None)
    if note_card_catalog:
        parts.append("note_card_catalog=" + note_card_catalog)

    note_card_context = collect_layered_note_card_context(
        project_dir,
        query=memory_focus or latest_user_focus,
        focus_max_cards=18,
        focus_limit_chars_per_card=1200,
        supplemental_max_cards=40,
        supplemental_limit_chars_per_card=320,
        total_char_budget=26000,
    )
    if note_card_context:
        parts.append("layered_note_card_context=" + note_card_context)

    conversation_memory = _conversation_memory_context(project_dir, state, total_char_budget=14000)
    if conversation_memory:
        parts.append("conversation_memory=" + conversation_memory)

    return "\n".join(parts)


def _search_terms_text(project_dir: Path) -> str:
    manifest = load_project_manifest(project_dir) or {}
    plan = manifest.get("search_plan", {}) or {}
    lines = []
    if plan.get("topic_terms"):
        lines.append("Topics: " + " / ".join(plan["topic_terms"][:8]))
    if plan.get("task_terms"):
        lines.append("Tasks: " + " / ".join(plan["task_terms"][:8]))
    if plan.get("method_terms"):
        lines.append("Methods: " + " / ".join(plan["method_terms"][:8]))
    if plan.get("exclusion_terms"):
        lines.append("Exclude: " + " / ".join(plan["exclusion_terms"][:8]))
    return "\n".join(lines)


def _looks_like_unexecuted_operation_claim(text: str) -> bool:
    patterns = [
        "已执行检索",
        "已经执行检索",
        "检索已执行",
        "已完成检索",
        "已下载并解析",
        "正在执行下载和解析",
        "我将立即下载并解析",
        "已筛选出",
        "已提取到",
        "已从",
        "全文正在解析中",
    ]
    lowered = text.lower()
    if any(pattern in text for pattern in patterns):
        return True
    if "arxiv" in lowered and "已执行" in text:
        return True
    if "semantic scholar" in lowered and "已执行" in text:
        return True
    if "crossref" in lowered and "已执行" in text:
        return True
    return False


def _fallback_agent_message(project_dir: Path, state: dict) -> str:
    stage = state["current_stage"]
    snapshot = _project_snapshot(project_dir)
    search_terms = _search_terms_text(project_dir)

    if stage == "scope":
        return (
            "We should tighten the research boundary first, then move directly into retrieval.\n"
            "Please tell me the target object, the operating-condition scope, and what you most want to avoid drifting into.\n"
            "I will update the search terms from your answer."
        )

    if stage == "search":
        return (
            "I already have an initial search bucket, and the next step is to turn it into concrete literature acquisition.\n"
            f"{search_terms}\n"
            "Please add one more layer of constraints: preferred years, preferred sources, must-exclude terms, and the method clues you care about most."
        ).strip()

    if stage == "acquisition":
        if snapshot["pdf_count"] == 0 and snapshot["parsed_count"] == 0:
            return (
                "The search terms are ready. The next step should be to download papers rather than keep discussing in the abstract.\n"
                f"{search_terms}\n"
                "If you agree with the current retrieval direction, reply `yes` and I will run the paper download step. If you want to revise the terms, tell me what to change."
            )
        return (
            f"I detected {snapshot['pdf_count']} local PDFs or {snapshot['parsed_count']} parsed files.\n"
            "The next step is the reading stage."
        )

    if stage == "reading":
        if snapshot["parsed_count"] == 0:
            return (
                f"There are already {snapshot['pdf_count']} local PDFs, but no parsed text yet.\n"
                "Reply `yes` and I will parse the PDFs. If you want to inspect the PDFs manually first, you can keep explaining."
            )
        if snapshot["pending_read_count"] > 0:
            return (
                f"I currently have {snapshot['card_count']} completed reading note card(s) covering {snapshot['card_count']}/{snapshot['primary_parsed_count']} primary parsed papers.\n"
                f"There are still {snapshot['pending_read_count']} parsed paper(s) left to read.\n"
                "Reply `yes` and I will continue reading the remaining parsed papers before moving into assessment."
            )
        if not state["actions"].get("assessment_generated"):
            return (
                "The paper note cards already exist, but there is no paper-grounded assessment yet.\n"
                "Reply `yes` and I will generate the assessment."
            )

    if stage == "assessment":
        assessment_excerpt = _file_excerpt(project_dir / "05_synthesis" / "paper_grounded_assessment.md", limit=1600)
        if assessment_excerpt:
            return (
                "I already made a first literature-grounded judgment from the local papers.\n"
                "At this stage I should extract reusable innovations, ideas, and method pieces from multiple local papers, combine them into one grounded brainstorming seed, and then let you judge whether to keep it.\n"
                "I should not ask you to invent the method from scratch.\n"
                f"{assessment_excerpt}\n\n"
                "Please judge the next grounded brainstorming seed only. If you truly decide to accept it, use `/adopt`; otherwise just tell me what to keep, reject, or refine."
            )
        if snapshot["card_count"] > 0 and not state["actions"].get("assessment_generated"):
            return (
                "We kept the local note cards, but the old synthesis record was cleared by the fresh restart.\n"
                "Reply `yes` or run `/assess`, and I will rebuild a fresh paper-grounded assessment from the preserved reading artifacts before we redo route convergence."
            )
        return (
            "At this point I should do literature-grounded brainstorming from multiple local papers, not ask you to provide a route first.\n"
            "Tell me only what should be kept, rejected, or refined. Only `/adopt` should move the workflow forward."
        )

    if stage == "ideation":
        route_status = _route_refinement_status(project_dir)
        if route_status.get("adopted"):
            return (
                "A grounded route has already been explicitly adopted and frozen into `06_ideation/route_refinement.md`.\n"
                "The next step is to carry that adopted route into the code-blueprint stage rather than continue unconstrained brainstorming."
            )
        return (
            "We are now in iterative route convergence.\n"
            "Each round I should combine transferrable ideas from multiple local papers into one grounded brainstorming proposal, then wait for you to judge it.\n"
            "You do not need to invent a route yourself. You only need to tell me what to keep or reject while I continue brainstorming. If you really want to lock the current route, use `/adopt`."
        )

    if stage == "code":
        return (
            "We are now in iterative code-design convergence.\n"
            "At this stage I should propose one multi-paper-grounded blueprint design round at a time, based on the adopted route and the local papers, instead of asking you to invent modules from scratch.\n"
            "You only need to tell me what to keep, reject, or refine. If you want to freeze the current design into `07_code/code_blueprint.md`, use `/codegen`."
        )

    if stage == "writing":
        packet = writing_packet_status(project_dir)
        packet_path = packet.get("path")
        packet_rel = packet_path.relative_to(project_dir).as_posix() if isinstance(packet_path, Path) else "08_writing/writing_packet.md"
        latest_source = packet.get("latest_source") or "(none)"
        if packet.get("blocked_by_blueprint"):
            return (
                "This support-material stage only starts after the code blueprint is complete.\n"
                + code_stage_gate_message(project_dir)
                + "\nI will not generate or use the writing support packet until `07_code/code_blueprint.md` is ready."
            )
        if packet.get("exists") and not packet.get("stale"):
            return (
                "This stage is for freezing support materials for downstream paper writing, not for drafting the paper itself.\n"
                f"I have already consolidated the core conversations, literature evidence, route decisions, and code blueprint into `{packet_rel}`.\n"
                f"Current packet status: synced. Latest upstream source: {latest_source}.\n"
                "If upstream materials change, I will refresh it automatically. If you want to rebuild it manually, use `/write`.\n"
                "The downstream writing logic should read this packet first instead of relying on the current chat turn."
            )
        return (
            "This stage is for freezing support materials for downstream paper writing, not for drafting the paper itself.\n"
            f"I will consolidate the core conversations, literature evidence, route decisions, and code blueprint into `{packet_rel}`.\n"
            f"The packet is not yet synced to the latest state. Latest upstream source: {latest_source}.\n"
            "I will refresh it automatically before the next answer, or you can trigger it immediately with `/write`."
        )

    return (
        "The project already has enough local material for downstream writing handoff.\n"
        "I will prioritize maintaining the local support packet and evidence inventory instead of asking for more manual input."
    )


def _agent_message(client: OpenAICompatClient, project_dir: Path, state: dict) -> str:
    fallback = _fallback_agent_message(project_dir, state)
    snapshot = _project_snapshot(project_dir)
    stage = state.get("current_stage", "scope")

    if stage in {"acquisition", "reading"} and snapshot["parsed_count"] <= 0:
        return fallback
    if stage in {"assessment", "ideation", "code", "writing"} and snapshot["card_count"] <= 0:
        return fallback
    if stage in {"assessment", "ideation", "code", "writing"} and not snapshot["assessment_ready"]:
        return fallback
    if stage == "writing" and not _code_blueprint_ready(project_dir):
        return fallback

    if not client.available:
        return fallback

    try:
        system_prompt = (
            "You are an academic research copilot operating inside a terminal workflow. "
            "Respond in Chinese. Prefer local evidence over speculation. "
            "If the project only has local note cards or assessments, ground your answer in them and cite local evidence labels or filenames when possible. "
            "Do not claim that a search, download, parsing run, or paper reading has happened unless the local context explicitly shows completed artifacts. "
            "Do not invent candidate papers, retrieval counts, or execution outcomes. "
            "Executable retrieval currently supports IEEE only; do not claim that arXiv, Semantic Scholar, or Crossref were executed unless local artifacts explicitly show it. "
            "If evidence is incomplete, say so directly. "
            "Give the current judgment first, then ask only one most important next-step question."
        )
        if stage == "assessment":
            system_prompt = (
                "You are an academic research copilot operating inside a terminal workflow. "
                "Respond in Chinese. Prefer local evidence over speculation. "
                "This is the synthesis/assessment stage. Your job is not to ask the user to invent a method. "
                "Instead, read the local note cards, the paper-grounded assessment, and the recent dialogue, then do grounded brainstorming. "
                "For this round, extract reusable innovations, ideas, or method components from multiple local papers and combine them into one focused brainstorming proposal for the current project. "
                "Do not center the proposal on only one paper unless the local evidence is genuinely too thin; when the evidence allows it, major points should be supported by multiple local paper labels such as [P03] and [P11]. "
                "Every substantive claim should cite local evidence labels or filenames when possible. "
                "Do not invent datasets, experiment results, retrieval counts, or execution outcomes. "
                "Do not ask the user to supply a method from scratch. "
                "Use a compact structure with: current judgment, cross-paper innovation points, grounded brainstorming proposal, risks/boundaries. "
                "End with exactly one short judgment request that asks the user only what to keep, reject, or refine. "
                "If the user really wants to lock the current route, they must use `/adopt`; ordinary free text should be treated as feedback only."
            )
        elif stage == "ideation":
            system_prompt = (
                "You are an academic research copilot operating inside a terminal workflow. "
                "Respond in Chinese. Prefer local evidence over speculation. "
                "This is the ideation stage. Treat it as iterative grounded brainstorming until the user explicitly adopts a route. "
                "Each round, combine transferrable innovations, ideas, or method pieces from multiple local papers into one concrete route proposal for this project. "
                "Do not keep asking the user to provide the route. The user should only judge the proposal: adopt it, reject it, or keep some parts while you continue. "
                "Use the recent ideation dialogue and feedback to avoid repeating rejected combinations and to preserve parts the user already liked. "
                "Do not center the route on only one paper unless the local evidence is genuinely too thin; when possible, each major bullet should be jointly supported by multiple local paper labels like [P03] and [P11]. "
                "Every substantive claim should cite local evidence labels or filenames when possible. "
                "Do not invent datasets, experiment results, retrieval counts, or execution outcomes. "
                "Use a compact structure with: current convergence status, combined paper ideas, proposed route for this round, what should not be copied directly. "
                "End with exactly one short judgment request asking only what to keep, reject, or refine in this round's proposal. "
                "If the user really wants to lock the current route, they must use `/adopt`; ordinary free text should be treated as feedback only."
            )
        elif stage == "code":
            system_prompt = (
                "You are an academic research copilot operating inside a terminal workflow. "
                "Respond in Chinese. Prefer local evidence over speculation. "
                "This is the code stage. Treat it as iterative blueprint-design convergence until the user explicitly runs `/codegen`. "
                "Use the adopted route, paper-grounded assessment, selected note-card evidence, and recent code-stage feedback as the only design basis. "
                "Do not ask the user to invent modules, losses, or workflows from scratch. "
                "Each round, propose one concrete multi-paper-grounded design slice for the current project, and combine evidence from multiple local papers when possible. "
                "Major design claims should cite local evidence labels like [P03] and [P11] when the provided evidence supports them. "
                "Do not rely only on high-level summaries if layered note-card evidence is available in the context. "
                "Do not invent datasets, experiment results, retrieval counts, or execution outcomes. "
                "Use a compact structure with: current code-design judgment, selected evidence basis, proposed design for this round, risks/tradeoffs. "
                "End with exactly one short judgment request asking only what to keep, reject, or refine. "
                "If the user wants to freeze the current blueprint into `07_code/code_blueprint.md`, they must use `/codegen`; ordinary free text is feedback only."
            )
        elif stage == "writing":
            system_prompt = (
                "You are an academic research copilot operating inside a terminal workflow. "
                "Respond in Chinese. Prefer local evidence over speculation. "
                "Treat the writing stage as support-material consolidation for a downstream paper-writing system, not as paper drafting. "
                "Prioritize summarizing what has already been frozen into local artifacts such as the writing packet, note cards, assessment, route refinement, and code blueprint. "
                "Cite local evidence labels or filenames when possible. "
                "Do not invent execution results or unfrozen claims. "
                "If evidence is incomplete, say so directly. "
                "Do not ask the user a follow-up question unless a truly blocking artifact is still missing."
            )
        response = client.chat(
            system_prompt=system_prompt,
            user_prompt=_context_bundle(project_dir, state),
            temperature=0.2,
            max_tokens=_interactive_max_tokens(),
        )
        if _looks_like_unexecuted_operation_claim(response):
            return (
                fallback
                + "\n\n\u8865\u5145\uff1a\u5982\u679c\u9700\u8981\u6267\u884c\u68c0\u7d22\u3001\u4e0b\u8f7d\u3001\u89e3\u6790\u6216\u603b\u7ed3\uff0c\u6211\u53ea\u4f1a\u5728\u5bf9\u5e94\u547d\u4ee4\u6216 `yes` \u89e6\u53d1\u5e76\u51fa\u73b0\u672c\u5730\u4ea7\u7269\u540e\uff0c\u518d\u786e\u8ba4\u5df2\u7ecf\u5b8c\u6210\u3002"
            )
        return response
    except Exception:
        return fallback


def _continue_agent_message(client: OpenAICompatClient, project_dir: Path, state: dict) -> str:
    previous = _strip_truncation_notice(str(state.get("last_agent_response", "") or ""))
    if not previous:
        return "\u5f53\u524d\u6ca1\u6709\u53ef\u7eed\u5199\u7684\u4e0a\u4e00\u6761\u56de\u7b54\u3002"

    if not client.available:
        return "\u5f53\u524d\u6a21\u578b\u8fde\u63a5\u4e0d\u53ef\u7528\uff0c\u6682\u65f6\u6ca1\u6cd5\u7ee7\u7eed\u7eed\u5199\u4e0a\u4e00\u6761\u56de\u7b54\u3002"

    try:
        response = client.chat(
            system_prompt=(
                "You are continuing your own previous Chinese answer in a terminal workflow. "
                "Continue exactly from where the prior answer was truncated. "
                "Do not restart from the beginning. Do not repeat sections that were already completed. "
                "If evidence is incomplete, say so directly. "
                "Do not claim that a search, download, parsing run, or paper reading has happened unless local context explicitly shows completed artifacts. "
                "If you finish the remainder naturally, stop without adding a new question unless it is necessary."
            ),
            user_prompt=(
                _context_bundle(project_dir, state)
                + "\n\nprevious_partial_answer=\n"
                + previous
                + "\n\nPlease continue from the cutoff point only."
            ),
            temperature=0.2,
            max_tokens=_continue_max_tokens(),
        )
        if _looks_like_unexecuted_operation_claim(response):
            return "\u6211\u4e0d\u80fd\u628a\u8fd8\u6ca1\u771f\u6b63\u6267\u884c\u7684\u68c0\u7d22\u3001\u4e0b\u8f7d\u3001\u89e3\u6790\u6216\u603b\u7ed3\u8bf4\u6210\u5df2\u7ecf\u5b8c\u6210\u3002\u8bf7\u5148\u89e6\u53d1\u5bf9\u5e94\u547d\u4ee4\uff0c\u7b49\u672c\u5730\u4ea7\u7269\u51fa\u73b0\u540e\u6211\u518d\u7ee7\u7eed\u5f80\u4e0b\u5206\u6790\u3002"
        return response
    except Exception:
        return "\u7eed\u5199\u4e0a\u4e00\u6761\u56de\u7b54\u65f6\u51fa\u9519\u4e86\u3002\u4f60\u53ef\u4ee5\u76f4\u63a5\u518d\u95ee\u4e00\u6b21\uff0c\u6211\u4f1a\u57fa\u4e8e\u5f53\u524d\u672c\u5730\u8bc1\u636e\u91cd\u65b0\u56de\u7b54\u3002"


def _run_python_script(script_path: Path, workdir: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=str(workdir),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore",
    )
    output = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
    return proc.returncode, output.strip()


def _run_python_script_live(script_path: Path, workdir: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=str(workdir),
        stdin=None,
        stdout=None,
        stderr=None,
        text=True,
    )
    return proc.returncode, "(live output streamed to terminal)"


def _execute_ieee(project_dir: Path, state: dict) -> None:
    manifest = load_project_manifest(project_dir) or {}
    _refresh_search_runtime(project_dir, manifest)
    _seed_download_registry_from_existing_project(project_dir)
    runner = project_dir / "02_search" / "runtime" / "run_literature_pipeline.py"
    if not runner.exists():
        runner = project_dir / "02_search" / "runtime" / "run_ieee_pipeline.py"
    print(
        "\n[Agent]\n"
        "Launching the literature retrieval bridge now.\n"
        "The preferred runner targets arXiv / Springer; if only the legacy IEEE bridge exists, it will be used as a fallback.\n"
    )
    code, output = _run_python_script_live(runner, runner.parent)
    state["actions"]["ieee_run"] = code == 0
    _append_session(project_dir, "System", f"Retrieval runner exit={code}\n\n{output}")
    _append_stage_note(project_dir, "acquisition", "System", f"Retrieval runner exit={code}\n\n{output}")
    write_text(project_dir / "03_papers" / "metadata" / "literature_run_log.txt", output + "\n")
    batch_summary = _record_ieee_batch(project_dir)
    _update_stage(project_dir, "search", "completed" if code == 0 else "failed")
    print(
        "\n[Agent]\n"
        f"Retrieval run finished with exit={code}.\n"
        f"Batch metadata: total={batch_summary['item_count']}, new={batch_summary['new_entries']}, known={batch_summary['known_entries']}.\n"
        f"Batch file: {batch_summary['batch_path']}\n"
    )


def _execute_mineru(project_dir: Path, state: dict) -> int:
    runner = project_dir / "03_papers" / "runtime" / "run_mineru_pipeline.py"
    print("\n[Agent]\nLaunching the MinerU bridge for incremental PDF parsing.\n")
    code, output = _run_python_script_live(runner, runner.parent)
    parsed_dir = project_dir / "03_papers" / "parsed_markdown"
    parsed_count = _count_files(parsed_dir, {".md", ".txt"})
    sample_files = _sample_files(parsed_dir, {".md", ".txt"}, limit=5)
    state["actions"]["mineru_run"] = code == 0 and parsed_count > 0
    summary_lines = [
        f"MinerU runner exit={code}",
        f"parsed_dir={parsed_dir}",
        f"parsed_count={parsed_count}",
    ]
    if sample_files:
        summary_lines.append("sample_parsed_files=" + ", ".join(sample_files))
    summary_text = "\n".join(summary_lines)
    _append_session(project_dir, "System", summary_text + f"\n\n{output}")
    _append_stage_note(project_dir, "reading", "System", summary_text + f"\n\n{output}")
    write_text(project_dir / "03_papers" / "runtime" / "mineru_run_log.txt", output + "\n")
    _update_stage(project_dir, "acquisition", "completed" if code == 0 else "failed")
    if code == 0 and parsed_count > 0:
        samples = "\n".join(f"- {item}" for item in sample_files) if sample_files else "- (no sample names)"
        print(
            "\n[Agent]\n"
            f"MinerU finished with exit={code}.\n"
            f"Parsed files detected: {parsed_count} under {parsed_dir}\n"
            f"Sample outputs:\n{samples}\n"
        )
    elif code == 0:
        print(
            "\n[Agent]\n"
            f"MinerU exited with code {code}, but no parsed markdown was detected yet.\n"
            f"Checked directory: {parsed_dir}\n"
            "Please inspect the MinerU log and output folder before moving to summarization.\n"
        )
    else:
        print(f"\n[Agent]\nMinerU failed with exit={code}.\n")
    return parsed_count


def _auto_continue_after_mineru(project_dir: Path, state: dict, client: OpenAICompatClient) -> bool:
    snapshot = _project_snapshot(project_dir)
    if snapshot["parsed_count"] <= 0 or snapshot["pending_read_count"] <= 0:
        return False

    print(
        "\n[Agent]\n"
        "MinerU produced parsed text and there are still unread parsed papers.\n"
        "I will continue with `/summarize` automatically.\n"
    )
    _execute_summarize(project_dir, state, client)
    return True


def _execute_summarize(project_dir: Path, state: dict, client: OpenAICompatClient) -> None:
    def progress(message: str) -> None:
        print(message, flush=True)

    print(
        "\n[Agent]\n"
        "Starting paper summarization now.\n"
        "I will turn parsed markdown into note cards, a digest, and a paper-grounded assessment when possible.\n"
    )
    count, digest_path = summarize_parsed_papers(project_dir, client=client, progress=progress)
    snapshot_after_reading = _project_snapshot(project_dir)
    assessment_path = None
    if count > 0 and snapshot_after_reading["pending_read_count"] <= 0:
        assessment_path = build_paper_grounded_assessment(project_dir, client=client, progress=progress)
    state["actions"]["papers_summarized"] = count > 0
    state["actions"]["assessment_generated"] = assessment_path is not None and assessment_path.exists()
    _append_session(
        project_dir,
        "System",
        (
            f"Reading coverage now includes {count}/{snapshot_after_reading['primary_parsed_count']} primary parsed papers. "
            f"Pending={snapshot_after_reading['pending_read_count']}. "
            f"Assessment={assessment_path if assessment_path else '(not generated yet)'}"
        ),
    )
    _append_stage_note(
        project_dir,
        "reading",
        "System",
        (
            f"Reading coverage now includes {count}/{snapshot_after_reading['primary_parsed_count']} primary parsed papers.\n"
            f"Pending: {snapshot_after_reading['pending_read_count']}\n"
            f"Digest: {digest_path}\n"
            f"Assessment: {assessment_path}"
        ),
    )
    if count > 0 and snapshot_after_reading["pending_read_count"] <= 0:
        _update_stage(project_dir, "reading", "completed")
    elif count > 0:
        _update_stage(project_dir, "reading", "in_progress")
    else:
        _update_stage(project_dir, "reading", "pending")
    if assessment_path and assessment_path.exists():
        _update_stage(project_dir, "assessment", "ready")
    print(
        "\n[Agent]\n"
        f"Reading coverage now includes {count}/{snapshot_after_reading['primary_parsed_count']} primary parsed paper(s). Pending: {snapshot_after_reading['pending_read_count']}\n"
        f"Digest path: {digest_path}\n"
        f"Assessment path: {assessment_path if assessment_path else '(not generated yet)'}\n"
    )


def _execute_assessment(project_dir: Path, state: dict, client: OpenAICompatClient) -> None:
    assessment_path = build_paper_grounded_assessment(project_dir, client=client)
    state["actions"]["assessment_generated"] = assessment_path is not None and assessment_path.exists()
    _append_session(project_dir, "System", f"Assessment regenerated: {assessment_path}")
    _append_stage_note(project_dir, "assessment", "System", f"Assessment regenerated: {assessment_path}")
    _update_stage(project_dir, "assessment", "ready" if assessment_path else "pending")
    print(f"\n[Agent]\n\u6587\u732e\u5224\u65ad\u5df2\u66f4\u65b0: {assessment_path if assessment_path else '(not generated)'}\n")


def _execute_codegen(project_dir: Path, state: dict, client: OpenAICompatClient) -> None:
    out_path, truncated = build_code_blueprint(project_dir, client=client)
    status = code_blueprint_status(project_dir)
    ready = bool(status.get("ready")) and not truncated
    state["current_stage"] = "code"
    state["actions"]["code_blueprint_generated"] = ready
    state["last_agent_stage"] = "code"
    state["last_agent_response"] = TRUNCATION_NOTICE if truncated else ""
    state["continuation_pending"] = truncated
    state["continuation_mode"] = "code_blueprint" if truncated else ""
    _append_session(
        project_dir,
        "System",
        (
            f"Code blueprint generated: {out_path} | ready={status.get('ready')} "
            f"| truncated={truncated} | missing={status.get('missing_sections', [])} "
            f"| incomplete={status.get('incomplete_sections', [])}"
        ),
    )
    _append_stage_note(
        project_dir,
        "code",
        "System",
        (
            f"Code blueprint generated: {out_path}\n"
            f"ready={status.get('ready')}\n"
            f"truncated={truncated}\n"
            f"missing={status.get('missing_sections', [])}\n"
            f"incomplete={status.get('incomplete_sections', [])}"
        ),
    )
    _update_stage(project_dir, "code", "ready" if ready else "in_progress")
    if truncated:
        print(
            "\n[Agent]\n"
            f"代码蓝图因长度上限被截断，当前已先写入未截断部分: {out_path}\n"
            "现在可以直接输入“继续”，我会在当前 `code_blueprint.md` 基础上往下接；不会自动跳到 writing。\n"
        )
    elif ready:
        print(
            "\n[Agent]\n"
            f"结构化代码蓝图已生成: {out_path}\n"
            "当前仍停留在 code 阶段。你可以继续提修改意见，或在满意时输入 `/next` 进入 writing。\n"
        )
    else:
        print(
            "\n[Agent]\n"
            + code_stage_gate_message(project_dir)
            + "\n"
        )


def _continue_codegen(project_dir: Path, state: dict, client: OpenAICompatClient) -> None:
    try:
        out_path, truncated = continue_code_blueprint(project_dir, client=client)
    except RuntimeError as exc:
        print(f"\n[Agent]\n{exc}\n")
        return

    status = code_blueprint_status(project_dir)
    ready = bool(status.get("ready")) and not truncated
    state["current_stage"] = "code"
    state["actions"]["code_blueprint_generated"] = ready
    state["last_agent_stage"] = "code"
    state["last_agent_response"] = TRUNCATION_NOTICE if truncated else ""
    state["continuation_pending"] = truncated
    state["continuation_mode"] = "code_blueprint" if truncated else ""
    _append_session(
        project_dir,
        "System",
        (
            f"Code blueprint continued: {out_path} | ready={status.get('ready')} "
            f"| truncated={truncated} | missing={status.get('missing_sections', [])} "
            f"| incomplete={status.get('incomplete_sections', [])}"
        ),
    )
    _append_stage_note(
        project_dir,
        "code",
        "System",
        (
            f"Code blueprint continued: {out_path}\n"
            f"ready={status.get('ready')}\n"
            f"truncated={truncated}\n"
            f"missing={status.get('missing_sections', [])}\n"
            f"incomplete={status.get('incomplete_sections', [])}"
        ),
    )
    _update_stage(project_dir, "code", "ready" if ready else "in_progress")
    if truncated:
        print(
            "\n[Agent]\n"
            f"代码蓝图已继续补写，但这轮仍然被截断: {out_path}\n"
            "可以再次直接输入“继续”，我会继续在当前文件基础上往下接。\n"
        )
    elif ready:
        print(
            "\n[Agent]\n"
            f"代码蓝图已续写完成: {out_path}\n"
            "当前仍停留在 code 阶段。你可以继续提修改意见，或在满意时输入 `/next` 进入 writing。\n"
        )
    else:
        print(
            "\n[Agent]\n"
            + code_stage_gate_message(project_dir)
            + "\n"
        )


def _execute_write(project_dir: Path, state: dict, client: OpenAICompatClient) -> None:
    if not _code_blueprint_ready(project_dir):
        print("\n[Agent]\n" + code_stage_gate_message(project_dir) + "\n")
        return

    previous_status = writing_packet_status(project_dir)
    try:
        out_path = build_writing_packet(project_dir, client=client)
    except RuntimeError as exc:
        print(f"\n[Agent]\n{exc}\n")
        return
    state["actions"]["writing_packet_generated"] = True
    state["actions"]["writing_packet_generated"] = True
    latest_source = previous_status.get("latest_source") or "(none)"
    action = "refreshed" if previous_status.get("exists") else "generated"
    _append_session(project_dir, "System", f"Writing support packet {action}: {out_path} | latest_source={latest_source}")
    _append_stage_note(project_dir, "writing", "System", f"Writing support packet {action}: {out_path} | latest_source={latest_source}")
    _update_stage(project_dir, "writing", "completed")
    print(f"\n[Agent]\nWriting support packet updated: {out_path}\n")


def _auto_refresh_writing_packet(project_dir: Path, state: dict, client: OpenAICompatClient) -> None:
    if state.get("current_stage") != "writing":
        return
    if not _code_blueprint_ready(project_dir):
        return

    packet_status = writing_packet_status(project_dir)
    needs_refresh = (
        not packet_status.get("exists")
        or bool(packet_status.get("stale"))
        or not bool(state.get("actions", {}).get("writing_packet_generated"))
    )
    if not needs_refresh:
        _update_stage(project_dir, "writing", "completed")
        return

    try:
        out_path = build_writing_packet(project_dir, client=client)
    except RuntimeError:
        return
    state["actions"]["writing_packet_generated"] = True
    latest_source = packet_status.get("latest_source") or "(none)"
    action = "auto-refreshed" if packet_status.get("exists") else "auto-generated"
    _append_session(project_dir, "System", f"Writing support packet {action}: {out_path} | latest_source={latest_source}")
    _append_stage_note(project_dir, "writing", "System", f"Writing support packet {action}: {out_path} | latest_source={latest_source}")
    _update_stage(project_dir, "writing", "completed")
    print(f"\n[Agent]\nWriting support packet auto-updated: {out_path}\n")


def _show_help() -> str:
    return (
        "Available commands:\n"
        "/help        Show command help\n"
        "/status      Show current stage and local artifact status\n"
        "/run_ieee    Compatibility alias for /run_retrieve\n"
        "/run_retrieve Run the arXiv / Springer retrieval bridge\n"
        "/run_mineru  Run the PDF parsing bridge\n"
        "/summarize   Continue generating remaining paper note cards and the reading digest; assess once reading is complete\n"
        "/assess      Regenerate the paper-grounded assessment\n"
        "/adopt       Explicitly adopt the current grounded route and freeze it into route_refinement.md\n"
        "/codegen     Rebuild the structured code blueprint\n"
        "/write       Refresh the paper-writing support packet after the code blueprint is ready\n"
        "/next        Move to the next stage when prerequisites are met\n"
        "/exit        End the current session\n\n"
        "Tip: in acquisition/reading stages, replying `yes` can also trigger the next step. "
        "In assessment/ideation, only `/adopt` will freeze the current grounded route and move on. "
        "In code, only `/codegen` will freeze the current blueprint."
    )


def _session_log_exists(project_dir: Path) -> bool:
    path = project_dir / "09_session" / "session_log.md"
    return path.exists() and bool(path.read_text(encoding="utf-8", errors="ignore").strip())


def _capture_console_output(func) -> tuple[object | None, str]:
    buffer = io.StringIO()
    result: object | None = None
    with contextlib.redirect_stdout(buffer):
        result = func()
    return result, buffer.getvalue()


def _normalize_console_output(text: str) -> str:
    clean = str(text or "").replace("\r\n", "\n").replace("\r", "\n")
    clean = clean.replace("[Agent]\n", "").replace("[Agent]", "")
    clean = re.sub(r"\n{3,}", "\n\n", clean)
    return clean.strip()


def _prepare_runtime_for_streamlit(root: Path, project_dir: Path) -> tuple[OpenAICompatClient, dict]:
    settings = load_settings(root=root)
    client = OpenAICompatClient.from_runtime(root, settings)
    _sync_project_manifest(project_dir, settings)
    state = _load_session_state(project_dir)
    _sync_state_with_files(project_dir, state)
    return client, state


def ensure_streamlit_session(root: Path, project_dir: Path) -> list[str]:
    client, state = _prepare_runtime_for_streamlit(root, project_dir)
    outputs: list[str] = []

    if not _session_log_exists(project_dir):
        _, maintenance_output = _capture_console_output(lambda: _advance_stage_if_ready(project_dir, state))
        maintenance_text = _normalize_console_output(maintenance_output)
        if maintenance_text:
            outputs.append(maintenance_text)

        _, refresh_output = _capture_console_output(lambda: _auto_refresh_writing_packet(project_dir, state, client))
        refresh_text = _normalize_console_output(refresh_output)
        if refresh_text:
            outputs.append(refresh_text)

        if not state.pop("suppress_next_agent_turn", False):
            agent_text = _agent_message(client, project_dir, state)
            state["last_agent_response"] = agent_text
            state["last_agent_stage"] = state["current_stage"]
            state["continuation_pending"] = TRUNCATION_NOTICE in agent_text
            state["continuation_mode"] = "agent_message" if state["continuation_pending"] else ""
            _append_session(project_dir, "Agent", agent_text)
            _append_stage_note(project_dir, state["current_stage"], "Agent", agent_text)
            outputs.append(agent_text)

    _save_session_state(project_dir, state)
    return outputs


def process_streamlit_turn(root: Path, project_dir: Path, user_text: str) -> list[str]:
    client, state = _prepare_runtime_for_streamlit(root, project_dir)
    outputs: list[str] = []
    user_text = str(user_text or "").strip()
    if not user_text:
        return outputs

    state["last_user_text"] = user_text

    if user_text == "/exit":
        _append_session(project_dir, "User", "/exit")
        _save_session_state(project_dir, state)
        return [f"本轮交互结束。项目目录：{project_dir}"]

    if user_text.startswith("/"):
        handled = False

        def _run_command() -> bool:
            nonlocal handled
            handled = _handle_command(project_dir, state, client, user_text)
            return handled

        _, command_output = _capture_console_output(_run_command)
        command_text = _normalize_console_output(command_output)
        if handled:
            state["suppress_next_agent_turn"] = False
            _save_session_state(project_dir, state)
            if command_text:
                outputs.append(command_text)
            return outputs
        _save_session_state(project_dir, state)
        return [command_text or "未知命令，输入 /help 查看支持的命令。"]

    if _is_continue_request(user_text) and state.get("continuation_pending"):
        stage_for_continue = state.get("last_agent_stage", state["current_stage"])
        _append_session(project_dir, "User", user_text)
        _append_stage_note(project_dir, stage_for_continue, "User", user_text)
        if state.get("continuation_mode") == "code_blueprint":
            _, continuation_output = _capture_console_output(lambda: _continue_codegen(project_dir, state, client))
            continuation_text = _normalize_console_output(continuation_output)
            state["suppress_next_agent_turn"] = False
            _save_session_state(project_dir, state)
            if continuation_text:
                outputs.append(continuation_text)
            return outputs

        continuation_text = _continue_agent_message(client, project_dir, state)
        state["last_agent_response"] = continuation_text
        state["last_agent_stage"] = stage_for_continue
        state["continuation_pending"] = TRUNCATION_NOTICE in continuation_text
        state["continuation_mode"] = "agent_message" if state["continuation_pending"] else ""
        state["suppress_next_agent_turn"] = False
        _append_session(project_dir, "Agent", continuation_text)
        _append_stage_note(project_dir, stage_for_continue, "Agent", continuation_text)
        _save_session_state(project_dir, state)
        return [continuation_text]

    state["continuation_pending"] = False
    state["continuation_mode"] = ""

    shortcut_stage = state["current_stage"]

    shortcut_handled = False

    def _run_shortcut() -> bool:
        nonlocal shortcut_handled
        shortcut_handled = _handle_stage_shortcut(project_dir, state, client, user_text)
        return shortcut_handled

    _, shortcut_output = _capture_console_output(_run_shortcut)
    shortcut_text = _normalize_console_output(shortcut_output)
    if shortcut_handled:
        _append_session(project_dir, "User", user_text)
        _append_stage_note(project_dir, shortcut_stage, "User", user_text)
        state["suppress_next_agent_turn"] = False
        _save_session_state(project_dir, state)
        if shortcut_text:
            outputs.append(shortcut_text)
        return outputs

    _append_session(project_dir, "User", user_text)
    _append_stage_note(project_dir, state["current_stage"], "User", user_text)

    followup_handled = False

    def _run_followup() -> bool:
        nonlocal followup_handled
        followup_handled = _handle_followup_search_request(project_dir, state, client, user_text)
        return followup_handled

    _, followup_output = _capture_console_output(_run_followup)
    followup_text = _normalize_console_output(followup_output)
    if followup_handled:
        state["suppress_next_agent_turn"] = False
        _save_session_state(project_dir, state)
        if followup_text:
            outputs.append(followup_text)
        return outputs

    stage = state["current_stage"]
    state["total_rounds"] += 1
    state["stage_rounds"][stage] = state["stage_rounds"].get(stage, 0) + 1

    if stage == "scope":
        _write_scope_notes(project_dir, user_text)
        _update_search_plan_from_feedback(project_dir, user_text, stage="scope", client=client)
        _update_stage(project_dir, stage, "in_progress")
    elif stage == "search":
        _write_search_notes(project_dir, user_text)
        _update_search_plan_from_feedback(project_dir, user_text, stage="search", client=client)
        _update_stage(project_dir, stage, "in_progress")
    elif stage == "assessment":
        _write_assessment_feedback(project_dir, user_text)
        _update_stage(project_dir, stage, "in_progress")
    elif stage == "ideation":
        _write_ideation_summary(project_dir, user_text)
        _update_stage(project_dir, stage, "in_progress")
    elif stage == "code":
        _write_code_notes(project_dir, user_text)
        _update_stage(project_dir, stage, "in_progress")
    elif stage == "writing":
        _append_stage_note(project_dir, "writing", "User", user_text)
        state["actions"]["writing_packet_generated"] = False

    _, maintenance_output = _capture_console_output(lambda: _advance_stage_if_ready(project_dir, state))
    maintenance_text = _normalize_console_output(maintenance_output)
    if maintenance_text:
        outputs.append(maintenance_text)

    _, refresh_output = _capture_console_output(lambda: _auto_refresh_writing_packet(project_dir, state, client))
    refresh_text = _normalize_console_output(refresh_output)
    if refresh_text:
        outputs.append(refresh_text)

    if not state.pop("suppress_next_agent_turn", False):
        agent_text = _agent_message(client, project_dir, state)
        state["last_agent_response"] = agent_text
        state["last_agent_stage"] = state["current_stage"]
        state["continuation_pending"] = TRUNCATION_NOTICE in agent_text
        state["continuation_mode"] = "agent_message" if state["continuation_pending"] else ""
        _append_session(project_dir, "Agent", agent_text)
        _append_stage_note(project_dir, state["current_stage"], "Agent", agent_text)
        outputs.append(agent_text)

    _save_session_state(project_dir, state)
    return outputs


def _manual_next_message(project_dir: Path, state: dict) -> str | None:
    snapshot = _project_snapshot(project_dir)
    stage = state["current_stage"]

    if stage == "acquisition" and snapshot["pdf_count"] == 0 and snapshot["parsed_count"] == 0:
        return "还没有本地论文。先执行 `/run_ieee` 或 `/run_retrieve`，或者直接回复 `yes` 开始下载。"
    if stage == "reading" and snapshot["parsed_count"] == 0:
        return "还没有解析文本。先执行 `/run_mineru`，或者直接回复 `yes` 开始解析 PDF。"
    if stage == "reading" and snapshot["pending_read_count"] > 0:
        return "还有已解析但未读完的论文。先执行 `/summarize`，或者直接回复 `yes` 继续补齐剩余论文卡片。"
    if stage == "assessment" and state["stage_rounds"].get("assessment", 0) <= 0:
        return "先看一轮 paper-grounded assessment，再决定保留哪条研究路线。"
    if stage == "ideation" and not state.get("actions", {}).get("route_adopted"):
        return "还没有明确采纳一条 grounded research route。请继续给我改进意见，或在你真的决定采用当前方案时输入 `/adopt`。"
    if stage == "code" and not _code_blueprint_ready(project_dir):
        return "还没有冻结 code blueprint。请继续判断我提出的设计收敛方案，或在满意时输入 `/codegen`。"
    return None


def _handle_route_adoption(
    project_dir: Path,
    state: dict,
    client: OpenAICompatClient,
    adoption_note: str,
) -> bool:
    stage = str(state.get("current_stage") or "")
    if stage not in {"assessment", "ideation"}:
        return False

    out_path = _freeze_accepted_route(project_dir, state, client, adoption_note)
    state["actions"]["route_adopted"] = True
    state["current_stage"] = "code"
    _append_session(project_dir, "System", f"Grounded research route adopted and frozen: {out_path}")
    _append_stage_note(project_dir, stage, "System", f"Grounded research route adopted and frozen: {out_path}")
    _update_stage(project_dir, "assessment", "completed")
    _update_stage(project_dir, "ideation", "completed")
    _update_stage(project_dir, "code", "ready")
    print(
        "\n[Agent]\n"
        f"已冻结你采纳的 research route: {out_path}\n"
        "下一轮将进入 code 阶段，把这条已采纳路线收成代码蓝图。\n"
    )
    return True


def _handle_command(project_dir: Path, state: dict, client: OpenAICompatClient, command: str) -> bool:
    snapshot = _project_snapshot(project_dir)
    blueprint = code_blueprint_status(project_dir)

    if command == "/help":
        print("\n[Agent]\n" + _show_help() + "\n")
        return True

    if command == "/status":
        packet = writing_packet_status(project_dir)
        route = _route_refinement_status(project_dir)
        print(
            "\n[Agent]\n"
            f"current_stage={state['current_stage']}\n"
            f"pdf_count={snapshot['pdf_count']}\n"
            f"parsed_count={snapshot['parsed_count']}\n"
            f"primary_parsed_count={snapshot['primary_parsed_count']}\n"
            f"card_count={snapshot['card_count']}\n"
            f"pending_read_count={snapshot['pending_read_count']}\n"
            f"assessment_ready={snapshot['assessment_ready']}\n"
            f"route_refinement_exists={route.get('exists')}\n"
            f"route_refinement_adopted={route.get('adopted')}\n"
            f"code_blueprint_ready={blueprint['ready']}\n"
            f"writing_packet_exists={packet.get('exists')}\n"
            f"writing_packet_stale={packet.get('stale')}\n"
            f"writing_packet_blocked_by_blueprint={packet.get('blocked_by_blueprint')}\n"
            f"writing_packet_latest_source={packet.get('latest_source', '')}\n"
        )
        return True

    if command in {"/run_ieee", "/run_retrieve"}:
        _execute_ieee(project_dir, state)
        _advance_stage_if_ready(project_dir, state)
        return True

    if command == "/run_mineru":
        _execute_mineru(project_dir, state)
        _auto_continue_after_mineru(project_dir, state, client)
        _advance_stage_if_ready(project_dir, state)
        return True

    if command == "/summarize":
        _execute_summarize(project_dir, state, client)
        _advance_stage_if_ready(project_dir, state)
        return True

    if command == "/assess":
        _execute_assessment(project_dir, state, client)
        _advance_stage_if_ready(project_dir, state)
        return True

    if command == "/adopt" or command.startswith("/adopt "):
        if state["current_stage"] not in {"assessment", "ideation"}:
            print("\n[Agent]\n`/adopt` 只在 assessment 或 ideation 阶段可用。\n")
            return True
        adoption_note = command[len("/adopt") :].strip() or "User explicitly adopted the current grounded route via /adopt."
        _handle_route_adoption(project_dir, state, client, adoption_note)
        return True

    if command == "/codegen":
        _execute_codegen(project_dir, state, client)
        return True

    if command == "/write":
        _execute_write(project_dir, state, client)
        return True

    if command == "/next":
        block_message = _manual_next_message(project_dir, state)
        if block_message:
            print(f"\n[Agent]\n{block_message}\n")
            return True

        idx = STAGE_ORDER.index(state["current_stage"])
        if idx < len(STAGE_ORDER) - 1:
            state["current_stage"] = STAGE_ORDER[idx + 1]
            print(f"\n[Agent]\nSwitched to stage: {state['current_stage']}\n")
        else:
            print("\n[Agent]\nAlready at the final stage.\n")
        return True

    return False


def _is_yes(text: str) -> bool:
    normalized = text.strip().lower()
    if normalized in YES_ANSWERS:
        return True
    yes_fragments = ["?", "??", "??", "??", "??", "??", "?"]
    return any(fragment in text for fragment in yes_fragments)


def _is_search_intent(text: str) -> bool:
    stripped = text.strip()
    if not stripped:
        return False

    lowered = stripped.lower()
    explicit_phrases = [
        "补充搜索",
        "补充检索",
        "继续检索",
        "继续搜索",
        "重新检索",
        "重新搜索",
        "再搜",
        "再检索",
        "查论文",
        "找论文",
        "查找论文",
        "补充文献",
        "追加文献",
        "搜论文",
        "搜几篇",
        "再找几篇",
        "再查几篇",
        "find papers",
        "search again",
        "search more",
        "look up papers",
        "retrieve papers",
        "retrieve more",
    ]
    if any(phrase in stripped or phrase in lowered for phrase in explicit_phrases):
        return True

    patterns = [
        r"(补充|继续|重新|再次|再)\s*(搜索|检索|搜)",
        r"(查|找)\s*(论文|文献)",
        r"(补充|追加)\s*(论文|文献)",
        r"(搜索|检索|搜).{0,8}(论文|文献)",
        r"(论文|文献).{0,8}(搜索|检索|补充|追加|查找|再搜|再查)",
        r"\b(search|lookup|retrieve)\b.{0,20}\b(paper|papers|literature)\b",
        r"\bfind\b.{0,20}\bpapers\b",
    ]
    return any(re.search(pattern, stripped, flags=re.IGNORECASE) for pattern in patterns)


def _handle_followup_search_request(
    project_dir: Path,
    state: dict,
    client: OpenAICompatClient,
    user_text: str,
) -> bool:
    if state["current_stage"] not in {"assessment", "ideation", "code", "writing"}:
        return False
    if not _is_search_intent(user_text):
        return False

    _write_search_notes(project_dir, user_text)
    _append_named_note(
        project_dir / "02_search" / "followup_search_requests.md",
        "Follow-up Search Request",
        user_text,
        "Follow-up Search Requests",
    )
    _update_search_plan_from_feedback(project_dir, user_text, stage="search_followup", client=client)
    state["current_stage"] = "acquisition"
    _append_session(project_dir, "System", "Follow-up search requested; search plan refreshed and the arXiv / Springer retrieval runner started.")
    print(
        "\n[Agent]\n"
        "I captured your follow-up search request, refreshed the search plan, and will run the arXiv / Springer retrieval step again.\n"
        "This may add new metadata or PDFs on top of the current project state.\n"
    )
    _execute_ieee(project_dir, state)
    _advance_stage_if_ready(project_dir, state)
    return True


def _handle_stage_shortcut(project_dir: Path, state: dict, client: OpenAICompatClient, user_text: str) -> bool:
    if not _is_yes(user_text):
        return False

    snapshot = _project_snapshot(project_dir)
    stage = state["current_stage"]

    if stage == "acquisition" and snapshot["pdf_count"] == 0 and snapshot["parsed_count"] == 0:
        _execute_ieee(project_dir, state)
        _advance_stage_if_ready(project_dir, state)
        return True

    if stage == "reading" and snapshot["parsed_count"] == 0 and snapshot["pdf_count"] > 0:
        _execute_mineru(project_dir, state)
        _auto_continue_after_mineru(project_dir, state, client)
        _advance_stage_if_ready(project_dir, state)
        return True

    if stage == "reading" and snapshot["parsed_count"] > 0 and snapshot["pending_read_count"] > 0:
        _execute_summarize(project_dir, state, client)
        _advance_stage_if_ready(project_dir, state)
        return True

    if (
        stage == "reading"
        and snapshot["card_count"] > 0
        and snapshot["pending_read_count"] <= 0
        and not state["actions"].get("assessment_generated")
    ):
        _execute_assessment(project_dir, state, client)
        _advance_stage_if_ready(project_dir, state)
        return True

    if (
        stage == "assessment"
        and snapshot["card_count"] > 0
        and snapshot["pending_read_count"] <= 0
        and not state["actions"].get("assessment_generated")
    ):
        _execute_assessment(project_dir, state, client)
        _advance_stage_if_ready(project_dir, state)
        return True

    if stage == "writing":
        _execute_write(project_dir, state, client)
        return True

    return False


def _load_or_create_project(
    root: Path,
    brief_path: Path | None,
    project_path: Path | None,
    settings: AgentSettings,
    client: OpenAICompatClient | None = None,
) -> Path:
    if project_path:
        return project_path.resolve()

    if brief_path:
        brief = parse_research_brief(brief_path.resolve())
    else:
        brief = ResearchBrief(
            project_name=_prompt("Project name / project_name", "interactive-research-project"),
            domain=_prompt("Domain / domain"),
            problem_statement=_prompt("Problem statement / problem_statement"),
            initial_idea=_prompt("Initial idea / initial_idea"),
            desired_outcomes=_prompt_list("Desired outcomes / desired_outcomes"),
            keywords_positive=_prompt_list("Positive keywords / keywords_positive"),
            keywords_negative=_prompt_list("Negative keywords / keywords_negative"),
            candidate_methods=_prompt_list("Candidate methods / candidate_methods"),
            available_assets=_prompt_list("Available assets / available_assets"),
            preferred_venues=_prompt_list("Preferred venues / preferred_venues"),
            evaluation_targets=_prompt_list("Evaluation targets / evaluation_targets"),
            questions_for_agent=_prompt_list("Questions for agent / questions_for_agent"),
            writing_goal=_prompt("Writing goal / writing_goal", "Draft a research-ready technical report"),
        )

    search_plan = build_search_plan(brief, settings, client=client)
    source_brief_path = brief_path.resolve() if brief_path else None
    return bootstrap_project(root, brief, search_plan, settings, source_brief_path=source_brief_path)


def run_interactive_session(
    root: Path,
    brief_path: Path | None = None,
    project_path: Path | None = None,
    fresh: bool = False,
) -> Path:
    settings = load_settings(root=root)
    client = OpenAICompatClient.from_runtime(root, settings)
    project_dir = _load_or_create_project(root, brief_path, project_path, settings=settings, client=client)
    _sync_project_manifest(project_dir, settings)
    existing_state = _load_session_state(project_dir)
    fresh_reset: dict[str, object] | None = None
    if fresh:
        fresh_reset = _fresh_reset_project(project_dir)
        state = _reset_session_state(
            project_dir,
            client=client,
            start_stage=str(fresh_reset["start_stage"]),
            stage_status_override=dict(fresh_reset["stage_status"]),
            reset_note=str(fresh_reset["log_message"]),
        )
    else:
        state = existing_state
    _sync_state_with_files(project_dir, state)

    if fresh:
        fresh_snapshot = dict(fresh_reset.get("snapshot", {}) or {}) if fresh_reset else {}
        print(
            "[Agent]\n"
            "已按 `--fresh` 重置当前项目会话。\n"
            f"已保留论文资产：pdf={fresh_snapshot.get('pdf_count', 0)}, "
            f"parsed={fresh_snapshot.get('parsed_count', 0)}, "
            f"cards={fresh_snapshot.get('card_count', 0)}。\n"
            f"已清空旧会话与后续阶段记录 {fresh_reset.get('removed_count', 0) if fresh_reset else 0} 项，"
            f"当前将从阶段 `{state.get('current_stage', 'scope')}` 继续。\n"
            "输入 /help 查看可用命令。\n"
        )
    else:
        print("[Agent]\n已进入交互式研究会话。输入 /help 查看可用命令。\n")
        if existing_state.get("total_rounds", 0) > 0:
            print(
                "[Agent]\n"
                f"检测到这是一个已有会话，当前将从阶段 `{existing_state.get('current_stage', 'scope')}` 继续。\n"
                "如果你想从头开始，请重新运行并加上 `--fresh`。\n"
            )

    while True:
        _advance_stage_if_ready(project_dir, state)
        _auto_refresh_writing_packet(project_dir, state, client)
        _save_session_state(project_dir, state)

        if not state.pop("suppress_next_agent_turn", False):
            agent_text = _agent_message(client, project_dir, state)
            state["last_agent_response"] = agent_text
            state["last_agent_stage"] = state["current_stage"]
            state["continuation_pending"] = TRUNCATION_NOTICE in agent_text
            state["continuation_mode"] = "agent_message" if state["continuation_pending"] else ""
            _save_session_state(project_dir, state)

            print("\n[Agent]\n" + agent_text + "\n")
            _append_session(project_dir, "Agent", agent_text)
            _append_stage_note(project_dir, state["current_stage"], "Agent", agent_text)
        else:
            _save_session_state(project_dir, state)

        user_text = input("[You]\n> ").strip()
        if not user_text:
            continue

        state["last_user_text"] = user_text

        if user_text == "/exit":
            _append_session(project_dir, "User", "/exit")
            _save_session_state(project_dir, state)
            print(f"\n[Agent]\n本轮交互结束。项目目录: {project_dir}\n")
            return project_dir

        if user_text.startswith("/"):
            handled = _handle_command(project_dir, state, client, user_text)
            if handled:
                state["suppress_next_agent_turn"] = True
            _save_session_state(project_dir, state)
            if handled:
                continue
            print("\n[Agent]\n未知命令，输入 /help 查看支持的命令。\n")
            continue

        if _is_continue_request(user_text) and state.get("continuation_pending"):
            stage_for_continue = state.get("last_agent_stage", state["current_stage"])
            _append_session(project_dir, "User", user_text)
            _append_stage_note(project_dir, stage_for_continue, "User", user_text)
            if state.get("continuation_mode") == "code_blueprint":
                _continue_codegen(project_dir, state, client)
                state["suppress_next_agent_turn"] = True
                _save_session_state(project_dir, state)
                continue
            continuation_text = _continue_agent_message(client, project_dir, state)
            state["last_agent_response"] = continuation_text
            state["last_agent_stage"] = stage_for_continue
            state["continuation_pending"] = TRUNCATION_NOTICE in continuation_text
            state["continuation_mode"] = "agent_message" if state["continuation_pending"] else ""
            state["suppress_next_agent_turn"] = True
            _save_session_state(project_dir, state)
            print("\n[Agent]\n" + continuation_text + "\n")
            _append_session(project_dir, "Agent", continuation_text)
            _append_stage_note(project_dir, stage_for_continue, "Agent", continuation_text)
            continue

        state["continuation_pending"] = False
        state["continuation_mode"] = ""

        shortcut_stage = state["current_stage"]
        if _handle_stage_shortcut(project_dir, state, client, user_text):
            _append_session(project_dir, "User", user_text)
            _append_stage_note(project_dir, shortcut_stage, "User", user_text)
            state["suppress_next_agent_turn"] = True
            _save_session_state(project_dir, state)
            continue

        _append_session(project_dir, "User", user_text)
        _append_stage_note(project_dir, state["current_stage"], "User", user_text)

        if _handle_followup_search_request(project_dir, state, client, user_text):
            state["suppress_next_agent_turn"] = True
            _save_session_state(project_dir, state)
            continue

        stage = state["current_stage"]
        state["total_rounds"] += 1
        state["stage_rounds"][stage] = state["stage_rounds"].get(stage, 0) + 1

        if stage == "scope":
            _write_scope_notes(project_dir, user_text)
            _update_search_plan_from_feedback(project_dir, user_text, stage="scope", client=client)
            _update_stage(project_dir, stage, "in_progress")
        elif stage == "search":
            _write_search_notes(project_dir, user_text)
            _update_search_plan_from_feedback(project_dir, user_text, stage="search", client=client)
            _update_stage(project_dir, stage, "in_progress")
        elif stage == "assessment":
            _write_assessment_feedback(project_dir, user_text)
            _update_stage(project_dir, stage, "in_progress")
        elif stage == "ideation":
            _write_ideation_summary(project_dir, user_text)
            _update_stage(project_dir, stage, "in_progress")
        elif stage == "code":
            _write_code_notes(project_dir, user_text)
            _update_stage(project_dir, stage, "in_progress")
        elif stage == "writing":
            _append_stage_note(project_dir, "writing", "User", user_text)
            state["actions"]["writing_packet_generated"] = False

        _save_session_state(project_dir, state)
