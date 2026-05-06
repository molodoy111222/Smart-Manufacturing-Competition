from __future__ import annotations

from pathlib import Path
from pprint import pformat

from ..io_utils import write_text, write_yaml
from ..models import AgentSettings, ResearchBrief, SearchPlan


def render_ieee_runtime_config(plan: SearchPlan, project_dir: Path) -> str:
    topic_terms = pformat(plan.topic_terms, width=88, sort_dicts=False)
    task_terms = pformat(plan.task_terms, width=88, sort_dicts=False)
    method_terms = pformat(plan.method_terms, width=88, sort_dicts=False)
    base_dir = project_dir / "03_papers"
    pdf_dir = base_dir / "pdfs"
    meta_csv = base_dir / "metadata" / "ieee_metadata.csv"
    params_json = base_dir / "metadata" / "ieee_query_params.json"

    return f"""from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Config:
    TOPIC_TERMS: list = field(default_factory=lambda: {topic_terms})
    CONTROL_TERMS: list = field(default_factory=lambda: {task_terms})
    METHOD_TERMS: list = field(default_factory=lambda: {method_terms})

    START_YEAR: int = {plan.year_from}
    END_YEAR: int = {plan.year_to}
    MAX_ITEMS: int = {plan.max_items}
    ROWS_PER_PAGE: int = 25
    SLEEP_S: float = 0.8

    SORT_BY: str = "citationCount"
    SORT_DESC: bool = True
    TOP_N_AFTER_SORT: int = 100
    HEADLESS: bool = False

    TEMP_PROFILE_PARENT: Path = Path("./tmp_profiles").resolve()
    BASE_DIR: Path = Path(r"{base_dir}").resolve()
    PDF_DIR: Path = Path(r"{pdf_dir}").resolve()
    META_CSV: Path = Path(r"{meta_csv}").resolve()
    PARAMS_JSON: Path = Path(r"{params_json}").resolve()

    DOWNLOAD_PDFS: bool = True
    IEEE_HOME_URL: str = "https://ieeexplore.ieee.org/"
    IEEE_SEARCH_REFERER: str = "https://ieeexplore.ieee.org/search/searchresult.jsp"


cfg = Config()
"""


def render_mineru_job_manifest(project_dir: Path) -> dict[str, object]:
    pdf_dir = project_dir / "03_papers" / "pdfs"
    out_base = project_dir / "03_papers" / "parsed_markdown"
    return {
        "pdf_dir": str(pdf_dir),
        "out_base": str(out_base),
        "output_format": "md",
        "model_version": "pipeline",
        "rename_pdfs_before_run": True,
        "notes": "Adapt this manifest to mineru_convert.py before execution.",
    }


def render_external_tool_notes(brief: ResearchBrief, settings: AgentSettings, project_dir: Path) -> str:
    lines = ["# External Tool Bridge Notes", ""]
    lines.append("## Why These Files Exist")
    lines.append("")
    lines.append(
        "The referenced downloader and MinerU scripts are useful, but they are currently standalone. "
        "This project writes bridge files so you can adapt them without touching the original scripts."
    )
    lines.append("")
    lines.append("## Referenced Tools")
    lines.append("")
    lines.append(f"- ieee_pipeline: `{settings.external_tools.ieee_pipeline}`")
    lines.append(f"- config_ieee: `{settings.external_tools.ieee_config}`")
    lines.append(f"- mineru_convert: `{settings.external_tools.mineru_convert}`")
    lines.append("")
    lines.append("## Generated Bridge Files")
    lines.append("")
    lines.append("- `02_search/runtime/ieee_runtime_config.py`")
    lines.append("- `02_search/runtime/config_ieee.py`")
    lines.append("- `02_search/runtime/run_ieee_pipeline.py`")
    lines.append("- `03_papers/runtime/mineru_job.yaml`")
    lines.append("- `03_papers/runtime/run_mineru_pipeline.py`")
    lines.append("")
    lines.append("## Suggested Landing Zones")
    lines.append("")
    lines.append(f"- PDFs: `{project_dir / '03_papers' / 'pdfs'}`")
    lines.append(f"- metadata: `{project_dir / '03_papers' / 'metadata'}`")
    lines.append(f"- parsed markdown: `{project_dir / '03_papers' / 'parsed_markdown'}`")
    lines.append("")
    lines.append("## Recommended Adaptation")
    lines.append("")
    lines.append("1. Use the generated IEEE runtime config as the term bucket reference.")
    lines.append("2. Refactor or clone the downloader so it imports the runtime config instead of a fixed config file.")
    lines.append("3. Run MinerU on the downloaded PDFs and place markdown into `parsed_markdown/`.")
    lines.append("4. Convert parsed markdown into note cards inside `04_reading/cards/`.")
    lines.append("")
    lines.append("## Current Project")
    lines.append("")
    lines.append(f"- project: {brief.project_name}")
    lines.append(f"- domain: {brief.domain}")
    lines.append("")
    return "\n".join(lines)


def render_ieee_runner(settings: AgentSettings) -> str:
    external_path = settings.external_tools.ieee_pipeline.replace("\\", "\\\\")
    return f"""import os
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
EXTERNAL_SCRIPT = Path(r"{external_path}")

if not str(EXTERNAL_SCRIPT).strip():
    raise RuntimeError(
        "External IEEE pipeline path is empty. "
        "Check configs/default_agent.yaml -> external_tools.ieee_pipeline."
    )

if not EXTERNAL_SCRIPT.exists():
    raise FileNotFoundError(f"External IEEE pipeline not found: {{EXTERNAL_SCRIPT}}")

_configure_console()
sys.path.insert(0, str(RUNTIME_DIR))
sys.path.insert(1, str(EXTERNAL_SCRIPT.parent))

spec = importlib.util.spec_from_file_location("hr_ieee_runtime", EXTERNAL_SCRIPT)
if spec is None or spec.loader is None:
    raise RuntimeError(f"Failed to load external IEEE pipeline module: {{EXTERNAL_SCRIPT}}")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

cfg = module.cfg
REGISTRY_PATH = cfg.BASE_DIR / "metadata" / "paper_download_registry.json"
BATCH_DIR = cfg.BASE_DIR / "metadata" / "batches"
RAW_META_CSV = cfg.BASE_DIR / "metadata" / "ieee_metadata_raw.csv"
LATEST_BATCH_JSON = cfg.BASE_DIR / "metadata" / "latest_ieee_batch.json"
DOWNLOAD_BATCH_CSV = cfg.BASE_DIR / "metadata" / "latest_ieee_download_batch.csv"


def _normalize_title(text: str) -> str:
    return re.sub(r"\\s+", " ", str(text or "").strip().lower())


def _identity_candidates(record: dict) -> list[str]:
    candidates = []
    arnumber = str(record.get("arnumber", "") or "").strip()
    if arnumber:
        candidates.append(f"arnumber:{{arnumber}}")
    doi = str(record.get("doi", "") or "").strip().lower()
    if doi:
        candidates.append(f"doi:{{doi}}")
    title = _normalize_title(record.get("title", ""))
    if title:
        candidates.append(f"title:{{title}}")
    return list(dict.fromkeys(candidates))


def _identity(record: dict) -> str:
    candidates = _identity_candidates(record)
    return candidates[0] if candidates else "title:"




def _matching_registry_keys(registry: dict, record: dict) -> list[str]:
    candidates = set(_identity_candidates(record))
    arnumber = str(record.get("arnumber", "") or "").strip()
    doi = str(record.get("doi", "") or "").strip().lower()
    title = _normalize_title(record.get("title", ""))
    matches = []
    for key, entry in registry.items():
        if key in candidates:
            matches.append(key)
            continue
        if not isinstance(entry, dict):
            continue
        if arnumber and str(entry.get("arnumber", "") or "").strip() == arnumber:
            matches.append(key)
            continue
        if doi and str(entry.get("doi", "") or "").strip().lower() == doi:
            matches.append(key)
            continue
        if title and _normalize_title(entry.get("title", "")) == title:
            matches.append(key)
    return list(dict.fromkeys(matches))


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
        return page_start, page_end, f"{{page_start}}-{{page_end}}"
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
    row.update({{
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
    }})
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


def _read_existing_metadata_df():
    if not cfg.META_CSV.exists():
        return module.pd.DataFrame()
    try:
        df = module.pd.read_csv(
            cfg.META_CSV,
            dtype=str,
            keep_default_na=False,
            encoding="utf-8-sig",
        )
    except Exception:
        return module.pd.DataFrame()
    return _ensure_citation_columns(df.fillna(""))


def _merge_metadata_df(existing_df, incoming_df):
    if existing_df is None or len(existing_df) == 0:
        if incoming_df is None:
            return module.pd.DataFrame()
        return _ensure_citation_columns(incoming_df.copy()).reset_index(drop=True)
    if incoming_df is None or len(incoming_df) == 0:
        return _ensure_citation_columns(existing_df.copy()).reset_index(drop=True)

    existing_df = _ensure_citation_columns(existing_df.copy()).fillna("")
    incoming_df = _ensure_citation_columns(incoming_df.copy()).fillna("")
    all_columns = list(dict.fromkeys(list(existing_df.columns) + list(incoming_df.columns)))

    for df in (existing_df, incoming_df):
        for column in all_columns:
            if column not in df.columns:
                df[column] = ""

    merged_records = {{}}
    order = []
    for frame in (existing_df, incoming_df):
        for record in frame[all_columns].to_dict(orient="records"):
            normalized = {{
                column: str(record.get(column, "") or "").strip()
                for column in all_columns
            }}
            key = _identity(normalized)
            if key not in merged_records:
                merged_records[key] = {{column: "" for column in all_columns}}
                order.append(key)
            for column, value in normalized.items():
                if value:
                    merged_records[key][column] = value
    return module.pd.DataFrame([merged_records[key] for key in order], columns=all_columns)


def _save_merged_metadata(df, params):
    existing_df = _read_existing_metadata_df()
    merged_df = _merge_metadata_df(existing_df, df)
    module.save_metadata(merged_df, params, cfg)
    return merged_df


def _load_registry() -> dict:
    if not REGISTRY_PATH.exists():
        return {{}}
    try:
        data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {{}}
    return data if isinstance(data, dict) else {{}}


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
        keys = _matching_registry_keys(registry, record)
        if any(registry.get(key, {{}}).get("downloaded") for key in keys):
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
        alias_keys = _matching_registry_keys(registry, record)
        arnumber = str(record.get("arnumber", "") or "").strip()
        matches = list(cfg.PDF_DIR.glob(f"{{arnumber}}_*.pdf")) if arnumber else []
        entry = {{}}
        for alias in alias_keys:
            candidate = registry.get(alias, {{}})
            if isinstance(candidate, dict):
                entry = dict(candidate)
                break
        for alias in alias_keys:
            if alias != key:
                registry.pop(alias, None)
        entry.update({{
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
        }})
        registry[key] = entry
        items.append(entry)
    return {{
        "created_at": now,
        "source": "ieee",
        "item_count": len(items),
        "downloaded_entries": sum(1 for item in items if item.get("downloaded")),
        "items": items,
    }}


module.ensure_dirs(cfg)
BATCH_DIR.mkdir(parents=True, exist_ok=True)
module.print_environment_info()
ORIGINAL_NORMALIZE_RECORD = module.normalize_record
module.normalize_record = _normalize_record_with_citation_fields

query = module.build_query(cfg)
module.preview_config_and_query(cfg, query)

params = {{
    "query_text": query,
    "max_items": cfg.MAX_ITEMS,
    "rows_per_page": cfg.ROWS_PER_PAGE,
    "sleep_s": cfg.SLEEP_S,
    "start_year": cfg.START_YEAR,
    "end_year": cfg.END_YEAR,
    "sort_by": cfg.SORT_BY,
    "sort_desc": cfg.SORT_DESC,
    "top_n_after_sort": cfg.TOP_N_AFTER_SORT,
}}

driver = None
temp_profile_dir = None

try:
    driver, temp_profile_dir = module.start_driver_fresh(
        headless=cfg.HEADLESS,
        temp_profile_parent=cfg.TEMP_PROFILE_PARENT,
    )
    driver.get(cfg.IEEE_HOME_URL)
    time.sleep(3)

    print("\\n[HR Bridge] Chrome launched with temporary profile:", temp_profile_dir)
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

    print("\\n[HR Bridge] df100 rows:", len(df100))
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
        print(f"[HR Bridge] skipped {{skipped_existing}} previously downloaded papers via registry")

    if len(df100) == 0:
        merged_df = _save_merged_metadata(df100, params)
        print("[HR Bridge] Skipping DOI enrichment and PDF download because the filtered result set is empty.")
    else:
        if "doi" in df100.columns:
            df100[["venue_type", "venue"]] = df100["doi"].apply(
                lambda value: module.pd.Series(module.venue_from_doi(value))
            )
        else:
            print("[HR Bridge] No DOI column was found in the result set; skipping venue enrichment.")

        merged_df = _save_merged_metadata(df100, params)

        if cfg.DOWNLOAD_PDFS:
            df100.to_csv(DOWNLOAD_BATCH_CSV, index=False, encoding="utf-8-sig")
            module.download_pdfs_from_csv(driver, DOWNLOAD_BATCH_CSV, cfg.PDF_DIR)
            batch_payload = _update_registry_from_df(df100, registry)
            safe_stamp = re.sub(r"[^0-9T]", "-", batch_payload["created_at"])
            batch_path = BATCH_DIR / f"ieee_batch_{{safe_stamp}}.json"
            batch_path.write_text(json.dumps(batch_payload, ensure_ascii=False, indent=2), encoding="utf-8")
            LATEST_BATCH_JSON.write_text(json.dumps(batch_payload, ensure_ascii=False, indent=2), encoding="utf-8")
            _save_registry(registry)
            print(
                f"[HR Bridge] registry updated: item_count={{batch_payload['item_count']}}, "
                f"downloaded_entries={{batch_payload['downloaded_entries']}}"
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
            print(f"[HR Bridge] Removed temporary profile: {{temp_profile_dir}}")
        except Exception as error:
            print(f"[HR Bridge] Failed to remove temporary profile: {{temp_profile_dir}}, error={{error}}")
"""


def render_mineru_runner(settings: AgentSettings, project_dir: Path) -> str:
    external_path = settings.external_tools.mineru_convert.replace("\\", "\\\\")
    pdf_dir = str(project_dir / "03_papers" / "pdfs").replace("\\", "\\\\")
    out_base = str(project_dir / "03_papers" / "parsed_markdown").replace("\\", "\\\\")
    return f"""import os
import sys
from pathlib import Path

os.environ["PYTHONIOENCODING"] = "utf-8"
os.environ.setdefault("PYTHONUTF8", "1")

PROJECT_ROOT = Path(r"{project_dir}")
REPO_ROOT = PROJECT_ROOT.parent.parent
SRC_DIR = REPO_ROOT / "src"

for candidate in [str(SRC_DIR), str(REPO_ROOT)]:
    if candidate not in sys.path:
        sys.path.insert(0, candidate)

from hr_research.integrations.mineru_bridge import run_incremental_mineru

run_incremental_mineru(
    external_script=Path(r"{external_path}"),
    project_root=PROJECT_ROOT,
    pdf_dir=Path(r"{pdf_dir}"),
    out_base=Path(r"{out_base}"),
)
"""


def write_runtime_files(
    project_dir: Path,
    brief: ResearchBrief,
    plan: SearchPlan,
    settings: AgentSettings,
) -> None:
    search_runtime_dir = project_dir / "02_search" / "runtime"
    paper_runtime_dir = project_dir / "03_papers" / "runtime"

    ieee_runtime_config_path = search_runtime_dir / "ieee_runtime_config.py"
    ieee_config_path = search_runtime_dir / "config_ieee.py"
    ieee_runner_path = search_runtime_dir / "run_ieee_pipeline.py"
    mineru_manifest_path = paper_runtime_dir / "mineru_job.yaml"
    mineru_runner_path = paper_runtime_dir / "run_mineru_pipeline.py"
    notes_path = paper_runtime_dir / "external_tool_notes.md"

    ieee_text = render_ieee_runtime_config(plan, project_dir)
    write_text(ieee_runtime_config_path, ieee_text)
    write_text(ieee_config_path, ieee_text)
    write_text(ieee_runner_path, render_ieee_runner(settings))
    write_yaml(mineru_manifest_path, render_mineru_job_manifest(project_dir))
    write_text(mineru_runner_path, render_mineru_runner(settings, project_dir))
    write_text(notes_path, render_external_tool_notes(brief, settings, project_dir))
