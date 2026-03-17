import os
from pathlib import Path
from dotenv import dotenv_values

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

# 直接读取 .env 文件内容，不依赖终端环境注入
env_values = dotenv_values(ENV_PATH)

def _get_config(key: str, default: str = "") -> str:
    # 优先用 .env 的值，其次才用系统环境变量
    value = env_values.get(key)
    if value is None or str(value).strip() == "":
        value = os.getenv(key, default)
    return str(value).strip()

DATA_DIR = BASE_DIR / "data"
INPUT_PAPERS_DIR = DATA_DIR / "input_papers"
PARSED_DIR = DATA_DIR / "parsed"
SPECS_DIR = DATA_DIR / "specs"
GENERATED_PROJECTS_DIR = DATA_DIR / "generated_projects"
PROMPTS_DIR = BASE_DIR / "prompts"

DASHSCOPE_API_KEY = _get_config("DASHSCOPE_API_KEY", "")
QWEN_MODEL = _get_config("QWEN_MODEL", "qwen3.5-plus")
QWEN_BASE_URL = _get_config(
    "QWEN_BASE_URL",
    "https://dashscope.aliyuncs.com/compatible-mode/v1"
)

for path in [DATA_DIR, INPUT_PAPERS_DIR, PARSED_DIR, SPECS_DIR, GENERATED_PROJECTS_DIR]:
    path.mkdir(parents=True, exist_ok=True)

print("ENV_PATH =", ENV_PATH)
print("ENV exists =", ENV_PATH.exists())
print("DASHSCOPE_API_KEY loaded =", bool(DASHSCOPE_API_KEY))
print("DASHSCOPE_API_KEY length =", len(DASHSCOPE_API_KEY) if DASHSCOPE_API_KEY else 0)
