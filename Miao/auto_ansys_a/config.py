import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
RUNS_DIR = BASE_DIR / "runs"
RUNS_DIR.mkdir(parents=True, exist_ok=True)

DEEPSEEK_API_KEY = os.getenv("sk-48034dbab4184afb85f9c9d6655d2d26", "")
DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")


def detect_ansys_version() -> int:
    env_ver = os.getenv("ANSYS_VERSION", "").strip()
    if env_ver:
        return int(env_ver)

    for ver in [252, 251, 242, 241]:
        if f"AWP_ROOT{ver}" in os.environ:
            return ver

    raise RuntimeError(
        "No supported Ansys installation detected. "
        "Please set ANSYS_VERSION or ensure AWP_ROOT241/242/251/252 exists."
    )


ANSYS_VERSION = detect_ansys_version()

# 恢复为手动 StartServer() 模式
WB_HOST = os.getenv("WB_HOST", "127.0.0.1")
WB_PORT = os.getenv("WB_PORT", "").strip()
WB_SECURITY = os.getenv("WB_SECURITY", "insecure").strip()

MECHANICAL_PROJECT_DIR = str(RUNS_DIR / "mechanical_project")
GEOMETRY_FILE = r"C:\Code\Smart-Manufacturing-Competition\Miao\auto_ansys_a\part1.STEP"