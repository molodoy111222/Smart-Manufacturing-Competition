from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import torch
from sentence_transformers import SentenceTransformer


_MODEL_CACHE: Dict[Tuple[str, str, bool], SentenceTransformer] = {}


def _resolve_device(device: str) -> str:
    device = (device or "cuda").strip().lower()
    if device in {"auto", "cuda"}:
        return "cuda" if torch.cuda.is_available() else "cpu"
    return device


def _normalize_model_path(model_name_or_path: str) -> str:
    p = Path(model_name_or_path)
    if p.exists():
        return str(p.resolve())

    repo_id = (model_name_or_path or "").strip()
    if "/" in repo_id:
        cache_root = Path(
            os.getenv("HF_HUB_CACHE")
            or os.getenv("HUGGINGFACE_HUB_CACHE")
            or (Path.home() / ".cache" / "huggingface" / "hub")
        )
        repo_cache_dir = cache_root / f"models--{repo_id.replace('/', '--')}"
        snapshots_dir = repo_cache_dir / "snapshots"
        if snapshots_dir.exists():
            snapshots = sorted([item for item in snapshots_dir.iterdir() if item.is_dir()])
            if snapshots:
                local_snapshot = snapshots[-1].resolve()
                print(f"Using cached embedding model snapshot: {local_snapshot}")
                return str(local_snapshot)
    return model_name_or_path


def _maybe_half(model: SentenceTransformer, resolved_device: str, use_fp16: bool) -> None:
    if not use_fp16 or not resolved_device.startswith("cuda"):
        return
    try:
        first_module = model._first_module()
        auto_model = getattr(first_module, "auto_model", None)
        if auto_model is not None:
            auto_model.half()
    except Exception:
        pass


def _load_model(
    model_name_or_path: str,
    device: str,
    use_fp16: bool,
) -> SentenceTransformer:
    resolved_path = _normalize_model_path(model_name_or_path)
    resolved_device = _resolve_device(device)
    cache_key = (resolved_path, resolved_device, bool(use_fp16))

    if cache_key in _MODEL_CACHE:
        return _MODEL_CACHE[cache_key]

    model = SentenceTransformer(resolved_path, device=resolved_device)
    _maybe_half(model, resolved_device, use_fp16)

    _MODEL_CACHE[cache_key] = model
    print(f"Embedding model loaded once: {resolved_path}")
    print(f"Embedding device: {resolved_device}")
    return model


class Embedder:
    def __init__(
        self,
        model_name: str,
        device: str = "cuda",
        batch_size: int = 64,
        normalize_embeddings: bool = True,
        use_fp16: bool = True,
    ):
        self.model_name = model_name
        self.device = _resolve_device(device)
        self.batch_size = int(batch_size)
        self.normalize_embeddings = bool(normalize_embeddings)
        self.use_fp16 = bool(use_fp16)
        self.model = _load_model(
            model_name_or_path=self.model_name,
            device=self.device,
            use_fp16=self.use_fp16,
        )

    def encode(self, texts: List[str]) -> np.ndarray:
        if not texts:
            return np.zeros((0, 1), dtype="float32")

        vecs = self.model.encode(
            texts,
            batch_size=self.batch_size,
            normalize_embeddings=self.normalize_embeddings,
            show_progress_bar=False,
            convert_to_numpy=True,
        )
        return np.asarray(vecs, dtype="float32")
