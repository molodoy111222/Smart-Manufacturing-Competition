import os
from pathlib import Path
from dotenv import dotenv_values

# 项目根目录：.../PaperSimAgent
BASE_DIR = Path(__file__).resolve().parent.parent

# .env 文件路径
ENV_PATH = BASE_DIR / ".env"

# 直接读取 .env 文件内容，不依赖终端环境注入
env_values = dotenv_values(ENV_PATH)
env_values = {
    str(key).lstrip("\ufeff"): value
    for key, value in env_values.items()
}


def _get_config(key: str, default: str = "") -> str:
    """
    优先读取 .env 文件中的值；
    如果 .env 中没有，再回退到系统环境变量。
    """
    value = env_values.get(key)
    if value is None or str(value).strip() == "":
        value = os.getenv(key, default)
    return str(value).strip()


def _get_bool_config(key: str, default: bool = False) -> bool:
    raw = _get_config(key, "1" if default else "0").lower()
    return raw in {"1", "true", "yes", "on"}


# =========================
# 目录定义
# =========================
DATA_DIR = BASE_DIR / "data"
INPUT_PAPERS_DIR = DATA_DIR / "input_papers"
PARSED_DIR = DATA_DIR / "parsed"
SPECS_DIR = DATA_DIR / "specs"
GENERATED_PROJECTS_DIR = DATA_DIR / "generated_projects"
PROMPTS_DIR = BASE_DIR / "prompts"

# 可选的其他目录，后续扩展时会更方便
LOGS_DIR = DATA_DIR / "logs"
OUTPUTS_DIR = DATA_DIR / "outputs"


# =========================
# 模型配置
# =========================
DASHSCOPE_API_KEY = _get_config("DASHSCOPE_API_KEY", "")
QWEN_MODEL = _get_config("QWEN_MODEL", "qwen3.5-plus")
QWEN_BASE_URL = _get_config(
    "QWEN_BASE_URL",
    "https://dashscope.aliyuncs.com/compatible-mode/v1"
)
DEBUG = _get_bool_config("PAPER_SIM_AGENT_DEBUG", False)


# =========================
# 自动创建目录
# =========================
for path in [
    DATA_DIR,
    INPUT_PAPERS_DIR,
    PARSED_DIR,
    SPECS_DIR,
    GENERATED_PROJECTS_DIR,
    PROMPTS_DIR,
    LOGS_DIR,
    OUTPUTS_DIR,
]:
    path.mkdir(parents=True, exist_ok=True)


if DEBUG:
    print("BASE_DIR =", BASE_DIR)
    print("ENV_PATH =", ENV_PATH)
    print("ENV exists =", ENV_PATH.exists())
    print("PROMPTS_DIR =", PROMPTS_DIR)
    print("SPECS_DIR =", SPECS_DIR)
    print("DASHSCOPE_API_KEY loaded =", bool(DASHSCOPE_API_KEY))
    print("QWEN_MODEL =", QWEN_MODEL)
    print("QWEN_BASE_URL =", QWEN_BASE_URL)
