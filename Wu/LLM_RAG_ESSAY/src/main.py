from __future__ import annotations

import csv
import re
import shutil
from pathlib import Path
from typing import Dict, List

from .settings import load_settings
from .ingest.load_texts import load_raw_texts
from .ingest.clean import basic_clean, truncate_references
from .ingest.chunk import make_chunks
from .rag.build_index import build_faiss_index
from .llm.generate_report import generate_full_report


def _normalize_reference_title(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(text or "").lower())


def _parse_reference_card_fields(text: str) -> Dict[str, str]:
    patterns = {
        "title": [
            r"(?m)^-\s*\*\*title\*\*:\s*(.+)$",
            r"(?m)^-\s*title:\s*(.+)$",
        ],
        "venue": [
            r"(?m)^-\s*\*\*venue\*\*:\s*(.+)$",
            r"(?m)^-\s*venue:\s*(.+)$",
        ],
        "year": [
            r"(?m)^-\s*\*\*year\*\*:\s*(.+)$",
            r"(?m)^-\s*year:\s*(.+)$",
        ],
        "source_file": [
            r"(?m)^-\s*\*\*source_file\*\*:\s*(.+)$",
            r"(?m)^-\s*source_file:\s*(.+)$",
        ],
    }

    result: Dict[str, str] = {}
    for key, regexes in patterns.items():
        for pattern in regexes:
            match = re.search(pattern, text or "")
            if match:
                result[key] = str(match.group(1) or "").strip()
                break
    return result


def _load_reference_metadata_lookup(refs_dir: Path) -> Dict[str, Dict]:
    lookup: Dict[str, Dict] = {}
    mapping_csv = refs_dir / "cards" / "cards_to_ieee_metadata_mapping.csv"
    ieee_csv = refs_dir / "ieee_metadata.csv"

    metadata_by_arnumber: Dict[str, Dict] = {}
    metadata_by_title: Dict[str, Dict] = {}
    if ieee_csv.exists():
        with ieee_csv.open("r", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                arnumber = str(row.get("arnumber") or "").strip()
                if arnumber:
                    metadata_by_arnumber[arnumber] = row
                normalized_title = _normalize_reference_title(row.get("title") or "")
                if normalized_title and normalized_title not in metadata_by_title:
                    metadata_by_title[normalized_title] = row

    def _build_lookup_entry(
        *,
        card_file: str,
        row: Dict[str, str],
        card_fields: Dict[str, str],
    ) -> Dict[str, str]:
        arnumber = str(
            row.get("arnumber")
            or row.get("matched_arnumber")
            or ""
        ).strip()
        ieee_row = metadata_by_arnumber.get(arnumber, {})
        if not ieee_row:
            normalized_title = _normalize_reference_title(
                row.get("metadata_title")
                or row.get("matched_title")
                or row.get("card_title")
                or card_fields.get("title")
                or ""
            )
            ieee_row = metadata_by_title.get(normalized_title, {})

        return {
            "ref_card_file": card_file,
            "ref_card_title": str(
                row.get("card_title")
                or row.get("matched_title")
                or card_fields.get("title")
                or ""
            ).strip(),
            "ref_match_type": str(
                row.get("match_type")
                or row.get("match_method")
                or ""
            ).strip(),
            "ref_arnumber": str(ieee_row.get("arnumber") or arnumber).strip(),
            "ref_title": str(
                ieee_row.get("title")
                or row.get("metadata_title")
                or row.get("matched_title")
                or row.get("card_title")
                or card_fields.get("title")
                or ""
            ).strip(),
            "ref_authors": str(ieee_row.get("authors") or "").strip(),
            "ref_year": str(
                ieee_row.get("year")
                or row.get("year")
                or card_fields.get("year")
                or ""
            ).strip(),
            "ref_doi": str(ieee_row.get("doi") or row.get("doi") or "").strip(),
            "ref_document_url": str(
                ieee_row.get("document_url")
                or row.get("document_url")
                or ""
            ).strip(),
            "ref_publication_title": str(
                ieee_row.get("publicationTitle")
                or ieee_row.get("container_title")
                or ieee_row.get("journal")
                or ieee_row.get("booktitle")
                or card_fields.get("venue")
                or ""
            ).strip(),
            "ref_journal": str(ieee_row.get("journal") or "").strip(),
            "ref_booktitle": str(
                ieee_row.get("booktitle")
                or card_fields.get("venue")
                or ""
            ).strip(),
            "ref_publisher": str(ieee_row.get("publisher") or "").strip(),
            "ref_volume": str(ieee_row.get("volume") or "").strip(),
            "ref_issue": str(
                ieee_row.get("issue")
                or ieee_row.get("number")
                or ""
            ).strip(),
            "ref_pages": str(
                ieee_row.get("pages")
                or ieee_row.get("page_range")
                or ""
            ).strip(),
            "ref_content_type": str(ieee_row.get("contentType") or "").strip(),
        }

    if mapping_csv.exists():
        with mapping_csv.open("r", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                card_file = str(
                    row.get("card_file")
                    or row.get("card_filename")
                    or ""
                ).strip()
                if not card_file:
                    continue

                card_fields: Dict[str, str] = {}
                card_path = refs_dir / "cards" / card_file
                if card_path.exists():
                    try:
                        card_fields = _parse_reference_card_fields(
                            card_path.read_text(encoding="utf-8")
                        )
                    except Exception:
                        card_fields = {}

                lookup[card_file] = _build_lookup_entry(
                    card_file=card_file,
                    row=row,
                    card_fields=card_fields,
                )

    for card_path in sorted((refs_dir / "cards").glob("*.md")):
        if card_path.name in lookup:
            continue
        try:
            card_fields = _parse_reference_card_fields(
                card_path.read_text(encoding="utf-8")
            )
        except Exception:
            card_fields = {}
        lookup[card_path.name] = _build_lookup_entry(
            card_file=card_path.name,
            row={},
            card_fields=card_fields,
        )
    return lookup


def _infer_section_role(title: str, source: str) -> str:
    hay = f"{title} {source}".lower()

    if any(k in hay for k in ["寮曡█", "鑳屾櫙", "缁艰堪", "鐩稿叧宸ヤ綔", "introduction", "background", "related"]):
        return "background"
    if any(k in hay for k in ["鏂规硶", "妯″瀷", "寤烘ā", "妗嗘灦", "绠楁硶", "绛栫暐", "method", "model", "framework", "algorithm"]):
        return "method"
    if any(k in hay for k in ["瀹為獙", "浠跨湡", "缁撴灉", "璇勪及", "娑堣瀺", "experiment", "simulation", "result", "evaluation", "ablation"]):
        return "experiment"
    if any(k in hay for k in ["璁ㄨ", "缁撹", "灞曟湜", "discussion", "conclusion"]):
        return "discussion"
    return "general"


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
    for path in [cleaned_dir, chunks_dir, index_dir]:
        if path.exists():
            shutil.rmtree(path)
        path.mkdir(parents=True, exist_ok=True)

    raw_items = load_raw_texts(raw_dir)
    if not raw_items:
        print(f"Skip {label} index build: no source files found in {raw_dir}")
        return

    reference_lookup = _load_reference_metadata_lookup(raw_dir) if label == "reference" else {}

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

        ref_meta = reference_lookup.get(rel.name, {})
        for c in chunks:
            (chunks_dir / f"{c.chunk_id}.txt").write_text(c.text, encoding="utf-8")
            source_id = rel.stem
            section_role = _infer_section_role(c.title, str(rel))
            chunk_meta = {
                "chunk_id": c.chunk_id,
                "source": c.source,
                "source_filename": rel.name,
                "source_id": source_id,
                "title": c.title,
                "section_role": section_role,
                "start_char": c.start_char,
                "end_char": c.end_char,
                "text": c.text,
                "library": label,
            }
            if ref_meta:
                chunk_meta.update(ref_meta)
            all_chunks.append(chunk_meta)

    if not all_chunks:
        print(f"Skip {label} index build: no chunks generated")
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
    print(f"{label} index build done.")


def build_index_pipeline() -> None:
    s = load_settings()

    index_jobs = [
        {
            "raw_dir": s.raw_dir,
            "cleaned_dir": s.cleaned_dir,
            "chunks_dir": s.chunks_dir,
            "index_dir": s.index_dir,
            "truncate_refs": True,
            "label": "evidence",
        },
        {
            "raw_dir": s.refs_dir,
            "cleaned_dir": s.refs_cleaned_dir,
            "chunks_dir": s.refs_chunks_dir,
            "index_dir": s.refs_index_dir,
            "truncate_refs": True,
            "label": "reference",
        },
        {
            "raw_dir": s.example_dir,
            "cleaned_dir": s.example_cleaned_dir,
            "chunks_dir": s.example_chunks_dir,
            "index_dir": s.style_index_dir,
            "truncate_refs": False,
            "label": "style",
        },
        {
            "raw_dir": s.experiments_dir,
            "cleaned_dir": s.experiments_cleaned_dir,
            "chunks_dir": s.experiments_chunks_dir,
            "index_dir": s.experiment_index_dir,
            "truncate_refs": False,
            "label": "experiment",
        },
    ]

    for job in index_jobs:
        _build_one_index(
            raw_dir=job["raw_dir"],
            cleaned_dir=job["cleaned_dir"],
            chunks_dir=job["chunks_dir"],
            index_dir=job["index_dir"],
            emb_model_name=s.emb_model_name,
            emb_device=s.emb_device,
            emb_batch_size=s.emb_batch_size,
            emb_normalize_embeddings=s.emb_normalize_embeddings,
            emb_use_fp16=s.emb_use_fp16,
            faiss_use_gpu=s.faiss_use_gpu,
            truncate_refs=job["truncate_refs"],
            label=job["label"],
        )


def generate_report_pipeline() -> None:
    s = load_settings()
    generate_full_report(s)


def main() -> None:
    build_index_pipeline()
    generate_report_pipeline()


if __name__ == "__main__":
    main()
