import json
from pathlib import Path
from typing import List, Dict

import faiss
import numpy as np

from .embed import Embedder


def build_faiss_index(chunks: List[Dict], index_dir: Path, emb_model_name: str) -> None:
    index_dir.mkdir(parents=True, exist_ok=True)

    embedder = Embedder(emb_model_name)
    texts = [c["text"] for c in chunks]
    vecs = embedder.encode(texts)  # (n, d)

    d = vecs.shape[1]
    index = faiss.IndexFlatIP(d)  # cosine similarity via normalized embeddings
    index.add(vecs)

    faiss.write_index(index, str(index_dir / "faiss.index"))

    meta_path = index_dir / "meta.jsonl"
    with meta_path.open("w", encoding="utf-8") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    print(f"✅ index saved: {index_dir / 'faiss.index'}")
    print(f"✅ meta  saved: {meta_path}")