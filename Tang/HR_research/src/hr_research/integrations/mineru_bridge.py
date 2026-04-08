from __future__ import annotations

import importlib.util
import json
import os
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path


def _configure_console() -> None:
    os.environ["PYTHONIOENCODING"] = "utf-8"
    os.environ.setdefault("PYTHONUTF8", "1")
    for stream_name in ["stdout", "stderr", "stdin"]:
        stream = getattr(sys, stream_name, None)
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass

    try:
        import ctypes

        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
        ctypes.windll.kernel32.SetConsoleCP(65001)
    except Exception:
        pass


@dataclass
class ParseCandidate:
    stage_index: int
    paper_id: int
    source_pdf: Path
    staged_pdf: Path


def _is_parsed_paper_dir(path: Path) -> bool:
    if not path.is_dir() or not path.name.isdigit():
        return False
    paper_id = path.name
    root = path / paper_id
    return (root / "full.md").exists() or (root / "txt" / f"{paper_id}.md").exists()


def _existing_parsed_ids(out_base: Path) -> set[int]:
    if not out_base.exists():
        return set()
    ids: set[int] = set()
    for item in out_base.iterdir():
        if _is_parsed_paper_dir(item):
            ids.add(int(item.name))
    return ids


def _numeric_pdf_id(pdf_path: Path) -> int | None:
    stem = pdf_path.stem
    return int(stem) if stem.isdigit() else None


def _load_parse_registry(project_root: Path) -> dict[str, dict]:
    path = project_root / "03_papers" / "metadata" / "paper_parse_registry.json"
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _save_parse_registry(project_root: Path, registry: dict[str, dict]) -> None:
    path = project_root / "03_papers" / "metadata" / "paper_parse_registry.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(registry, ensure_ascii=False, indent=2), encoding="utf-8")


def _next_available_paper_id(pdf_dir: Path, out_base: Path) -> int:
    seen = set(_existing_parsed_ids(out_base))
    for pdf in pdf_dir.glob("*.pdf"):
        paper_id = _numeric_pdf_id(pdf)
        if paper_id is not None:
            seen.add(paper_id)
    return (max(seen) + 1) if seen else 1


def _build_candidates(project_root: Path, pdf_dir: Path, out_base: Path) -> list[ParseCandidate]:
    parsed_ids = _existing_parsed_ids(out_base)
    next_paper_id = _next_available_paper_id(pdf_dir, out_base)
    stage_root = project_root / "03_papers" / "runtime" / "mineru_staging"
    staged_pdf_dir = stage_root / "pdfs"
    if stage_root.exists():
        shutil.rmtree(stage_root)
    staged_pdf_dir.mkdir(parents=True, exist_ok=True)

    candidates: list[ParseCandidate] = []
    stage_index = 1
    for pdf_path in sorted(pdf_dir.glob("*.pdf"), key=lambda p: p.name.lower()):
        numeric_id = _numeric_pdf_id(pdf_path)
        if numeric_id is not None and numeric_id in parsed_ids:
            continue

        if numeric_id is not None:
            paper_id = numeric_id
        else:
            paper_id = next_paper_id
            next_paper_id += 1

        staged_pdf = staged_pdf_dir / f"{stage_index}.pdf"
        shutil.copy2(pdf_path, staged_pdf)
        candidates.append(
            ParseCandidate(
                stage_index=stage_index,
                paper_id=paper_id,
                source_pdf=pdf_path,
                staged_pdf=staged_pdf,
            )
        )
        stage_index += 1

    return candidates


def _load_external_module(external_script: Path):
    if not external_script.exists():
        raise FileNotFoundError(f"External MinerU script not found: {external_script}")
    spec = importlib.util.spec_from_file_location("hr_mineru_runtime", external_script)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load external MinerU script: {external_script}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _merge_candidate_outputs(
    project_root: Path,
    out_base: Path,
    candidates: list[ParseCandidate],
) -> dict[str, dict]:
    stage_out_base = project_root / "03_papers" / "runtime" / "mineru_staging" / "out"
    registry = _load_parse_registry(project_root)
    merged: dict[str, dict] = {}

    for candidate in candidates:
        stage_root = stage_out_base / str(candidate.stage_index) / str(candidate.stage_index)
        if not stage_root.exists():
            merged[str(candidate.paper_id)] = {
                "paper_id": candidate.paper_id,
                "source_pdf": str(candidate.source_pdf),
                "status": "missing_stage_output",
            }
            continue

        dest_parent = out_base / str(candidate.paper_id)
        dest_root = dest_parent / str(candidate.paper_id)
        dest_parent.mkdir(parents=True, exist_ok=True)
        if dest_root.exists():
            shutil.rmtree(dest_root)
        shutil.copytree(stage_root, dest_root)

        renamed_pdf = candidate.source_pdf
        if not candidate.source_pdf.stem.isdigit():
            target_pdf = candidate.source_pdf.with_name(f"{candidate.paper_id}.pdf")
            if target_pdf.exists() and target_pdf.resolve() != candidate.source_pdf.resolve():
                raise FileExistsError(f"Target PDF already exists: {target_pdf}")
            candidate.source_pdf.replace(target_pdf)
            renamed_pdf = target_pdf

        entry = {
            "paper_id": candidate.paper_id,
            "source_pdf": str(candidate.source_pdf),
            "current_pdf": str(renamed_pdf),
            "parsed_dir": str(dest_root),
            "full_md": str(dest_root / "full.md"),
            "text_md": str(dest_root / "txt" / f"{candidate.paper_id}.md"),
            "status": "parsed",
        }
        registry[str(candidate.paper_id)] = entry
        merged[str(candidate.paper_id)] = entry

    _save_parse_registry(project_root, registry)
    return merged


def run_incremental_mineru(
    *,
    external_script: Path,
    project_root: Path,
    pdf_dir: Path,
    out_base: Path,
) -> None:
    _configure_console()
    project_root = project_root.resolve()
    pdf_dir = pdf_dir.resolve()
    out_base = out_base.resolve()
    out_base.mkdir(parents=True, exist_ok=True)

    candidates = _build_candidates(project_root, pdf_dir, out_base)
    if not candidates:
        print("[HR Bridge] no new or unparsed PDFs detected; skipping MinerU.")
        return

    stage_root = project_root / "03_papers" / "runtime" / "mineru_staging"
    stage_pdf_dir = stage_root / "pdfs"
    stage_out_base = stage_root / "out"
    stage_out_base.mkdir(parents=True, exist_ok=True)

    print(f"[HR Bridge] incremental MinerU run: {len(candidates)} PDF(s) pending")
    for candidate in candidates:
        print(
            f"[HR Bridge] stage {candidate.stage_index} -> paper_id={candidate.paper_id} "
            f"source={candidate.source_pdf.name}"
        )

    module = _load_external_module(external_script)
    module.PROJECT_ROOT = stage_root
    module.PDF_DIR = stage_pdf_dir
    module.OUT_BASE = stage_out_base
    module.START_N = 1
    module.END_N = len(candidates)
    module.RENAME_PDFS_BEFORE_RUN = False
    module.main()

    merged = _merge_candidate_outputs(project_root, out_base, candidates)
    batch_path = project_root / "03_papers" / "metadata" / "latest_mineru_batch.json"
    batch_payload = {
        "item_count": len(candidates),
        "items": list(merged.values()),
    }
    batch_path.parent.mkdir(parents=True, exist_ok=True)
    batch_path.write_text(json.dumps(batch_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[HR Bridge] merged {len(merged)} parsed paper(s) into {out_base}")
