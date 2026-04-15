import os
import sys
import time
import json
import re
from pathlib import Path
import importlib.util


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

RUNTIME_DIR = Path(__file__).resolve().parent
EXTERNAL_SCRIPT = Path(r"D:\\\\Smart Manufacturing Competition\\\\Yu\\\\DownloadPDF\\\\ieee_pipeline.py")

if not str(EXTERNAL_SCRIPT).strip():
    raise RuntimeError(
        "External IEEE pipeline path is empty. "
        "Check configs/default_agent.yaml -> external_tools.ieee_pipeline."
    )

if not EXTERNAL_SCRIPT.exists():
    raise FileNotFoundError(f"External IEEE pipeline not found: {EXTERNAL_SCRIPT}")

_configure_console()
sys.path.insert(0, str(RUNTIME_DIR))
sys.path.insert(1, str(EXTERNAL_SCRIPT.parent))

spec = importlib.util.spec_from_file_location("hr_ieee_runtime", EXTERNAL_SCRIPT)
if spec is None or spec.loader is None:
    raise RuntimeError(f"Failed to load external IEEE pipeline module: {EXTERNAL_SCRIPT}")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

cfg = module.cfg
REGISTRY_PATH = cfg.BASE_DIR / "metadata" / "paper_download_registry.json"
BATCH_DIR = cfg.BASE_DIR / "metadata" / "batches"
RAW_META_CSV = cfg.BASE_DIR / "metadata" / "ieee_metadata_raw.csv"
LATEST_BATCH_JSON = cfg.BASE_DIR / "metadata" / "latest_ieee_batch.json"


def _normalize_title(text: str) -> str:
    return re.sub(r"\s+", " ", str(text or "").strip().lower())


def _identity(record: dict) -> str:
    doi = str(record.get("doi", "") or "").strip().lower()
    if doi:
        return f"doi:{doi}"
    arnumber = str(record.get("arnumber", "") or "").strip()
    if arnumber:
        return f"arnumber:{arnumber}"
    return f"title:{_normalize_title(record.get('title', ''))}"




def _first_nonempty(record: dict, *keys: str) -> str:
    for key in keys:
        value = record.get(key, "")
        if value is None:
            continue
        if isinstance(value, list):
            value = ", ".join(str(item).strip() for item in value if str(item).strip())
        text = str(value).strip()
        if text:
            return text
    return ""


def _page_fields(record: dict) -> tuple[str, str, str]:
    page_range = _first_nonempty(record, "pages", "pageRange", "page_range")
    page_start = _first_nonempty(record, "startPage", "startingPage", "start_page", "firstPage")
    page_end = _first_nonempty(record, "endPage", "endingPage", "end_page", "lastPage")
    if page_range:
        return page_start, page_end, page_range
    if page_start and page_end:
        if page_start == page_end:
            return page_start, page_end, page_start
        return page_start, page_end, f"{page_start}-{page_end}"
    if page_start:
        return page_start, page_end, page_start
    return page_start, page_end, ""


def _normalize_record_with_citation_fields(rec: dict) -> dict:
    row = ORIGINAL_NORMALIZE_RECORD(rec)
    publication_title = _first_nonempty(
        rec,
        "publicationTitle",
        "publicationtitle",
        "journalTitle",
        "conferenceTitle",
    ) or str(row.get("publicationTitle", "") or "").strip()
    content_type = _first_nonempty(rec, "contentType", "articleContentType") or str(
        row.get("contentType", "") or ""
    ).strip()
    page_start, page_end, page_range = _page_fields(rec)
    content_lower = content_type.lower()
    journal = publication_title if ("journal" in content_lower or "magazine" in content_lower or "periodical" in content_lower) else ""
    booktitle = publication_title if ("conference" in content_lower or "proceeding" in content_lower) else ""
    row.update({
        "publicationTitle": publication_title,
        "container_title": publication_title,
        "journal": journal,
        "booktitle": booktitle,
        "publisher": _first_nonempty(rec, "publisher"),
        "volume": _first_nonempty(rec, "volume"),
        "issue": _first_nonempty(rec, "issue", "issueNumber"),
        "number": _first_nonempty(rec, "issue", "issueNumber"),
        "page_start": page_start,
        "page_end": page_end,
        "page_range": page_range,
        "pages": page_range,
        "issn": _first_nonempty(rec, "issn"),
        "isbn": _first_nonempty(rec, "isbn"),
        "contentType": content_type,
    })
    return row


def _ensure_citation_columns(df):
    desired_columns = [
        "publicationTitle",
        "container_title",
        "journal",
        "booktitle",
        "publisher",
        "volume",
        "issue",
        "number",
        "page_start",
        "page_end",
        "page_range",
        "pages",
        "issn",
        "isbn",
        "contentType",
    ]
    for column in desired_columns:
        if column not in df.columns:
            df[column] = ""
    return df


def _load_registry() -> dict:
    if not REGISTRY_PATH.exists():
        return {}
    try:
        data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def _save_registry(registry: dict) -> None:
    REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    REGISTRY_PATH.write_text(json.dumps(registry, ensure_ascii=False, indent=2), encoding="utf-8")


def _filter_previously_downloaded(df, registry: dict):
    if df is None or len(df) == 0:
        return df, 0

    kept_records = []
    skipped = 0
    for _, row in df.iterrows():
        record = row.to_dict()
        key = _identity(record)
        if registry.get(key, {}).get("downloaded"):
            skipped += 1
            continue
        kept_records.append(record)

    if not kept_records:
        return module.pd.DataFrame(columns=df.columns), skipped

    filtered = module.pd.DataFrame(kept_records)
    filtered = filtered[df.columns]
    return filtered.reset_index(drop=True), skipped


def _update_registry_from_df(df, registry: dict) -> dict:
    now = time.strftime("%Y-%m-%dT%H:%M:%S")
    items = []
    for _, row in df.iterrows():
        record = row.to_dict()
        key = _identity(record)
        arnumber = str(record.get("arnumber", "") or "").strip()
        matches = list(cfg.PDF_DIR.glob(f"{arnumber}_*.pdf")) if arnumber else []
        entry = dict(registry.get(key, {}))
        entry.update({
            "identity": key,
            "source": "ieee",
            "arnumber": arnumber,
            "title": str(record.get("title", "") or "").strip(),
            "doi": str(record.get("doi", "") or "").strip(),
            "year": str(record.get("year", "") or "").strip(),
            "publicationTitle": str(record.get("publicationTitle", "") or "").strip(),
            "journal": str(record.get("journal", "") or "").strip(),
            "booktitle": str(record.get("booktitle", "") or "").strip(),
            "volume": str(record.get("volume", "") or "").strip(),
            "issue": str(record.get("issue", "") or "").strip(),
            "pages": str(record.get("pages", "") or "").strip(),
            "document_url": str(record.get("document_url", "") or "").strip(),
            "pdfLink": str(record.get("pdfLink", "") or "").strip(),
            "downloaded": bool(matches),
            "pdf_files": [str(path.resolve()) for path in matches],
            "first_seen_at": entry.get("first_seen_at") or now,
            "last_seen_at": now,
        })
        registry[key] = entry
        items.append(entry)
    return {
        "created_at": now,
        "source": "ieee",
        "item_count": len(items),
        "downloaded_entries": sum(1 for item in items if item.get("downloaded")),
        "items": items,
    }


module.ensure_dirs(cfg)
BATCH_DIR.mkdir(parents=True, exist_ok=True)
module.print_environment_info()
ORIGINAL_NORMALIZE_RECORD = module.normalize_record
module.normalize_record = _normalize_record_with_citation_fields

query = module.build_query(cfg)
module.preview_config_and_query(cfg, query)

params = {
    "query_text": query,
    "max_items": cfg.MAX_ITEMS,
    "rows_per_page": cfg.ROWS_PER_PAGE,
    "sleep_s": cfg.SLEEP_S,
    "start_year": cfg.START_YEAR,
    "end_year": cfg.END_YEAR,
    "sort_by": cfg.SORT_BY,
    "sort_desc": cfg.SORT_DESC,
    "top_n_after_sort": cfg.TOP_N_AFTER_SORT,
}

driver = None
temp_profile_dir = None

try:
    driver, temp_profile_dir = module.start_driver_fresh(
        headless=cfg.HEADLESS,
        temp_profile_parent=cfg.TEMP_PROFILE_PARENT,
    )
    driver.get(cfg.IEEE_HOME_URL)
    time.sleep(3)

    print("\n[HR Bridge] Chrome launched with temporary profile:", temp_profile_dir)
    print("[HR Bridge] Complete IEEE sign-in in the browser window if needed.")
    input("[HR Bridge] Press Enter after sign-in to continue the IEEE retrieval flow... ")

    session = module.build_session_from_driver(driver)
    print("[HR Bridge] session ready, cookies:", len(driver.get_cookies()))

    df100 = module.fetch_filtered_n(
        session=session,
        query=params["query_text"],
        target_n=params["max_items"],
        rows_per_page=params["rows_per_page"],
        sleep_s=params["sleep_s"],
        start_year=params["start_year"],
        end_year=params["end_year"],
    )

    sort_key = params.get("sort_by", "citationCount")
    if sort_key in df100.columns:
        df100 = df100.sort_values(
            sort_key,
            ascending=not params.get("sort_desc", True),
        ).reset_index(drop=True)

    df100 = _ensure_citation_columns(df100)
    show_cols = [
        "arnumber",
        "title",
        "year",
        "publicationDate",
        "authors",
        "publicationTitle",
        "container_title",
        "journal",
        "booktitle",
        "publisher",
        "volume",
        "issue",
        "number",
        "page_start",
        "page_end",
        "page_range",
        "pages",
        "issn",
        "isbn",
        "contentType",
        "is_open_access",
        "citationCount",
        "downloadCount",
        "document_url",
        "pdfLink",
        "doi",
    ]
    show_cols = [column for column in show_cols if column in df100.columns]
    df100 = df100[show_cols].head(cfg.TOP_N_AFTER_SORT).reset_index(drop=True)

    print("\n[HR Bridge] df100 rows:", len(df100))
    if len(df100) > 0:
        print(df100.head(cfg.TOP_N_AFTER_SORT).to_string(max_colwidth=80))
    else:
        print("[HR Bridge] The current query returned no results. Empty metadata was still saved; consider narrowing or rewriting the search terms.")

    registry = _load_registry()
    df_raw = df100.copy()
    if len(df_raw) > 0:
        df_raw.to_csv(RAW_META_CSV, index=False, encoding="utf-8-sig")
    df100, skipped_existing = _filter_previously_downloaded(df100, registry)
    if skipped_existing:
        print(f"[HR Bridge] skipped {skipped_existing} previously downloaded papers via registry")

    if len(df100) == 0:
        module.save_metadata(df100, params, cfg)
        print("[HR Bridge] Skipping DOI enrichment and PDF download because the filtered result set is empty.")
    else:
        if "doi" in df100.columns:
            df100[["venue_type", "venue"]] = df100["doi"].apply(
                lambda value: module.pd.Series(module.venue_from_doi(value))
            )
        else:
            print("[HR Bridge] No DOI column was found in the result set; skipping venue enrichment.")

        module.save_metadata(df100, params, cfg)

        if cfg.DOWNLOAD_PDFS:
            module.download_pdfs_from_csv(driver, cfg.META_CSV, cfg.PDF_DIR)
            batch_payload = _update_registry_from_df(df100, registry)
            safe_stamp = re.sub(r"[^0-9T]", "-", batch_payload["created_at"])
            batch_path = BATCH_DIR / f"ieee_batch_{safe_stamp}.json"
            batch_path.write_text(json.dumps(batch_payload, ensure_ascii=False, indent=2), encoding="utf-8")
            LATEST_BATCH_JSON.write_text(json.dumps(batch_payload, ensure_ascii=False, indent=2), encoding="utf-8")
            _save_registry(registry)
            print(
                f"[HR Bridge] registry updated: item_count={batch_payload['item_count']}, "
                f"downloaded_entries={batch_payload['downloaded_entries']}"
            )
finally:
    if driver is not None:
        try:
            driver.quit()
        except Exception:
            pass

    if temp_profile_dir is not None and Path(temp_profile_dir).exists():
        try:
            import shutil

            shutil.rmtree(temp_profile_dir, ignore_errors=True)
            print(f"[HR Bridge] Removed temporary profile: {temp_profile_dir}")
        except Exception as error:
            print(f"[HR Bridge] Failed to remove temporary profile: {temp_profile_dir}, error={error}")
