from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from .settings import load_settings
from .ingest.load_texts import load_raw_texts
from .ingest.clean import basic_clean, truncate_references
from .ingest.chunk import make_chunks
from .rag.build_index import build_faiss_index
from .llm.generate_report import generate_full_report


def _build_one_index(
    raw_dir: Path,
    cleaned_dir: Path,
    chunks_dir: Path,
    index_dir: Path,
    emb_model_name: str,
    emb_device: str,
    emb_batch_size: int,
    emb_normalize_embeddings: bool,
    emb_use_fp16: bool,
    faiss_use_gpu: bool,
    truncate_refs: bool = True,
    label: str = "evidence",
) -> None:
    cleaned_dir.mkdir(parents=True, exist_ok=True)
    chunks_dir.mkdir(parents=True, exist_ok=True)
    index_dir.mkdir(parents=True, exist_ok=True)

    raw_items = load_raw_texts(raw_dir)
    if not raw_items:
        print(f"⚠️ {raw_dir} 为空，跳过 {label} 索引构建。")
        return

    all_chunks: List[Dict] = []
    s = load_settings()

    for path, text in raw_items:
        cleaned = basic_clean(text)
        if truncate_refs:
            cleaned = truncate_references(cleaned)

        rel = path.relative_to(raw_dir)
        out_clean = cleaned_dir / rel.with_suffix(".txt")
        out_clean.parent.mkdir(parents=True, exist_ok=True)
        out_clean.write_text(cleaned, encoding="utf-8")

        chunks = make_chunks(
            source=str(rel).replace("\\", "/"),
            text=cleaned,
            max_chars=s.max_chars,
            overlap=s.overlap_chars,
            min_chars=s.min_chars,
            split_on_headings=s.split_on_headings,
        )

        for c in chunks:
            (chunks_dir / f"{c.chunk_id}.txt").write_text(c.text, encoding="utf-8")
            all_chunks.append(
                {
                    "chunk_id": c.chunk_id,
                    "source": c.source,
                    "title": c.title,
                    "start_char": c.start_char,
                    "end_char": c.end_char,
                    "text": c.text,
                    "library": label,
                }
            )

    if not all_chunks:
        print(f"⚠️ {label} 切块为空，跳过索引构建。")
        return

    build_faiss_index(
        chunks=all_chunks,
        index_dir=index_dir,
        emb_model_name=emb_model_name,
        emb_device=emb_device,
        emb_batch_size=emb_batch_size,
        emb_normalize_embeddings=emb_normalize_embeddings,
        emb_use_fp16=emb_use_fp16,
        faiss_use_gpu=faiss_use_gpu,
    )
    print(f"✅ {label} index build done.")


def build_index_pipeline() -> None:
    s = load_settings()

    _build_one_index(
        raw_dir=s.raw_dir,
        cleaned_dir=s.cleaned_dir,
        chunks_dir=s.chunks_dir,
        index_dir=s.index_dir,
        emb_model_name=s.emb_model_name,
        emb_device=s.emb_device,
        emb_batch_size=s.emb_batch_size,
        emb_normalize_embeddings=s.emb_normalize_embeddings,
        emb_use_fp16=s.emb_use_fp16,
        faiss_use_gpu=s.faiss_use_gpu,
        truncate_refs=True,
        label="evidence",
    )

    _build_one_index(
        raw_dir=s.example_dir,
        cleaned_dir=s.example_cleaned_dir,
        chunks_dir=s.example_chunks_dir,
        index_dir=s.style_index_dir,
        emb_model_name=s.emb_model_name,
        emb_device=s.emb_device,
        emb_batch_size=s.emb_batch_size,
        emb_normalize_embeddings=s.emb_normalize_embeddings,
        emb_use_fp16=s.emb_use_fp16,
        faiss_use_gpu=s.faiss_use_gpu,
        truncate_refs=False,
        label="style",
    )

    _build_one_index(
        raw_dir=s.experiments_dir,
        cleaned_dir=s.experiments_cleaned_dir,
        chunks_dir=s.experiments_chunks_dir,
        index_dir=s.experiment_index_dir,
        emb_model_name=s.emb_model_name,
        emb_device=s.emb_device,
        emb_batch_size=s.emb_batch_size,
        emb_normalize_embeddings=s.emb_normalize_embeddings,
        emb_use_fp16=s.emb_use_fp16,
        faiss_use_gpu=s.faiss_use_gpu,
        truncate_refs=False,
        label="experiment",
    )


def generate_report_pipeline() -> None:
    s = load_settings()
    generate_full_report(s)


def main() -> None:
    build_index_pipeline()
    generate_report_pipeline()


if __name__ == "__main__":
    main()