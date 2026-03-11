from pathlib import Path
from typing import List, Tuple

SUPPORTED_EXT = {".md", ".txt"}


def load_raw_texts(raw_dir: Path) -> List[Tuple[Path, str]]:
    items: List[Tuple[Path, str]] = []
    if not raw_dir.exists():
        return items

    for p in sorted(raw_dir.rglob("*")):
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXT:
            text = p.read_text(encoding="utf-8", errors="ignore")
            items.append((p, text))
    return items