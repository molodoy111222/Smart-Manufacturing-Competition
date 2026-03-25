import json
import re
from pathlib import Path
from src.settings import PROMPTS_DIR, GENERATED_PROJECTS_DIR
from src.llm.qwen_client import QwenClient


SYSTEM_PROMPT = "你是一个严格的科研仿真代码生成器。你必须优先保证生成项目可运行，并默认提供 quick/full 两套实验配置。"


def _safe_project_name(project_name: str) -> str:
    candidate = re.sub(r"[^A-Za-z0-9_-]+", "_", (project_name or "").strip())
    return candidate or "generated_project"


def _resolve_project_file(project_dir: Path, rel_path: str) -> Path:
    candidate = (project_dir / rel_path).resolve()
    project_root = project_dir.resolve()

    if candidate == project_root or project_root not in candidate.parents:
        raise ValueError(f"Generated file path escapes project directory: {rel_path}")

    return candidate


def generate_code_project(spec: dict) -> str:
    prompt_path = PROMPTS_DIR / "generate_code.txt"
    prompt_template = prompt_path.read_text(encoding="utf-8")

    user_prompt = (
        f"{prompt_template}\n\n"
        f"下面是实验规格 JSON：\n\n"
        f"{json.dumps(spec, ensure_ascii=False, indent=2)}"
    )

    client = QwenClient()
    raw_output = client.chat(SYSTEM_PROMPT, user_prompt, temperature=0.2)

    try:
        result = json.loads(raw_output)
    except json.JSONDecodeError as e:
        raise ValueError(f"Generated project is not valid JSON:\n{raw_output}") from e

    project_name = _safe_project_name(result.get("project_name", "generated_project"))
    files = result.get("files", [])

    if not isinstance(files, list) or not files:
        raise ValueError("Generated project JSON must contain a non-empty 'files' list.")

    project_dir = GENERATED_PROJECTS_DIR / project_name
    project_dir.mkdir(parents=True, exist_ok=True)

    for item in files:
        if not isinstance(item, dict):
            raise ValueError(f"Each generated file entry must be an object: {item!r}")

        rel_path = str(item.get("path", "")).strip()
        content = item.get("content", "")

        if not rel_path:
            raise ValueError(f"Generated file entry is missing 'path': {item!r}")
        if not isinstance(content, str):
            raise ValueError(f"Generated file content must be a string: {item!r}")

        file_path = _resolve_project_file(project_dir, rel_path)
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content, encoding="utf-8")

    return str(project_dir)
