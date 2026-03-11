import json
from pathlib import Path
from typing import List, Dict

import faiss

from .embed import Embedder


def _load_meta(meta_jsonl: Path) -> List[Dict]:
    items: List[Dict] = []
    with meta_jsonl.open("r", encoding="utf-8") as f:
        for line in f:
            items.append(json.loads(line))
    return items


def retrieve(query: str, index_dir: Path, emb_model_name: str, top_k: int = 8) -> List[Dict]:
    index_path = index_dir / "faiss.index"
    meta_path = index_dir / "meta.jsonl"
    if not index_path.exists() or not meta_path.exists():
        raise RuntimeError("❌ 索引不存在：请先运行 build_index 流程生成 index/faiss.index 与 index/meta.jsonl")

    index = faiss.read_index(str(index_path))
    meta = _load_meta(meta_path)

    embedder = Embedder(emb_model_name)
    qv = embedder.encode([query])  # (1, d)

    scores, ids = index.search(qv, top_k)
    results: List[Dict] = []
    for score, idx in zip(scores[0], ids[0]):
        if idx < 0:
            continue
        item = dict(meta[idx])
        item["score"] = float(score)
        results.append(item)
    return results