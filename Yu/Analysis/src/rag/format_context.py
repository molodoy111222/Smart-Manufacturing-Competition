"""
格式化检索上下文
"""
from typing import List, Dict


def format_context(chunks: List[Dict], max_chars: int = 9000) -> str:
    """将检索结果格式化为上下文字符串"""
    parts = []
    total = 0

    for i, c in enumerate(chunks, 1):
        block = (
            f"[{i}] source={c.get('source')} title={c.get('title')} "
            f"span=({c.get('start_char')},{c.get('end_char')}) score={c.get('score', 0.0):.4f}\n"
            f"{c.get('text')}\n"
        )
        if total + len(block) > max_chars:
            break
        parts.append(block)
        total += len(block)

    return "\n---\n".join(parts)
