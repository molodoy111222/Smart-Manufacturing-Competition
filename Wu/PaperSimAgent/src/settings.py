import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
INPUT_PAPERS_DIR = DATA_DIR / "input_papers"
PARSED_DIR = DATA_DIR / "parsed"
SPECS_DIR = DATA_DIR / "specs"
GENERATED_PROJECTS_DIR = DATA_DIR / "generated_projects"
PROMPTS_DIR = BASE_DIR / "prompts"

DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY", "")
QWEN_MODEL = os.getenv("QWEN_MODEL", "qwen3.5-plus")
QWEN_BASE_URL = os.getenv(
    "QWEN_BASE_URL",
    "https://dashscope.aliyuncs.com/compatible-mode/v1"
)

for path in [DATA_DIR, INPUT_PAPERS_DIR, PARSED_DIR, SPECS_DIR, GENERATED_PROJECTS_DIR]:
    path.mkdir(parents=True, exist_ok=True)