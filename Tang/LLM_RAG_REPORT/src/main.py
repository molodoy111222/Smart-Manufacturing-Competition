from __future__ import annotations

from .settings import load_settings
from .ingest.load_texts import load_raw_texts
from .ingest.clean import basic_clean, truncate_references
from .ingest.chunk import make_chunks
from .rag.build_index import build_faiss_index
from .llm.generate_report import generate_full_report


def build_index_pipeline():
    s = load_settings()

    s.cleaned_dir.mkdir(parents=True, exist_ok=True)
    s.chunks_dir.mkdir(parents=True, exist_ok=True)
    s.index_dir.mkdir(parents=True, exist_ok=True)

    raw_items = load_raw_texts(s.raw_dir)
    if not raw_items:
        raise RuntimeError("❌ data/raw 为空：请放入 .md 或 .txt。")

    all_chunks = []
    for path, text in raw_items:
        cleaned = basic_clean(text)
        cleaned = truncate_references(cleaned)

        rel = path.relative_to(s.raw_dir)
        out_clean = s.cleaned_dir / rel.with_suffix(".txt")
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
            (s.chunks_dir / f"{c.chunk_id}.txt").write_text(c.text, encoding="utf-8")
            all_chunks.append(
                {
                    "chunk_id": c.chunk_id,
                    "source": c.source,
                    "title": c.title,
                    "start_char": c.start_char,
                    "end_char": c.end_char,
                    "text": c.text,
                }
            )

    build_faiss_index(all_chunks, s.index_dir, s.emb_model_name)
    print("✅ Build index done.")


def generate_report_pipeline():
    s = load_settings()
    generate_full_report(s)


def main():
    build_index_pipeline()
    generate_report_pipeline()


if __name__ == "__main__":
    main()