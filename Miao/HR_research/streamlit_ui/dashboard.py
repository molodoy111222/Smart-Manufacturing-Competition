from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Callable

import streamlit as st

from backend_bridge import (
    backend_label,
    bootstrap_project as backend_bootstrap_project,
    build_search_plan as backend_build_search_plan,
    code_blueprint_status as backend_code_blueprint_status,
    create_llm_client,
    ensure_streamlit_session,
    load_project_manifest as backend_load_project_manifest,
    load_settings as backend_load_settings,
    parse_research_brief as backend_parse_research_brief,
    process_streamlit_turn,
    writing_packet_status as backend_writing_packet_status,
)


def ensure_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_text(path: Path, text: str) -> None:
    ensure_dir(path.parent)
    path.write_text(text, encoding="utf-8")


STAGE_META = [
    ("01_scoping", "研究定界", "收敛问题定义、目标和约束条件。"),
    ("02_search", "检索计划", "整理检索词桶和搜索时间窗口。"),
    ("03_papers", "论文获取", "跟踪 PDF、元数据和外部运行桥接。"),
    ("04_reading", "论文阅读", "把解析文本整理成论文卡片和阅读摘要。"),
    ("05_synthesis", "证据判断", "基于本地证据评估当前研究路线。"),
    ("06_ideation", "路线细化", "比较候选方案并收窄方向。"),
    ("07_code", "代码蓝图", "冻结最小可行实现方案。"),
    ("08_writing", "写作交接", "整理下游写作所需的支持材料。"),
]

PAGE_OPTIONS = ["工作台", "论文", "蓝图与写作", "文件"]

PAGE_HELP = {
    "工作台": [
        "适合直接提问当前项目状态、主路线、证据缺口和下一步建议。",
        "如果你想推进研究流程，优先使用“可执行动作”里的按钮。",
        "“阶段产物”适合快速核对当前阶段的核心文档，不需要逐个翻目录。",
    ],
    "论文": [
        "先用关键词筛选论文卡片，再选择单篇查看摘要、卡片和解析文本。",
        "如果列表为空，先回到工作台执行“重建阅读摘要”。",
        "阅读时建议先看“摘要”，确认相关后再展开全文卡片。",
    ],
    "蓝图与写作": [
        "这里适合集中查看证据判断、路线细化、代码蓝图和写作交接包。",
        "如果蓝图缺章节，先补齐代码蓝图，再考虑生成写作交接包。",
        "这一页更偏决策检查，不适合做长篇阅读。",
    ],
    "文件": [
        "这里主要用于看项目清单、配置和会话状态，属于低频管理页。",
        "如果你只是想继续研究流程，优先回到“工作台”。",
        "看到异常时，先检查总览和会话页，再决定是否改配置。",
    ],
}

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
        "07_code/decision_log.md",
        "07_code/blueprint_sync_checklist.md",
        "07_code/module_specs/01_data_and_interfaces.md",
        "07_code/module_specs/02_core_components.md",
        "07_code/module_specs/03_training_runtime.md",
        "07_code/module_specs/04_evaluation_protocol.md",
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


def run_dashboard(root: Path | None = None, backend_root: Path | None = None) -> None:
    ui_root = (root or Path(__file__).resolve().parents[1]).resolve()
    backend_root = (backend_root or ui_root).resolve()
    st.set_page_config(
        page_title="研究工作台",
        page_icon="",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    _load_styles(ui_root)
    _init_state()
    st.session_state["hr_backend_root"] = str(backend_root)

    projects_root = backend_root / "projects"
    ensure_dir(projects_root)
    project_paths = _discover_projects(projects_root)
    selected_project = _render_sidebar(backend_root, project_paths)
    _render_runtime_status(backend_root)

    if not selected_project:
        _render_empty_state(ui_root, backend_root)
        return

    project_dir = projects_root / selected_project
    manifest = backend_load_project_manifest(backend_root, project_dir) or {}
    metrics = _project_metrics(project_dir)
    current_stage = _resolve_current_stage(manifest.get("stage_status", {}) or {})
    _ensure_project_chat_seed(backend_root, project_dir, manifest, metrics, current_stage)

    page = st.session_state.get("hr_page", PAGE_OPTIONS[0])
    if page == "工作台":
        _render_chat_workspace(backend_root, project_dir, manifest, metrics, current_stage)
        return
    if page == "论文":
        _render_papers_page(project_dir, manifest, metrics, current_stage)
        return
    if page == "蓝图与写作":
        _render_blueprint_page(project_dir, manifest, metrics, current_stage)
        return
    _render_project_admin_page(backend_root, project_dir, manifest, metrics, current_stage)


def _init_state() -> None:
    st.session_state.setdefault("hr_page", PAGE_OPTIONS[0])
    if st.session_state["hr_page"] not in PAGE_OPTIONS:
        st.session_state["hr_page"] = PAGE_OPTIONS[0]
    st.session_state.setdefault("hr_selected_project", "")
    st.session_state.setdefault("hr_pending_selected_project", "")
    st.session_state.setdefault("hr_pending_clear_brief", False)
    st.session_state.setdefault("hr_pending_success_message", "")
    st.session_state.setdefault("hr_pending_error_message", "")
    st.session_state.setdefault("hr_brief_upload_version", 0)
    st.session_state.setdefault("hr_chat_messages", {})
    st.session_state.setdefault("hr_new_brief_name", "research_brief.md")
    st.session_state.setdefault("hr_new_brief_text", "")


def _load_styles(root: Path) -> None:
    css_path = Path(__file__).resolve().parent / "assets" / "streamlit_app.css"
    if not css_path.exists():
        return
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def _discover_projects(projects_root: Path) -> list[str]:
    names: list[str] = []
    for path in sorted(projects_root.iterdir()) if projects_root.exists() else []:
        if (path.is_dir() and (path / "project_manifest.yaml").exists()) or (path / "project_manifest.json").exists():
            names.append(path.name)
    return names


def _render_sidebar(backend_root: Path, project_paths: list[str]) -> str:
    with st.sidebar:
        pending_success = st.session_state.get("hr_pending_success_message", "")
        if pending_success:
            st.success(pending_success)
            st.session_state["hr_pending_success_message"] = ""

        pending_error = st.session_state.get("hr_pending_error_message", "")
        if pending_error:
            st.error(pending_error)
            st.session_state["hr_pending_error_message"] = ""

        if st.session_state.get("hr_pending_clear_brief", False):
            st.session_state["hr_new_brief_name"] = "research_brief.md"
            st.session_state["hr_new_brief_text"] = ""
            st.session_state["hr_brief_upload_version"] += 1
            st.session_state["hr_pending_clear_brief"] = False

        st.markdown("### HR Research")
        st.radio(
            "页面",
            PAGE_OPTIONS,
            key="hr_page",
            label_visibility="collapsed",
        )

        st.markdown("### 项目")
        if project_paths:
            pending_project = st.session_state.get("hr_pending_selected_project", "")
            if pending_project in project_paths:
                st.session_state["hr_selected_project"] = pending_project
                st.session_state["hr_pending_selected_project"] = ""
            if st.session_state["hr_selected_project"] not in project_paths:
                st.session_state["hr_selected_project"] = project_paths[0]
            st.selectbox(
                "Project",
                options=project_paths,
                key="hr_selected_project",
                label_visibility="collapsed",
            )
        else:
            st.caption("还没有已初始化的项目。")

        selected_project = st.session_state.get("hr_selected_project", "")
        if selected_project:
            project_dir = backend_root / "projects" / selected_project
            manifest = backend_load_project_manifest(backend_root, project_dir) or {}
            metrics = _project_metrics(project_dir)
            stage_status = manifest.get("stage_status", {}) or {}
            st.caption(f"阶段：{_stage_label(_resolve_current_stage(stage_status))}")
            st.caption(
                f"材料：PDF {metrics['pdf_count']} / 解析 {metrics['parsed_count']} / 卡片 {metrics['card_count']}"
            )
            st.caption("蓝图：" + ("已就绪" if metrics["blueprint_ready"] else "未完成"))
            notes = _project_health_notes(project_dir, metrics)
            if notes:
                st.warning(notes[0])

        if st.button("刷新", use_container_width=True):
            st.rerun()

        with st.expander("新建项目", expanded=not project_paths):
            upload_key = f"hr_brief_upload_{st.session_state['hr_brief_upload_version']}"
            uploaded = st.file_uploader("上传研究简报", type=["md"], key=upload_key)
            st.text_input("研究简报文件名", key="hr_new_brief_name")
            st.text_area(
                "或直接粘贴研究简报内容",
                key="hr_new_brief_text",
                height=180,
                placeholder="如果你不想上传文件，可以直接把研究简报内容粘贴到这里。",
            )
            if st.button("根据研究简报创建项目", use_container_width=True):
                _create_project_from_sidebar(backend_root, uploaded)
        return selected_project


def _create_project_from_sidebar(backend_root: Path, uploaded_file: object | None) -> None:
    brief_text = ""
    original_name = st.session_state.get("hr_new_brief_name", "research_brief.md").strip() or "research_brief.md"
    if uploaded_file is not None:
        brief_text = uploaded_file.getvalue().decode("utf-8", errors="ignore")
        original_name = getattr(uploaded_file, "name", original_name) or original_name
    elif st.session_state.get("hr_new_brief_text", "").strip():
        brief_text = st.session_state["hr_new_brief_text"].strip()

    if not brief_text.strip():
        st.warning("请先上传研究简报文件，或者粘贴研究简报内容。")
        return

    tmp_dir = backend_root / ".streamlit_tmp"
    ensure_dir(tmp_dir)
    safe_name = re.sub(r"[^\w.\-]+", "_", original_name).strip("._") or "research_brief.md"
    tmp_path = tmp_dir / f"{int(time.time())}_{safe_name}"
    write_text(tmp_path, brief_text)

    try:
        settings = backend_load_settings(backend_root)
        client = create_llm_client(backend_root, settings)
        brief = backend_parse_research_brief(backend_root, tmp_path)
        search_plan = backend_build_search_plan(backend_root, brief, settings, client=client)
        project_dir = backend_bootstrap_project(
            root=backend_root,
            brief=brief,
            search_plan=search_plan,
            settings=settings,
            source_brief_path=tmp_path,
        )
    except Exception as exc:
        st.session_state["hr_pending_error_message"] = f"创建项目失败：{type(exc).__name__}: {exc}"
        st.rerun()
        return

    st.session_state["hr_pending_selected_project"] = project_dir.name
    st.session_state["hr_pending_clear_brief"] = True
    st.session_state["hr_pending_success_message"] = f"项目已创建：{project_dir.name}"
    st.rerun()


def _render_empty_state(ui_root: Path, backend_root: Path) -> None:
    st.markdown(
        """
<div class="hr-page-head">
  <div class="hr-project-title">没有可用项目</div>
  <div class="hr-muted">在侧边栏新建或选择 <span class="hr-inline-code">projects/</span> 下的项目。</div>
</div>
        """,
        unsafe_allow_html=True,
    )
    start_hint = ui_root / "streamlit_app.py"
    if backend_root != ui_root:
        st.caption(f"当前后端目录：{backend_root}")
    st.code(f"streamlit run {start_hint}", language="powershell")


def _render_runtime_status(app_root: Path) -> None:
    status = _llm_runtime_status(app_root)
    state_cls = "online" if status["available"] else "offline"
    st.markdown(
        f"""
<div class="hr-runtime-banner {state_cls}">
  <span>回答模式：{_escape_html(status["label"])}</span>
  <span>{_escape_html(status["meta"])}</span>
</div>
        """,
        unsafe_allow_html=True,
    )


def _render_page_help(page_name: str) -> None:
    tips = PAGE_HELP.get(page_name, [])
    if not tips:
        return
    with st.expander("使用说明", expanded=False):
        for tip in tips:
            st.markdown(f"- {tip}")


def _render_chat_workspace(app_root: Path, project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    _render_project_shell(project_dir, manifest, metrics, current_stage, compact=True)
    messages = st.session_state["hr_chat_messages"][project_dir.name]

    chat_col, side_col = st.columns([1.65, 1], gap="medium")
    with chat_col:
        st.markdown("#### 对话")
        st.caption("直接在页面底部输入问题，或先点下面的快捷问题开始。")
        quick_prompts = [
            ("现在到哪一步", "请基于本地项目状态，说明当前项目进行到哪一步，并给出最重要的下一步。"),
            ("证据缺口", "请总结当前路线最大的证据缺口，以及应该优先阅读或补充什么材料。"),
            ("下一步怎么做", "请给出我现在最应该执行的 3 个动作，按优先级排序。"),
        ]
        quick_cols = st.columns(len(quick_prompts))
        for index, (label, prompt_text) in enumerate(quick_prompts):
            if quick_cols[index].button(label, use_container_width=True, key=f"quick_prompt_{project_dir.name}_{index}"):
                _run_chat_turn(app_root, project_dir, prompt_text, spinner="正在整理项目上下文...")

        with st.container(height=620, border=True):
            for message in messages:
                with st.chat_message(message["role"]):
                    _render_chat_message(message)

    with side_col:
        st.markdown("#### 下一步")
        st.info(_next_recommended_step(project_dir, metrics))
        _render_actions(app_root, project_dir, compact=True)
        st.markdown("#### 项目快照")
        _render_current_context(project_dir, manifest, metrics, current_stage)
        with st.expander("阶段产物", expanded=False):
            _render_artifacts(project_dir, current_stage, compact=True)
        with st.expander("运行日志", expanded=False):
            _render_logs(project_dir, compact=True)

    prompt = st.chat_input("你可以问我当前项目、所处阶段、论文材料或下一步建议。")
    if not prompt:
        return

    _run_chat_turn(app_root, project_dir, prompt, spinner="正在推进研究会话...")


def _render_papers_page(project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    _render_project_shell(project_dir, manifest, metrics, current_stage, compact=True)
    cards = _note_card_rows(project_dir)
    if not cards:
        st.info("还没有可读的论文卡片。")
        cols = st.columns(3)
        cols[0].metric("PDF", metrics["pdf_count"])
        cols[1].metric("解析文本", metrics["parsed_count"])
        cols[2].metric("卡片", metrics["card_count"])
        if int(metrics["pdf_count"]) > 0 and int(metrics["parsed_count"]) == 0:
            st.warning("已有 PDF，但还没有解析文本。优先运行 PDF 解析。")
        elif int(metrics["parsed_count"]) > 0:
            st.warning("已有解析文本，但还没有论文卡片。优先重建阅读摘要。")

        pdf_dir = project_dir / "03_papers" / "pdfs"
        pdfs = sorted(pdf_dir.glob("*.pdf"))[:24] if pdf_dir.exists() else []
        if pdfs:
            with st.expander("查看已下载 PDF", expanded=True):
                st.code("\n".join(path.name for path in pdfs), language="text")
        metadata = project_dir / "03_papers" / "metadata" / "literature_metadata.csv"
        if metadata.exists():
            with st.expander("查看文献元数据预览", expanded=False):
                st.code(_read_excerpt(metadata, 2600), language="text")
        return

    search_query = st.text_input("筛选论文卡片", placeholder="按标题或正文关键词搜索")
    filtered = [
        card
        for card in cards
        if not search_query
        or search_query.lower() in card["title"].lower()
        or search_query.lower() in card["body"].lower()
    ]
    if not filtered:
        st.info("没有匹配这组筛选条件的论文卡片。")
        return

    selected_key = f"paper_selected_{project_dir.name}"
    available_titles = [card["title"] for card in filtered]
    if st.session_state.get(selected_key) not in available_titles:
        st.session_state[selected_key] = available_titles[0]

    left_col, right_col = st.columns([0.82, 1.98], gap="large")

    with left_col:
        st.markdown(f"#### 论文卡片（{len(filtered)}）")
        selected_title = st.radio(
            "选择论文卡片",
            options=available_titles,
            key=selected_key,
            label_visibility="collapsed",
        )
        digest_path = project_dir / "04_reading" / "reading_digest.md"
        if digest_path.exists():
            with st.expander("阅读摘要预览", expanded=False):
                st.markdown(_read_excerpt(digest_path, 1600))

    selected = next((card for card in filtered if card["title"] == selected_title), filtered[0])

    with right_col:
        st.markdown(f"### {selected['title']}")
        st.caption(selected["path"])
        meta_left, meta_right, meta_extra = st.columns(3)
        meta_left.metric("卡片文件", "已就绪")
        meta_right.metric("解析文本", "已匹配" if selected.get("parsed_body") else "未匹配")
        meta_extra.metric("PDF", "已匹配" if selected.get("pdf_path") else "未匹配")

        tab_summary, tab_note, tab_parsed = st.tabs(["摘要", "论文卡片", "解析文本"])
        with tab_summary:
            st.markdown(selected["summary"])
        with tab_note:
            st.markdown(selected["body"])
        with tab_parsed:
            if selected.get("parsed_body"):
                st.markdown(selected["parsed_body"])
            else:
                st.caption("这张论文卡片还没有匹配到对应的解析文本。")

        with st.expander("查看文件路径", expanded=False):
            st.code(
                "\n".join(
                    [
                        f"note_card: {selected['path']}",
                        f"parsed: {selected.get('parsed_path') or '（未匹配）'}",
                        f"pdf: {selected.get('pdf_path') or '（未匹配）'}",
                    ]
                ),
                language="text",
            )


def _render_blueprint_page(project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    _render_project_shell(project_dir, manifest, metrics, current_stage, compact=True)
    backend_root = Path(st.session_state.get("hr_backend_root", project_dir.parents[1]))
    blueprint = backend_code_blueprint_status(backend_root, project_dir)
    writing = backend_writing_packet_status(backend_root, project_dir)
    columns = st.columns(4)
    columns[0].metric("蓝图", "就绪" if blueprint.get("ready") else "未完成")
    columns[1].metric("写作包", "已生成" if writing.get("exists") else "缺失")
    columns[2].metric("模块规格", metrics["module_spec_count"])
    columns[3].metric("状态", "受阻" if writing.get("blocked_by_blueprint") else "可推进")

    if blueprint.get("missing_sections"):
        st.warning("蓝图缺少这些章节：" + ", ".join(str(item).replace("## ", "") for item in blueprint["missing_sections"]))
    if blueprint.get("incomplete_sections"):
        st.warning("蓝图这些章节还不完整：" + ", ".join(str(item).replace("## ", "") for item in blueprint["incomplete_sections"]))

    tabs = st.tabs(["证据", "路线", "代码蓝图", "写作包", "模块规格"])
    with tabs[0]:
        _render_markdown_file(project_dir / "05_synthesis" / "paper_grounded_assessment.md", empty="还没有生成证据判断。")
    with tabs[1]:
        _render_markdown_file(project_dir / "06_ideation" / "route_refinement.md", empty="还没有生成路线细化结果。")
    with tabs[2]:
        _render_markdown_file(project_dir / "07_code" / "code_blueprint.md", empty="还没有生成代码蓝图。")
    with tabs[3]:
        _render_markdown_file(project_dir / "08_writing" / "writing_packet.md", empty="还没有生成写作交接包。")
    with tabs[4]:
        _render_markdown_file(project_dir / "07_code" / "decision_log.md", empty="还没有生成蓝图决策日志。")
        _render_markdown_file(project_dir / "07_code" / "blueprint_sync_checklist.md", empty="还没有生成蓝图同步清单。")
        spec_paths = sorted((project_dir / "07_code" / "module_specs").glob("*.md"))
        if not spec_paths:
            st.info("还没有生成模块规格页。")
        for index, path in enumerate(spec_paths):
            with st.expander(path.name, expanded=index == 0):
                _render_markdown_file(path, empty="这个模块规格页还是空的。")


def _render_project_admin_page(app_root: Path, project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    _render_project_shell(project_dir, manifest, metrics, current_stage, compact=True)
    settings = backend_load_settings(app_root)
    st.markdown("#### 项目文件")
    base_left, base_right = st.columns(2)
    base_left.text_input("后端来源", value=backend_label(app_root), disabled=True)
    base_left.text_input("项目目录", value=str(project_dir), disabled=True)
    base_left.text_input("当前阶段", value=_stage_label(current_stage), disabled=True)
    base_right.text_input("项目名", value=str((manifest.get("brief", {}) or {}).get("project_name", project_dir.name)), disabled=True)
    base_right.text_input("项目文件夹", value=project_dir.name, disabled=True)

    st.markdown("#### 运行与资源")
    run_left, run_right = st.columns(2)
    run_left.text_input("论文文件数", value=str(metrics["pdf_count"]), disabled=True)
    run_left.text_input("解析文本数", value=str(metrics["parsed_count"]), disabled=True)
    run_right.text_input("卡片数", value=str(metrics["card_count"]), disabled=True)
    run_right.text_input("模块规格数", value=str(metrics["module_spec_count"]), disabled=True)
    run_right.text_input("蓝图状态", value="已就绪" if metrics["blueprint_ready"] else "未完成", disabled=True)

    with st.expander("展开项目清单", expanded=False):
        st.json(manifest)

    with st.expander("展开运行配置", expanded=False):
        st.json(settings.to_dict())

    with st.expander("展开目录预览", expanded=False):
        st.code(_directory_preview(project_dir), language="text")

    with st.expander("展开会话状态", expanded=False):
        session_state_path = project_dir / "09_session" / "session_state.json"
        if session_state_path.exists():
            st.json(json.loads(session_state_path.read_text(encoding="utf-8")))
        else:
            st.caption("还没有保存的会话状态。")

    with st.expander("展开会话日志", expanded=False):
        _render_markdown_file(project_dir / "09_session" / "session_log.md", empty="还没有会话日志。")


def _render_project_shell(project_dir: Path, manifest: dict, metrics: dict, current_stage: str, compact: bool = False) -> None:
    brief = manifest.get("brief", {}) or {}
    summary = _project_summary_line(brief)
    recommendation = _next_recommended_step(project_dir, metrics)
    st.markdown(
        f"""
<div class="hr-page-head">
  <div class="hr-page-grid">
    <div>
      <div class="hr-project-title">{_escape_html(brief.get('project_name', project_dir.name))}</div>
      <div class="hr-muted">{_escape_html(summary)}</div>
    </div>
    <div class="hr-next-box">
      <div class="hr-stat-label">当前阶段</div>
      <div class="hr-next-value">{_escape_html(_stage_label(current_stage))}</div>
      <div class="hr-stat-label">下一步</div>
      <div class="hr-muted">{_escape_html(recommendation)}</div>
    </div>
  </div>
</div>
        """,
        unsafe_allow_html=True,
    )
    if compact:
        _render_metric_strip(metrics, compact=True)
    else:
        _render_metric_strip(metrics, compact=False)
        _render_stage_strip(manifest.get("stage_status", {}) or {}, current_stage)
    _render_project_health(project_dir, metrics)


def _render_metric_strip(metrics: dict, compact: bool = False) -> None:
    cards = [
        ("PDF", metrics["pdf_count"]),
        ("解析文本", metrics["parsed_count"]),
        ("卡片", metrics["card_count"]),
        ("蓝图", "已就绪" if metrics["blueprint_ready"] else "未完成"),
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
        status_display = _stage_status_label(status)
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
                status=_escape_html(status_display),
                description=_escape_html(description),
            )
        )
    st.markdown(f'<div class="hr-stage-grid">{"".join(items)}</div>', unsafe_allow_html=True)


def _render_current_context(project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    brief = manifest.get("brief", {}) or {}
    search_plan = manifest.get("search_plan", {}) or {}
    st.markdown(
        f"- 当前阶段：`{_stage_label(current_stage)}`  \n"
        f"- 论文文件 / 解析文本 / 卡片：`{metrics['pdf_count']} / {metrics['parsed_count']} / {metrics['card_count']}`  \n"
        f"- 时间窗口：`{search_plan.get('year_from', '(n/a)')}` 到 `{search_plan.get('year_to', '(n/a)')}`  \n"
        f"- 写作包：`{'已生成' if metrics.get('writing_exists') else '缺失'}`"
    )

    with st.expander("研究简报", expanded=False):
        st.markdown(f"- 领域：`{brief.get('domain', '（缺失）')}`")
        st.markdown(f"- 问题：{brief.get('problem_statement', '（缺失）')}")
        st.markdown(f"- 初始想法：{brief.get('initial_idea', '（缺失）')}")
        if brief.get("desired_outcomes"):
            st.markdown("**期望产出**")
            for item in brief["desired_outcomes"]:
                st.markdown(f"- {item}")

    with st.expander("检索计划", expanded=False):
        st.markdown(f"- 主题词桶：{', '.join(search_plan.get('topic_terms', [])[:6]) or '（无）'}")
        st.markdown(f"- 任务词桶：{', '.join(search_plan.get('task_terms', [])[:5]) or '（无）'}")
        st.markdown(f"- 方法词桶：{', '.join(search_plan.get('method_terms', [])[:5]) or '（无）'}")

    recent = _recent_artifacts(project_dir, limit=2)
    if recent:
        with st.expander("最近产物", expanded=False):
            for item in recent:
                st.caption(item["path"])
                st.markdown(item["excerpt"])


def _render_artifacts(project_dir: Path, current_stage: str, compact: bool = False) -> None:
    paths = [project_dir / rel for rel in ARTIFACTS_BY_STAGE.get(current_stage, [])]
    if current_stage == "04_reading":
        paths.extend(sorted((project_dir / "04_reading" / "cards").glob("*.md"))[:4])
    cards = [path for path in paths if path.exists()]
    if not cards:
        st.info("当前阶段还没有可展示的产物。")
        return
    st.caption(f"当前展示 {len(cards)} 份阶段相关文档。")
    if compact:
        st.code("\n".join(path.relative_to(project_dir).as_posix() for path in cards), language="text")
        return
    for path in cards:
        with st.expander(path.relative_to(project_dir).as_posix(), expanded=False):
            st.markdown(_read_excerpt(path, 2600))


def _render_actions(app_root: Path, project_dir: Path, compact: bool = False) -> None:
    actions = _ordered_actions(project_dir, metrics=_project_metrics(project_dir))
    if compact:
        actions = actions[:3]
    step = 1 if compact else 2
    for start in range(0, len(actions), step):
        cols = st.columns(2) if not compact else [st.container()]
        row = actions[start : start + step]
        for idx, action in enumerate(row):
            label = action["label"]
            if action["recommended"]:
                label = f"推荐：{label}"
            if cols[idx].button(label, use_container_width=True, key=f"action_{action['key']}"):
                _run_chat_command_action(app_root, project_dir, action["command"])
            cols[idx].caption(action["hint"])

    if not compact:
        st.caption("检索与解析会调用项目内 runtime 脚本。")


def _run_chat_command_action(app_root: Path, project_dir: Path, command: str) -> None:
    _run_chat_turn(app_root, project_dir, command, spinner="正在执行研究命令...")


def _run_chat_turn(app_root: Path, project_dir: Path, prompt: str, spinner: str) -> None:
    messages = st.session_state["hr_chat_messages"].setdefault(project_dir.name, [])
    before_snapshot = _artifact_snapshot(project_dir)
    messages.append({"role": "user", "content": prompt})
    with st.spinner(spinner):
        replies = process_streamlit_turn(app_root, project_dir, prompt)
    for reply in replies:
        if reply.strip():
            messages.append({"role": "assistant", "content": reply})
    _append_artifact_updates_to_chat(messages, project_dir, before_snapshot, prompt)
    st.rerun()


def _render_logs(project_dir: Path, compact: bool = False) -> None:
    paths = [
        project_dir / "09_session" / "session_log.md",
        project_dir / "03_papers" / "metadata" / "literature_run_log.txt",
        project_dir / "03_papers" / "metadata" / "ieee_run_log.txt",
        project_dir / "03_papers" / "runtime" / "mineru_run_log.txt",
    ]
    if compact:
        existing = [path.relative_to(project_dir).as_posix() for path in paths if path.exists()]
        if existing:
            st.code("\n".join(existing), language="text")
        else:
            st.caption("暂无日志文件。")
        return
    for path in paths:
        with st.expander(path.relative_to(project_dir).as_posix(), expanded=False):
            if path.exists():
                st.markdown(_read_excerpt(path, 2600))
            else:
                st.caption("暂无内容。")


def _render_markdown_file(path: Path, empty: str) -> None:
    if not path.exists():
        st.info(empty)
        return
    st.markdown(path.read_text(encoding="utf-8", errors="ignore"))


def _render_chat_message(message: dict[str, object]) -> None:
    if message.get("kind") == "artifact_full":
        _render_artifact_full_message(message)
        return
    st.markdown(str(message.get("content", "")))


def _render_artifact_bundle_message(message: dict[str, object]) -> None:
    st.markdown(str(message.get("content", "本轮有文档更新。")))
    artifacts = list(message.get("artifacts", []) or [])
    for index, artifact in enumerate(artifacts, start=1):
        title = str(artifact.get("title", "") or artifact.get("path", f"artifact-{index}"))
        relative = str(artifact.get("path", ""))
        body = str(artifact.get("body", "") or "")
        with st.expander(f"{index}. {title}", expanded=index == 1):
            if relative:
                st.caption(relative)
            if body.strip():
                st.markdown(body)
            else:
                st.caption("这个文件目前还是空的。")

def _render_artifact_full_message(message: dict[str, object]) -> None:
    st.markdown(str(message.get("content", "本轮已生成文档产物。")))
    title = str(message.get("title", "文档产物"))
    st.markdown(f"### {title}")
    relative = str(message.get("path", ""))
    if relative:
        st.caption(relative)
    body = str(message.get("body", "") or "")
    if body.strip():
        with st.container(height=560, border=True):
            st.markdown(body)
    else:
        st.caption("这个文件目前还是空的。")


def _artifact_snapshot(project_dir: Path) -> dict[str, int]:
    snapshot: dict[str, int] = {}
    for path in _iter_project_markdown_paths(project_dir):
        snapshot[path.relative_to(project_dir).as_posix()] = path.stat().st_mtime_ns
    return snapshot


def _iter_project_markdown_paths(project_dir: Path):
    for path in sorted(project_dir.rglob("*.md")):
        relative = path.relative_to(project_dir).as_posix()
        if path.name.startswith("_template"):
            continue
        if relative.startswith("03_papers/parsed_markdown/"):
            continue
        yield path


def _append_artifact_updates_to_chat(
    messages: list[dict[str, str]],
    project_dir: Path,
    before_snapshot: dict[str, int],
    trigger_text: str,
) -> None:
    artifact_message = _artifact_message_from_snapshot(project_dir, before_snapshot, trigger_text)
    if artifact_message:
        messages.append(artifact_message)


def _artifact_message_from_snapshot(
    project_dir: Path,
    before_snapshot: dict[str, int],
    trigger_text: str,
) -> dict[str, object] | None:
    after_snapshot = _artifact_snapshot(project_dir)
    changed = [
        relative
        for relative, mtime_ns in after_snapshot.items()
        if before_snapshot.get(relative) != mtime_ns
    ]
    if not changed:
        return None

    primary_relative = _select_primary_artifact(changed, trigger_text)
    if not primary_relative:
        return None

    path = project_dir / primary_relative
    if not path.exists():
        return None

    body = path.read_text(encoding="utf-8", errors="ignore")

    return {
        "role": "assistant",
        "kind": "artifact_full",
        "content": "本轮生成了这个 Markdown 文件：",
        "path": primary_relative,
        "title": _artifact_title(path),
        "body": body,
    }

    return {
        "role": "assistant",
        "kind": "artifact_full",
        "content": f"本轮共更新 {len(artifacts)} 个 Markdown 文件。",
        "artifacts": artifacts,
    }

def _select_primary_artifact(changed: list[str], trigger_text: str) -> str | None:
    lowered = trigger_text.strip().lower()
    command_map = [
        (("/codegen",), "07_code/code_blueprint.md"),
        (("/write",), "08_writing/writing_packet.md"),
        (("/assess",), "05_synthesis/paper_grounded_assessment.md"),
        (("/adopt",), "06_ideation/route_refinement.md"),
        (("/summarize",), "04_reading/reading_digest.md"),
    ]
    for triggers, target in command_map:
        if any(token in lowered for token in triggers) and target in changed:
            return target

    priority = [
        "07_code/code_blueprint.md",
        "08_writing/writing_packet.md",
        "05_synthesis/paper_grounded_assessment.md",
        "06_ideation/route_refinement.md",
        "04_reading/reading_digest.md",
    ]
    for target in priority:
        if target in changed:
            return target

    filtered = [
        relative
        for relative in changed
        if not relative.startswith("09_session/")
        and "/live_" not in relative
        and "search_plan_seed.md" not in relative
        and "search_queries.md" not in relative
        and "external_tool_notes.md" not in relative
    ]
    if filtered:
        return filtered[0]
    return changed[0] if changed else None


def _artifact_title(path: Path) -> str:
    if path.parent.name == "cards":
        text = path.read_text(encoding="utf-8", errors="ignore")
        return _extract_note_card_title(text, path.stem)
    text = path.read_text(encoding="utf-8", errors="ignore")
    label_map = {
        "reading_digest.md": "阅读摘要",
        "paper_grounded_assessment.md": "证据判断",
        "route_refinement.md": "路线细化",
        "code_blueprint.md": "代码蓝图",
        "writing_packet.md": "写作交接包",
    }
    return label_map.get(path.name, _first_heading(text, path.stem))


def _project_metrics(project_dir: Path) -> dict[str, object]:
    backend_root = Path(st.session_state.get("hr_backend_root", project_dir.parents[1]))
    blueprint = backend_code_blueprint_status(backend_root, project_dir)
    writing = backend_writing_packet_status(backend_root, project_dir)
    return {
        "pdf_count": _count_files(project_dir / "03_papers" / "pdfs", {".pdf"}),
        "parsed_count": _count_files(project_dir / "03_papers" / "parsed_markdown", {".md", ".txt"}),
        "card_count": _count_files(project_dir / "04_reading" / "cards", {".md"}, skip_prefix="_template"),
        "module_spec_count": _count_files(project_dir / "07_code" / "module_specs", {".md"}),
        "blueprint_ready": bool(blueprint.get("ready")),
        "assessment_ready": (project_dir / "05_synthesis" / "paper_grounded_assessment.md").exists(),
        "writing_exists": bool(writing.get("exists")),
        "writing_stale": bool(writing.get("stale")),
    }


def _next_recommended_step(project_dir: Path, metrics: dict[str, object]) -> str:
    assessment_exists = (project_dir / "05_synthesis" / "paper_grounded_assessment.md").exists()
    writing_status = backend_writing_packet_status(
        Path(st.session_state.get("hr_backend_root", project_dir.parents[1])),
        project_dir,
    )

    if int(metrics["parsed_count"]) > 0 and int(metrics["card_count"]) == 0:
        return "先重建阅读摘要，生成论文卡片和阅读摘要。"
    if int(metrics["card_count"]) > 0 and not assessment_exists:
        return "先生成证据判断，把论文证据压成路线判断。"
    if assessment_exists and not bool(metrics["blueprint_ready"]):
        return "先生成代码蓝图，明确最小可行实现方案。"
    if bool(metrics["blueprint_ready"]) and (not writing_status.get("exists") or writing_status.get("stale")):
        return "先生成写作交接包，整理后续写作所需材料。"
    return "优先在工作台继续提问，确认当前主路线或证据缺口。"


def _project_health_notes(project_dir: Path, metrics: dict[str, object]) -> list[str]:
    notes: list[str] = []
    pdf_count = int(metrics.get("pdf_count", 0) or 0)
    parsed_count = int(metrics.get("parsed_count", 0) or 0)
    card_count = int(metrics.get("card_count", 0) or 0)
    has_late_artifacts = bool(metrics.get("assessment_ready")) or bool(metrics.get("blueprint_ready")) or bool(
        metrics.get("writing_exists")
    )

    if pdf_count > 0 and parsed_count == 0:
        notes.append("已有 PDF，但没有解析文本。")
    if parsed_count > 0 and card_count == 0:
        notes.append("已有解析文本，但没有论文卡片。")
    if has_late_artifacts and card_count == 0:
        notes.append("已有后续材料，但本地论文卡片缺失；建议核对是否为历史迁移项目。")
    if metrics.get("writing_stale"):
        notes.append("写作交接包需要刷新。")
    return notes


def _render_project_health(project_dir: Path, metrics: dict[str, object]) -> None:
    notes = _project_health_notes(project_dir, metrics)
    if not notes:
        return
    with st.expander("项目体检", expanded=True):
        for note in notes:
            st.markdown(f"- {note}")


def _llm_runtime_status(app_root: Path) -> dict[str, str | bool]:
    settings = backend_load_settings(app_root)
    client = create_llm_client(app_root, settings)
    if client.available:
        provider = re.sub(r"^https?://", "", client.base_url or settings.llm_base_url).rstrip("/")
        return {
            "available": True,
            "label": "在线",
            "description": "当前会优先调用在线模型生成回答；如果接口异常，才会回退到本地离线整理。",
            "meta": f"后端：{backend_label(app_root)} | 模型：{client.model} | 接口：{provider}",
        }
    return {
        "available": False,
        "label": "离线",
        "description": "当前只基于本地项目文件做整理回答。要启用在线回答，请在项目根目录配置 .env 中的 HR_LLM_API_KEY / HR_LLM_BASE_URL / HR_LLM_MODEL。",
        "meta": f"后端：{backend_label(app_root)} | 未检测到可用的在线模型配置",
    }


def _ordered_actions(project_dir: Path, metrics: dict[str, object]) -> list[dict[str, object]]:
    assessment_exists = (project_dir / "05_synthesis" / "paper_grounded_assessment.md").exists()
    writing_status = backend_writing_packet_status(
        Path(st.session_state.get("hr_backend_root", project_dir.parents[1])),
        project_dir,
    )

    actions = [
        {
            "key": "retrieve",
            "label": "运行文献获取",
            "command": "/run_retrieve",
            "recommended": int(metrics["pdf_count"]) == 0 and int(metrics["parsed_count"]) == 0,
            "hint": "触发 arXiv / Springer 文献检索与开放 PDF 下载桥接。",
            "rank": 0 if int(metrics["pdf_count"]) == 0 and int(metrics["parsed_count"]) == 0 else 8,
        },
        {
            "key": "mineru",
            "label": "运行 PDF 解析",
            "command": "/run_mineru",
            "recommended": int(metrics["pdf_count"]) > 0 and int(metrics["parsed_count"]) == 0,
            "hint": "把已下载的 PDF 解析成 markdown，继续后面的阅读流程。",
            "rank": 1 if int(metrics["pdf_count"]) > 0 and int(metrics["parsed_count"]) == 0 else 9,
        },
        {
            "key": "summarize",
            "label": "重建阅读摘要",
            "command": "/summarize",
            "recommended": int(metrics["parsed_count"]) > 0 and int(metrics["card_count"]) == 0,
            "hint": "从解析文本生成论文卡片和阅读摘要。",
            "rank": 2 if int(metrics["parsed_count"]) > 0 and int(metrics["card_count"]) == 0 else 10,
        },
        {
            "key": "assessment",
            "label": "生成证据判断",
            "command": "/assess",
            "recommended": int(metrics["card_count"]) > 0 and not assessment_exists,
            "hint": "把论文卡片压缩成路线判断和证据结论。",
            "rank": 3 if int(metrics["card_count"]) > 0 and not assessment_exists else 11,
        },
        {
            "key": "blueprint",
            "label": "生成代码蓝图",
            "command": "/codegen",
            "recommended": assessment_exists and not bool(metrics["blueprint_ready"]),
            "hint": "把研究路线转成可执行的最小实现方案。",
            "rank": 4 if assessment_exists and not bool(metrics["blueprint_ready"]) else 12,
        },
        {
            "key": "writing",
            "label": "生成写作交接包",
            "command": "/write",
            "recommended": bool(metrics["blueprint_ready"]) and (not writing_status.get("exists") or writing_status.get("stale")),
            "hint": "冻结当前材料，交给后续写作流程使用。",
            "rank": 5 if bool(metrics["blueprint_ready"]) and (not writing_status.get("exists") or writing_status.get("stale")) else 13,
        },
    ]
    return sorted(actions, key=lambda item: (item["rank"], item["label"]))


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


def _stage_status_label(status: str) -> str:
    mapping = {
        "completed": "已完成",
        "in_progress": "进行中",
        "pending": "待开始",
        "ready": "就绪",
        "failed": "失败",
    }
    return mapping.get(str(status).lower(), str(status))


def _project_summary_line(brief: dict) -> str:
    pieces = [
        str(brief.get("domain", "") or "").strip(),
        str(brief.get("problem_statement", "") or "").strip(),
        str(brief.get("writing_goal", "") or "").strip(),
    ]
    pieces = [piece for piece in pieces if piece]
    return " | ".join(pieces) if pieces else "这个项目已经有一套落在文件系统里的研究轨迹，可以直接开始查看和推进。"


def _ensure_project_chat_seed(app_root: Path, project_dir: Path, manifest: dict, metrics: dict, current_stage: str) -> None:
    store = st.session_state["hr_chat_messages"]
    if project_dir.name in store:
        return
    ensure_streamlit_session(app_root, project_dir)
    history = _load_session_messages(project_dir)
    if history:
        store[project_dir.name] = history
        return
    brief = manifest.get("brief", {}) or {}
    intro = "\n".join(
        [
            f"我正在查看项目 `{brief.get('project_name', project_dir.name)}`。",
            f"当前阶段：`{_stage_label(current_stage)}`。",
            f"领域：{brief.get('domain', '（缺失）')}",
            f"问题：{brief.get('problem_statement', '（缺失）')}",
            f"现有材料：{metrics['pdf_count']} 份论文文件、{metrics['parsed_count']} 份解析文本、{metrics['card_count']} 张论文卡片。",
            "你可以直接问我当前路线、相关论文、证据缺口，或者下一步该怎么推进，我会尽量基于本地材料回答。",
        ]
    )
    store[project_dir.name] = [{"role": "assistant", "content": intro}]


def _load_session_messages(project_dir: Path, limit: int = 40) -> list[dict[str, object]]:
    path = project_dir / "09_session" / "session_log.md"
    if not path.exists():
        return []

    text = path.read_text(encoding="utf-8", errors="ignore")
    pattern = re.compile(r"(?m)^## (Agent|User|System) \| .+$")
    matches = list(pattern.finditer(text))
    if not matches:
        return []

    messages: list[dict[str, object]] = []
    for index, match in enumerate(matches):
        speaker = match.group(0).split(" | ", 1)[0].replace("## ", "").strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        if not body:
            continue
        role = "user" if speaker == "User" else "assistant"
        if speaker == "System":
            artifact_message = _artifact_message_from_session_system(project_dir, body)
            if artifact_message:
                messages.append(artifact_message)
                continue
            body = f"**系统**\n\n{body}"
        messages.append({"role": role, "content": body})
    return _dedupe_loaded_artifact_messages(messages)[-limit:]


def _artifact_message_from_session_system(project_dir: Path, body: str) -> dict[str, object] | None:
    relative = _artifact_relative_from_text(project_dir, body)
    if not relative:
        return None

    path = project_dir / relative
    if not path.exists() or not path.is_file():
        return None

    return {
        "role": "assistant",
        "kind": "artifact_full",
        "content": "已从会话日志恢复这个 Markdown 产物：",
        "path": relative,
        "title": _artifact_title(path),
        "body": path.read_text(encoding="utf-8", errors="ignore"),
    }


def _artifact_relative_from_text(project_dir: Path, text: str) -> str | None:
    known_paths = [
        "04_reading/reading_digest.md",
        "05_synthesis/paper_grounded_assessment.md",
        "06_ideation/route_refinement.md",
        "07_code/code_blueprint.md",
        "08_writing/writing_packet.md",
    ]
    normalized = str(text or "").replace("\\", "/")
    for relative in known_paths:
        if relative in normalized and (project_dir / relative).exists():
            return relative

    project_name = project_dir.name.replace("\\", "/")
    match = re.search(rf"{re.escape(project_name)}/([^|\n\r]+?\.md)\b", normalized)
    if not match:
        return None

    candidate = match.group(1).strip().lstrip("/")
    if candidate.startswith("03_papers/parsed_markdown/"):
        return None
    if (project_dir / candidate).exists():
        return candidate
    return None


def _dedupe_loaded_artifact_messages(messages: list[dict[str, object]]) -> list[dict[str, object]]:
    seen_paths: set[str] = set()
    kept_reversed: list[dict[str, object]] = []
    for message in reversed(messages):
        if message.get("kind") == "artifact_full":
            path = str(message.get("path", ""))
            if path in seen_paths:
                continue
            seen_paths.add(path)
        kept_reversed.append(message)
    return list(reversed(kept_reversed))


def _answer_user_question(
    app_root: Path,
    project_dir: Path,
    manifest: dict,
    metrics: dict,
    current_stage: str,
    question: str,
) -> str:
    settings = backend_load_settings(app_root)
    client = create_llm_client(app_root, settings)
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
        f"- 现有材料规模是 `{metrics['pdf_count']}` 份论文文件、`{metrics['parsed_count']}` 份解析文本、`{metrics['card_count']}` 张论文卡片。",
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
        title = _extract_note_card_title(body, path.stem)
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


def _extract_note_card_title(text: str, fallback: str) -> str:
    lines = text.splitlines()
    in_citation = False
    for raw_line in lines:
        line = raw_line.strip()
        if line.startswith("## "):
            in_citation = line.lower() == "## citation"
            continue
        if not in_citation:
            continue
        match = re.match(r"^-\s*(?:\*\*)?title(?:\*\*)?\s*:\s*(.+?)\s*$", line, flags=re.I)
        if match:
            value = match.group(1).strip()
            if value:
                return value
    heading = _first_heading(text, fallback)
    if heading.strip().lower() == "paper note card":
        return fallback
    return heading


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
