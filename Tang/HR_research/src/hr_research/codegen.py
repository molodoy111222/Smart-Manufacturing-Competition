from __future__ import annotations

import os
import re
from pathlib import Path

from .io_utils import ensure_dir, write_text
from .llm_client import OpenAICompatClient
from .papers import collect_layered_note_card_context
from .project import load_project_manifest


REQUIRED_BLUEPRINT_SECTIONS = [
    "## Module Graph",
    "## Prototype File Tree",
    "## Training Workflow",
    "## Evaluation Script Checklist",
]

LAYERED_OVERVIEW_SECTIONS = [
    "## Purpose And Usage",
    "## Frozen Defaults",
    "## Decision And Traceability",
    "## Change Protocol",
]

LAYERED_MODULE_SPEC_FILES = [
    "01_data_and_interfaces.md",
    "02_core_components.md",
    "03_training_runtime.md",
    "04_evaluation_protocol.md",
]

LAYERED_SYNC_CHECKLIST_HEADINGS = [
    "## Goal",
    "## Step 1: Identify New Decisions",
    "## Step 2: Update Module Specs",
    "## Step 3: Update Blueprint Overview",
    "## Step 4: Check For Silent Drift",
    "## Step 5: Mark Open Items Explicitly",
    "## Exit Condition",
]

REQUIRED_DECISION_LOG_FIELDS = [
    "`status`",
    "`date`",
    "`topic`",
    "`decision`",
    "`rationale`",
    "`affects`",
    "`sources`",
    "`supersedes`",
]

REQUIRED_MODULE_SPEC_HEADINGS = [
    "## Status",
    "## Purpose",
    "## Blueprint Anchors",
    "## Frozen Defaults And Contracts",
    "## Non-Goals",
    "## Open Hooks",
]

REQUIRED_BLUEPRINT_SUBSECTIONS = {
    "## Module Graph": [
        "### Module Responsibilities",
        "### Interfaces And Data Contracts",
        "### Risks And Deferred Decisions",
    ],
    "## Prototype File Tree": [
        "### Prototype Tree",
        "### File Responsibilities",
        "### Config And Artifact Anchors",
    ],
    "## Training Workflow": [
        "### Training Stages",
        "### Runtime Entry Points",
        "### Logging Checkpoints And Failure Gates",
    ],
    "## Evaluation Script Checklist": [
        "### Evaluation Scripts",
        "### Metrics And Tables",
        "### Ablations And Baselines",
    ],
}

BLUEPRINT_EXCLUDED_NAMES = {
    "code_blueprint.md",
    "code_blueprint_template.md",
    "decision_log.md",
    "blueprint_sync_checklist.md",
    "code_refinement_notes.md",
    "live_code_dialogue.md",
}

CODE_ARTIFACT_EXTENSIONS = {
    ".py",
    ".ipynb",
    ".yaml",
    ".yml",
    ".json",
    ".toml",
    ".ini",
    ".txt",
    ".md",
}

TRUNCATION_MARKER = "[HR Notice]"
CONTEXT_OMISSION_MARKER = "[HR Context Notice]"


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _strip_truncation_notice(text: str) -> str:
    marker_index = text.find(TRUNCATION_MARKER)
    if marker_index >= 0:
        return text[:marker_index].rstrip()
    return text.strip()


def _has_truncation_notice(text: str) -> bool:
    return TRUNCATION_MARKER in text


def _bounded_max_tokens(raw: str, default: int) -> int:
    raw = raw.strip()
    if raw.isdigit():
        return max(1200, min(12000, int(raw)))
    return default


def _codegen_max_tokens() -> int:
    raw = os.getenv("HR_CODEGEN_MAX_TOKENS", "").strip()
    if raw:
        return _bounded_max_tokens(raw, 8000)
    return _bounded_max_tokens(os.getenv("HR_INTERACTIVE_MAX_TOKENS", ""), 8000)


def _codegen_continue_max_tokens() -> int:
    raw = os.getenv("HR_CODEGEN_CONTINUE_MAX_TOKENS", "").strip()
    if raw:
        return _bounded_max_tokens(raw, 12000)
    return _bounded_max_tokens(os.getenv("HR_INTERACTIVE_CONTINUE_MAX_TOKENS", ""), 12000)


def _file_excerpt(path: Path, limit: int = 2400) -> str:
    if not path.exists():
        return ""
    text = _read_text(path).strip()
    if not text:
        return ""
    return text[:limit]


def _head_tail_excerpt(path: Path, head_limit: int = 1600, tail_limit: int = 2600) -> str:
    if not path.exists():
        return ""
    text = _read_text(path).strip()
    if not text:
        return ""
    if len(text) <= head_limit + tail_limit + 120:
        return text
    head = text[:head_limit].rstrip()
    tail = text[-tail_limit:].lstrip()
    return "\n\n".join([head, CONTEXT_OMISSION_MARKER, tail]).strip()


def _extract_heading_blocks(text: str, level: int) -> dict[str, str]:
    sections: dict[str, str] = {}
    heading_pattern = rf"(?m)^{'#' * level}\s+.+$"
    matches = list(re.finditer(heading_pattern, text))
    for index, match in enumerate(matches):
        heading = match.group(0).strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        sections[heading] = text[start:end].strip()
    return sections


def _extract_sections(text: str) -> dict[str, str]:
    return _extract_heading_blocks(text, level=2)


def _extract_subsections(text: str) -> dict[str, str]:
    return _extract_heading_blocks(text, level=3)


def _meaningful_lines(body: str) -> list[str]:
    lines: list[str] = []
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#"):
            continue
        cleaned = line.strip("-*` ")
        if not cleaned:
            continue
        if cleaned.lower() in {"todo", "tbd", "(pending)", "pending"}:
            continue
        lines.append(cleaned)
    return lines


def _has_meaningful_content(body: str) -> bool:
    return bool(_meaningful_lines(body))


def _has_detailed_content(body: str, *, min_chars: int = 80, min_lines: int = 2) -> bool:
    lines = _meaningful_lines(body)
    if not lines:
        return False
    joined = " ".join(lines)
    return len(joined) >= min_chars or len(lines) >= min_lines


def _blueprint_detail_gaps(heading: str, body: str) -> list[str]:
    gaps: list[str] = []
    subsections = _extract_subsections(body)
    for subheading in REQUIRED_BLUEPRINT_SUBSECTIONS.get(heading, []):
        subbody = subsections.get(subheading, "")
        label = f"{heading} / {subheading}"
        if not subbody:
            gaps.append(label)
            continue
        if not _has_detailed_content(subbody):
            gaps.append(label)
    return gaps


def _blueprint_schema_block() -> str:
    lines = ["Required Markdown structure:"]
    for heading in LAYERED_OVERVIEW_SECTIONS:
        lines.append(heading)
    for heading in REQUIRED_BLUEPRINT_SECTIONS:
        lines.append(heading)
        for subheading in REQUIRED_BLUEPRINT_SUBSECTIONS.get(heading, []):
            lines.append(subheading)
    lines.extend(
        [
            "## Open Questions",
            "Use `07_code/decision_log.md`, `07_code/module_specs/*.md`, and `07_code/blueprint_sync_checklist.md` as first-class companion artifacts.",
        ]
    )
    return "\n".join(lines)


def _module_specs_dir(project_dir: Path) -> Path:
    return project_dir / "07_code" / "module_specs"


def _layered_doc_paths(project_dir: Path) -> dict[str, Path]:
    return {
        "decision_log": project_dir / "07_code" / "decision_log.md",
        "sync_checklist": project_dir / "07_code" / "blueprint_sync_checklist.md",
        **{
            f"module_spec:{name}": _module_specs_dir(project_dir) / name
            for name in LAYERED_MODULE_SPEC_FILES
        },
    }


def _module_specs_context(project_dir: Path) -> str:
    base = _module_specs_dir(project_dir)
    if not base.exists():
        return ""
    chunks: list[str] = []
    for name in LAYERED_MODULE_SPEC_FILES:
        path = base / name
        excerpt = _head_tail_excerpt(path, head_limit=500, tail_limit=900)
        if not excerpt:
            continue
        chunks.append(f"### {name}\n{excerpt}")
    return "\n\n".join(chunks).strip()


def _overview_fallback_sections(project_dir: Path) -> dict[str, str]:
    project_name = (load_project_manifest(project_dir) or {}).get("brief", {}).get("project_name", project_dir.name)
    module_spec_lines = [f"- `07_code/module_specs/{name}`" for name in LAYERED_MODULE_SPEC_FILES]
    return {
        "## Purpose And Usage": "\n".join(
            [
                f"- project_name: {project_name}",
                "- 这份 `code_blueprint.md` 只负责总览、冻结默认值和索引，不再承担保存全部细节的职责。",
                "- 具体设计收敛过程请看 `07_code/decision_log.md`。",
                "- 模块级输入输出契约请看 `07_code/module_specs/`。",
                "- 后续会话回填规则请看 `07_code/blueprint_sync_checklist.md`。",
            ]
        ),
        "## Frozen Defaults": "\n".join(
            [
                "- 当前冻结默认值应以 `07_code/decision_log.md` 中 status=adopted/refined 的条目为准。",
                "- 如果该文件尚未充分生成，本页只保留结构骨架，待后续 `/codegen` 或继续收敛后补齐。",
            ]
        ),
        "## Decision And Traceability": "\n".join(
            [
                "- overview: `07_code/code_blueprint.md`",
                "- accepted decisions: `07_code/decision_log.md`",
                *module_spec_lines,
                "- sync rules: `07_code/blueprint_sync_checklist.md`",
            ]
        ),
        "## Change Protocol": "\n".join(
            [
                "1. 新的代码设计如果被明确“保留/采纳/调整”，先写入 `decision_log.md`。",
                "2. 再把影响的接口与职责回填到 `module_specs/*.md`。",
                "3. 如果默认值、文件树或主流程改变，再同步更新 `code_blueprint.md`。",
                "4. 最后按 `blueprint_sync_checklist.md` 逐项核对，避免细节只停留在会话里。",
            ]
        ),
    }


def _overview_section_gaps(text: str) -> list[str]:
    sections = _extract_sections(text)
    return [heading for heading in LAYERED_OVERVIEW_SECTIONS if not _has_meaningful_content(sections.get(heading, ""))]


def _decision_log_status(project_dir: Path) -> dict[str, object]:
    path = _layered_doc_paths(project_dir)["decision_log"]
    if not path.exists():
        return {"exists": False, "missing": ["decision_log.md"], "incomplete": []}
    text = _read_text(path)
    missing: list[str] = []
    incomplete: list[str] = []
    if "## Usage" not in text:
        missing.append("decision_log.md / Usage")
    sections = _extract_sections(text)
    decision_sections = [(heading, body) for heading, body in sections.items() if re.fullmatch(r"## DEC-\d+", heading)]
    decision_count = len(decision_sections)
    if decision_count < 3:
        incomplete.append("decision_log.md / decision coverage")
    for heading, body in decision_sections:
        if not _has_detailed_content(body, min_chars=120, min_lines=6):
            incomplete.append(f"decision_log.md / {heading.replace('## ', '')} / detail depth")
        missing_fields = [field for field in REQUIRED_DECISION_LOG_FIELDS if field not in body]
        if missing_fields:
            incomplete.append(f"decision_log.md / {heading.replace('## ', '')} / structured fields")
    return {"exists": True, "missing": missing, "incomplete": incomplete}


def _sync_checklist_status(project_dir: Path) -> dict[str, object]:
    path = _layered_doc_paths(project_dir)["sync_checklist"]
    if not path.exists():
        return {"exists": False, "missing": ["blueprint_sync_checklist.md"], "incomplete": []}
    text = _read_text(path)
    missing = [heading.replace("## ", "blueprint_sync_checklist.md / ") for heading in LAYERED_SYNC_CHECKLIST_HEADINGS if heading not in text]
    return {"exists": True, "missing": missing, "incomplete": []}


def _module_specs_status(project_dir: Path) -> dict[str, object]:
    base = _module_specs_dir(project_dir)
    if not base.exists():
        return {"exists": False, "missing": ["module_specs/"], "incomplete": []}
    missing: list[str] = []
    incomplete: list[str] = []
    for name in LAYERED_MODULE_SPEC_FILES:
        path = base / name
        if not path.exists():
            missing.append(f"module_specs/{name}")
            continue
        text = _read_text(path)
        for heading in REQUIRED_MODULE_SPEC_HEADINGS:
            if heading not in text:
                incomplete.append(f"module_specs/{name} / {heading.replace('## ', '')}")
        if "##" not in text or len(_meaningful_lines(text)) < 4:
            incomplete.append(f"module_specs/{name} / detail depth")
    return {"exists": True, "missing": missing, "incomplete": incomplete}


def _layered_bundle_status(project_dir: Path) -> dict[str, object]:
    paths = _layered_doc_paths(project_dir)
    any_present = any(path.exists() for path in paths.values())
    overview_gaps = _overview_section_gaps(_read_text(project_dir / "07_code" / "code_blueprint.md")) if (project_dir / "07_code" / "code_blueprint.md").exists() else []
    decision_status = _decision_log_status(project_dir)
    sync_status = _sync_checklist_status(project_dir)
    module_status = _module_specs_status(project_dir)

    missing = list(decision_status["missing"]) + list(sync_status["missing"]) + list(module_status["missing"])
    incomplete = list(decision_status["incomplete"]) + list(sync_status["incomplete"]) + list(module_status["incomplete"])
    if any_present:
        incomplete.extend(item.replace("## ", "") for item in overview_gaps)

    return {
        "any_present": any_present,
        "ready": any_present and not missing and not incomplete,
        "missing": missing,
        "incomplete": incomplete,
    }


def code_blueprint_status(project_dir: Path) -> dict[str, object]:
    path = project_dir / "07_code" / "code_blueprint.md"
    if not path.exists():
        return {
            "path": path,
            "exists": False,
            "ready": False,
            "missing_sections": list(REQUIRED_BLUEPRINT_SECTIONS),
            "incomplete_sections": [],
            "format": "missing",
        }

    text = _read_text(path)
    sections = _extract_sections(text)
    missing_sections: list[str] = []
    incomplete_sections: list[str] = []

    for heading in REQUIRED_BLUEPRINT_SECTIONS:
        body = sections.get(heading, "")
        if not body:
            missing_sections.append(heading)
            continue
        if not _has_meaningful_content(body):
            incomplete_sections.append(heading)
            continue
        if not _has_detailed_content(body, min_chars=180, min_lines=4):
            incomplete_sections.append(f"{heading} / detail depth")
        incomplete_sections.extend(_blueprint_detail_gaps(heading, body))

    if _blueprint_semantically_misaligned(text, project_dir):
        incomplete_sections.append("当前项目一致性")

    layered_status = _layered_bundle_status(project_dir)
    if layered_status.get("any_present"):
        missing_sections.extend(str(item) for item in layered_status.get("missing", []))
        incomplete_sections.extend(str(item) for item in layered_status.get("incomplete", []))

    format_label = "layered" if layered_status.get("ready") else ("partial-layered" if layered_status.get("any_present") else "legacy")

    return {
        "path": path,
        "exists": True,
        "ready": not missing_sections and not incomplete_sections,
        "missing_sections": missing_sections,
        "incomplete_sections": incomplete_sections,
        "format": format_label,
    }


def code_stage_gate_message(project_dir: Path) -> str:
    status = code_blueprint_status(project_dir)
    missing = list(status["missing_sections"]) + list(status["incomplete_sections"])
    if not missing:
        return ""
    friendly = [item.replace("## ", "") for item in missing]
    return (
        "还不能进入 writing 阶段。`07_code/code_blueprint.md` 还没有满足最小完成条件。\n"
        "至少需要补齐这些内容："
        + "、".join(friendly)
        + "。\n"
        "你可以继续在 code 阶段补充细节，或执行 `/codegen` 让我重建结构化代码蓝图。"
    )


def _blueprint_context(project_dir: Path) -> str:
    manifest = load_project_manifest(project_dir) or {}
    brief = manifest.get("brief", {}) or {}
    route_text = _head_tail_excerpt(project_dir / "06_ideation" / "route_refinement.md", head_limit=1600, tail_limit=2600)
    assessment_text = _head_tail_excerpt(project_dir / "05_synthesis" / "paper_grounded_assessment.md", head_limit=1800, tail_limit=2800)
    dialogue_text = _head_tail_excerpt(project_dir / "07_code" / "live_code_dialogue.md", head_limit=1200, tail_limit=4200)
    note_text = _head_tail_excerpt(project_dir / "07_code" / "code_refinement_notes.md", head_limit=1200, tail_limit=3800)
    existing_blueprint_text = _head_tail_excerpt(project_dir / "07_code" / "code_blueprint.md", head_limit=1000, tail_limit=2400)
    decision_log_text = _head_tail_excerpt(project_dir / "07_code" / "decision_log.md", head_limit=800, tail_limit=1800)
    sync_checklist_text = _head_tail_excerpt(project_dir / "07_code" / "blueprint_sync_checklist.md", head_limit=700, tail_limit=1200)
    module_specs_text = _module_specs_context(project_dir)
    artifact_text = project_code_artifact_summary(
        project_dir,
        max_listed_files=18,
        max_excerpt_files=8,
        max_excerpt_chars=1600,
    )
    evidence_query = "\n".join(
        part.strip()
        for part in [
            brief.get("problem_statement", ""),
            brief.get("initial_idea", ""),
            route_text,
            note_text,
            dialogue_text,
        ]
        if str(part).strip()
    )
    note_card_context = collect_layered_note_card_context(
        project_dir,
        query=evidence_query,
        focus_max_cards=12,
        focus_limit_chars_per_card=1000,
        supplemental_max_cards=20,
        supplemental_limit_chars_per_card=280,
        total_char_budget=16000,
    )

    lines = [
        f"project_name={brief.get('project_name', project_dir.name)}",
        f"domain={brief.get('domain', '')}",
        f"problem_statement={brief.get('problem_statement', '')}",
        f"initial_idea={brief.get('initial_idea', '')}",
    ]
    if route_text:
        lines.append("route_refinement_excerpt=\n" + route_text)
    if assessment_text:
        lines.append("paper_grounded_assessment_excerpt=\n" + assessment_text)
    if dialogue_text:
        lines.append("live_code_dialogue_excerpt=\n" + dialogue_text)
    if note_text:
        lines.append("code_refinement_notes_excerpt=\n" + note_text)
    if existing_blueprint_text:
        lines.append("existing_code_blueprint_excerpt=\n" + existing_blueprint_text)
    if decision_log_text:
        lines.append("existing_decision_log_excerpt=\n" + decision_log_text)
    if sync_checklist_text:
        lines.append("existing_blueprint_sync_checklist_excerpt=\n" + sync_checklist_text)
    if module_specs_text:
        lines.append("existing_module_specs_excerpt=\n" + module_specs_text)
    if artifact_text:
        lines.append("prototype_code_artifact_summary=\n" + artifact_text)
    if note_card_context:
        lines.append("selected_note_card_evidence=\n" + note_card_context)
    return "\n\n".join(lines)


def _dialogue_blocks(text: str) -> list[dict[str, str]]:
    blocks: list[dict[str, str]] = []
    pattern = re.compile(r"(?m)^## (Agent|User|System) \| (.+)$")
    matches = list(pattern.finditer(text))
    for index, match in enumerate(matches):
        role = match.group(1).strip()
        timestamp = match.group(2).strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        if body:
            blocks.append({"role": role, "timestamp": timestamp, "body": body})
    return blocks


def _latest_block_containing(blocks: list[dict[str, str]], needles: list[str], role: str = "Agent") -> str:
    lowered_needles = [needle.lower() for needle in needles]
    for block in reversed(blocks):
        if block.get("role") != role:
            continue
        body = block.get("body", "")
        lowered = body.lower()
        if any(needle in lowered for needle in lowered_needles):
            return body
    return ""


def _extract_fenced_block(text: str, fence_label: str) -> str:
    match = re.search(rf"```{re.escape(fence_label)}\s*\n(.*?)```", text, flags=re.DOTALL)
    return match.group(1).strip() if match else ""


def _slice_between(text: str, start_marker: str, end_markers: list[str]) -> str:
    start_index = text.find(start_marker)
    if start_index < 0:
        return ""
    sliced = text[start_index + len(start_marker) :]
    end_index = len(sliced)
    for marker in end_markers:
        marker_index = sliced.find(marker)
        if marker_index >= 0:
            end_index = min(end_index, marker_index)
    return sliced[:end_index].strip()


def _markdown_list_items(text: str, prefix_pattern: str) -> list[str]:
    items: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if re.match(prefix_pattern, line):
            item = re.sub(prefix_pattern, "", line).strip()
            item = re.sub(r"\*\*(.+?)\*\*", r"\1", item)
            if item:
                items.append(item)
    return items


def _dialogue_grounded_robotic_arm_blueprint(project_dir: Path) -> str:
    dialogue_path = project_dir / "07_code" / "live_code_dialogue.md"
    if not dialogue_path.exists():
        return ""

    dialogue_text = _read_text(dialogue_path)
    lowered_dialogue = dialogue_text.lower()
    robotics_signals = [
        "pidtd3twodofenv",
        "delta_gains",
        "机械臂",
        "2-dof",
        "trajectory tracking",
        "pid-td3",
    ]
    if sum(token in lowered_dialogue for token in robotics_signals) < 2:
        return ""

    blocks = _dialogue_blocks(dialogue_text)
    module_block = _latest_block_containing(blocks, ["## module graph", "模块图"])
    tree_block = _latest_block_containing(blocks, ["## prototype file tree", "原型文件树"])
    training_block = _latest_block_containing(blocks, ["## training workflow", "训练工作流"])
    eval_block = _latest_block_containing(blocks, ["## evaluation script checklist", "评估脚本"])

    module_mermaid = _extract_fenced_block(module_block, "mermaid")
    module_items = _markdown_list_items(
        _slice_between(module_block, "**模块职责说明**", ["**风险与权衡**", "**本轮判断请求**"]),
        r"^\d+\.\s+",
    )
    module_risks = _markdown_list_items(
        _slice_between(module_block, "**风险与权衡**", ["**本轮判断请求**"]),
        r"^-\s+",
    )

    tree_text = _extract_fenced_block(tree_block, "text")
    tree_items = _markdown_list_items(
        _slice_between(tree_block, "**关键文件职责说明**：", ["**风险与权衡**", "**本轮判断请求**"]),
        r"^\d+\.\s+",
    )
    tree_risks = _markdown_list_items(
        _slice_between(tree_block, "**风险与权衡**", ["**本轮判断请求**"]),
        r"^-\s+",
    )

    training_markdown = _extract_fenced_block(training_block, "markdown")
    training_init = _slice_between(
        training_markdown,
        "### 1. 初始化阶段",
        ["### 2. 训练循环", "### 2. 训练循环（`TD3Trainer.train()`）"],
    )
    training_loop = _slice_between(
        training_markdown,
        "### 2. 训练循环（`TD3Trainer.train()`）",
        ["### 3. 评估与检查点", "### 4. 日志记录"],
    ) or _slice_between(training_markdown, "### 2. 训练循环", ["### 3. 评估与检查点", "### 4. 日志记录"])
    training_eval_ckpt = _slice_between(training_markdown, "### 3. 评估与检查点", ["### 4. 日志记录", "### 5. 训练终止与产出"])
    training_logging = _slice_between(training_markdown, "### 4. 日志记录", ["### 5. 训练终止与产出"])
    training_finish = _slice_between(training_markdown, "### 5. 训练终止与产出", [])

    eval_scripts_block = _slice_between(eval_block, "#### **1. 核心脚本与模块**", ["#### **2. 评估流程"])
    eval_process_block = _slice_between(eval_block, "#### **2. 评估流程 (`evaluate.py`)", ["#### **3. 指标计算体系", "#### **3. 指标计算清单"])
    eval_metrics_block = _slice_between(eval_block, "#### **3. 指标计算体系 (`metrics_evaluator.py`)", ["**风险与权衡**", "**本轮判断请求**"])
    if not eval_metrics_block:
        eval_metrics_block = _slice_between(eval_block, "3.  **指标计算清单 (`metrics_evaluator.py` 中实现)", ["4.  **与文献的对应**", "**风险与权衡**"])

    state_shape = "状态按 `q, dq, e, integral_e, e_history` 组织，首版固定 `k=4`。"
    if "k=4" not in dialogue_text and "k = 4" not in dialogue_text:
        state_shape = "状态包含关节状态、跟踪误差、积分误差与短时误差历史。"

    control_dt_note = ""
    if "control_dt=0.02" in dialogue_text or "control_dt = 0.02" in dialogue_text:
        control_dt_note = "首版默认 `control_dt=0.02s`、`sim_dt=0.002s`，每个控制周期执行 10 个仿真子步。"

    i_max_note = ""
    if "i_{\\max}=0.5" in dialogue_text or "i_max=0.5" in dialogue_text or "i_max = 0.5" in dialogue_text:
        i_max_note = "积分防饱和采用 `i_max = 0.5 * q_max` 的首版设置，并按关节分别裁剪积分项。"

    reward_note = ""
    if "alpha_c" in dialogue_text:
        reward_note = "奖励保持“误差主导、能耗与约束为辅、平滑最弱”的层次，首版允许 `alpha_c` 为较小正值而非直接置零。"

    action_note = "智能体仅输出 6 维归一化 `delta_gains`，动作到物理增益的映射、缩放与正值约束全部留在环境端。"
    if "动作到物理增益的映射发生在环境内部" not in dialogue_text:
        action_note = "智能体输出标准化增益调节动作，环境负责将其映射为各关节的物理增益调整量。"

    update_after_note = ""
    if "update_after=start_steps" in dialogue_text or "update_after = self.start_steps" in dialogue_text:
        update_after_note = "默认将 `update_after` 设为 `start_steps`，以便训练逻辑更直观；如需更早学习，可在配置中单独覆盖。"

    tensorboard_only = "训练日志优先保留 TensorBoard 与本地结构化日志，不引入 WandB。"
    if "首版不要同时接入 TensorBoard 和 WandB" not in dialogue_text:
        tensorboard_only = "日志后端保持轻量，避免在首版同时接入多套外部实验平台。"

    blueprint = "\n".join(
        [
            "# Code Blueprint",
            "",
            "## Project",
            "",
            "- project_name: rl_in_roboarm_research",
            "- method_scope: 面向 2-DOF 平面机械臂扰动轨迹跟踪的有界增益自适应 PID-TD3 混合控制最小可行原型。",
            "- source_of_truth: `07_code/live_code_dialogue.md` 中 code 阶段已保留/采纳的设计收敛记录。",
            "",
            "## Module Graph",
            "",
            "### Module Responsibilities",
            "",
            *(
                ["```mermaid", module_mermaid, "```", ""]
                if module_mermaid
                else []
            ),
            *([f"- {item}" for item in module_items] if module_items else []),
            "- `PIDTD3TwoDOFEnv` 负责封装机械臂动力学、PID 基线控制、扰动注入、奖励计算和终止逻辑，是训练与评估共享的唯一环境契约。",
            "- `TD3Trainer` 仅负责稳定训练闭环；完整评估、基线调度和消融实验留给独立脚本处理，避免训练器职责膨胀。",
            "",
            "### Interfaces And Data Contracts",
            "",
            f"- {state_shape}",
            f"- {action_note}",
            f"- {control_dt_note}" if control_dt_note else "- 环境内部区分控制步长与仿真步长，以保证数值稳定和可解释的控制节奏。",
            f"- {i_max_note}" if i_max_note else "- 积分项必须带 anti-windup 裁剪，避免增益调节与误差积分相互放大。",
            f"- {reward_note}" if reward_note else "- 奖励与终止逻辑需同时覆盖跟踪误差、控制代价、约束违反和平滑性惩罚。",
            "- `env.step(action)` 必须返回 `(next_state, reward, terminated, truncated, info)`；其中 `info` 至少包含 `ref_q`、`actual_q`、`tau`、`constraint_violation`、`delta_gains`，以支撑轻量训练评估与完整离线评估。",
            "- `MetricsEvaluator.update()` 接收完整逐步元组 `(state, action, reward, next_state, terminated, truncated, info)`；`finalize_episode()` 输出单回合指标字典，`get_summary()` 输出跨回合汇总统计。",
            "- `train.py`、`evaluate.py`、`run_baselines.py`、`run_ablation_study.py` 都通过统一配置加载器读取 `env.yaml`、`train.yaml`、`eval.yaml`，保证实验复现路径一致。",
            "",
            "### Risks And Deferred Decisions",
            "",
            *([f"- {item}" for item in module_risks] if module_risks else []),
            "- 纯 TD3 力矩输出基线可能明显更不稳定，需要允许其使用更保守的探索与学习率设置，并在结果表中标记训练稳定性。",
            "- 残差力矩动作、SAC、sim-to-real、多任务适配器等扩展明确后置，不写入首版主干模块图。",
            "",
            "## Prototype File Tree",
            "",
            "### Prototype Tree",
            "",
            "```text",
            "rl_in_roboarm_research/",
            "├── configs/",
            "│   ├── env.yaml",
            "│   ├── train.yaml",
            "│   └── eval.yaml",
            "├── scripts/",
            "│   ├── train.py",
            "│   ├── evaluate.py",
            "│   ├── run_baselines.py",
            "│   └── run_ablation_study.py",
            "├── src/",
            "│   ├── envs/",
            "│   │   ├── __init__.py",
            "│   │   ├── pid_td3_2dof_env.py",
            "│   │   └── utils/",
            "│   │       ├── dynamics.py",
            "│   │       ├── pid_controller.py",
            "│   │       ├── trajectory_generator.py",
            "│   │       └── disturbance_injector.py",
            "│   ├── agent/",
            "│   │   ├── __init__.py",
            "│   │   ├── td3.py",
            "│   │   ├── buffer.py",
            "│   │   └── networks.py",
            "│   ├── training/",
            "│   │   ├── __init__.py",
            "│   │   └── trainer.py",
            "│   └── utils/",
            "│       ├── __init__.py",
            "│       ├── metrics_evaluator.py",
            "│       ├── logging.py",
            "│       └── helpers.py",
            "├── data/",
            "│   └── trajectories/",
            "├── outputs/",
            "│   └── experiments/",
            "│       └── <timestamp>_<exp_name>/",
            "│           ├── logs/",
            "│           ├── checkpoints/",
            "│           └── eval_results/",
            "└── tests/",
            "    ├── test_env.py",
            "    ├── test_agent.py",
            "    └── test_metrics.py",
            "```",
            "",
            "### File Responsibilities",
            "",
            *([f"- {item}" for item in tree_items] if tree_items else []),
            "- `configs/env.yaml` 聚合机械臂动力学、PID 初值、参考轨迹、扰动类型、关节/速度/力矩约束，以及 `k`、`control_dt`、`sim_dt`、`i_max` 等环境核心参数。",
            "- `configs/train.yaml` 聚合训练器、智能体和缓冲区参数，至少包括 `start_steps`、`update_after`、`update_every`、`gradient_steps`、`batch_size`、`actor_lr`、`critic_lr`、`eval_freq`、`save_freq`。",
            "- `configs/eval.yaml` 聚合评估回合数、随机种子、`steady_state_error_band`、`steady_state_window`、可选末端指标开关以及输出格式控制。",
            "- `scripts/run_baselines.py` 负责组织固定 PID、纯 TD3 力矩输出、PID+TD3 增益调节三条主基线；`scripts/run_ablation_study.py` 按优先级组织历史状态、平滑惩罚和约束权重相关消融。",
            "",
            "### Config And Artifact Anchors",
            "",
            "- 训练输出统一落到 `outputs/experiments/<timestamp>_<exp_name>/`，其中 `checkpoints/` 明确保留 `best`、`latest`、`final` 三类模型。",
            "- `eval_results/` 默认写入 `eval_results.json`，并可选导出 CSV 与图表，供基线和消融脚本复用。",
            "- 首版坚持三主配置文件，不再拆成过多细碎 YAML；如需为纯 TD3 基线提供更保守配置，应通过局部覆盖方式实现，而不是再平铺新的主配置层级。",
            "",
            "## Training Workflow",
            "",
            "### Training Stages",
            "",
            "- 初始化阶段：`train.py` 加载 `env.yaml`、`train.yaml`、`eval.yaml`，分别独立构造训练环境与评估环境；二者不能共享同一个 `dynamics` 或 `pid` 实例，以避免隐藏状态串扰。",
            "- 环境阶段：训练环境使用保守的 6 维增益调节动作空间，环境内部负责归一化动作到物理增益的映射、正值约束、anti-windup、奖励计算与异常终止保护。",
            f"- 交互阶段：当 `t < start_steps` 时使用随机动作填充缓冲区；之后切换为带高斯噪声的 TD3 策略动作。{update_after_note}" if update_after_note else "- 交互阶段：先用随机动作填充缓冲区，再切换为带高斯噪声的 TD3 策略动作；`start_steps`、`update_after`、`update_every`、`gradient_steps` 四个参数必须显式分离。",
            "- 更新阶段：仅当 `t >= update_after`、`len(buffer) >= batch_size` 且 `t % update_every == 0` 时触发梯度更新；每次更新循环执行 `gradient_steps` 次 `agent.update(batch)`，避免把 `gradient_steps` 再重复传入 `update()` 接口。",
            "- 轻量评估阶段：训练器内部只做 `avg_return`、`avg_episode_len`、`avg_rmse` 三项监控；超调量、稳态误差、能耗和约束统计全部留给独立 `evaluate.py` 与 `MetricsEvaluator`。",
            "- 收尾阶段：训练结束保存 `final` 模型，并将 `best` 模型作为默认评估入口；如出现严重越界、NaN/Inf 或连续若干步力矩接近饱和，应显式记录原因。",
            "",
            "### Runtime Entry Points",
            "",
            "- `python scripts/train.py --env-config configs/env.yaml --train-config configs/train.yaml --experiment-name <exp_name>`：启动训练主流程，创建 `env`、`eval_env`、`TD3Agent`、`ReplayBuffer`、`TD3Trainer` 与日志目录。",
            "- `python scripts/evaluate.py --env-config configs/env.yaml --eval-config configs/eval.yaml --checkpoint <best_or_final>`：在独立评估环境中运行无噪声策略，并输出 `eval_results.json` 与可选 CSV/图表。",
            "- `python scripts/run_baselines.py ...`：依次运行固定 PID、纯 TD3 力矩输出、PID+TD3 增益调节三条主基线，并复用统一评估入口。",
            "- `python scripts/run_ablation_study.py ...`：按“有无历史状态”优先，其次“有无平滑惩罚”，再次“增强约束惩罚”的顺序运行消融，残差力矩相关动作消融后置。",
            "",
            "### Logging Checkpoints And Failure Gates",
            "",
            f"- {tensorboard_only}",
            "- 训练器在回合结束时记录 `episode_return`、`episode_length`，并在轻量评估时记录 `avg_return`、`avg_episode_len`、`avg_rmse`；日志器必须允许为空值，以便无日志器模式下仍可运行。",
            "- 检查点策略：每次评估后仅在 `avg_return` 改善时覆盖 `best`；按固定频率覆盖 `latest`；训练结束保存 `final`。",
            "- 经验回放存储的终止标志统一为 `done = terminated or truncated`，避免时间截断回合信息丢失。",
            "- 更新前必须显式检查 `len(buffer) >= batch_size`；若网络输出、损失或关键张量出现 NaN/Inf，应立即记录上下文并中止当前训练轮次。",
            "- 连续若干步力矩达到上限附近时应作为独立异常终止类型单独计数，以区分普通越界、最大步数终止和数值失稳。",
            "",
            "## Evaluation Script Checklist",
            "",
            "### Evaluation Scripts",
            "",
            "- `scripts/evaluate.py`：评估主入口，负责加载 `env.yaml`、`eval.yaml` 与指定检查点，实例化独立 `PIDTD3TwoDOFEnv`，并运行无噪声策略。",
            "- `src/utils/metrics_evaluator.py`：统一指标计算模块，负责逐步累计、单回合收口与跨回合汇总，并支持 `N/A` 指标处理。",
            "- `scripts/run_baselines.py`：复用统一评估入口比较固定 PID、纯 TD3 力矩输出和 PID+TD3 增益调节三条主基线。",
            "- `scripts/run_ablation_study.py`：围绕主方法复用统一评估流程，运行关键消融并输出与主实验同口径的结果文件。",
            "",
            "### Metrics And Tables",
            "",
            "- 跟踪性能：按关节优先报告 RMSE、MAE、最大超调量、调整时间和稳态误差；其中超调量、调整时间和稳态误差必须由 `steady_state_error_band` 与 `steady_state_window` 参数化。",
            "- 控制代价与平滑性：报告控制能耗（力矩平方积分）与动作变化率；动作平滑性既服务奖励分析，也服务消融对比。",
            "- 安全约束：报告关节位置、速度、力矩约束违反次数与违反时间占比，并与特殊终止次数联动分析。",
            "- 增益调节行为：对 PID+TD3 方法报告 `delta_gains` 的标准差、平均绝对值和必要的范围统计；固定 PID 等不适用项返回 `N/A`。",
            "- 回合统计与输出：`MetricsEvaluator.finalize_episode()` 输出单回合指标字典，`get_summary()` 输出跨回合均值/标准差；默认写入 `eval_results.json`，并可选导出 CSV 与图表。",
            "",
            "### Ablations And Baselines",
            "",
            "- 主基线固定为：固定 PID、纯 TD3 力矩输出、PID+TD3 增益调节（我们的方法）；其中纯 TD3 基线允许使用更保守的超参数并在结果表中注明稳定性状态。",
            "- 消融优先级固定为：1) 有无历史状态；2) 有无平滑惩罚；3) 更强约束惩罚；残差力矩动作空间相关消融后置，不纳入首版核心清单。",
            "- 评估脚本必须在运行前显式检查 `info` 字段完整性；若缺少 `ref_q`、`actual_q`、`tau`、`constraint_violation`、`delta_gains` 等关键字段，应告警或报错，而不是静默降级。",
            "",
            "## Open Questions",
            "",
            "- 纯 TD3 力矩输出基线若持续不稳定，是否仅通过更保守超参数缓解，还是需要更换为更稳的端到端 DRL 参照方法。",
            "- 首版是否只报告关节空间指标，还是在资源允许时同步补充末端空间指标作为附录或可选输出。",
            "- 在不破坏最小可行主线的前提下，后续何时再考虑残差力矩补偿、SAC 对照或 sim-to-real 扩展。",
            "",
        ]
    )
    return blueprint.replace("`agent.yaml`", "`train.yaml`")


def _generic_fallback_blueprint(project_dir: Path) -> str:
    manifest = load_project_manifest(project_dir) or {}
    brief = manifest.get("brief", {}) or {}
    project_name = brief.get("project_name", project_dir.name)
    domain = brief.get("domain", "")
    initial_idea = brief.get("initial_idea", "")
    return "\n".join(
        [
            "# Code Blueprint",
            "",
            "## Project",
            "",
            f"- project_name: {project_name}",
            f"- domain: {domain}",
            f"- initial_idea: {initial_idea}",
            "",
            "## Module Graph",
            "",
            "### Module Responsibilities",
            "",
            "- `data/preprocess.py`: load raw signals, resample them, slice windows, and build the time-frequency or waveform inputs used by downstream models.",
            "- `data/dataset.py`: expose the source-domain, target-domain, and few-shot dataset splits with the labels and domain metadata needed by training and evaluation.",
            "- `models/encoders.py`: define the content encoder and style encoder so the prototype keeps task-relevant fault cues separate from transfer-specific style factors.",
            "- `models/generator.py`: implement the conditional generator that injects style codes into the content representation and outputs transferred samples.",
            "- `models/discriminator.py`: implement the adversarial critic that distinguishes real target-style samples from generated samples and stabilizes the transfer objective.",
            "- `models/classifier.py`: hold the downstream diagnosis head that measures whether generated samples improve target-task classification.",
            "- `train/*.py`: orchestrate staged pretraining, adversarial joint training, and optional few-shot fine-tuning.",
            "- `eval/*.py`: compute core transfer metrics, ablation results, and the report-ready tables or figures.",
            "",
            "### Interfaces And Data Contracts",
            "",
            "- Dataset items should at minimum carry `signal`, `label`, `domain_id`, and any split metadata needed to reproduce source-target transfer settings.",
            "- The style encoder should return a fixed-width style vector plus any auxiliary statistics needed by the generator or regularizers.",
            "- The generator interface should accept content features plus style codes and emit a generated sample whose shape matches the downstream discriminator and classifier expectations.",
            "- Training modules should exchange a shared batch dictionary rather than ad-hoc tuples so new losses, logging fields, and ablation flags can be added without breaking every caller.",
            "- Evaluation scripts should consume checkpoints, config files, and explicit split definitions and then write metrics to stable result directories under `07_code/prototype/outputs/`.",
            "",
            "### Risks And Deferred Decisions",
            "",
            "- The exact backbone depth, normalization strategy, and style-code dimension remain validation items and should stay configurable rather than hard-coded.",
            "- If adversarial training is unstable, the prototype should allow simplified warm starts or a reduced-loss variant without rewriting the whole module graph.",
            "- Dataset-specific preprocessing and transfer-pair definitions should live in config files so new public benchmarks can be swapped in with minimal code churn.",
            "",
            "## Prototype File Tree",
            "",
            "### Prototype Tree",
            "",
            "```text",
            "07_code/prototype/",
            "  configs/",
            "    default.yaml",
            "    datasets.yaml",
            "    ablations.yaml",
            "  data/",
            "    preprocess.py",
            "    dataset.py",
            "    splits.py",
            "  models/",
            "    encoders.py",
            "    generator.py",
            "    discriminator.py",
            "    classifier.py",
            "    losses.py",
            "  train/",
            "    pretrain.py",
            "    train_gan.py",
            "    finetune.py",
            "    hooks.py",
            "  eval/",
            "    eval_metrics.py",
            "    eval_ablation.py",
            "    export_tables.py",
            "  scripts/",
            "    run_train.py",
            "    run_eval.py",
            "  outputs/",
            "    checkpoints/",
            "    metrics/",
            "    figures/",
            "```",
            "",
            "### File Responsibilities",
            "",
            "- `configs/default.yaml`: single source of truth for model width, loss weights, optimizer settings, and training-stage switches.",
            "- `configs/datasets.yaml`: dataset roots, domain names, split identifiers, and few-shot episode settings.",
            "- `data/preprocess.py`: signal normalization, resampling, spectrogram conversion, and any domain-specific preprocessing needed before batching.",
            "- `data/splits.py`: reproducible source-target partition logic so experiments and tables can be regenerated exactly.",
            "- `models/losses.py`: adversarial, reconstruction, content-consistency, style, and classification losses in one place so ablations can disable them cleanly.",
            "- `train/hooks.py`: checkpoint naming, metric logging, early-stop conditions, and artifact export hooks shared across training stages.",
            "- `eval/export_tables.py`: collect raw metrics and emit paper-ready summary tables or CSV files.",
            "",
            "### Config And Artifact Anchors",
            "",
            "- Training entry scripts should always accept a config path, an output directory, and a random seed so runs stay reproducible.",
            "- Checkpoints should be saved under `outputs/checkpoints/<stage>/` with explicit filenames that encode dataset pair and seed.",
            "- Metrics, confusion matrices, and ablation summaries should land under `outputs/metrics/` and `outputs/figures/` instead of being scattered across ad-hoc folders.",
            "",
            "## Training Workflow",
            "",
            "### Training Stages",
            "",
            "1. Pretrain the content encoder and classifier on source-domain labeled data to establish a stable fault-diagnosis baseline before transfer.",
            "2. Pretrain or warm-start the style encoder with condition labels, domain IDs, or reconstruction objectives so the generator receives a meaningful style signal.",
            "3. Jointly train the generator, encoders, and discriminator with adversarial, content, style, and task losses while monitoring transfer stability and classifier utility.",
            "4. Fine-tune the classifier with generated target-style samples plus any few-shot target labels if the adopted route includes low-label adaptation.",
            "5. Run ablations that remove style injection, content preservation, or task-loss components one by one so the claimed gains remain attributable.",
            "",
            "### Runtime Entry Points",
            "",
            "- `python -m prototype.scripts.run_train --config configs/default.yaml --stage pretrain` should launch source-only encoder and classifier pretraining.",
            "- `python -m prototype.scripts.run_train --config configs/default.yaml --stage gan` should launch the joint adversarial transfer stage.",
            "- `python -m prototype.scripts.run_train --config configs/default.yaml --stage finetune` should launch the optional few-shot adaptation stage.",
            "- Every stage should emit a resolved config snapshot, a seed record, and the selected dataset pair into the run directory before training starts.",
            "",
            "### Logging Checkpoints And Failure Gates",
            "",
            "- Log per-epoch task accuracy, adversarial losses, reconstruction or consistency losses, and any style-regularization terms so instability is diagnosable.",
            "- Save both `last` and `best` checkpoints, and define `best` against the metric that matches the project claim rather than a generic training loss.",
            "- Trigger an explicit warning or early stop when the discriminator saturates, generated samples collapse, or target-task performance regresses for multiple evaluations in a row.",
            "- Export a compact run summary after each stage so later writing can recover the chosen configuration and artifact paths without re-reading raw logs.",
            "",
            "## Evaluation Script Checklist",
            "",
            "### Evaluation Scripts",
            "",
            "- `scripts/run_eval.py`: evaluate the frozen checkpoint set against the declared source-target transfer tasks and write a run-level report.",
            "- `eval/eval_metrics.py`: compute target accuracy, macro-F1, class-wise sensitivity, and any domain-gap indicators promised by the project.",
            "- `eval/eval_ablation.py`: disable style injection, content constraints, adversarial loss terms, or few-shot adaptation modules one by one.",
            "- `eval/export_tables.py`: aggregate per-run metrics into paper-ready CSV, Markdown, or figure inputs.",
            "",
            "### Metrics And Tables",
            "",
            "- Report the primary diagnosis metrics per transfer pair and per seed, not just a single pooled number.",
            "- Preserve the exact baseline list, metric definitions, and table grouping so the writing stage can mirror the implementation faithfully.",
            "- Where relevant, include confusion matrices, per-class recall, and robustness summaries that expose whether transfer helps minority or difficult fault categories.",
            "",
            "### Ablations And Baselines",
            "",
            "- Compare against source-only training, at least one standard domain adaptation baseline, and the full proposed generator-based method.",
            "- Include ablations on style encoder usage, generator conditioning strategy, and few-shot support size if those pieces are central to the claim.",
            "- Keep the evaluation checklist tied to explicit output files so each table or figure in the paper can be traced back to a script and artifact directory.",
            "",
            "## Open Questions",
            "",
            "- Final backbone depth and style-code dimension still need validation.",
            "- Need to finalize the primary public datasets and source-target task splits.",
            "",
        ]
    )


def _fallback_blueprint(project_dir: Path) -> str:
    dialogue_grounded = _dialogue_grounded_robotic_arm_blueprint(project_dir).strip()
    if dialogue_grounded:
        return dialogue_grounded + ("\n" if not dialogue_grounded.endswith("\n") else "")
    return _generic_fallback_blueprint(project_dir)


def _blueprint_semantically_misaligned(text: str, project_dir: Path) -> bool:
    dialogue_path = project_dir / "07_code" / "live_code_dialogue.md"
    if not dialogue_path.exists():
        return False

    dialogue_text = _read_text(dialogue_path).lower()
    blueprint_text = text.lower()
    robotics_tokens = ["pidtd3twodofenv", "delta_gains", "机械臂", "td3", "pid", "trajectory tracking"]
    transfer_tokens = [
        "generator.py",
        "discriminator.py",
        "style encoder",
        "source-domain",
        "target-domain",
        "few-shot",
        "domain adaptation",
        "train_gan.py",
    ]
    robotics_in_dialogue = sum(token in dialogue_text for token in robotics_tokens)
    transfer_in_blueprint = sum(token in blueprint_text for token in transfer_tokens)
    robotics_in_blueprint = sum(token in blueprint_text for token in robotics_tokens)
    return robotics_in_dialogue >= 3 and transfer_in_blueprint >= 3 and robotics_in_blueprint <= 2


def _ensure_required_subsections(heading: str, body: str, fallback_body: str) -> str:
    if not fallback_body.strip():
        return body.strip()
    if not body.strip():
        return fallback_body.strip()
    sections = _extract_subsections(body)
    fallback_sections = _extract_subsections(fallback_body)
    lines = [body.rstrip(), ""]
    for subheading in REQUIRED_BLUEPRINT_SUBSECTIONS.get(heading, []):
        subbody = sections.get(subheading, "")
        if subbody and _has_detailed_content(subbody):
            continue
        fallback_subbody = fallback_sections.get(subheading, "").strip()
        if not fallback_subbody:
            continue
        lines.extend([subheading, "", fallback_subbody, ""])
    return "\n".join(lines).strip()


def _ensure_blueprint_sections(text: str, project_dir: Path) -> str:
    sections = _extract_sections(text)
    fallback_sections = _extract_sections(_fallback_blueprint(project_dir))
    overview_fallbacks = _overview_fallback_sections(project_dir)
    first_heading = re.search(r"(?m)^##\s+.+$", text)
    prefix = text[: first_heading.start()].strip() if first_heading else text.strip()
    lines = []
    if prefix:
        lines.extend([prefix, ""])

    ordered_headings: list[str] = []
    if "## Project" in sections or "## Project" in fallback_sections:
        ordered_headings.append("## Project")
    ordered_headings.extend(LAYERED_OVERVIEW_SECTIONS[:1])
    ordered_headings.extend(REQUIRED_BLUEPRINT_SECTIONS)
    ordered_headings.extend(LAYERED_OVERVIEW_SECTIONS[1:3])
    if "## Open Questions" in sections or "## Open Questions" in fallback_sections:
        ordered_headings.append("## Open Questions")
    ordered_headings.append(LAYERED_OVERVIEW_SECTIONS[-1])

    seen: set[str] = set()
    for heading in ordered_headings:
        seen.add(heading)
        body = sections.get(heading, "")
        fallback = fallback_sections.get(heading, "")
        overview_fallback = overview_fallbacks.get(heading, "")
        if heading in REQUIRED_BLUEPRINT_SECTIONS:
            if not body or not _has_meaningful_content(body):
                body = fallback
            body = _ensure_required_subsections(heading, body, fallback)
        elif heading in LAYERED_OVERVIEW_SECTIONS:
            if not body.strip():
                body = overview_fallback
            elif not _has_detailed_content(body, min_chars=60, min_lines=2):
                body = body.rstrip()
                if overview_fallback.strip():
                    body = (body + "\n\n" + overview_fallback.strip()).strip()
        elif not body.strip() and fallback.strip():
            body = fallback
        if not body.strip():
            continue
        lines.extend([heading, "", body, ""])
    for heading, body in sections.items():
        if heading in seen:
            continue
        lines.extend([heading, "", body, ""])
    return "\n".join(lines).strip() + "\n"


def _normalize_blueprint_text(text: str, project_dir: Path, truncated: bool) -> str:
    clean = _strip_truncation_notice(text).strip()
    if not clean.startswith("# "):
        clean = "# Code Blueprint\n\n" + clean
    if truncated:
        return clean.rstrip() + "\n"
    return _ensure_blueprint_sections(clean, project_dir)


def _compact_plain_text(text: str, max_chars: int = 240) -> str:
    cleaned = re.sub(r"```.*?```", " ", str(text or ""), flags=re.S)
    cleaned = cleaned.replace("`", "").replace("**", "").replace("*", "")
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if len(cleaned) <= max_chars:
        return cleaned
    return cleaned[: max_chars - 1].rstrip() + "…"


def _parse_markdown_file_bundle(text: str) -> dict[str, str]:
    files: dict[str, str] = {}
    for match in re.finditer(r"<<<FILE:(.+?)>>>\s*(.*?)\s*<<<END FILE>>>", text, flags=re.S):
        rel_path = match.group(1).strip().replace("\\", "/")
        body = match.group(2).strip()
        if rel_path and body:
            files[rel_path] = body + ("\n" if not body.endswith("\n") else "")
    return files


def _decision_log_prompt(project_dir: Path) -> str:
    blueprint_excerpt = _head_tail_excerpt(project_dir / "07_code" / "code_blueprint.md", head_limit=1000, tail_limit=2200)
    parts = [_blueprint_context(project_dir)]
    if blueprint_excerpt:
        parts.append("generated_code_blueprint_excerpt=\n" + blueprint_excerpt)
    return "\n\n".join(part for part in parts if part.strip())


def _generate_decision_log_with_llm(project_dir: Path, client: OpenAICompatClient) -> str:
    try:
        response = client.chat(
            system_prompt=(
                "You are generating `07_code/decision_log.md` for an academic research prototype. "
                "Respond in Chinese. Use only the provided local project context. "
                "Extract only decisions that were clearly adopted, retained, or explicitly refined during ideation/code convergence. "
                "Do not invent undecided items. "
                "Output a single Markdown file with this exact structure: "
                "`# Decision Log`, `## Usage`, then multiple sections named exactly `## DEC-001`, `## DEC-002`, ... "
                "Each decision section must contain flat bullet lines for `status`, `date`, `topic`, `decision`, `rationale`, `affects`, `sources`, `supersedes`."
            ),
            user_prompt=_decision_log_prompt(project_dir),
            temperature=0.1,
            max_tokens=min(3600, _codegen_max_tokens()),
        ).strip()
    except Exception:
        return ""
    response = _strip_truncation_notice(response).strip()
    if not response.startswith("# "):
        response = "# Decision Log\n\n" + response
    return response + ("\n" if not response.endswith("\n") else "")


def _fallback_decision_log(project_dir: Path) -> str:
    lines = [
        "# Decision Log",
        "",
        "## Usage",
        "",
        "- 本文件记录当前项目在 ideation/code 阶段已经被明确保留或收紧的设计结论。",
        "- 如果某个主题后续被重写，应新增条目并在 `supersedes` 中指向旧条目，而不是静默覆盖。",
        "",
    ]

    entries: list[dict[str, str]] = []
    route_path = project_dir / "06_ideation" / "route_refinement.md"
    if route_path.exists():
        route_text = _read_text(route_path)
        sections = _extract_sections(route_text)
        summary = _compact_plain_text(sections.get("## Accepted Route Summary", route_text), max_chars=260)
        entries.append(
            {
                "date": "route_refinement",
                "topic": "Top-level route",
                "decision": summary,
                "rationale": "该路线来自已采纳的 route refinement 文档，是后续 code-stage 设计的上位约束。",
                "sources": "06_ideation/route_refinement.md",
            }
        )

    notes_path = project_dir / "07_code" / "code_refinement_notes.md"
    if notes_path.exists():
        note_sections = _extract_heading_blocks(_read_text(notes_path), level=2)
        for heading, body in list(note_sections.items())[:10]:
            raw_heading = heading.replace("##", "").strip()
            topic, timestamp = (raw_heading.split("|", 1) + [""])[:2]
            entries.append(
                {
                    "date": timestamp.strip() or "code_refinement",
                    "topic": topic.strip() or "Code refinement",
                    "decision": _compact_plain_text(body, max_chars=240),
                    "rationale": "该条来自 code refinement notes 中已经被保留的实现收紧记录。",
                    "sources": f"07_code/code_refinement_notes.md @ {timestamp.strip() or topic.strip() or 'section'}",
                }
            )

    if not entries:
        entries.append(
            {
                "date": "unknown",
                "topic": "Pending blueprint convergence",
                "decision": "当前还没有足够的本地 code-stage 收敛记录，需在下一轮 `/codegen` 前继续补充。",
                "rationale": "在缺少明确采纳记录时，不应伪造决策。",
                "sources": "07_code/live_code_dialogue.md",
            }
        )

    for index, entry in enumerate(entries[:12], start=1):
        lines.extend(
            [
                f"## DEC-{index:03d}",
                f"- `status`: adopted",
                f"- `date`: {entry['date']}",
                f"- `topic`: {entry['topic']}",
                f"- `decision`: {entry['decision']}",
                f"- `rationale`: {entry['rationale']}",
                "- `affects`: `code_blueprint.md`, `module_specs/*.md`",
                f"- `sources`: {entry['sources']}",
                "- `supersedes`: none",
                "",
            ]
        )
    return "\n".join(lines).strip() + "\n"


def _module_spec_bundle_prompt(project_dir: Path) -> str:
    blueprint_excerpt = _head_tail_excerpt(project_dir / "07_code" / "code_blueprint.md", head_limit=1200, tail_limit=2600)
    decision_excerpt = _head_tail_excerpt(project_dir / "07_code" / "decision_log.md", head_limit=800, tail_limit=1800)
    parts = [_blueprint_context(project_dir)]
    if blueprint_excerpt:
        parts.append("generated_code_blueprint_excerpt=\n" + blueprint_excerpt)
    if decision_excerpt:
        parts.append("generated_decision_log_excerpt=\n" + decision_excerpt)
    return "\n\n".join(part for part in parts if part.strip())


def _generate_module_specs_with_llm(project_dir: Path, client: OpenAICompatClient) -> dict[str, str]:
    expected = [f"07_code/module_specs/{name}" for name in LAYERED_MODULE_SPEC_FILES]
    try:
        response = client.chat(
            system_prompt=(
                "You are generating the companion module-spec files for a layered code blueprint package. "
                "Respond in Chinese. Use only local project context. "
                "Return exactly four Markdown files using this delimiter format: "
                "`<<<FILE:relative/path>>> ... <<<END FILE>>>`. "
                "The files must be: "
                + ", ".join(expected)
                + ". "
                "Each file must include the headings `## Status`, `## Purpose`, `## Blueprint Anchors`, `## Frozen Defaults And Contracts`, `## Non-Goals`, and `## Open Hooks`. "
                "Do not invent execution results."
            ),
            user_prompt=_module_spec_bundle_prompt(project_dir),
            temperature=0.1,
            max_tokens=min(5200, _codegen_max_tokens()),
        ).strip()
    except Exception:
        return {}
    bundle = _parse_markdown_file_bundle(_strip_truncation_notice(response))
    return {path: bundle[path] for path in expected if path in bundle}


def _fallback_module_specs(project_dir: Path) -> dict[str, str]:
    blueprint_path = project_dir / "07_code" / "code_blueprint.md"
    sections = _extract_sections(_read_text(blueprint_path)) if blueprint_path.exists() else {}
    module_graph_excerpt = _compact_plain_text(sections.get("## Module Graph", ""), max_chars=420)
    tree_excerpt = _compact_plain_text(sections.get("## Prototype File Tree", ""), max_chars=420)
    train_excerpt = _compact_plain_text(sections.get("## Training Workflow", ""), max_chars=420)
    eval_excerpt = _compact_plain_text(sections.get("## Evaluation Script Checklist", ""), max_chars=420)

    def _spec(title: str, anchors: list[str], frozen: list[str], non_goals: list[str], hooks: list[str]) -> str:
        return "\n".join(
            [
                f"# {title}",
                "",
                "## Status",
                "",
                "- fallback scaffold generated from the current blueprint context",
                "",
                "## Purpose",
                "",
                "- 作为分层蓝图包中的模块规格页，承接当前 `code_blueprint.md` 的结构化细节。",
                "",
                "## Blueprint Anchors",
                "",
                *[f"- {item}" for item in anchors],
                "",
                "## Frozen Defaults And Contracts",
                "",
                *[f"- {item}" for item in frozen],
                "",
                "## Non-Goals",
                "",
                *[f"- {item}" for item in non_goals],
                "",
                "## Open Hooks",
                "",
                *[f"- {item}" for item in hooks],
                "",
            ]
        ).strip() + "\n"

    return {
        "07_code/module_specs/01_data_and_interfaces.md": _spec(
            "Module Spec 01: Data And Interfaces",
            ["`code_blueprint.md` / Module Graph", "`code_blueprint.md` / Prototype File Tree", "`decision_log.md`"],
            [
                module_graph_excerpt or "当前主链路和数据流需要从 `code_blueprint.md` 的模块图继续细化。",
                tree_excerpt or "当前原型文件树与数据落点需要从 `code_blueprint.md` 的文件树继续细化。",
            ],
            [
                "不在这一页重复完整训练流程。",
                "未明确冻结的字段契约不应被偷偷写死。",
            ],
            [
                "继续补充数据字段、目录约定、接口输入输出。",
                "继续把会话中新确认的契约写回 decision log 与本页。",
            ],
        ),
        "07_code/module_specs/02_core_components.md": _spec(
            "Module Spec 02: Core Components",
            ["`code_blueprint.md` / Module Graph", "`decision_log.md`"],
            [
                module_graph_excerpt or "当前核心模块职责需要从模块图继续拆解。",
            ],
            [
                "不在这一页承载全部实验或写作说明。",
                "不把未采纳的备选方案写成主线默认值。",
            ],
            [
                "继续补充组件职责、依赖、可替换边界。",
                "如核心模块被收紧或替换，先更新 decision log。",
            ],
        ),
        "07_code/module_specs/03_training_runtime.md": _spec(
            "Module Spec 03: Training Runtime",
            ["`code_blueprint.md` / Training Workflow", "`decision_log.md`"],
            [
                train_excerpt or "当前训练阶段、入口、日志和检查点规则需要从训练流程章节继续细化。",
            ],
            [
                "不在这一页承担全部评估指标定义。",
                "不把未确认的超参数当成最终冻结默认值。",
            ],
            [
                "继续补充训练阶段拆分、失败门槛、日志频率和检查点规则。",
                "继续记录哪些训练策略是主线，哪些只是备选消融。",
            ],
        ),
        "07_code/module_specs/04_evaluation_protocol.md": _spec(
            "Module Spec 04: Evaluation Protocol",
            ["`code_blueprint.md` / Evaluation Script Checklist", "`decision_log.md`"],
            [
                eval_excerpt or "当前评估脚本、指标、基线和消融规则需要从评估清单章节继续细化。",
            ],
            [
                "不把图像观感或展示性输出误写成主结论。",
                "不遗漏测试集隔离、重复运行与统计汇总要求。",
            ],
            [
                "继续补充主指标、结果文件、表格映射和消融规则。",
                "继续把任何新增评估约束回填到 decision log 与本页。",
            ],
        ),
    }


def _default_blueprint_sync_checklist() -> str:
    module_spec_lines = [f"- `07_code/module_specs/{name}`" for name in LAYERED_MODULE_SPEC_FILES]
    return (
        "# Blueprint Sync Checklist\n\n"
        "## Goal\n\n"
        "这份清单用于保证 code-stage 会话里已经确认的结构细节不会只停留在对话中，而会被同步回蓝图包。\n\n"
        "## Step 1: Identify New Decisions\n\n"
        "- 是否出现了新的“保留 / 采纳 / 收紧 / 降级为可选”结论？\n"
        "- 是否新增了默认值、文件树变化、训练顺序、评估规则或接口契约？\n"
        "- 如有，先更新 `07_code/decision_log.md`。\n\n"
        "## Step 2: Update Module Specs\n\n"
        + "\n".join(module_spec_lines)
        + "\n- 按影响范围把新决策回填到对应规格页，而不是只改总览页。\n\n"
        "## Step 3: Update Blueprint Overview\n\n"
        "- 当冻结默认值、主流程、文件树或追溯关系变化时，同步更新 `07_code/code_blueprint.md`。\n\n"
        "## Step 4: Check For Silent Drift\n\n"
        "- 排查总览页是否仍保留过时默认值。\n"
        "- 排查某个设计是否已降级为可选，但蓝图仍把它写成核心。\n"
        "- 排查测试集隔离、日志、检查点或评估约束是否只出现在对话里。\n\n"
        "## Step 5: Mark Open Items Explicitly\n\n"
        "- 仍未冻结的问题必须写进 `code_blueprint.md` 的开放问题区域，而不是悬空。\n\n"
        "## Exit Condition\n\n"
        "- `decision_log.md` 已更新或确认无需更新\n"
        "- 受影响的 `module_specs/*.md` 已回填\n"
        "- `code_blueprint.md` 已同步总览、默认值与文件树\n"
        "- 新增的未决问题已经被显式列出\n"
    )


def _existing_support_doc_text(path: Path, *, min_chars: int = 120, min_lines: int = 4) -> str:
    if not path.exists():
        return ""
    text = _read_text(path).strip()
    if not text:
        return ""
    if not _has_detailed_content(text, min_chars=min_chars, min_lines=min_lines):
        return ""
    return text + ("\n" if not text.endswith("\n") else "")


def _valid_sync_checklist_text(project_dir: Path) -> str:
    path = _layered_doc_paths(project_dir)["sync_checklist"]
    if not path.exists():
        return ""
    text = _read_text(path).strip()
    if not text:
        return ""
    if any(heading not in text for heading in LAYERED_SYNC_CHECKLIST_HEADINGS):
        return ""
    return text + ("\n" if not text.endswith("\n") else "")


def _write_layered_support_docs(project_dir: Path, client: OpenAICompatClient | None = None) -> None:
    ensure_dir(_module_specs_dir(project_dir))
    paths = _layered_doc_paths(project_dir)

    decision_text = ""
    if client and client.available:
        decision_text = _generate_decision_log_with_llm(project_dir, client)
    if not decision_text:
        decision_text = _existing_support_doc_text(paths["decision_log"], min_chars=180, min_lines=8) or _fallback_decision_log(project_dir)
    write_text(paths["decision_log"], decision_text)

    bundle: dict[str, str] = {}
    if client and client.available:
        bundle = _generate_module_specs_with_llm(project_dir, client)
    fallback_bundle = _fallback_module_specs(project_dir)
    for rel_path, fallback_text in fallback_bundle.items():
        target_path = project_dir / rel_path
        text = bundle.get(rel_path) or _existing_support_doc_text(target_path, min_chars=140, min_lines=6) or fallback_text
        write_text(target_path, text)

    sync_text = _valid_sync_checklist_text(project_dir) or _default_blueprint_sync_checklist()
    write_text(paths["sync_checklist"], sync_text)


def build_code_blueprint(project_dir: Path, client: OpenAICompatClient | None = None) -> tuple[Path, bool]:
    out_path = project_dir / "07_code" / "code_blueprint.md"
    truncated = False
    fallback_text = _fallback_blueprint(project_dir)

    if client and client.available:
        try:
            text = client.chat(
                system_prompt=(
                    "You are generating a structured code blueprint for an academic research prototype. "
                    "Respond in Chinese. Ground the blueprint in the provided local project context. "
                    "Use the adopted route, assessment, code-stage dialogue, and selected note-card evidence as the only design basis. "
                    "Important design choices should cite local evidence labels like [P08] when the provided evidence supports them. "
                    "Do not invent execution results. Keep every concrete implementation detail that already appears in the local context; "
                    "when there is rich detail, preserve it with bullets and exact file/module names instead of compressing it into generic prose. "
                    "Use Markdown with the exact H2 and H3 headings defined below. "
                    "Under Module Graph, explicitly cover module responsibilities, interfaces/data contracts, and unresolved risks. "
                    "Under Prototype File Tree, include concrete paths, per-file responsibilities, config anchors, checkpoint and artifact locations. "
                    "Under Training Workflow, include numbered stages, runtime entry points, logging/checkpoint conventions, and failure gates. "
                    "Under Evaluation Script Checklist, include scripts, metrics/tables, baselines, ablations, and expected outputs. "
                    + _blueprint_schema_block()
                    + " "
                    "Do not ask follow-up questions."
                ),
                user_prompt=_blueprint_context(project_dir),
                temperature=0.2,
                max_tokens=_codegen_max_tokens(),
            ).strip()
            truncated = _has_truncation_notice(text)
            if not truncated and _blueprint_semantically_misaligned(text, project_dir):
                text = fallback_text
        except Exception:
            text = fallback_text
    else:
        text = fallback_text

    text = _normalize_blueprint_text(text, project_dir, truncated=truncated)
    write_text(out_path, text)
    _write_layered_support_docs(project_dir, client=client)
    return out_path, truncated


def continue_code_blueprint(project_dir: Path, client: OpenAICompatClient | None = None) -> tuple[Path, bool]:
    out_path = project_dir / "07_code" / "code_blueprint.md"
    if not out_path.exists():
        return build_code_blueprint(project_dir, client=client)
    if not client or not client.available:
        raise RuntimeError("LLM client is not configured.")

    existing = _strip_truncation_notice(_read_text(out_path)).strip()
    if not existing:
        return build_code_blueprint(project_dir, client=client)

    response = client.chat(
        system_prompt=(
            "You are continuing a partially generated structured code blueprint for an academic research prototype. "
            "Respond in Chinese. Continue exactly from the cutoff point only. "
            "Do not restart from the beginning. Do not repeat content that is already present in the existing blueprint. "
            "Use the adopted route, assessment, code-stage dialogue, and selected note-card evidence as the only design basis. "
            "Important design choices should cite local evidence labels like [P08] when the provided evidence supports them. "
            "Do not invent execution results. "
            "Preserve concrete implementation details and continue with the exact required H2/H3 structure. "
            + _blueprint_schema_block()
            + " "
            "Keep the same Markdown document and continue the unfinished section or the next required heading directly."
        ),
        user_prompt=(
            _blueprint_context(project_dir)
            + "\n\ncurrent_partial_code_blueprint=\n"
            + existing
            + "\n\nContinue from the cutoff point only."
        ),
        temperature=0.2,
        max_tokens=_codegen_continue_max_tokens(),
    ).strip()
    truncated = _has_truncation_notice(response)
    continuation = _strip_truncation_notice(response).strip()
    merged = existing.rstrip()
    if continuation:
        merged += ("\n" if not merged.endswith("\n") else "") + continuation
    if not truncated and _blueprint_semantically_misaligned(merged, project_dir):
        merged = _fallback_blueprint(project_dir)
    merged = _normalize_blueprint_text(merged, project_dir, truncated=truncated)
    write_text(out_path, merged)
    _write_layered_support_docs(project_dir, client=client)
    return out_path, truncated


def project_code_artifact_summary(
    project_dir: Path,
    max_listed_files: int = 12,
    max_excerpt_files: int = 6,
    max_excerpt_chars: int = 1200,
) -> str:
    code_root = project_dir / "07_code"
    if not code_root.exists():
        return "No `07_code` directory was found."

    files = []
    for path in sorted(code_root.rglob("*")):
        if not path.is_file():
            continue
        if path.name in BLUEPRINT_EXCLUDED_NAMES:
            continue
        if "__pycache__" in path.parts:
            continue
        if "module_specs" in path.parts:
            continue
        if path.suffix.lower() not in CODE_ARTIFACT_EXTENSIONS:
            continue
        files.append(path)

    if not files:
        return "No prototype code artifacts were found under `07_code` yet. The current handoff still depends mainly on the structured code blueprint."

    lines = ["## Prototype Code Artifacts", "", f"- detected_files: {len(files)}", ""]
    for path in files[:max_listed_files]:
        lines.append(f"- {path.relative_to(project_dir).as_posix()}")

    excerpt_candidates = [
        path
        for path in files
        if path.suffix.lower() in {".py", ".yaml", ".yml", ".json", ".toml"}
    ][:max_excerpt_files]

    if excerpt_candidates:
        lines.extend(["", "## Prototype Config / Script Excerpts", ""])
        for path in excerpt_candidates:
            lines.append(f"### {path.relative_to(project_dir).as_posix()}")
            lines.append("")
            lines.append("```text")
            lines.append(_read_text(path)[:max_excerpt_chars].strip())
            lines.append("```")
            lines.append("")

    return "\n".join(lines).strip()
