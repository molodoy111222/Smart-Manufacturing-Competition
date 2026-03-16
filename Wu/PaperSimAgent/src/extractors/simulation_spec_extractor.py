import json
from pathlib import Path
from src.settings import PROMPTS_DIR, SPECS_DIR
from src.llm.qwen_client import QwenClient


SYSTEM_PROMPT = "你是一个严格的科研论文实验仿真信息抽取器。"


def extract_simulation_spec(experiment_text: str):
    prompt_path = PROMPTS_DIR / "extract_simulation_spec.txt"
    prompt_template = prompt_path.read_text(encoding="utf-8")

    user_prompt = f"{prompt_template}\n\n以下是论文实验相关文本：\n\n{experiment_text[:20000]}"

    client = QwenClient()
    raw_output = client.chat(SYSTEM_PROMPT, user_prompt, temperature=0.1)

    try:
        spec = json.loads(raw_output)
    except json.JSONDecodeError as e:
        raise ValueError(f"Model output is not valid JSON:\n{raw_output}") from e

    spec_path = SPECS_DIR / "latest_spec.json"
    spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")

    return spec, str(spec_path)
