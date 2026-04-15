from typing import List, Dict


def format_context(chunks: List[Dict], max_chars: int = 9000) -> str:
    parts = []
    total = 0

    for i, c in enumerate(chunks, 1):
        meta = [
            f"source={c.get('source')}",
            f"title={c.get('title')}",
        ]
        if c.get("source_id"):
            meta.append(f"source_id={c.get('source_id')}")
        elif c.get("paper_id"):
            meta.append(f"source_id={c.get('paper_id')}")
        if c.get("section_role"):
            meta.append(f"role={c.get('section_role')}")
        if c.get("source_filename"):
            meta.append(f"file={c.get('source_filename')}")
        meta.append(f"span=({c.get('start_char')},{c.get('end_char')})")
        meta.append(f"score={c.get('score', 0.0):.4f}")
        block = (
            f"[{i}] {' '.join(meta)}\n"
            f"{c.get('text')}\n"
        )
        if total + len(block) > max_chars:
            break
        parts.append(block)
        total += len(block)

    return "\n---\n".join(parts)
