from __future__ import annotations

import csv
import html
import json
import math
import os
import re
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable
from urllib import error, parse, request

from ..io_utils import ensure_dir, timestamp_now, write_json
from ..models import AgentSettings, ExternalToolPaths, SearchBucket, SearchPlan
from ..project import load_project_manifest


ARXIV_API_URL = "https://export.arxiv.org/api/query"
SPRINGER_OPENACCESS_API_URL = "https://api.springernature.com/openaccess/json"
SPRINGER_META_API_URL = "https://api.springernature.com/meta/v2/json"
SPRINGER_SEARCH_URL = "https://link.springer.com/search"
DEFAULT_TIMEOUT_S = 60
HTTP_USER_AGENT = (
    "HRResearchBot/0.1 (+https://example.invalid; "
    "local research retrieval for project bootstrapping)"
)


def _load_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def _log(progress: Callable[[str], None] | None, message: str) -> None:
    if progress is not None:
        progress(message)


def _normalize_space(text: str) -> str:
    return re.sub(r"\s+", " ", str(text or "").strip())


def _safe_filename(text: str, max_len: int = 96) -> str:
    value = re.sub(r"[\\/:*?\"<>|]+", "_", _normalize_space(text))
    value = re.sub(r"_+", "_", value).strip("._ ")
    return (value or "paper")[:max_len]


def _normalize_title_key(text: str) -> str:
    return re.sub(r"\s+", " ", str(text or "").strip().lower())


def _paper_identity(record: dict) -> str:
    doi = str(record.get("doi", "") or "").strip().lower()
    if doi:
        return f"doi:{doi}"
    arnumber = str(record.get("arnumber", "") or "").strip()
    if arnumber:
        return f"arnumber:{arnumber}"
    source_id = str(record.get("source_id", "") or record.get("paper_id", "") or "").strip()
    source = str(record.get("source", "") or "").strip().lower()
    if source_id:
        return f"{source}:{source_id}" if source else source_id
    title_key = _normalize_title_key(record.get("title", ""))
    if source and title_key:
        return f"{source}:title:{title_key}"
    return f"title:{title_key}"


def _http_get_text(url: str, *, headers: dict[str, str] | None = None, timeout: int = DEFAULT_TIMEOUT_S) -> str:
    req = request.Request(
        url,
        headers={
            "User-Agent": HTTP_USER_AGENT,
            "Accept": "text/html,application/json,application/xml;q=0.9,*/*;q=0.8",
            **(headers or {}),
        },
    )
    with request.urlopen(req, timeout=timeout) as resp:
        charset = resp.headers.get_content_charset() or "utf-8"
        return resp.read().decode(charset, errors="ignore")


def _http_get_bytes(url: str, *, headers: dict[str, str] | None = None, timeout: int = DEFAULT_TIMEOUT_S) -> tuple[bytes, str]:
    req = request.Request(
        url,
        headers={
            "User-Agent": HTTP_USER_AGENT,
            "Accept": "application/pdf,application/octet-stream;q=0.8,*/*;q=0.5",
            **(headers or {}),
        },
    )
    with request.urlopen(req, timeout=timeout) as resp:
        content_type = resp.headers.get("Content-Type", "")
        return resp.read(), content_type


def _extract_year(value: str) -> int | None:
    match = re.search(r"\b(20\d{2}|19\d{2})\b", str(value or ""))
    if not match:
        return None
    try:
        return int(match.group(1))
    except ValueError:
        return None


def _within_year_window(record: dict, plan: SearchPlan) -> bool:
    year = _extract_year(record.get("year") or record.get("published_at") or "")
    if year is None:
        return True
    return int(plan.year_from) <= year <= int(plan.year_to)


def _term_groups(plan: SearchPlan) -> list[list[str]]:
    groups: list[list[str]] = []
    for values, limit in [
        (plan.topic_terms, 4),
        (plan.task_terms, 3),
        (plan.method_terms, 3),
    ]:
        group = [_normalize_space(item) for item in values[:limit] if _normalize_space(item)]
        if group:
            groups.append(group)
    return groups


def _source_query_text(plan: SearchPlan, bucket: SearchBucket) -> str:
    groups = _term_groups(plan)
    if not groups:
        return _normalize_space(bucket.query)

    flattened: list[str] = []
    for group in groups:
        flattened.extend(group[:2])
    return " ".join(flattened[:8]).strip()


def _arxiv_search_query(plan: SearchPlan) -> str:
    clauses: list[str] = []
    for group in _term_groups(plan):
        group_expr = " OR ".join(f'all:"{item}"' for item in group)
        clauses.append(f"({group_expr})")
    query = " AND ".join(clauses)
    for term in plan.exclusion_terms[:4]:
        cleaned = _normalize_space(term)
        if cleaned:
            query += f' ANDNOT all:"{cleaned}"'
    return query or 'all:"research"'


def _meta_tag_map(page_html: str) -> dict[str, list[str]]:
    pattern = re.compile(
        r'<meta[^>]+(?:name|property)=["\']([^"\']+)["\'][^>]+content=["\']([^"\']*)["\']',
        flags=re.I,
    )
    meta: dict[str, list[str]] = {}
    for key, value in pattern.findall(page_html):
        meta.setdefault(key.lower(), []).append(html.unescape(value))
    return meta


def _first_meta(meta: dict[str, list[str]], key: str) -> str:
    values = meta.get(key.lower(), [])
    return _normalize_space(values[0]) if values else ""


def _all_meta(meta: dict[str, list[str]], key: str) -> list[str]:
    return [_normalize_space(value) for value in meta.get(key.lower(), []) if _normalize_space(value)]


def _extract_pdf_url_from_html(page_html: str) -> str:
    patterns = [
        r'<meta[^>]+name=["\']citation_pdf_url["\'][^>]+content=["\']([^"\']+)["\']',
        r'href=["\'](https://link\.springer\.com/content/pdf/[^"\']+\.pdf[^"\']*)["\']',
        r'href=["\'](/content/pdf/[^"\']+\.pdf[^"\']*)["\']',
    ]
    for pattern in patterns:
        match = re.search(pattern, page_html, flags=re.I)
        if not match:
            continue
        url = html.unescape(match.group(1))
        return parse.urljoin("https://link.springer.com", url)
    return ""


def _parse_springer_record(record: dict, *, query_text: str) -> dict:
    urls = record.get("url") or []
    document_url = ""
    pdf_url = ""

    if isinstance(urls, list):
        for item in urls:
            if isinstance(item, dict):
                value = _normalize_space(item.get("value", ""))
                fmt = str(item.get("format", "") or "").lower()
            else:
                value = _normalize_space(item)
                fmt = ""
            if not value:
                continue
            if not document_url and ("html" in fmt or "/article/" in value or "/chapter/" in value):
                document_url = value
            if not pdf_url and ("pdf" in fmt or value.lower().endswith(".pdf")):
                pdf_url = value

    doi = _normalize_space(record.get("doi", ""))
    published = (
        _normalize_space(record.get("publicationDate", ""))
        or _normalize_space(record.get("coverDate", ""))
        or _normalize_space(record.get("onlineDate", ""))
    )

    creators = record.get("creators") or record.get("authors") or []
    authors: list[str] = []
    for item in creators:
        if isinstance(item, dict):
            name = _normalize_space(item.get("creator") or item.get("name") or item.get("fullName"))
        else:
            name = _normalize_space(item)
        if name:
            authors.append(name)

    title = _normalize_space(record.get("title", ""))
    if isinstance(record.get("title"), list):
        title = _normalize_space(" ".join(str(item) for item in record.get("title", [])))

    abstract = _normalize_space(record.get("abstract", "") or record.get("summary", ""))
    source_id = _normalize_space(record.get("identifier", "") or record.get("publicationName", "") or doi)

    return {
        "source": "springer",
        "source_id": source_id,
        "title": title,
        "abstract": abstract,
        "authors": "; ".join(authors),
        "year": str(_extract_year(published) or ""),
        "published_at": published,
        "doi": doi,
        "document_url": document_url,
        "pdf_url": pdf_url,
        "query": query_text,
        "downloaded": False,
        "local_pdf_path": "",
    }


def _search_arxiv(plan: SearchPlan, *, limit: int, progress: Callable[[str], None] | None = None) -> list[dict]:
    query = _arxiv_search_query(plan)
    params = {
        "search_query": query,
        "start": 0,
        "max_results": limit,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
    }
    url = f"{ARXIV_API_URL}?{parse.urlencode(params)}"
    _log(progress, f"[retrieve] arXiv query: {query}")

    xml_text = _http_get_text(url, headers={"Accept": "application/atom+xml"})
    root = ET.fromstring(xml_text)
    ns = {
        "atom": "http://www.w3.org/2005/Atom",
        "arxiv": "http://arxiv.org/schemas/atom",
    }
    records: list[dict] = []

    for entry in root.findall("atom:entry", ns):
        title = _normalize_space(entry.findtext("atom:title", default="", namespaces=ns))
        summary = _normalize_space(entry.findtext("atom:summary", default="", namespaces=ns))
        published = _normalize_space(entry.findtext("atom:published", default="", namespaces=ns))
        authors = [
            _normalize_space(author.findtext("atom:name", default="", namespaces=ns))
            for author in entry.findall("atom:author", ns)
        ]
        entry_id = _normalize_space(entry.findtext("atom:id", default="", namespaces=ns))
        pdf_url = ""
        document_url = entry_id
        source_id = ""

        for link in entry.findall("atom:link", ns):
            href = _normalize_space(link.attrib.get("href", ""))
            title_attr = str(link.attrib.get("title", "") or "").lower()
            rel = str(link.attrib.get("rel", "") or "").lower()
            link_type = str(link.attrib.get("type", "") or "").lower()
            if href and not document_url and rel == "alternate":
                document_url = href
            if href and ("pdf" in title_attr or href.endswith(".pdf") or link_type == "application/pdf"):
                pdf_url = href

        if entry_id:
            source_id = entry_id.rsplit("/", 1)[-1]
        if not pdf_url and entry_id:
            pdf_url = entry_id.replace("/abs/", "/pdf/") + ".pdf"

        record = {
            "source": "arxiv",
            "source_id": source_id,
            "title": title,
            "abstract": summary,
            "authors": "; ".join([item for item in authors if item]),
            "year": str(_extract_year(published) or ""),
            "published_at": published,
            "doi": "",
            "document_url": document_url,
            "pdf_url": pdf_url,
            "query": query,
            "downloaded": False,
            "local_pdf_path": "",
        }
        if _within_year_window(record, plan):
            records.append(record)

    return records[:limit]


def _springer_api_key(project_dir: Path | None = None) -> str:
    direct = str(os.getenv("SPRINGER_API_KEY", "") or os.getenv("HR_SPRINGER_API_KEY", "")).strip()
    if direct:
        return direct

    env_values: dict[str, str] = {}
    candidates: list[Path] = []
    if project_dir is not None:
        project_root = project_dir.parents[1]
        candidates.extend(
            [
                project_root / ".env",
                project_root.parent / "LLM_RAG_ESSAY" / ".env",
            ]
        )

    for candidate in candidates:
        env_values.update(_load_env_file(candidate))

    return str(env_values.get("SPRINGER_API_KEY", "") or env_values.get("HR_SPRINGER_API_KEY", "")).strip()


def _springer_api_candidates(query_text: str, *, limit: int, project_dir: Path | None = None) -> list[str]:
    api_key = _springer_api_key(project_dir=project_dir)
    if not api_key:
        return []
    params = {
        "q": query_text,
        "p": str(limit),
        "s": "1",
        "api_key": api_key,
    }
    return [
        f"{SPRINGER_OPENACCESS_API_URL}?{parse.urlencode(params)}",
        f"{SPRINGER_META_API_URL}?{parse.urlencode(params)}",
    ]


def _search_springer_via_api(
    plan: SearchPlan,
    *,
    query_text: str,
    limit: int,
    project_dir: Path | None = None,
    progress: Callable[[str], None] | None = None,
) -> list[dict]:
    records: list[dict] = []
    for url in _springer_api_candidates(query_text, limit=limit, project_dir=project_dir):
        try:
            _log(progress, f"[retrieve] Springer API query: {query_text}")
            data = json.loads(_http_get_text(url, headers={"Accept": "application/json"}))
        except Exception as exc:
            _log(progress, f"[retrieve] Springer API fallback triggered: {type(exc).__name__}: {exc}")
            continue

        for item in data.get("records", []) or []:
            record = _parse_springer_record(item, query_text=query_text)
            if not record.get("document_url") and item.get("identifier"):
                identifier = _normalize_space(item.get("identifier", ""))
                record["document_url"] = f"https://link.springer.com/{identifier.lstrip('/')}"
            if _within_year_window(record, plan):
                records.append(record)
        if records:
            break
    return records[:limit]


def _search_springer_via_html(
    plan: SearchPlan,
    *,
    query_text: str,
    limit: int,
    progress: Callable[[str], None] | None = None,
) -> list[dict]:
    collected: list[dict] = []
    seen_urls: set[str] = set()

    for page in range(1, 4):
        params = {
            "query": query_text,
            "facet-content-type": '"Article"',
            "page": str(page),
        }
        search_url = f"{SPRINGER_SEARCH_URL}?{parse.urlencode(params)}"
        _log(progress, f"[retrieve] Springer HTML query: {query_text} | page={page}")
        try:
            page_html = _http_get_text(search_url)
        except Exception as exc:
            _log(progress, f"[retrieve] Springer HTML page failed: {type(exc).__name__}: {exc}")
            break

        urls = re.findall(r'href="(/article/[^"#?]+)"', page_html, flags=re.I)
        if not urls:
            break

        for rel_url in urls:
            article_url = parse.urljoin("https://link.springer.com", rel_url)
            if article_url in seen_urls:
                continue
            seen_urls.add(article_url)

            try:
                article_html = _http_get_text(article_url)
            except Exception as exc:
                _log(progress, f"[retrieve] Springer detail failed: {type(exc).__name__}: {exc}")
                continue

            meta = _meta_tag_map(article_html)
            pdf_url = _first_meta(meta, "citation_pdf_url") or _extract_pdf_url_from_html(article_html)
            record = {
                "source": "springer",
                "source_id": _first_meta(meta, "citation_doi") or article_url.rsplit("/", 1)[-1],
                "title": _first_meta(meta, "citation_title"),
                "abstract": _first_meta(meta, "description"),
                "authors": "; ".join(_all_meta(meta, "citation_author")),
                "year": str(
                    _extract_year(
                        _first_meta(meta, "citation_publication_date")
                        or _first_meta(meta, "citation_online_date")
                    )
                    or ""
                ),
                "published_at": _first_meta(meta, "citation_publication_date") or _first_meta(meta, "citation_online_date"),
                "doi": _first_meta(meta, "citation_doi"),
                "document_url": article_url,
                "pdf_url": parse.urljoin(article_url, pdf_url) if pdf_url else "",
                "query": query_text,
                "downloaded": False,
                "local_pdf_path": "",
            }
            if not record["title"]:
                continue
            if not _within_year_window(record, plan):
                continue
            collected.append(record)
            if len(collected) >= limit:
                return collected

        if len(collected) >= limit:
            break

    return collected[:limit]


def _search_springer(
    plan: SearchPlan,
    *,
    query_text: str,
    limit: int,
    project_dir: Path | None = None,
    progress: Callable[[str], None] | None = None,
) -> list[dict]:
    api_records = _search_springer_via_api(
        plan,
        query_text=query_text,
        limit=limit,
        project_dir=project_dir,
        progress=progress,
    )
    if api_records:
        return api_records
    return _search_springer_via_html(plan, query_text=query_text, limit=limit, progress=progress)


def _download_pdf(record: dict, pdf_dir: Path) -> dict:
    pdf_url = _normalize_space(record.get("pdf_url", ""))
    if not pdf_url:
        return record

    source = _normalize_space(record.get("source", "")).lower() or "paper"
    source_id = _safe_filename(record.get("source_id") or record.get("doi") or record.get("title") or "paper", max_len=48)
    title = _safe_filename(record.get("title") or "paper", max_len=72)
    out_path = pdf_dir / f"{source}_{source_id}_{title}.pdf"

    if out_path.exists() and out_path.stat().st_size > 0:
        record["downloaded"] = True
        record["local_pdf_path"] = str(out_path.resolve())
        return record

    try:
        payload, content_type = _http_get_bytes(pdf_url)
    except Exception:
        return record

    if not payload:
        return record
    if not pdf_url.lower().endswith(".pdf") and "pdf" not in content_type.lower():
        return record

    ensure_dir(out_path.parent)
    out_path.write_bytes(payload)
    if out_path.stat().st_size <= 0:
        try:
            out_path.unlink()
        except Exception:
            pass
        return record

    record["downloaded"] = True
    record["local_pdf_path"] = str(out_path.resolve())
    return record


def _write_metadata_csv(path: Path, rows: list[dict]) -> None:
    ensure_dir(path.parent)
    fieldnames = [
        "source",
        "source_id",
        "title",
        "abstract",
        "authors",
        "year",
        "published_at",
        "doi",
        "document_url",
        "pdf_url",
        "query",
        "downloaded",
        "local_pdf_path",
    ]
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def _build_download_registry(existing: dict[str, dict], rows: list[dict]) -> dict[str, dict]:
    now = timestamp_now()
    registry = dict(existing)
    for row in rows:
        identity = _paper_identity(row)
        current = dict(registry.get(identity, {}))
        current.update(
            {
                "identity": identity,
                "source": row.get("source", ""),
                "source_id": row.get("source_id", ""),
                "title": row.get("title", ""),
                "doi": row.get("doi", ""),
                "year": row.get("year", ""),
                "document_url": row.get("document_url", ""),
                "pdf_url": row.get("pdf_url", ""),
                "downloaded": bool(row.get("downloaded")),
                "local_pdf_path": row.get("local_pdf_path", ""),
                "first_seen_at": current.get("first_seen_at") or now,
                "last_seen_at": now,
            }
        )
        registry[identity] = current
    return registry


def _load_registry(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def run_literature_pipeline(
    project_dir: Path,
    plan: SearchPlan,
    settings: AgentSettings,
    *,
    progress: Callable[[str], None] | None = None,
) -> dict[str, object]:
    papers_root = project_dir / "03_papers"
    pdf_dir = papers_root / settings.paper_dirs.get("pdf_dirname", "pdfs")
    metadata_dir = papers_root / settings.paper_dirs.get("metadata_dirname", "metadata")
    ensure_dir(pdf_dir)
    ensure_dir(metadata_dir)

    configured_sources = [str(bucket.source or "").strip().lower() for bucket in plan.source_queries]
    active_sources = [source for source in configured_sources if source in {"arxiv", "springer"}]
    if not active_sources:
        active_sources = [source.lower() for source in settings.default_sources if source.lower() in {"arxiv", "springer"}]
    if not active_sources:
        active_sources = ["arxiv", "springer"]

    per_source_limit = max(4, int(math.ceil(max(plan.max_items, 1) / max(len(active_sources), 1))))
    _log(progress, f"[retrieve] active_sources={active_sources} | per_source_limit={per_source_limit}")

    gathered: list[dict] = []
    seen_identity: set[str] = set()

    for source in active_sources:
        bucket = next((item for item in plan.source_queries if str(item.source).strip().lower() == source), None)
        if bucket is None:
            bucket = SearchBucket(source=source, query="", rationale="")
        query_text = _source_query_text(plan, bucket)

        if source == "arxiv":
            records = _search_arxiv(plan, limit=per_source_limit, progress=progress)
        else:
            records = _search_springer(
                plan,
                query_text=query_text,
                limit=per_source_limit,
                project_dir=project_dir,
                progress=progress,
            )

        _log(progress, f"[retrieve] {source} metadata hits={len(records)}")

        for record in records:
            identity = _paper_identity(record)
            if identity in seen_identity:
                continue
            seen_identity.add(identity)
            gathered.append(record)

        if source == "arxiv":
            time.sleep(3.0)

    downloaded_rows: list[dict] = []
    for record in gathered[: max(plan.max_items, 1)]:
        downloaded_rows.append(_download_pdf(dict(record), pdf_dir))

    metadata_csv_path = metadata_dir / "literature_metadata.csv"
    registry_path = metadata_dir / "paper_download_registry.json"
    latest_batch_path = metadata_dir / "latest_literature_batch.json"
    batch_dir = metadata_dir / "batches"
    ensure_dir(batch_dir)

    _write_metadata_csv(metadata_csv_path, downloaded_rows)
    registry = _build_download_registry(_load_registry(registry_path), downloaded_rows)
    write_json(registry_path, registry)

    batch_payload = {
        "created_at": timestamp_now(),
        "sources": active_sources,
        "item_count": len(downloaded_rows),
        "downloaded_entries": sum(1 for item in downloaded_rows if item.get("downloaded")),
        "items": [
            {
                "identity": _paper_identity(item),
                "source": item.get("source", ""),
                "source_id": item.get("source_id", ""),
                "title": item.get("title", ""),
                "doi": item.get("doi", ""),
                "year": item.get("year", ""),
                "document_url": item.get("document_url", ""),
                "pdf_url": item.get("pdf_url", ""),
                "downloaded": bool(item.get("downloaded")),
                "local_pdf_path": item.get("local_pdf_path", ""),
            }
            for item in downloaded_rows
        ],
    }
    safe_stamp = re.sub(r"[^0-9T]", "-", batch_payload["created_at"])
    write_json(batch_dir / f"literature_batch_{safe_stamp}.json", batch_payload)
    write_json(latest_batch_path, batch_payload)

    return {
        "sources": active_sources,
        "metadata_csv": str(metadata_csv_path),
        "latest_batch_json": str(latest_batch_path),
        "registry_path": str(registry_path),
        "item_count": batch_payload["item_count"],
        "downloaded_entries": batch_payload["downloaded_entries"],
        "pdf_dir": str(pdf_dir),
    }


def _plan_from_dict(data: dict) -> SearchPlan:
    buckets = [SearchBucket(**item) for item in data.get("source_queries", []) or []]
    kwargs = {
        key: value
        for key, value in data.items()
        if key in SearchPlan.__dataclass_fields__ and key != "source_queries"
    }
    kwargs["source_queries"] = buckets
    return SearchPlan(**kwargs)


def _settings_from_dict(data: dict) -> AgentSettings:
    external = ExternalToolPaths(**(data.get("external_tools", {}) or {}))
    kwargs = {
        key: value
        for key, value in data.items()
        if key in AgentSettings.__dataclass_fields__ and key not in {"external_tools"}
    }
    default_sources = [str(item).strip().lower() for item in kwargs.get("default_sources", []) if str(item).strip()]
    if default_sources in ([], ["ieee"]):
        kwargs["default_sources"] = ["arxiv", "springer"]
    kwargs["external_tools"] = external
    return AgentSettings(**kwargs)


def run_project_literature_pipeline(
    project_dir: Path,
    *,
    progress: Callable[[str], None] | None = None,
) -> dict[str, object]:
    manifest = load_project_manifest(project_dir) or {}
    plan = _plan_from_dict(manifest.get("search_plan", {}) or {})
    settings = _settings_from_dict(manifest.get("settings", {}) or {})
    return run_literature_pipeline(project_dir, plan, settings, progress=progress)
