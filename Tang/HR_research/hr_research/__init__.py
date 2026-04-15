from __future__ import annotations

from pathlib import Path

# Compatibility shim so `python -m hr_research.cli ...` works from the repo root
# even when the package has not been installed in editable mode.
_REAL_PACKAGE_DIR = Path(__file__).resolve().parent.parent / "src" / "hr_research"
__path__ = [str(_REAL_PACKAGE_DIR)]

_real_init = _REAL_PACKAGE_DIR / "__init__.py"
if _real_init.exists():
    exec(compile(_real_init.read_text(encoding="utf-8"), str(_real_init), "exec"), globals(), globals())
