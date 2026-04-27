from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
APP_DIR = ROOT / "streamlit_ui"
SRC = ROOT / "src"

if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from backend_bridge import resolve_backend_root
from dashboard import run_dashboard


if __name__ == "__main__":
    run_dashboard(ROOT, resolve_backend_root(ROOT))
