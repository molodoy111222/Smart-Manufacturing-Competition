from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable, List

from .simple_yaml import safe_dump, safe_load


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def write_text(path: Path, text: str) -> None:
    ensure_dir(path.parent)
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, data: Any) -> None:
    ensure_dir(path.parent)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def write_yaml(path: Path, data: Any) -> None:
    ensure_dir(path.parent)
    path.write_text(safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")


def read_yaml(path: Path) -> Any:
    return safe_load(path.read_text(encoding="utf-8"))


def timestamp_now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def dedupe_keep_order(items: Iterable[str]) -> List[str]:
    seen = set()
    results: List[str] = []
    for item in items:
        value = str(item).strip()
        if not value or value in seen:
            continue
        seen.add(value)
        results.append(value)
    return results


def split_lines_or_csv(value: str | list[str] | None) -> List[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return dedupe_keep_order(str(item).strip() for item in value if str(item).strip())

    raw = str(value).strip()
    if not raw:
        return []

    lines = []
    for piece in re.split(r"[\n,;；、]+", raw):
        cleaned = re.sub(r"^[-*]\s*", "", piece).strip()
        if cleaned:
            lines.append(cleaned)
    return dedupe_keep_order(lines)


def slugify(text: str) -> str:
    raw = re.sub(r"\s+", "-", text.strip().lower())
    raw = re.sub(r"[^\w\u4e00-\u9fff-]+", "-", raw)
    raw = re.sub(r"-{2,}", "-", raw).strip("-_")
    return raw or "research-project"
