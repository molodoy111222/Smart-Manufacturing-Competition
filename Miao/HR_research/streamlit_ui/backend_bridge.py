from __future__ import annotations

import contextlib
import hashlib
import importlib
import importlib.util
import io
import os
import re
import sys
from functools import lru_cache
from pathlib import Path
from types import ModuleType
from typing import Any


UI_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = UI_ROOT.parents[1]
DEFAULT_TANG_ROOT = REPO_ROOT / "Tang" / "HR_research"


def resolve_backend_root(preferred_root: Path | None = None) -> Path:
    override = os.getenv("HR_STREAMLIT_BACKEND_ROOT", "").strip()
    if override:
        candidate = Path(override).expanduser().resolve()
        if _looks_like_backend_root(candidate):
            return candidate

    if _looks_like_backend_root(DEFAULT_TANG_ROOT):
        return DEFAULT_TANG_ROOT.resolve()

    candidate = (preferred_root or UI_ROOT).resolve()
    if _looks_like_backend_root(candidate):
        return candidate
    return UI_ROOT


def backend_label(backend_root: Path) -> str:
    backend_root = backend_root.resolve()
    if backend_root == UI_ROOT.resolve():
        return "Miao"
    if backend_root == DEFAULT_TANG_ROOT.resolve():
        return "Tang"
    return backend_root.name


def load_settings(root: Path):
    return _backend_attr(root, "config", "load_settings")(root=root)


def create_llm_client(root: Path, settings: Any):
    client_cls = _backend_attr(root, "llm_client", "OpenAICompatClient")
    return client_cls.from_runtime(root, settings)


def parse_research_brief(root: Path, brief_path: Path):
    return _backend_attr(root, "intake", "parse_research_brief")(brief_path)


def build_search_plan(root: Path, brief: Any, settings: Any, client: Any = None):
    return _backend_attr(root, "query_builder", "build_search_plan")(brief, settings, client=client)


def bootstrap_project(
    root: Path,
    brief: Any,
    search_plan: Any,
    settings: Any,
    source_brief_path: Path | None = None,
):
    return _backend_attr(root, "project", "bootstrap_project")(
        root=root,
        brief=brief,
        search_plan=search_plan,
        settings=settings,
        source_brief_path=source_brief_path,
    )


def load_project_manifest(root: Path, project_dir: Path):
    return _backend_attr(root, "project", "load_project_manifest")(project_dir)


def code_blueprint_status(root: Path, project_dir: Path):
    return _backend_attr(root, "codegen", "code_blueprint_status")(project_dir)


def writing_packet_status(root: Path, project_dir: Path):
    return _backend_attr(root, "writing", "writing_packet_status")(project_dir)


def ensure_streamlit_session(root: Path, project_dir: Path) -> list[str]:
    interactive, client, state = _prepare_runtime_for_streamlit(root, project_dir)
    outputs: list[str] = []

    if not _session_log_exists(project_dir):
        _, maintenance_output = _capture_console_output(
            lambda: interactive._advance_stage_if_ready(project_dir, state)
        )
        maintenance_text = _normalize_console_output(maintenance_output)
        if maintenance_text:
            outputs.append(maintenance_text)

        _, refresh_output = _capture_console_output(
            lambda: interactive._auto_refresh_writing_packet(project_dir, state, client)
        )
        refresh_text = _normalize_console_output(refresh_output)
        if refresh_text:
            outputs.append(refresh_text)

        if not state.pop("suppress_next_agent_turn", False):
            agent_text = interactive._agent_message(client, project_dir, state)
            state["last_agent_response"] = agent_text
            state["last_agent_stage"] = state["current_stage"]
            state["continuation_pending"] = interactive.TRUNCATION_NOTICE in agent_text
            state["continuation_mode"] = "agent_message" if state["continuation_pending"] else ""
            interactive._append_session(project_dir, "Agent", agent_text)
            interactive._append_stage_note(project_dir, state["current_stage"], "Agent", agent_text)
            outputs.append(agent_text)

    interactive._save_session_state(project_dir, state)
    return outputs


def process_streamlit_turn(root: Path, project_dir: Path, user_text: str) -> list[str]:
    interactive, client, state = _prepare_runtime_for_streamlit(root, project_dir)
    outputs: list[str] = []
    user_text = _normalize_user_command(root, str(user_text or "").strip())
    if not user_text:
        return outputs

    state["last_user_text"] = user_text

    if user_text == "/exit":
        interactive._append_session(project_dir, "User", "/exit")
        interactive._save_session_state(project_dir, state)
        return [f"本轮交互结束。项目目录：{project_dir}"]

    if user_text.startswith("/"):
        handled = False

        def _run_command() -> bool:
            nonlocal handled
            handled = interactive._handle_command(project_dir, state, client, user_text)
            return handled

        _, command_output = _capture_console_output(_run_command)
        command_text = _normalize_console_output(command_output)
        if handled:
            state["suppress_next_agent_turn"] = False
            interactive._save_session_state(project_dir, state)
            if command_text:
                outputs.append(command_text)
            return outputs
        interactive._save_session_state(project_dir, state)
        return [command_text or "未知命令，输入 `/help` 查看支持的命令。"]

    if interactive._is_continue_request(user_text) and state.get("continuation_pending"):
        stage_for_continue = state.get("last_agent_stage", state["current_stage"])
        interactive._append_session(project_dir, "User", user_text)
        interactive._append_stage_note(project_dir, stage_for_continue, "User", user_text)
        if state.get("continuation_mode") == "code_blueprint":
            _, continuation_output = _capture_console_output(
                lambda: interactive._continue_codegen(project_dir, state, client)
            )
            continuation_text = _normalize_console_output(continuation_output)
            state["suppress_next_agent_turn"] = False
            interactive._save_session_state(project_dir, state)
            if continuation_text:
                outputs.append(continuation_text)
            return outputs

        continuation_text = interactive._continue_agent_message(client, project_dir, state)
        state["last_agent_response"] = continuation_text
        state["last_agent_stage"] = stage_for_continue
        state["continuation_pending"] = interactive.TRUNCATION_NOTICE in continuation_text
        state["continuation_mode"] = "agent_message" if state["continuation_pending"] else ""
        state["suppress_next_agent_turn"] = False
        interactive._append_session(project_dir, "Agent", continuation_text)
        interactive._append_stage_note(project_dir, stage_for_continue, "Agent", continuation_text)
        interactive._save_session_state(project_dir, state)
        return [continuation_text]

    state["continuation_pending"] = False
    state["continuation_mode"] = ""

    shortcut_stage = state["current_stage"]
    shortcut_handled = False

    def _run_shortcut() -> bool:
        nonlocal shortcut_handled
        shortcut_handled = interactive._handle_stage_shortcut(project_dir, state, client, user_text)
        return shortcut_handled

    _, shortcut_output = _capture_console_output(_run_shortcut)
    shortcut_text = _normalize_console_output(shortcut_output)
    if shortcut_handled:
        interactive._append_session(project_dir, "User", user_text)
        interactive._append_stage_note(project_dir, shortcut_stage, "User", user_text)
        state["suppress_next_agent_turn"] = False
        interactive._save_session_state(project_dir, state)
        if shortcut_text:
            outputs.append(shortcut_text)
        return outputs

    interactive._append_session(project_dir, "User", user_text)
    interactive._append_stage_note(project_dir, state["current_stage"], "User", user_text)

    followup_handled = False

    def _run_followup() -> bool:
        nonlocal followup_handled
        followup_handled = interactive._handle_followup_search_request(project_dir, state, client, user_text)
        return followup_handled

    _, followup_output = _capture_console_output(_run_followup)
    followup_text = _normalize_console_output(followup_output)
    if followup_handled:
        state["suppress_next_agent_turn"] = False
        interactive._save_session_state(project_dir, state)
        if followup_text:
            outputs.append(followup_text)
        return outputs

    stage = state["current_stage"]
    state["total_rounds"] += 1
    state["stage_rounds"][stage] = state["stage_rounds"].get(stage, 0) + 1

    if stage == "scope":
        interactive._write_scope_notes(project_dir, user_text)
        interactive._update_search_plan_from_feedback(project_dir, user_text, stage="scope", client=client)
        interactive._update_stage(project_dir, stage, "in_progress")
    elif stage == "search":
        interactive._write_search_notes(project_dir, user_text)
        interactive._update_search_plan_from_feedback(project_dir, user_text, stage="search", client=client)
        interactive._update_stage(project_dir, stage, "in_progress")
    elif stage == "assessment":
        interactive._write_assessment_feedback(project_dir, user_text)
        interactive._update_stage(project_dir, stage, "in_progress")
    elif stage == "ideation":
        interactive._write_ideation_summary(project_dir, user_text)
        interactive._update_stage(project_dir, stage, "in_progress")
    elif stage == "code":
        interactive._write_code_notes(project_dir, user_text)
        interactive._update_stage(project_dir, stage, "in_progress")
    elif stage == "writing":
        interactive._append_stage_note(project_dir, "writing", "User", user_text)
        state["actions"]["writing_packet_generated"] = False

    _, maintenance_output = _capture_console_output(
        lambda: interactive._advance_stage_if_ready(project_dir, state)
    )
    maintenance_text = _normalize_console_output(maintenance_output)
    if maintenance_text:
        outputs.append(maintenance_text)

    _, refresh_output = _capture_console_output(
        lambda: interactive._auto_refresh_writing_packet(project_dir, state, client)
    )
    refresh_text = _normalize_console_output(refresh_output)
    if refresh_text:
        outputs.append(refresh_text)

    if not state.pop("suppress_next_agent_turn", False):
        agent_text = interactive._agent_message(client, project_dir, state)
        state["last_agent_response"] = agent_text
        state["last_agent_stage"] = state["current_stage"]
        state["continuation_pending"] = interactive.TRUNCATION_NOTICE in agent_text
        state["continuation_mode"] = "agent_message" if state["continuation_pending"] else ""
        interactive._append_session(project_dir, "Agent", agent_text)
        interactive._append_stage_note(project_dir, state["current_stage"], "Agent", agent_text)
        outputs.append(agent_text)

    interactive._save_session_state(project_dir, state)
    return outputs


def _normalize_user_command(root: Path, user_text: str) -> str:
    if user_text != "/run_retrieve":
        return user_text
    help_text = ""
    interactive = _backend_module(root, "interactive")
    if hasattr(interactive, "_show_help"):
        try:
            help_text = str(interactive._show_help() or "")
        except Exception:
            help_text = ""
    if "/run_retrieve" in help_text:
        return user_text
    return "/run_ieee"


def _prepare_runtime_for_streamlit(root: Path, project_dir: Path):
    interactive = _backend_module(root, "interactive")
    settings = load_settings(root)
    client = create_llm_client(root, settings)
    interactive._sync_project_manifest(project_dir, settings)
    state = interactive._load_session_state(project_dir)
    interactive._sync_state_with_files(project_dir, state)
    return interactive, client, state


def _looks_like_backend_root(path: Path) -> bool:
    return (path / "src" / "hr_research" / "__init__.py").exists()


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


def _backend_attr(root: Path, module_name: str, attr_name: str):
    module = _backend_module(root, module_name)
    return getattr(module, attr_name)


def _backend_module(root: Path, module_name: str) -> ModuleType:
    backend_root = resolve_backend_root(root)
    if backend_root.resolve() == UI_ROOT.resolve():
        return importlib.import_module(f"hr_research.{module_name}")

    alias = _ensure_backend_package_loaded(backend_root)
    return importlib.import_module(f"{alias}.{module_name}")


@lru_cache(maxsize=4)
def _ensure_backend_package_loaded(backend_root: Path) -> str:
    package_root = (backend_root / "src" / "hr_research").resolve()
    init_path = package_root / "__init__.py"
    if not init_path.exists():
        raise FileNotFoundError(f"Backend package not found: {init_path}")

    digest = hashlib.md5(str(package_root).encode("utf-8")).hexdigest()[:8]
    alias = f"streamlit_backend_hr_research_{digest}"
    if alias in sys.modules:
        return alias

    spec = importlib.util.spec_from_file_location(
        alias,
        init_path,
        submodule_search_locations=[str(package_root)],
    )
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load backend package from {init_path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[alias] = module
    spec.loader.exec_module(module)
    return alias
