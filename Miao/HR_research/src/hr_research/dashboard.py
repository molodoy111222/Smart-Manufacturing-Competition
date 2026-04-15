from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Callable

import streamlit as st

from .codegen import build_code_blueprint, code_blueprint_status
from .config import load_settings
from .intake import parse_research_brief
from .io_utils import ensure_dir, write_text
from .llm_client import OpenAICompatClient
from .papers import build_paper_grounded_assessment, summarize_parsed_papers
from .project import bootstrap_project, load_project_manifest
from .query_builder import build_search_plan
from .writing import build_writing_packet, writing_packet_status


STAGE_META = [
    ("01_scoping", "Scope", "Lock the problem framing and constraints."),
    ("02_search", "Search", "Refine search buckets and query windows."),
    ("03_papers", "Acquisition", "Track PDFs, metadata, and runtime bridges."),
    ("04_reading", "Reading", "Turn parsed papers into note cards and digest."),
    ("05_synthesis", "Assessment", "Judge the route from local evidence."),
    ("06_ideation", "Ideation", "Compare routes and trim the option space."),
    ("07_code", "Code", "Freeze the MVP implementation blueprint."),
    ("08_writing", "Writing", "Package downstream writing support materials."),
]

PAGE_OPTIONS = ["Chat Workspace", "Papers", "Blueprint", "Project Admin"]

ARTIFACTS_BY_STAGE = {
    "01_scoping": [
        "00_intake/normalized_brief.md",
        "01_scoping/material_requirements.md",
        "01_scoping/interaction_contract.md",
        "01_scoping/planned_rounds.md",
        "01_scoping/user_scope_feedback.md",
        "01_scoping/live_scope_dialogue.md",
    ],
    "02_search": [
        "02_search/search_queries.md",
        "02_search/search_plan.yaml",
        "02_search/search_plan_seed.md",
        "02_search/search_refinement_notes.md",
        "02_search/live_search_refinement.md",
    ],
    "03_papers": [
        "03_papers/metadata/literature_metadata.csv",
        "03_papers/metadata/latest_literature_batch.json",
        "03_papers/metadata/literature_run_log.txt",
        "03_papers/metadata/ieee_metadata.csv",
        "03_papers/metadata/latest_ieee_batch.json",
        "03_papers/metadata/ieee_run_log.txt",
        "03_papers/runtime/external_tool_notes.md",
        "03_papers/runtime/mineru_run_log.txt",
    ],
    "04_reading": [
        "04_reading/reading_digest.md",
        "04_reading/live_reading_dialogue.md",
    ],
    "05_synthesis": [
        "05_synthesis/paper_grounded_assessment.md",
        "05_synthesis/assessment_feedback.md",
        "05_synthesis/live_assessment_dialogue.md",
    ],
    "06_ideation": [
        "06_ideation/route_refinement.md",
        "06_ideation/live_ideation_dialogue.md",
    ],
    "07_code": [
        "07_code/code_blueprint.md",
        "07_code/live_code_dialogue.md",
    ],
    "08_writing": [
        "08_writing/writing_packet.md",
        "08_writing/writing_packet_seed.md",
        "08_writing/live_writing_dialogue.md",
    ],
}

STOPWORDS = {
    "about",
    "after",
    "against",
    "already",
    "also",
    "and",
    "are",
    "been",
    "from",
    "have",
    "just",
    "more",
    "that",
    "than",
    "the",
    "their",
    "them",
    "then",
    "they",
    "this",
    "what",
    "with",
    "一个",
    "一些",
    "什么",
    "怎么",
    "当前",
    "哪些",
    "研究",
    "这个",
    "那个",
}


def run_dashboard(root: Path | None = None) -> None:
    app_root = (root or Path.cwd()).resolve()
    st.set_page_config(
        page_title="HR Research Studio",
        page_icon="",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    _load_styles(app_root)
    _init_state()

    st.markdown('<div class="hr-shell-title">HR Research Studio</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hr-shell-subtitle">A Streamlit research workspace for scoping, papers, synthesis, code planning, and writing handoff.</div>',
        unsafe_allow_html=True,
    )

    projects_root = app_root / "projects"
    ensure_dir(projects_root)
    project_paths = _discover_projects(projects_root)
    selected_project = _render_sidebar(app_root, project_paths)

    if not selected_project:
        _render_empty_state(app_root)
        return

    project_dir = projects_root / selected_project
    manifest = load_project_manifest(project_dir) or {}
    metrics = _project_metrics(project_dir)
    current_stage = _resolve_current_stage(manifest.get("stage_status", {}) or {})
    _ensure_project_chat_seed(project_dir, manifest, metrics, current_stage)

    page = st.session_state.get("hr_page", PAGE_OPTIONS[0])
    if page == "Chat Workspace":
        _render_chat_workspace(app_root, project_dir, manifest, metrics, current_stage)
        return
    if page == "Papers":
        _render_papers_page(project_dir, manifest, metrics, current_stage)
        return
    if page == "Blueprint":
        _render_blueprint_page(project_dir, manifest, metrics, current_stage)
        return
    _render_project_admin_page(app_root, project_dir, manifest, metrics, current_stage)


def _init_state() -> None:
    st.session_state.setdefault("hr_page", PAGE_OPTIONS[0])
    st.session_state.setdefault("hr_selected_project", "")
    st.session_state.setdefault("hr_chat_messages", {})
    st.session_state.setdefault("hr_new_brief_name", "research_brief.md")
    st.session_state.setdefault("hr_new_brief_text", "")


def _load_styles(root: Path) -> None:
    css_path = root / "assets" / "streamlit_app.css"
    if not css_path.exists():
        return
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def _discover_projects(projects_root: Path) -> list[str]:
    names: list[str] = []
    for path in sorted(projects_root.iterdir()) if projects_root.exists() else []:
        if (path.is_dir() and (path / "project_manifest.yaml").exists()) or (path / "project_manifest.json").exists():
            names.append(path.name)
    return names


def _render_sidebar(app_root: Path, project_paths: list[str]) -> str:
    with st.sidebar:
        st.markdown("### Workspace")
        st.radio(
            "Page",
            PAGE_OPTIONS,
            key="hr_page",
            label_visibility="collapsed",
        )

        st.markdown("### Project")
        if project_paths:
            if st.session_state["hr_selected_project"] not in project_paths:
                st.session_state["hr_selected_project"] = project_paths[0]
            st.selectbox(
                "Project",
                options=project_paths,
                key="hr_selected_project",
                label_visibility="collapsed",
            )
        else:
            st.caption("No initialized projects found yet.")

        if st.button("Refresh Project List", use_container_width=True):
            st.rerun()

        selected_project = st.session_state.get("hr_selected_project", "")
        if selected_project:
            project_dir = app_root / "projects" / selected_project
            manifest = load_project_manifest(project_dir) or {}
            metrics = _project_metrics(project_dir)
            stage_status = manifest.get("stage_status", {}) or {}
            st.markdown("### Status")
            st.caption(f"Current stage: {_stage_label(_resolve_current_stage(stage_status))}")
            st.metric("PDFs", metrics["pdf_count"])
            st.metric("Parsed", metrics["parsed_count"])
            st.metric("Cards", metrics["card_count"])
            st.metric("Blueprint", "Ready" if metrics["blueprint_ready"] else "Pending")

        with st.expander("Create Project", expanded=not project_paths):
            uploaded = st.file_uploader("Upload a research brief", type=["md"], key="hr_brief_upload")
            st.text_input("Brief filename", key="hr_new_brief_name")
            st.text_area(
                "Or paste a brief markdown",
                key="hr_new_brief_text",
                height=180,
                placeholder="Paste a research brief here if you do not want to upload a file.",
            )
            if st.button("Create Project From Brief", use_container_width=True):
                _create_project_from_sidebar(app_root, uploaded)
        return selected_project


def _create_project_from_sidebar(app_root: Path, uploaded_file: object | None) -> None:
    brief_text = ""
    original_name = st.session_state.get("hr_new_brief_name", "research_brief.md").strip() or "research_brief.md"
    if uploaded_file is not None:
        brief_text = uploaded_file.getvalue().decode("utf-8", errors="ignore")
        original_name = getattr(uploaded_file, "name", original_name) or original_name
    elif st.session_state.get("hr_new_brief_text", "").strip():
        brief_text = st.session_state["hr_new_brief_text"].strip()

    if not brief_text.strip():
        st.warning("Upload a brief or paste markdown before creating a project.")
        return

    tmp_dir = app_root / ".streamlit_tmp"
    ensure_dir(tmp_dir)
    safe_name = re.sub(r"[^\w.\-]+", "_", original_name).strip("._") or "research_brief.md"
    tmp_path = tmp_dir / f"{int(time.time())}_{safe_name}"
    write_text(tmp_path, brief_text)

    settings = load_settings(root=app_root)
    client = OpenAICompatClient.from_runtime(app_root, settings)
    brief = parse_research_brief(tmp_path)
    search_plan = build_search_plan(brief, settings, client=client)
    project_dir = bootstrap_project(
        root=app_root,
        brief=brief,
        search_plan=search_plan,
        settings=settings,
        source_brief_path=tmp_path,
    )
    st.session_state["hr_selected_project"] = project_dir.name
    st.session_state["hr_new_brief_text"] = ""
    st.success(f"Project created: {project_dir.name}")
    st.rerun()


def _render_empty_state(app_root: Path) -> None:
    st.markdown(
        """
<div class="hr-hero">
  <div class="hr-kicker">Start Here</div>
  <div class="hr-project-title">No research project is loaded yet.</div>
  <div class="hr-muted">Create a project from a research brief in the sidebar. The app will then read the generated project structure under <span class="hr-inline-code">projects/</span>.</div>
</div>
        """,
        unsafe_allow_html=True,
    )
    st.code(f"streamlit run {app_root / 'streamlit_app.py'}", language="powershell")


def _render_chat_workspace(app_root: Path, project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    _render_project_shell(project_dir, manifest, metrics, current_stage)
    messages = st.session_state["hr_chat_messages"][project_dir.name]
    for message in messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    tab_context, tab_artifacts, tab_actions, tab_logs = st.tabs(
        ["Current Context", "Artifacts", "Actions", "Logs"]
    )
    with tab_context:
        _render_current_context(project_dir, manifest, metrics, current_stage)
    with tab_artifacts:
        _render_artifacts(project_dir, current_stage)
    with tab_actions:
        _render_actions(app_root, project_dir)
    with tab_logs:
        _render_logs(project_dir)

    prompt = st.chat_input("Ask about this project, the current stage, papers, or next steps.")
    if not prompt:
        return

    messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Reviewing local materials..."):
            reply = _answer_user_question(app_root, project_dir, manifest, metrics, current_stage, prompt)
        st.markdown(reply)
    messages.append({"role": "assistant", "content": reply})


def _render_papers_page(project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    _render_project_shell(project_dir, manifest, metrics, current_stage)
    digest_path = project_dir / "04_reading" / "reading_digest.md"
    if digest_path.exists():
        with st.expander("Reading Digest Snapshot", expanded=False):
            st.markdown(_read_excerpt(digest_path, 2500))

    cards = _note_card_rows(project_dir)
    if not cards:
        st.info("No note cards found yet. Run the reading summarization action first.")
        return

    search_query = st.text_input("Filter note cards", placeholder="Search by title or body keywords")
    filtered = [
        card
        for card in cards
        if not search_query
        or search_query.lower() in card["title"].lower()
        or search_query.lower() in card["body"].lower()
    ]
    if not filtered:
        st.info("No note cards matched that filter.")
        return

    card_labels = [card["title"] for card in filtered]
    selected_label = st.selectbox("Select a note card", card_labels, label_visibility="collapsed")
    selected = next((card for card in filtered if card["title"] == selected_label), filtered[0])

    st.markdown(
        f"""
<div class="hr-card">
  <div class="hr-card-title">{_escape_html(selected['title'])}</div>
  <div class="hr-card-meta">{_escape_html(selected['path'])}</div>
  <div class="hr-muted">Related parsed file: {_escape_html(selected.get('parsed_path') or '(not matched)')}</div>
</div>
        """,
        unsafe_allow_html=True,
    )

    tab_summary, tab_note, tab_parsed, tab_paths = st.tabs(["Summary", "Note Card", "Parsed Text", "Paths"])
    with tab_summary:
        st.markdown(selected["summary"])
    with tab_note:
        st.markdown(selected["body"])
    with tab_parsed:
        if selected.get("parsed_body"):
            st.markdown(selected["parsed_body"])
        else:
            st.caption("No related parsed markdown was matched for this note card.")
    with tab_paths:
        st.code(
            "\n".join(
                [
                    f"note_card: {selected['path']}",
                    f"parsed: {selected.get('parsed_path') or '(not matched)'}",
                    f"pdf: {selected.get('pdf_path') or '(not matched)'}",
                ]
            ),
            language="text",
        )


def _render_blueprint_page(project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    _render_project_shell(project_dir, manifest, metrics, current_stage)
    blueprint = code_blueprint_status(project_dir)
    writing = writing_packet_status(project_dir)
    columns = st.columns(3)
    columns[0].metric("Blueprint Ready", "Yes" if blueprint.get("ready") else "No")
    columns[1].metric("Writing Packet", "Ready" if writing.get("exists") else "Missing")
    columns[2].metric("Writing Blocked", "Yes" if writing.get("blocked_by_blueprint") else "No")

    if blueprint.get("missing_sections"):
        st.warning("Missing blueprint sections: " + ", ".join(str(item).replace("## ", "") for item in blueprint["missing_sections"]))
    if blueprint.get("incomplete_sections"):
        st.warning("Incomplete blueprint sections: " + ", ".join(str(item).replace("## ", "") for item in blueprint["incomplete_sections"]))

    tabs = st.tabs(["Assessment", "Route", "Code Blueprint", "Writing Packet"])
    with tabs[0]:
        _render_markdown_file(project_dir / "05_synthesis" / "paper_grounded_assessment.md", empty="No assessment yet.")
    with tabs[1]:
        _render_markdown_file(project_dir / "06_ideation" / "route_refinement.md", empty="No route refinement yet.")
    with tabs[2]:
        _render_markdown_file(project_dir / "07_code" / "code_blueprint.md", empty="No code blueprint yet.")
    with tabs[3]:
        _render_markdown_file(project_dir / "08_writing" / "writing_packet.md", empty="No writing packet yet.")


def _render_project_admin_page(app_root: Path, project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    _render_project_shell(project_dir, manifest, metrics, current_stage)
    settings = load_settings(root=app_root)
    tabs = st.tabs(["Overview", "Manifest", "Config", "Session"])
    with tabs[0]:
        st.json(
            {
                "project_dir": str(project_dir),
                "metrics": metrics,
                "current_stage": current_stage,
                "recent_artifacts": _recent_artifact_labels(project_dir),
            }
        )
        st.code(_directory_preview(project_dir), language="text")
    with tabs[1]:
        st.json(manifest)
    with tabs[2]:
        st.json(settings.to_dict())
    with tabs[3]:
        _render_markdown_file(project_dir / "09_session" / "session_log.md", empty="No session log yet.")
        with st.expander("session_state.json", expanded=False):
            session_state_path = project_dir / "09_session" / "session_state.json"
            if session_state_path.exists():
                st.json(json.loads(session_state_path.read_text(encoding="utf-8")))
            else:
                st.caption("No saved session state found.")


def _render_project_shell(project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    brief = manifest.get("brief", {}) or {}
    summary = _project_summary_line(brief)
    chips = brief.get("keywords_positive", [])[:6]
    st.markdown(
        f"""
<div class="hr-hero">
  <div class="hr-hero-grid">
    <div>
      <div class="hr-kicker">Chat Workspace</div>
      <div class="hr-project-title">{_escape_html(brief.get('project_name', project_dir.name))}</div>
      <div class="hr-muted">{_escape_html(summary)}</div>
      <div class="hr-chip-row">{''.join(f'<span class="hr-chip">{_escape_html(str(item))}</span>' for item in chips)}</div>
    </div>
    <div class="hr-card" style="margin-bottom: 0;">
      <div class="hr-card-title">Current Focus</div>
      <div class="hr-card-meta">{_escape_html(_stage_label(current_stage))}</div>
      <div class="hr-muted">{_escape_html(_stage_description(current_stage))}</div>
      <div class="hr-card-meta" style="margin-top: 0.75rem;">Project directory: {_escape_html(project_dir.name)}</div>
    </div>
  </div>
</div>
        """,
        unsafe_allow_html=True,
    )
    _render_metric_strip(metrics)
    _render_stage_strip(manifest.get("stage_status", {}) or {}, current_stage)


def _render_metric_strip(metrics: dict) -> None:
    cards = [
        ("PDFs", metrics["pdf_count"]),
        ("Parsed", metrics["parsed_count"]),
        ("Cards", metrics["card_count"]),
        ("Blueprint", "Ready" if metrics["blueprint_ready"] else "Pending"),
    ]
    inner = "".join(
        f'<div class="hr-stat"><div class="hr-stat-label">{_escape_html(label)}</div><div class="hr-stat-value">{_escape_html(str(value))}</div></div>'
        for label, value in cards
    )
    st.markdown(f'<div class="hr-stat-grid">{inner}</div>', unsafe_allow_html=True)


def _render_stage_strip(stage_status: dict, current_stage: str) -> None:
    items = []
    for key, label, description in STAGE_META:
        status = str(stage_status.get(key, "pending"))
        active_cls = " active" if key == current_stage else ""
        items.append(
            """
<div class="hr-stage-pill{active_cls}">
  <div class="hr-stage-name">{label}</div>
  <div class="hr-stage-status {status_cls}">{status}</div>
  <div class="hr-muted">{description}</div>
</div>
            """.format(
                active_cls=active_cls,
                label=_escape_html(label),
                status_cls=_escape_html(status.lower()),
                status=_escape_html(status),
                description=_escape_html(description),
            )
        )
    st.markdown(f'<div class="hr-stage-grid">{"".join(items)}</div>', unsafe_allow_html=True)


def _render_current_context(project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    brief = manifest.get("brief", {}) or {}
    search_plan = manifest.get("search_plan", {}) or {}
    st.markdown(
        f"""
<div class="hr-card">
  <div class="hr-card-title">Project Snapshot</div>
  <div class="hr-muted">{_escape_html(_project_summary_line(brief))}</div>
</div>
        """,
        unsafe_allow_html=True,
    )
    left, right = st.columns([1.2, 1], gap="large")
    with left:
        st.markdown("#### Research Brief")
        st.markdown(f"- Domain: `{brief.get('domain', '(missing)')}`")
        st.markdown(f"- Problem: {brief.get('problem_statement', '(missing)')}")
        st.markdown(f"- Initial idea: {brief.get('initial_idea', '(missing)')}")
        if brief.get("desired_outcomes"):
            st.markdown("#### Desired Outcomes")
            for item in brief["desired_outcomes"]:
                st.markdown(f"- {item}")
    with right:
        st.markdown("#### Search Plan")
        year_from = search_plan.get("year_from", "(n/a)")
        year_to = search_plan.get("year_to", "(n/a)")
        st.markdown(f"- Window: `{year_from}` to `{year_to}`")
        st.markdown(f"- Topic terms: {', '.join(search_plan.get('topic_terms', [])[:6]) or '(none)'}")
        st.markdown(f"- Task terms: {', '.join(search_plan.get('task_terms', [])[:5]) or '(none)'}")
        st.markdown(f"- Method terms: {', '.join(search_plan.get('method_terms', [])[:5]) or '(none)'}")
        st.markdown(f"- Current stage: `{_stage_label(current_stage)}`")
        st.markdown(f"- PDFs / Parsed / Cards: `{metrics['pdf_count']} / {metrics['parsed_count']} / {metrics['card_count']}`")

    recent = _recent_artifacts(project_dir)
    if recent:
        st.markdown("#### Recent Artifacts")
        for item in recent:
            with st.expander(item["label"], expanded=False):
                st.caption(item["path"])
                st.markdown(item["excerpt"])


def _render_artifacts(project_dir: Path, current_stage: str) -> None:
    paths = [project_dir / rel for rel in ARTIFACTS_BY_STAGE.get(current_stage, [])]
    if current_stage == "04_reading":
        paths.extend(sorted((project_dir / "04_reading" / "cards").glob("*.md"))[:6])
    cards = [path for path in paths if path.exists()]
    if not cards:
        st.info("No stage artifacts available yet.")
        return
    for path in cards:
        with st.expander(path.relative_to(project_dir).as_posix(), expanded=False):
            st.markdown(_read_excerpt(path, 2600))


def _render_actions(app_root: Path, project_dir: Path) -> None:
    col1, col2 = st.columns(2)
    if col1.button("Rebuild Reading Digest", use_container_width=True):
        _run_progress_action(
            "Rebuilding reading digest and note cards",
            lambda progress, client: summarize_parsed_papers(project_dir, client=client, progress=progress),
            app_root,
        )
        st.rerun()
    if col2.button("Build Paper Assessment", use_container_width=True):
        _run_progress_action(
            "Building paper-grounded assessment",
            lambda progress, client: build_paper_grounded_assessment(project_dir, client=client, progress=progress),
            app_root,
        )
        st.rerun()

    col3, col4 = st.columns(2)
    if col3.button("Generate Code Blueprint", use_container_width=True):
        _run_progress_action(
            "Generating code blueprint",
            lambda progress, client: build_code_blueprint(project_dir, client=client),
            app_root,
        )
        st.rerun()
    if col4.button("Prepare Writing Packet", use_container_width=True):
        _run_progress_action(
            "Preparing writing packet",
            lambda progress, client: build_writing_packet(project_dir),
            app_root,
        )
        st.rerun()

    st.caption(
        "arXiv / Springer retrieval and MinerU parsing are both wired through generated runtime scripts in this repo. Use the bridge scripts under `02_search/runtime/` and `03_papers/runtime/` when you want to run those pipelines."
    )


def _run_progress_action(
    label: str,
    runner: Callable[[Callable[[str], None], OpenAICompatClient], object],
    app_root: Path,
) -> None:
    settings = load_settings(root=app_root)
    client = OpenAICompatClient.from_runtime(app_root, settings)
    with st.status(label, expanded=True) as status:
        output = st.empty()
        logs: list[str] = []

        def progress(message: str) -> None:
            logs.append(message)
            output.code("\n".join(logs[-12:]), language="text")

        try:
            result = runner(progress, client)
            if result is not None:
                logs.append(f"result={result}")
                output.code("\n".join(logs[-12:]), language="text")
            status.update(label=f"{label} complete", state="complete")
        except Exception as exc:
            logs.append(f"error={type(exc).__name__}: {exc}")
            output.code("\n".join(logs[-12:]), language="text")
            status.update(label=f"{label} failed", state="error")


def _render_logs(project_dir: Path) -> None:
    paths = [
        project_dir / "09_session" / "session_log.md",
        project_dir / "03_papers" / "metadata" / "literature_run_log.txt",
        project_dir / "03_papers" / "metadata" / "ieee_run_log.txt",
        project_dir / "03_papers" / "runtime" / "mineru_run_log.txt",
    ]
    for path in paths:
        with st.expander(path.relative_to(project_dir).as_posix(), expanded=False):
            if path.exists():
                st.markdown(_read_excerpt(path, 2600))
            else:
                st.caption("Not available.")


def _render_markdown_file(path: Path, empty: str) -> None:
    if not path.exists():
        st.info(empty)
        return
    st.markdown(path.read_text(encoding="utf-8", errors="ignore"))


def _project_metrics(project_dir: Path) -> dict[str, object]:
    return {
        "pdf_count": _count_files(project_dir / "03_papers" / "pdfs", {".pdf"}),
        "parsed_count": _count_files(project_dir / "03_papers" / "parsed_markdown", {".md", ".txt"}),
        "card_count": _count_files(project_dir / "04_reading" / "cards", {".md"}, skip_prefix="_template"),
        "blueprint_ready": bool(code_blueprint_status(project_dir).get("ready")),
    }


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


def _resolve_current_stage(stage_status: dict) -> str:
    for key, _, _ in STAGE_META:
        if str(stage_status.get(key, "")).lower() == "in_progress":
            return key
    for key, _, _ in STAGE_META:
        if str(stage_status.get(key, "")).lower() == "ready":
            return key
    completed = [key for key, _, _ in STAGE_META if str(stage_status.get(key, "")).lower() == "completed"]
    return completed[-1] if completed else STAGE_META[0][0]


def _stage_label(stage_key: str) -> str:
    for key, label, _ in STAGE_META:
        if key == stage_key:
            return label
    return stage_key


def _stage_description(stage_key: str) -> str:
    for key, _, description in STAGE_META:
        if key == stage_key:
            return description
    return ""


def _project_summary_line(brief: dict) -> str:
    pieces = [
        str(brief.get("domain", "") or "").strip(),
        str(brief.get("problem_statement", "") or "").strip(),
        str(brief.get("writing_goal", "") or "").strip(),
    ]
    pieces = [piece for piece in pieces if piece]
    return " | ".join(pieces) if pieces else "This project already has a filesystem-backed research trail and is ready to be explored."


def _ensure_project_chat_seed(project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    store = st.session_state["hr_chat_messages"]
    if project_dir.name in store:
        return
    brief = manifest.get("brief", {}) or {}
    intro = "\n".join(
        [
            f"I am looking at `{brief.get('project_name', project_dir.name)}`.",
            f"Current stage: `{_stage_label(current_stage)}`.",
            f"Domain: {brief.get('domain', '(missing)')}",
            f"Problem: {brief.get('problem_statement', '(missing)')}",
            f"Assets: {metrics['pdf_count']} PDFs, {metrics['parsed_count']} parsed docs, {metrics['card_count']} note cards.",
            "Ask me about the current route, relevant papers, evidence gaps, or next steps and I will answer from the local project materials.",
        ]
    )
    store[project_dir.name] = [{"role": "assistant", "content": intro}]


def _answer_user_question(
    app_root: Path,
    project_dir: Path,
    manifest: dict,
    metrics: dict,
    current_stage: str,
    question: str,
) -> str:
    settings = load_settings(root=app_root)
    client = OpenAICompatClient.from_runtime(app_root, settings)
    evidence = _context_documents(project_dir, current_stage)
    snippets = _rank_evidence(question, evidence)

    if client.available:
        system_prompt = (
            "You are a research copilot inside a Streamlit workspace. "
            "Answer in Chinese. Use only the provided local project context. "
            "Be concise, practical, and explicit about what file-backed evidence supports your answer. "
            "Do not invent results or claim unseen data."
        )
        brief = manifest.get("brief", {}) or {}
        prompt_parts = [
            f"project_name={brief.get('project_name', project_dir.name)}",
            f"domain={brief.get('domain', '')}",
            f"problem_statement={brief.get('problem_statement', '')}",
            f"current_stage={_stage_label(current_stage)}",
            f"metrics={json.dumps(metrics, ensure_ascii=False)}",
            f"user_question={question}",
            "local_evidence:",
        ]
        for item in snippets[:5]:
            prompt_parts.append(f"[{item['label']}]\n{item['excerpt']}\n")
        try:
            return client.chat(system_prompt, "\n\n".join(prompt_parts), temperature=0.2, max_tokens=900).strip()
        except Exception:
            pass

    return _fallback_answer(question, metrics, current_stage, snippets)


def _fallback_answer(question: str, metrics: dict, current_stage: str, snippets: list[dict[str, str]]) -> str:
    lines = [
        "我先基于本地项目材料给你一个离线回答。",
        "",
        "## 当前判断",
        "",
        f"- 这个项目当前更偏向 `{_stage_label(current_stage)}` 阶段，说明主要精力在 `{_stage_description(current_stage)}`。",
        f"- 现有材料规模是 `{metrics['pdf_count']}` 篇 PDF、`{metrics['parsed_count']}` 份解析文本、`{metrics['card_count']}` 张 note card。",
    ]
    if metrics["blueprint_ready"]:
        lines.append("- `07_code/code_blueprint.md` 已达到可用状态，可以继续往实现或写作交接推进。")
    else:
        lines.append("- `07_code/code_blueprint.md` 还没有完全就绪，说明实现方案可能还需要进一步收敛。")

    if snippets:
        lines.extend(["", "## 相关证据", ""])
        for item in snippets[:3]:
            lines.append(f"- `{item['label']}`")
            lines.append(item["excerpt"])
            lines.append("")
    else:
        lines.extend(
            [
                "",
                "## 相关证据",
                "",
                "- 本地关键文档里没有找到和这个问题直接强匹配的片段，建议你换一种更具体的问法，例如问某个阶段、某份文档或某类方法。",
                "",
            ]
        )

    lines.extend(["## 建议下一步", ""])
    lowered = question.lower()
    if any(token in lowered for token in ["paper", "论文", "文献", "reading"]):
        lines.append("- 先看 `04_reading/reading_digest.md` 和最新几张 note card，把证据面缩小到最相关的 5 到 8 篇。")
    elif any(token in lowered for token in ["code", "实现", "蓝图", "mvp"]):
        lines.append("- 打开 `07_code/code_blueprint.md`，优先确认模块图、训练流程和评测脚本 checklist 是否完整。")
    elif any(token in lowered for token in ["write", "写作", "论文"]):
        lines.append("- 先检查 `05_synthesis/paper_grounded_assessment.md` 和 `08_writing/writing_packet.md`，确认论证链已经闭合。")
    else:
        lines.append(f"- 继续围绕 `{_stage_label(current_stage)}` 阶段发问会更高效，比如要我解释当前主路线、证据缺口，或下一步动作。")
    return "\n".join(lines).strip()


def _context_documents(project_dir: Path, current_stage: str) -> list[dict[str, str]]:
    relative_paths = []
    for paths in ARTIFACTS_BY_STAGE.values():
        relative_paths.extend(paths)
    relative_paths.extend(
        [
            "04_reading/reading_digest.md",
            "05_synthesis/paper_grounded_assessment.md",
            "06_ideation/route_refinement.md",
            "07_code/code_blueprint.md",
            "08_writing/writing_packet.md",
        ]
    )

    docs: list[dict[str, str]] = []
    seen: set[str] = set()
    for rel in relative_paths:
        if rel in seen:
            continue
        seen.add(rel)
        path = project_dir / rel
        if not path.exists():
            continue
        docs.append(
            {
                "label": path.name,
                "path": path.relative_to(project_dir).as_posix(),
                "text": _read_excerpt(path, 3200),
            }
        )

    cards_dir = project_dir / "04_reading" / "cards"
    if cards_dir.exists():
        for path in sorted(cards_dir.glob("*.md"))[:8]:
            if path.name.startswith("_template"):
                continue
            docs.append(
                {
                    "label": path.stem,
                    "path": path.relative_to(project_dir).as_posix(),
                    "text": _read_excerpt(path, 2200),
                }
            )
    stage_specific = ARTIFACTS_BY_STAGE.get(current_stage, [])
    stage_paths = [project_dir / rel for rel in stage_specific if (project_dir / rel).exists()]
    for path in stage_paths[:3]:
        docs.append(
            {
                "label": f"current:{path.name}",
                "path": path.relative_to(project_dir).as_posix(),
                "text": _read_excerpt(path, 2600),
            }
        )
    return docs


def _rank_evidence(question: str, documents: list[dict[str, str]]) -> list[dict[str, str]]:
    tokens = _question_tokens(question)
    ranked: list[dict[str, str]] = []
    for doc in documents:
        lowered = doc["text"].lower()
        score = 0
        for token in tokens:
            score += lowered.count(token)
        if score <= 0:
            continue
        ranked.append(
            {
                "label": doc["path"],
                "score": score,
                "excerpt": _extract_snippet(doc["text"], tokens),
            }
        )
    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked


def _question_tokens(text: str) -> list[str]:
    items = []
    for token in re.findall(r"[\u4e00-\u9fffA-Za-z0-9_-]{2,}", text.lower()):
        if token in STOPWORDS:
            continue
        items.append(token)
    deduped: list[str] = []
    seen: set[str] = set()
    for token in items:
        if token in seen:
            continue
        seen.add(token)
        deduped.append(token)
    return deduped[:10]


def _extract_snippet(text: str, tokens: list[str], limit: int = 320) -> str:
    lowered = text.lower()
    for token in tokens:
        index = lowered.find(token)
        if index != -1:
            start = max(0, index - 120)
            end = min(len(text), index + limit)
            return text[start:end].strip()
    return text[:limit].strip()


def _recent_artifacts(project_dir: Path, limit: int = 4) -> list[dict[str, str]]:
    candidates: list[Path] = []
    for paths in ARTIFACTS_BY_STAGE.values():
        for rel in paths:
            path = project_dir / rel
            if path.exists():
                candidates.append(path)
    cards_dir = project_dir / "04_reading" / "cards"
    if cards_dir.exists():
        candidates.extend(path for path in cards_dir.glob("*.md") if path.is_file() and not path.name.startswith("_template"))
    unique = sorted(set(candidates), key=lambda item: item.stat().st_mtime, reverse=True)
    results: list[dict[str, str]] = []
    for path in unique[:limit]:
        results.append(
            {
                "label": path.name,
                "path": path.relative_to(project_dir).as_posix(),
                "excerpt": _read_excerpt(path, 900),
            }
        )
    return results


def _recent_artifact_labels(project_dir: Path, limit: int = 6) -> list[str]:
    return [item["path"] for item in _recent_artifacts(project_dir, limit=limit)]


def _note_card_rows(project_dir: Path) -> list[dict[str, str]]:
    cards_dir = project_dir / "04_reading" / "cards"
    parsed_dir = project_dir / "03_papers" / "parsed_markdown"
    rows: list[dict[str, str]] = []
    if not cards_dir.exists():
        return rows
    for path in sorted(cards_dir.glob("*.md")):
        if path.name.startswith("_template"):
            continue
        body = path.read_text(encoding="utf-8", errors="ignore")
        title = _first_heading(body, path.stem)
        parsed_path = _match_parsed_path(path, parsed_dir)
        parsed_body = _read_excerpt(parsed_path, 2600) if parsed_path else ""
        pdf_path = _match_pdf_path(parsed_path, project_dir / "03_papers" / "pdfs") if parsed_path else None
        rows.append(
            {
                "title": title,
                "path": path.relative_to(project_dir).as_posix(),
                "summary": _read_excerpt(path, 1000),
                "body": body,
                "parsed_path": parsed_path.relative_to(project_dir).as_posix() if parsed_path else "",
                "parsed_body": parsed_body,
                "pdf_path": pdf_path.relative_to(project_dir).as_posix() if pdf_path else "",
            }
        )
    return rows


def _match_parsed_path(note_card_path: Path, parsed_dir: Path) -> Path | None:
    if not parsed_dir.exists():
        return None
    numbers = re.findall(r"\d+", note_card_path.stem)
    candidates: list[Path] = []
    if len(numbers) >= 2:
        paper_id = numbers[1].lstrip("0") or "0"
        candidates.extend(
            sorted(path for path in parsed_dir.rglob("full.md") if f"/{paper_id}/" in path.as_posix().replace("\\", "/"))
        )
        candidates.extend(
            sorted(path for path in parsed_dir.rglob("*.md") if f"/{paper_id}/" in path.as_posix().replace("\\", "/"))
        )
    if candidates:
        return candidates[0]
    fulls = sorted(parsed_dir.rglob("full.md"))
    return fulls[0] if fulls else None


def _match_pdf_path(parsed_path: Path, pdf_dir: Path) -> Path | None:
    if parsed_path is None or not pdf_dir.exists():
        return None
    numbers = [part for part in parsed_path.parts if part.isdigit()]
    if numbers:
        expected = numbers[0].lstrip("0") or "0"
        direct = pdf_dir / f"{expected}.pdf"
        if direct.exists():
            return direct
    files = sorted(pdf_dir.glob("*.pdf"))
    return files[0] if files else None


def _directory_preview(project_dir: Path, limit: int = 80) -> str:
    lines = [project_dir.name]
    count = 0
    for path in sorted(project_dir.rglob("*")):
        relative = path.relative_to(project_dir)
        indent = "  " * (len(relative.parts) - 1)
        suffix = "/" if path.is_dir() else ""
        lines.append(f"{indent}{relative.name}{suffix}")
        count += 1
        if count >= limit:
            lines.append("  ...")
            break
    return "\n".join(lines)


def _first_heading(text: str, fallback: str) -> str:
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("#"):
            return re.sub(r"^#+\s*", "", line).strip()
        if 6 <= len(line) <= 120:
            return line
    return fallback


def _read_excerpt(path: Path, limit: int = 1600) -> str:
    text = path.read_text(encoding="utf-8", errors="ignore").strip()
    if len(text) <= limit:
        return text
    return text[:limit].rstrip() + "\n...[truncated]..."


def _escape_html(text: object) -> str:
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#x27;")
    )
