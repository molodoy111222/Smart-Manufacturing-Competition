from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import List

import yaml
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    root: Path

    # paths
    raw_dir: Path
    example_dir: Path
    cleaned_dir: Path
    example_cleaned_dir: Path
    chunks_dir: Path
    example_chunks_dir: Path
    index_dir: Path
    style_index_dir: Path
    outputs_dir: Path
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
    context_max_chars: int
    style_context_max_chars: int

    # paper config
    generate_chapters: List[int]
    min_outline_sections: int
    min_section_chars: int
    paper_topic: str
    paper_title: str
    paper_authors: str
    paper_keywords: str
    paper_abstract: str
    abstract_max_chars: int
    auto_abstract: bool

    # skeleton
    skeleton_mode: str

    # embedding
    emb_model: str
    emb_dimensions: int
    emb_batch_size: int
    qwen_api_key: str

    # llm
    api_key: str
    base_url: str
    model: str
    temperature: float
    max_tokens_section: int
    max_tokens_outline: int
    max_tokens_summary: int
    max_tokens_skeleton_section: int
    max_tokens_skeleton_summary: int
    max_tokens_front_matter: int
    timeout_s: int


def load_settings() -> Settings:
    root = Path(__file__).resolve().parents[1]
    cfg_path = root / "configs" / "config.yaml"
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))

    # Qwen API Key（Embedding）
    qwen_api_key = os.getenv("QWEN_API_KEY", "").strip()
    if not qwen_api_key:
        raise RuntimeError("❌ 未检测到 QWEN_API_KEY，请在 .env 中配置。")

    # MiniMax API Key（LLM）
    api_key = os.getenv("MINIMAX_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("❌ 未检测到 MINIMAX_API_KEY，请在 .env 中配置。")

    paths = cfg["paths"]
    chunking = cfg["chunking"]
    retrieval = cfg["retrieval"]
    paper = cfg.get("paper", {})
    skeleton = cfg["skeleton"]
    llm = cfg["llm"]
    emb = cfg["embedding"]

    return Settings(
        root=root,
        raw_dir=root / paths["raw_dir"],
        example_dir=root / paths["example_dir"],
        cleaned_dir=root / paths["cleaned_dir"],
        example_cleaned_dir=root / paths["example_cleaned_dir"],
        chunks_dir=root / paths["chunks_dir"],
        example_chunks_dir=root / paths["example_chunks_dir"],
        index_dir=root / paths["index_dir"],
        style_index_dir=root / paths["style_index_dir"],
        outputs_dir=root / paths["outputs_dir"],
        prompts_dir=root / "prompts",
        skeleton_path=root / paths["skeleton_path"],
        max_chars=int(chunking["max_chars"]),
        overlap_chars=int(chunking["overlap_chars"]),
        min_chars=int(chunking["min_chars"]),
        split_on_headings=bool(chunking["split_on_headings"]),
        top_k=int(retrieval["top_k"]),
        style_top_k=int(retrieval.get("style_top_k", 4)),
        context_max_chars=int(retrieval["context_max_chars"]),
        style_context_max_chars=int(retrieval.get("style_context_max_chars", 5000)),
        generate_chapters=[int(x) for x in paper.get("generate_chapters", [])],
        min_outline_sections=int(paper.get("min_outline_sections", 3)),
        min_section_chars=int(paper.get("min_section_chars", 1200)),
        paper_topic=str(paper.get("topic", "")),
        paper_title=str(paper.get("title", "")),
        paper_authors=str(paper.get("authors", "")),
        paper_keywords=str(paper.get("keywords", "")),
        paper_abstract=str(paper.get("abstract", "")),
        abstract_max_chars=int(paper.get("abstract_max_chars", 500)),
        auto_abstract=bool(paper.get("auto_abstract", True)),
        skeleton_mode=str(skeleton.get("mode", "direct")).strip().lower(),
        emb_model=str(emb["model"]),
        emb_dimensions=int(emb.get("dimensions", 1024)),
        emb_batch_size=int(emb.get("batch_size", 10)),
        qwen_api_key=qwen_api_key,
        api_key=api_key,
        base_url=llm["base_url"],
        model=llm["model"],
        temperature=float(llm["temperature"]),
        max_tokens_section=int(llm["max_tokens_section"]),
        max_tokens_outline=int(llm["max_tokens_outline"]),
        max_tokens_summary=int(llm["max_tokens_summary"]),
        max_tokens_skeleton_section=int(llm.get("max_tokens_skeleton_section", 2200)),
        max_tokens_skeleton_summary=int(llm.get("max_tokens_skeleton_summary", 700)),
        max_tokens_front_matter=int(llm.get("max_tokens_front_matter", 600)),
        timeout_s=int(llm["timeout_s"]),
    )
