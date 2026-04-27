import os
import sys
from pathlib import Path

os.environ["PYTHONIOENCODING"] = "utf-8"
os.environ.setdefault("PYTHONUTF8", "1")

PROJECT_ROOT = Path(r"C:\Code\Smart-Manufacturing-Competition\Tang\HR_research\projects\fault-style-transfer-research")
REPO_ROOT = PROJECT_ROOT.parent.parent
SRC_DIR = REPO_ROOT / "src"

for candidate in [str(SRC_DIR), str(REPO_ROOT)]:
    if candidate not in sys.path:
        sys.path.insert(0, candidate)

from hr_research.integrations.mineru_bridge import run_incremental_mineru

run_incremental_mineru(
    external_script=Path(r"D:\\\\Smart Manufacturing Competition\\\\Yu\\\\DownloadPDF\\\\mineru_convert.py"),
    project_root=PROJECT_ROOT,
    pdf_dir=Path(r"C:\\Code\\Smart-Manufacturing-Competition\\Tang\\HR_research\\projects\\fault-style-transfer-research\\03_papers\\pdfs"),
    out_base=Path(r"C:\\Code\\Smart-Manufacturing-Competition\\Tang\\HR_research\\projects\\fault-style-transfer-research\\03_papers\\parsed_markdown"),
)
