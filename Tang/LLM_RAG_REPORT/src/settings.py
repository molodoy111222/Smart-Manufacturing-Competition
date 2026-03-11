from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

import yaml
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    root: Path

    # paths
    raw_dir: Path
    cleaned_dir: Path
    chunks_dir: Path
    index_dir: Path
    outputs_dir: Path
    prompts_dir: Path

    # chunking
    max_chars: int
    overlap_chars: int
    min_chars: int
    split_on_headings: bool

    # retrieval
    top_k: int
    context_max_chars: int

    # embedding
    emb_model_name: str

    # llm
    api_key: str
    base_url: str
    model: str
    temperature: float
    max_tokens_section: int
    max_tokens_outline: int
    max_tokens_summary: int
    timeout_s: int


def load_settings() -> Settings:
    root = Path(__file__).resolve().parents[1]  # project root
    cfg_path = root / "configs" / "config.yaml"
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))

    # env
    api_key = (os.getenv("SILICONFLOW_API_KEY") or "").strip()
    if not api_key:
        raise RuntimeError("❌ 未检测到环境变量 SILICONFLOW_API_KEY，请在 .env 中配置。")

    base_url = (os.getenv("BASE_URL") or cfg["llm"]["base_url"]).strip()
    model = (os.getenv("MODEL") or cfg["llm"]["model"]).strip()

    paths = cfg["paths"]
    chunking = cfg["chunking"]
    retrieval = cfg["retrieval"]
    llm = cfg["llm"]
    emb = cfg["embedding"]

    return Settings(
        root=root,
        raw_dir=root / paths["raw_dir"],
        cleaned_dir=root / paths["cleaned_dir"],
        chunks_dir=root / paths["chunks_dir"],
        index_dir=root / paths["index_dir"],
        outputs_dir=root / paths["outputs_dir"],
        prompts_dir=root / "prompts",
        max_chars=int(chunking["max_chars"]),
        overlap_chars=int(chunking["overlap_chars"]),
        min_chars=int(chunking["min_chars"]),
        split_on_headings=bool(chunking["split_on_headings"]),
        top_k=int(retrieval["top_k"]),
        context_max_chars=int(retrieval["context_max_chars"]),
        emb_model_name=str(emb["model_name"]),
        api_key=api_key,
        base_url=base_url,
        model=model,
        temperature=float(llm["temperature"]),
        max_tokens_section=int(llm["max_tokens_section"]),
        max_tokens_outline=int(llm["max_tokens_outline"]),
        max_tokens_summary=int(llm["max_tokens_summary"]),
        timeout_s=int(llm["timeout_s"]),
    )