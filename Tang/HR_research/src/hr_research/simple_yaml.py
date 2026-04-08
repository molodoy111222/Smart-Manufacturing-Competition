from __future__ import annotations

import ast
from typing import Any


try:
    import yaml as _yaml  # type: ignore
except Exception:  # pragma: no cover
    _yaml = None


def _parse_scalar(value: str) -> Any:
    raw = value.strip()
    if raw in {"true", "True"}:
        return True
    if raw in {"false", "False"}:
        return False
    if raw in {"null", "None", "~"}:
        return None
    if (raw.startswith('"') and raw.endswith('"')) or (raw.startswith("'") and raw.endswith("'")):
        return raw[1:-1]
    if raw.startswith("[") or raw.startswith("{") or raw.startswith("("):
        try:
            return ast.literal_eval(raw)
        except Exception:
            pass
    try:
        if "." in raw:
            return float(raw)
        return int(raw)
    except Exception:
        return raw


def _simple_load(text: str) -> Any:
    result: dict[str, Any] = {}
    stack = [(0, result)]
    current_key = None

    for raw_line in text.splitlines():
        if not raw_line.strip() or raw_line.strip().startswith("#"):
            continue

        indent = len(raw_line) - len(raw_line.lstrip(" "))
        line = raw_line.strip()

        while len(stack) > 1 and indent < stack[-1][0]:
            stack.pop()

        container = stack[-1][1]

        if line.startswith("- "):
            item = _parse_scalar(line[2:])
            if not isinstance(container, list):
                if current_key is None:
                    continue
                parent = stack[-2][1]
                parent[current_key] = []
                container = parent[current_key]
                stack[-1] = (stack[-1][0], container)
            container.append(item)
            continue

        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        current_key = key

        if value:
            container[key] = _parse_scalar(value)
            continue

        next_container: Any = {}
        container[key] = next_container
        stack.append((indent + 2, next_container))

    for key, value in list(result.items()):
        if value == {}:
            result[key] = []
    return result


def safe_load(text: str) -> Any:
    if _yaml is not None:
        return _yaml.safe_load(text)
    return _simple_load(text)


def _format_scalar(value: Any) -> str:
    if value is True:
        return "true"
    if value is False:
        return "false"
    if value is None:
        return "null"
    if isinstance(value, (int, float)):
        return str(value)
    text = str(value)
    if any(ch in text for ch in [":", "#"]) or text.strip() != text:
        return '"' + text.replace('"', '\\"') + '"'
    return text


def _dump_lines(data: Any, indent: int = 0) -> list[str]:
    prefix = " " * indent
    lines: list[str] = []

    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, dict):
                lines.append(f"{prefix}{key}:")
                lines.extend(_dump_lines(value, indent + 2))
            elif isinstance(value, list):
                lines.append(f"{prefix}{key}:")
                lines.extend(_dump_lines(value, indent + 2))
            else:
                lines.append(f"{prefix}{key}: {_format_scalar(value)}")
        return lines

    if isinstance(data, list):
        for item in data:
            if isinstance(item, (dict, list)):
                lines.append(f"{prefix}-")
                lines.extend(_dump_lines(item, indent + 2))
            else:
                lines.append(f"{prefix}- {_format_scalar(item)}")
        return lines

    return [f"{prefix}{_format_scalar(data)}"]


def safe_dump(data: Any, allow_unicode: bool = True, sort_keys: bool = False) -> str:
    if _yaml is not None:
        return _yaml.safe_dump(data, allow_unicode=allow_unicode, sort_keys=sort_keys)
    return "\n".join(_dump_lines(data)) + "\n"
