from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

import faiss

from .embed import Embedder


def _maybe_use_faiss_gpu(index: faiss.Index, use_gpu: bool) -> faiss.Index:
    if not use_gpu:
        return index

    try:
        if hasattr(faiss, "StandardGpuResources"):
            res = faiss.StandardGpuResources()
            return faiss.index_cpu_to_gpu(res, 0, index)
    except Exception as e:
        print(f"FAISS GPU unavailable, falling back to CPU: {e}")

    return index


def build_faiss_index(
    chunks: List[Dict],
    index_dir: Path,
    emb_model_name: str,
    emb_device: str = "cuda",
    emb_batch_size: int = 64,
    emb_normalize_embeddings: bool = True,
    emb_use_fp16: bool = True,
    faiss_use_gpu: bool = True,
) -> None:
    index_dir.mkdir(parents=True, exist_ok=True)

    embedder = Embedder(
        model_name=emb_model_name,
        device=emb_device,
        batch_size=emb_batch_size,
        normalize_embeddings=emb_normalize_embeddings,
        use_fp16=emb_use_fp16,
    )

    texts = [c["text"] for c in chunks]
    vecs = embedder.encode(texts)

    if vecs.ndim != 2 or vecs.shape[0] == 0:
        raise RuntimeError("Embedding results are empty, cannot build index.")

    d = int(vecs.shape[1])

    cpu_index = faiss.IndexFlatIP(d)
    work_index = _maybe_use_faiss_gpu(cpu_index, faiss_use_gpu)
    work_index.add(vecs)

    if work_index is not cpu_index:
        try:
            cpu_index = faiss.index_gpu_to_cpu(work_index)
        except Exception:
            cpu_index = faiss.IndexFlatIP(d)
            cpu_index.add(vecs)

    faiss.write_index(cpu_index, str(index_dir / "faiss.index"))

    meta_path = index_dir / "meta.jsonl"
    with meta_path.open("w", encoding="utf-8") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    print(f"index saved: {index_dir / 'faiss.index'}")
    print(f"meta saved: {meta_path}")
