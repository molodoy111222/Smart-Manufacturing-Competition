from __future__ import annotations

import re
from pathlib import Path

from .io_utils import write_text
from .llm_client import OpenAICompatClient
from .project import load_project_manifest


REQUIRED_BLUEPRINT_SECTIONS = [
    "## Module Graph",
    "## Prototype File Tree",
    "## Training Workflow",
    "## Evaluation Script Checklist",
]

BLUEPRINT_EXCLUDED_NAMES = {
    "code_blueprint.md",
    "code_blueprint_template.md",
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


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _file_excerpt(path: Path, limit: int = 2400) -> str:
    if not path.exists():
        return ""
    text = _read_text(path).strip()
    if not text:
        return ""
    return text[:limit]


def _extract_sections(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    matches = list(re.finditer(r"(?m)^##\s+.+$", text))
    for index, match in enumerate(matches):
        heading = match.group(0).strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        sections[heading] = text[start:end].strip()
    return sections


def _has_meaningful_content(body: str) -> bool:
    for line in body.splitlines():
        cleaned = line.strip().strip("-*`")
        if not cleaned:
            continue
        if cleaned.lower() in {"todo", "tbd", "(pending)", "pending"}:
            continue
        return True
    return False


def code_blueprint_status(project_dir: Path) -> dict[str, object]:
    path = project_dir / "07_code" / "code_blueprint.md"
    if not path.exists():
        return {
            "path": path,
            "exists": False,
            "ready": False,
            "missing_sections": list(REQUIRED_BLUEPRINT_SECTIONS),
            "incomplete_sections": [],
        }

    text = _read_text(path)
    sections = _extract_sections(text)
    missing_sections: list[str] = []
    incomplete_sections: list[str] = []

    for heading in REQUIRED_BLUEPRINT_SECTIONS:
        body = sections.get(heading, "")
        if not body:
            missing_sections.append(heading)
        elif not _has_meaningful_content(body):
            incomplete_sections.append(heading)

    return {
        "path": path,
        "exists": True,
        "ready": not missing_sections and not incomplete_sections,
        "missing_sections": missing_sections,
        "incomplete_sections": incomplete_sections,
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
    route_text = _file_excerpt(project_dir / "06_ideation" / "route_refinement.md", limit=2800)
    assessment_text = _file_excerpt(project_dir / "05_synthesis" / "paper_grounded_assessment.md", limit=3200)
    dialogue_text = _file_excerpt(project_dir / "07_code" / "live_code_dialogue.md", limit=3200)
    note_text = _file_excerpt(project_dir / "07_code" / "code_refinement_notes.md", limit=2200)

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
    return "\n\n".join(lines)


def _fallback_blueprint(project_dir: Path) -> str:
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
            "- `data/preprocess` -> load raw signals, resample, slice windows, build time-frequency inputs",
            "- `models/encoders` -> content encoder and style encoder",
            "- `models/generator` -> conditional generator with style injection",
            "- `models/discriminator` -> PatchGAN discriminator",
            "- `train/train_gan.py` -> staged training for encoders, generator, discriminator, classifier",
            "- `eval/eval_metrics.py` -> target-domain accuracy, macro-F1, ablation and few-shot protocol",
            "",
            "## Prototype File Tree",
            "",
            "```text",
            "07_code/prototype/",
            "  configs/",
            "    default.yaml",
            "  data/",
            "    dataset.py",
            "    preprocess.py",
            "  models/",
            "    encoders.py",
            "    generator.py",
            "    discriminator.py",
            "    classifier.py",
            "  train/",
            "    pretrain.py",
            "    train_gan.py",
            "    finetune.py",
            "  eval/",
            "    eval_metrics.py",
            "    eval_ablation.py",
            "  scripts/",
            "    run_train.py",
            "    run_eval.py",
            "```",
            "",
            "## Training Workflow",
            "",
            "1. Pretrain the content encoder and classifier on source-domain labeled data.",
            "2. Pretrain or warm-start the style encoder with condition labels or domain IDs.",
            "3. Jointly train the generator, encoders, and discriminator with adversarial, content, style, and task losses.",
            "4. Fine-tune the classifier with generated target-style samples plus a few labeled target samples.",
            "",
            "## Evaluation Script Checklist",
            "",
            "- `run_train.py`: staged training entry point",
            "- `eval_metrics.py`: target accuracy and macro-F1 on each transfer task",
            "- `eval_ablation.py`: remove style/content/task constraints one by one",
            "- `few_shot_protocol.yaml`: 1-shot / 3-shot / 5-shot experiment settings",
            "",
            "## Open Questions",
            "",
            "- Final backbone depth and style-code dimension still need validation.",
            "- Need to finalize the primary public datasets and source-target task splits.",
            "",
        ]
    )


def _ensure_blueprint_sections(text: str, project_dir: Path) -> str:
    sections = _extract_sections(text)
    lines = [text.rstrip(), ""]
    for heading in REQUIRED_BLUEPRINT_SECTIONS:
        body = sections.get(heading, "")
        if body and _has_meaningful_content(body):
            continue
        fallback = _extract_sections(_fallback_blueprint(project_dir)).get(heading, "")
        lines.extend([heading, "", fallback, ""])
    return "\n".join(lines).strip() + "\n"


def build_code_blueprint(project_dir: Path, client: OpenAICompatClient | None = None) -> Path:
    out_path = project_dir / "07_code" / "code_blueprint.md"

    if client and client.available:
        try:
            text = client.chat(
                system_prompt=(
                    "You are generating a structured code blueprint for an academic research prototype. "
                    "Respond in Chinese. Ground the blueprint in the provided local project context. "
                    "Do not invent execution results. Output Markdown with these exact headings: "
                    "## Module Graph, ## Prototype File Tree, ## Training Workflow, ## Evaluation Script Checklist. "
                    "The file tree should be concrete and implementation-oriented."
                ),
                user_prompt=_blueprint_context(project_dir),
                temperature=0.2,
                max_tokens=1600,
            ).strip()
        except Exception:
            text = _fallback_blueprint(project_dir)
    else:
        text = _fallback_blueprint(project_dir)

    if not text.startswith("# "):
        text = "# Code Blueprint\n\n" + text
    text = _ensure_blueprint_sections(text, project_dir)
    write_text(out_path, text)
    return out_path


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
