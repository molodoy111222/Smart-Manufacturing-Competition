from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

import yaml
from dotenv import load_dotenv

_PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(dotenv_path=_PROJECT_ROOT / ".env", override=True)


@dataclass
class Settings:
    root: Path

    # paths
    raw_dir: Path
    refs_dir: Path
    example_dir: Path
    structure_dir: Path
    cleaned_dir: Path
    refs_cleaned_dir: Path
    example_cleaned_dir: Path
    chunks_dir: Path
    refs_chunks_dir: Path
    example_chunks_dir: Path

    experiments_dir: Path
    experiments_cleaned_dir: Path
    experiments_chunks_dir: Path

    index_dir: Path
    style_index_dir: Path
    experiment_index_dir: Path
    refs_index_dir: Path

    outputs_dir: Path
    derivations_dir: Path
    literature_overview_path: Path
    report_title_path: Path
    abstract_path: Path
    keywords_path: Path
    self_review_path: Path
    prompts_dir: Path
    skeleton_path: Path

    # chunking
    max_chars: int
    overlap_chars: int
    min_chars: int
    split_on_headings: bool

    # retrieval
    top_k: int
    style_top_k: int
    experiment_top_k: int
    context_max_chars: int
    style_context_max_chars: int
    experiment_context_max_chars: int
    literature_overview_max_chars: int
    derivation_context_max_chars: int

    # skeleton
    skeleton_mode: str

    # embedding
    emb_model_name: str
    emb_device: str
    emb_batch_size: int
    emb_normalize_embeddings: bool
    emb_use_fp16: bool
    faiss_use_gpu: bool

    # llm
    api_key: str
    base_url: str
    model: str
    temperature: float
    max_tokens_section: int
    max_tokens_outline: int
    max_tokens_summary: int
    max_tokens_title: int
    max_tokens_abstract: int
    max_tokens_keywords: int
    max_tokens_self_review: int
    max_tokens_reference_screen: int
    max_tokens_claim_plan: int
    max_tokens_literature_overview: int
    max_tokens_skeleton_section: int
    max_tokens_skeleton_summary: int
    max_tokens_derivation: int
    timeout_s: int


def load_settings() -> Settings:
    root = Path(__file__).resolve().parents[1]
    cfg_path = root / "configs" / "config.yaml"
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))

    api_key = (os.getenv("SILICONFLOW_API_KEY") or "").strip()
    if not api_key:
        raise RuntimeError("❌ 未检测到环境变量 SILICONFLOW_API_KEY，请在 .env 中配置。")

    base_url = (os.getenv("BASE_URL") or cfg["llm"]["base_url"]).strip()
    model = (os.getenv("MODEL") or cfg["llm"]["model"]).strip()

    paths = cfg["paths"]
    chunking = cfg["chunking"]
    retrieval = cfg["retrieval"]
    skeleton = cfg["skeleton"]
    llm = cfg["llm"]
    emb = cfg["embedding"]

    return Settings(
        root=root,
        raw_dir=root / paths["raw_dir"],
        refs_dir=root / paths["refs_dir"],
        example_dir=root / paths["example_dir"],
        structure_dir=root / paths["structure_dir"],
        cleaned_dir=root / paths["cleaned_dir"],
        refs_cleaned_dir=root / paths["refs_cleaned_dir"],
        example_cleaned_dir=root / paths["example_cleaned_dir"],
        chunks_dir=root / paths["chunks_dir"],
        refs_chunks_dir=root / paths["refs_chunks_dir"],
        example_chunks_dir=root / paths["example_chunks_dir"],
        experiments_dir=root / paths["experiments_dir"],
        experiments_cleaned_dir=root / paths["experiments_cleaned_dir"],
        experiments_chunks_dir=root / paths["experiments_chunks_dir"],
        index_dir=root / paths["index_dir"],
        style_index_dir=root / paths["style_index_dir"],
        experiment_index_dir=root / paths["experiment_index_dir"],
        refs_index_dir=root / paths["refs_index_dir"],
        outputs_dir=root / paths["outputs_dir"],
        derivations_dir=root / paths["derivations_dir"],
        literature_overview_path=root / paths["literature_overview_path"],
        report_title_path=root / paths["report_title_path"],
        abstract_path=root / paths["abstract_path"],
        keywords_path=root / paths["keywords_path"],
        self_review_path=root / paths["self_review_path"],
        prompts_dir=root / "prompts",
        skeleton_path=root / paths["skeleton_path"],
        max_chars=int(chunking["max_chars"]),
        overlap_chars=int(chunking["overlap_chars"]),
        min_chars=int(chunking["min_chars"]),
        split_on_headings=bool(chunking["split_on_headings"]),
        top_k=int(retrieval["top_k"]),
        style_top_k=int(retrieval.get("style_top_k", 4)),
        experiment_top_k=int(retrieval.get("experiment_top_k", 8)),
        context_max_chars=int(retrieval["context_max_chars"]),
        style_context_max_chars=int(retrieval.get("style_context_max_chars", 5000)),
        experiment_context_max_chars=int(retrieval.get("experiment_context_max_chars", 7000)),
        literature_overview_max_chars=int(retrieval.get("literature_overview_max_chars", 5000)),
        derivation_context_max_chars=int(retrieval.get("derivation_context_max_chars", 6000)),
        skeleton_mode=str(skeleton.get("mode", "direct")).strip().lower(),
        emb_model_name=str(emb["model_name"]),
        emb_device=str(emb.get("device", "cuda")),
        emb_batch_size=int(emb.get("batch_size", 64)),
        emb_normalize_embeddings=bool(emb.get("normalize_embeddings", True)),
        emb_use_fp16=bool(emb.get("use_fp16", True)),
        faiss_use_gpu=bool(emb.get("faiss_use_gpu", True)),
        api_key=api_key,
        base_url=base_url,
        model=model,
        temperature=float(llm["temperature"]),
        max_tokens_title=int(llm.get("max_tokens_title", 160)),
        max_tokens_abstract=int(llm.get("max_tokens_abstract", 600)),
        max_tokens_keywords=int(llm.get("max_tokens_keywords", 120)),
        max_tokens_self_review=int(llm.get("max_tokens_self_review", 1800)),
        max_tokens_reference_screen=int(llm.get("max_tokens_reference_screen", 900)),
        max_tokens_claim_plan=int(llm.get("max_tokens_claim_plan", 1600)),
        max_tokens_literature_overview=int(llm.get("max_tokens_literature_overview", 1800)),
        max_tokens_section=int(llm["max_tokens_section"]),
        max_tokens_outline=int(llm["max_tokens_outline"]),
        max_tokens_summary=int(llm["max_tokens_summary"]),
        max_tokens_skeleton_section=int(llm.get("max_tokens_skeleton_section", 2200)),
        max_tokens_skeleton_summary=int(llm.get("max_tokens_skeleton_summary", 700)),
        max_tokens_derivation=int(llm.get("max_tokens_derivation", 3600)),
        timeout_s=int(llm["timeout_s"]),
    )
