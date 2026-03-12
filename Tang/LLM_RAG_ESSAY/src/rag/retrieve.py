from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

import faiss

from .embed import Embedder


def _load_meta(meta_jsonl: Path) -> List[Dict]:
    items: List[Dict] = []
    with meta_jsonl.open("r", encoding="utf-8") as f:
        for line in f:
            items.append(json.loads(line))
    return items


def _maybe_use_faiss_gpu(index: faiss.Index, use_gpu: bool) -> faiss.Index:
    if not use_gpu:
        return index

    try:
        if hasattr(faiss, "StandardGpuResources"):
            res = faiss.StandardGpuResources()
            return faiss.index_cpu_to_gpu(res, 0, index)
    except Exception as e:
        print(f"⚠️ FAISS GPU 不可用，回退 CPU：{e}")

    return index


def retrieve(
    query: str,
    index_dir: Path,
    emb_model_name: str,
    top_k: int = 8,
    emb_device: str = "cuda",
    emb_batch_size: int = 64,
    emb_normalize_embeddings: bool = True,
    emb_use_fp16: bool = True,
    faiss_use_gpu: bool = True,
) -> List[Dict]:
    """
    检索逻辑：
    - 若索引不存在，直接返回空列表，而不是抛异常
    - 这样在 direct 快速测试模式下，即使 data/raw 或 data/example 为空，
      也可以仅依据章节骨架继续生成正文
    """
    index_path = index_dir / "faiss.index"
    meta_path = index_dir / "meta.jsonl"

    if not index_path.exists() or not meta_path.exists():
        return []

    cpu_index = faiss.read_index(str(index_path))
    index = _maybe_use_faiss_gpu(cpu_index, faiss_use_gpu)

    meta = _load_meta(meta_path)

    embedder = Embedder(
        model_name=emb_model_name,
        device=emb_device,
        batch_size=emb_batch_size,
        normalize_embeddings=emb_normalize_embeddings,
        use_fp16=emb_use_fp16,
    )
    qv = embedder.encode([query])

    scores, ids = index.search(qv, top_k)
    results: List[Dict] = []
    for score, idx in zip(scores[0], ids[0]):
        if idx < 0:
            continue
        item = dict(meta[idx])
        item["score"] = float(score)
        results.append(item)
    return results