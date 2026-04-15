import os
import sys
from pathlib import Path

os.environ["PYTHONIOENCODING"] = "utf-8"
os.environ.setdefault("PYTHONUTF8", "1")

SRC_ROOT = Path(r"C:\\Code\\Smart-Manufacturing-Competition\\Miao\\HR_research\\src")
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from hr_research.integrations.mineru_bridge import run_incremental_mineru

run_incremental_mineru(
    external_script=Path(r"D:\\\\Smart Manufacturing Competition\\\\Yu\\\\DownloadPDF\\\\mineru_convert.py"),
    project_root=Path(r"C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research"),
    pdf_dir=Path(r"C:\\Code\\Smart-Manufacturing-Competition\\Miao\\HR_research\\projects\\fault-style-transfer-research\\03_papers\\pdfs"),
    out_base=Path(r"C:\\Code\\Smart-Manufacturing-Competition\\Miao\\HR_research\\projects\\fault-style-transfer-research\\03_papers\\parsed_markdown"),
)
