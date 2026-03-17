import json
from pathlib import Path
from src.settings import PROMPTS_DIR, GENERATED_PROJECTS_DIR
from src.llm.qwen_client import QwenClient


SYSTEM_PROMPT = "你是一个严格的科研仿真代码生成器。你必须优先保证生成项目可运行，并默认提供 quick/full 两套实验配置。"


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

    project_name = result.get("project_name", "generated_project")
    files = result.get("files", [])

    project_dir = GENERATED_PROJECTS_DIR / project_name
    project_dir.mkdir(parents=True, exist_ok=True)

    for item in files:
        rel_path = item["path"]
        content = item["content"]

        file_path = project_dir / rel_path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content, encoding="utf-8")

    return str(project_dir)
