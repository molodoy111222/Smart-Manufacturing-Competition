import os
import sys
from pathlib import Path

os.environ["PYTHONIOENCODING"] = "utf-8"
os.environ.setdefault("PYTHONUTF8", "1")

SRC_ROOT = Path(r"C:\\Code\\Smart-Manufacturing-Competition\\Miao\\HR_research\\src")
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from hr_research.integrations.literature_sources import run_project_literature_pipeline


def _progress(message: str) -> None:
    print(message, flush=True)


result = run_project_literature_pipeline(
    project_dir=Path(r"C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research"),
    progress=_progress,
)
print("[HR Bridge] retrieval summary:", result)
