from __future__ import annotations

import csv
import html
import json
import math
import os
import re
import shutil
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
SPRINGER_SEARCH_URL = "https://link.springer.com/search"
DEFAULT_TIMEOUT_S = 60
HTTP_USER_AGENT = (
    "HRResearchBot/0.1 (+https://example.invalid; "
    "local research retrieval for project bootstrapping)"
)
SPRINGER_TITLE_BLACKLIST = [
    r"\babstract book\b",
    r"\bbook of abstracts\b",
    r"\bmeeting abstracts\b",
    r"\bannual meeting\b",
    r"\bproceedings\b",
    r"\bconference\b",
    r"\bcongress\b",
    r"\bworkshop\b",
    r"\bsymposium\b",
    r"\beditorial\b",
    r"\berratum\b",
    r"\bcorrection\b",
    r"\bpreface\b",
    r"\bforeword\b",
    r"\broad damage\b",
    r"\bsmartphone-based\b",
    r"\bautonomous driving\b",
    r"\bobject detection\b",
    r"\bimage classification\b",
    r"\btext-to-image\b",
    r"\bface\b",
    r"\bportrait\b",
    r"\bfashion\b",
    r"\bspeech emotion\b",
    r"\bsentiment\b",
    r"\brecommendation system\b",
    r"\bfinancial prediction\b",
    r"\bsleep\b",
    r"\bwearable\b",
]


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


def _text_variants(term: str) -> set[str]:
    cleaned = _normalize_title_key(term)
    variants = {cleaned}
    if "-" in cleaned:
        variants.add(cleaned.replace("-", " "))
    if " " in cleaned:
        variants.add(cleaned.replace(" ", "-"))
    return {item for item in variants if item}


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


def _retry_after_seconds(exc: Exception, default: float = 2.0) -> float:
    if isinstance(exc, error.HTTPError):
        retry_after = exc.headers.get("Retry-After") if getattr(exc, "headers", None) else None
        if retry_after:
            try:
                return max(1.0, float(retry_after))
            except ValueError:
                pass
    return default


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


def _looks_like_pdf(payload: bytes) -> bool:
    return payload[:1024].lstrip().startswith(b"%PDF-")


def _path_looks_like_pdf(path: Path) -> bool:
    try:
        with path.open("rb") as handle:
            return _looks_like_pdf(handle.read(1024))
    except Exception:
        return False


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


def _normalize_plan_year_window(
    plan: SearchPlan,
    *,
    progress: Callable[[str], None] | None = None,
) -> SearchPlan:
    current_year = int(time.localtime().tm_year)
    year_from = int(plan.year_from)
    year_to = int(plan.year_to)
    changed = False

    if year_to < current_year:
        year_to = current_year
        changed = True

    if year_from > year_to:
        year_from = year_to
        changed = True

    if changed:
        _log(
            progress,
            f"[retrieve] year window auto-corrected to {year_from}-{year_to}",
        )
        return SearchPlan(
            topic_terms=list(plan.topic_terms),
            task_terms=list(plan.task_terms),
            method_terms=list(plan.method_terms),
            exclusion_terms=list(plan.exclusion_terms),
            reading_questions=list(plan.reading_questions),
            source_queries=list(plan.source_queries),
            year_from=year_from,
            year_to=year_to,
            max_items=int(plan.max_items),
        )
    return plan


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


def _springer_query_candidates(plan: SearchPlan, base_query: str) -> list[str]:
    groups = _term_groups(plan)
    topic_terms = groups[0] if len(groups) >= 1 else []
    task_terms = groups[1] if len(groups) >= 2 else []
    method_terms = groups[2] if len(groups) >= 3 else []

    candidates: list[str] = []

    def _add(query: str) -> None:
        cleaned = _normalize_space(query)
        if cleaned and cleaned not in candidates:
            candidates.append(cleaned)

    _add(base_query)
    _add(" ".join(topic_terms[:2] + task_terms[:2] + method_terms[:1]))
    _add(" ".join(topic_terms[:2] + task_terms[:1] + method_terms[:1]))
    _add(" ".join(topic_terms[:2] + task_terms[:1]))
    _add(" ".join(topic_terms[:2] + method_terms[:1]))
    return candidates


def _arxiv_search_query(plan: SearchPlan) -> str:
    clauses: list[str] = []
    for group in _term_groups(plan):
        group_expr = " OR ".join(f'all:"{item}"' for item in group)
        clauses.append(f"({group_expr})")
    query = " AND ".join(clauses)
    for term in plan.exclusion_terms[:8]:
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


def _count_term_hits(text: str, terms: list[str]) -> int:
    normalized = _normalize_title_key(text)
    if not normalized:
        return 0

    hits = 0
    seen: set[str] = set()
    for term in terms:
        cleaned = _normalize_title_key(term)
        if not cleaned or cleaned in seen:
            continue
        if any(variant in normalized for variant in _text_variants(cleaned)):
            hits += 1
            seen.add(cleaned)
    return hits


def _springer_document_url_from_identifier(identifier: str, doi: str = "") -> str:
    cleaned = _normalize_space(identifier)
    clean_doi = _normalize_space(doi)

    if cleaned.startswith("http://") or cleaned.startswith("https://"):
        return cleaned
    if cleaned.lower().startswith("doi:"):
        cleaned = cleaned.split(":", 1)[1].strip()
    if clean_doi:
        return f"https://link.springer.com/article/{clean_doi}"
    if cleaned:
        return f"https://link.springer.com/article/{cleaned.lstrip('/')}"
    return ""


def _enrich_springer_record_from_detail(
    record: dict,
    *,
    progress: Callable[[str], None] | None = None,
) -> dict:
    if _normalize_space(record.get("source", "")).lower() != "springer":
        return record
    if _normalize_space(record.get("pdf_url", "")):
        return record

    enriched = dict(record)
    document_url = _normalize_space(enriched.get("document_url", ""))
    doi = _normalize_space(enriched.get("doi", ""))

    if not document_url:
        document_url = _springer_document_url_from_identifier(
            _normalize_space(enriched.get("source_id", "")),
            doi=doi,
        )
        enriched["document_url"] = document_url
    if not document_url:
        return enriched

    try:
        page_html = _http_get_text(document_url, headers={"Accept": "text/html,*/*;q=0.8"})
    except Exception as exc:
        _log(progress, f"[retrieve] Springer detail fetch skipped: {type(exc).__name__}: {exc}")
        return enriched

    meta = _meta_tag_map(page_html)
    pdf_url = (
        _first_meta(meta, "citation_pdf_url")
        or _extract_pdf_url_from_html(page_html)
    )
    if pdf_url:
        enriched["pdf_url"] = pdf_url

    if not _normalize_space(enriched.get("abstract", "")):
        abstract = (
            _first_meta(meta, "dc.description")
            or _first_meta(meta, "description")
            or _first_meta(meta, "og:description")
        )
        if abstract:
            enriched["abstract"] = abstract

    return enriched


def _springer_record_is_relevant(record: dict, plan: SearchPlan) -> bool:
    title = _normalize_title_key(record.get("title", ""))
    abstract = _normalize_title_key(record.get("abstract", ""))
    combined = f"{title} {abstract}".strip()

    if not title:
        return False
    if any(re.search(pattern, title) for pattern in SPRINGER_TITLE_BLACKLIST):
        return False
    if _count_term_hits(combined, plan.exclusion_terms[:6]) > 0:
        return False

    topic_hits = _count_term_hits(combined, plan.topic_terms[:6])
    task_hits = _count_term_hits(combined, plan.task_terms[:5])
    method_hits = _count_term_hits(combined, plan.method_terms[:5])
    return topic_hits >= 1 and (task_hits + method_hits) >= 1


def _filter_springer_records(records: list[dict], plan: SearchPlan) -> list[dict]:
    kept: list[dict] = []
    for record in records:
        if _springer_record_is_relevant(record, plan):
            kept.append(record)
    return kept


def _classify_relevance(
    record: dict,
    plan: SearchPlan,
    *,
    require_downloaded_pdf: bool = False,
) -> tuple[str, int, str]:
    title = _normalize_title_key(record.get("title", ""))
    abstract = _normalize_title_key(record.get("abstract", ""))
    combined = f"{title} {abstract}".strip()

    if not title:
        return ("noise", 0, "missing_title")
    if any(re.search(pattern, title) for pattern in SPRINGER_TITLE_BLACKLIST):
        return ("noise", 0, "title_blacklist")
    if require_downloaded_pdf and not bool(record.get("downloaded")):
        return ("noise", 0, "no_downloadable_pdf")

    exclusion_hits = _count_term_hits(combined, plan.exclusion_terms[:6])
    if exclusion_hits > 0:
        return ("noise", 0, "matched_exclusion_terms")

    topic_hits = _count_term_hits(combined, plan.topic_terms[:6])
    task_hits = _count_term_hits(combined, plan.task_terms[:5])
    method_hits = _count_term_hits(combined, plan.method_terms[:5])
    title_topic_hits = _count_term_hits(title, plan.topic_terms[:6])
    title_task_hits = _count_term_hits(title, plan.task_terms[:5])
    title_method_hits = _count_term_hits(title, plan.method_terms[:5])

    score = (
        topic_hits * 3
        + (task_hits + method_hits) * 2
        + title_topic_hits * 2
        + title_task_hits
        + title_method_hits
    )

    if topic_hits == 0:
        return ("noise", score, "no_topic_match")
    if topic_hits >= 2 and task_hits >= 1 and method_hits >= 1:
        return ("high_relevance", score, "topic+task+method")
    if topic_hits >= 1 and (task_hits >= 1 or method_hits >= 1):
        return ("bridge_relevance", score, "topic+task_or_method")
    if topic_hits >= 1:
        return ("weak_relevance", score, "topic_only")
    return ("noise", score, "default_noise")


def _annotate_relevance(record: dict, plan: SearchPlan, *, require_downloaded_pdf: bool = False) -> dict:
    annotated = dict(record)
    label, score, reason = _classify_relevance(
        annotated,
        plan,
        require_downloaded_pdf=require_downloaded_pdf,
    )
    annotated["relevance_label"] = label
    annotated["relevance_score"] = score
    annotated["relevance_reason"] = reason
    return annotated


def _move_noise_pdf(record: dict, noise_dir: Path) -> dict:
    updated = dict(record)
    local_path = _normalize_space(updated.get("local_pdf_path", ""))
    if not local_path:
        updated["noise_removed"] = False
        updated["noise_pdf_path"] = ""
        return updated

    src = Path(local_path)
    if not src.exists():
        updated["noise_removed"] = False
        updated["noise_pdf_path"] = ""
        return updated

    ensure_dir(noise_dir)
    target = noise_dir / src.name
    if target.resolve() != src.resolve():
        counter = 1
        while target.exists():
            target = noise_dir / f"{src.stem}_{counter}{src.suffix}"
            counter += 1
        shutil.move(str(src), str(target))
    else:
        target = src

    updated["noise_removed"] = True
    updated["noise_pdf_path"] = str(target.resolve())
    updated["local_pdf_path"] = ""
    updated["downloaded"] = False
    return updated


def _quarantine_invalid_pdf_files(pdf_dir: Path, noise_dir: Path) -> list[Path]:
    moved: list[Path] = []
    if not pdf_dir.exists():
        return moved

    ensure_dir(noise_dir)
    for src in pdf_dir.glob("*.pdf"):
        if _path_looks_like_pdf(src):
            continue

        target = noise_dir / src.name
        if target.resolve() != src.resolve():
            counter = 1
            while target.exists():
                target = noise_dir / f"{src.stem}_{counter}{src.suffix}"
                counter += 1
            shutil.move(str(src), str(target))
        else:
            target = src
        moved.append(target)
    return moved


def _split_and_cleanup_records(
    rows: list[dict],
    plan: SearchPlan,
    noise_dir: Path,
    *,
    require_downloaded_pdf: bool = False,
) -> tuple[list[dict], list[dict]]:
    kept: list[dict] = []
    noise: list[dict] = []
    for row in rows:
        annotated = _annotate_relevance(row, plan, require_downloaded_pdf=require_downloaded_pdf)
        if annotated.get("relevance_label") == "noise":
            noise.append(_move_noise_pdf(annotated, noise_dir))
        else:
            annotated["noise_removed"] = False
            annotated["noise_pdf_path"] = ""
            kept.append(annotated)
    return kept, noise


def _search_arxiv(plan: SearchPlan, *, limit: int, progress: Callable[[str], None] | None = None) -> list[dict] | None:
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

    xml_text = ""
    last_exc: Exception | None = None
    for attempt in range(1, 4):
        try:
            xml_text = _http_get_text(url, headers={"Accept": "application/atom+xml"})
            break
        except Exception as exc:
            last_exc = exc
            if isinstance(exc, error.HTTPError) and exc.code == 429:
                wait_s = _retry_after_seconds(exc, default=3.0 * attempt)
                _log(progress, f"[retrieve] arXiv rate limited (429), retry {attempt}/3 after {wait_s:.1f}s")
                if attempt < 3:
                    time.sleep(wait_s)
                    continue
            elif attempt < 3:
                _log(progress, f"[retrieve] arXiv transient error retry {attempt}/3: {type(exc).__name__}: {exc}")
                time.sleep(min(4.0, 1.5 * attempt))
                continue
            break

    if not xml_text:
        if last_exc is not None:
            _log(progress, f"[retrieve] arXiv skipped after retries: {type(last_exc).__name__}: {last_exc}")
            return None
        return []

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
    return [f"{SPRINGER_OPENACCESS_API_URL}?{parse.urlencode(params)}"]


def _search_springer_via_api(
    plan: SearchPlan,
    *,
    query_text: str,
    limit: int,
    project_dir: Path | None = None,
    progress: Callable[[str], None] | None = None,
) -> list[dict]:
    records: list[dict] = []
    for candidate_query in _springer_query_candidates(plan, query_text):
        for url in _springer_api_candidates(candidate_query, limit=limit, project_dir=project_dir):
            try:
                _log(progress, f"[retrieve] Springer API query: {candidate_query}")
                data = json.loads(_http_get_text(url, headers={"Accept": "application/json"}))
            except Exception as exc:
                _log(progress, f"[retrieve] Springer API fallback triggered: {type(exc).__name__}: {exc}")
                continue

            batch: list[dict] = []
            for item in data.get("records", []) or []:
                record = _parse_springer_record(item, query_text=candidate_query)
                if not record.get("document_url") and item.get("identifier"):
                    identifier = _normalize_space(item.get("identifier", ""))
                    record["document_url"] = _springer_document_url_from_identifier(identifier, doi=str(record.get("doi", "") or ""))
                if _within_year_window(record, plan):
                    batch.append(record)
            filtered = _filter_springer_records(batch, plan)
            if filtered:
                records.extend(filtered)
                return records[:limit]
    return records[:limit]


def _search_springer_via_html(
    plan: SearchPlan,
    *,
    query_text: str,
    limit: int,
    progress: Callable[[str], None] | None = None,
) -> list[dict]:
    _log(progress, "[retrieve] Springer HTML fallback disabled by default to prioritize correctness over noisy hits.")
    return []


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
    source = _normalize_space(record.get("source", "")).lower() or "paper"
    doi = _normalize_space(record.get("doi", ""))
    record = _enrich_springer_record_from_detail(record) if source == "springer" else dict(record)
    pdf_candidates = [_normalize_space(record.get("pdf_url", ""))]
    if source == "springer" and doi:
        pdf_candidates.append(f"https://link.springer.com/content/pdf/{doi}.pdf")
    pdf_candidates = [item for item in pdf_candidates if item]
    if not pdf_candidates:
        return record

    source_id = _safe_filename(record.get("source_id") or record.get("doi") or record.get("title") or "paper", max_len=48)
    title = _safe_filename(record.get("title") or "paper", max_len=72)
    out_path = pdf_dir / f"{source}_{source_id}_{title}.pdf"

    if out_path.exists() and out_path.stat().st_size > 0 and _path_looks_like_pdf(out_path):
        record["downloaded"] = True
        if not _normalize_space(record.get("pdf_url", "")) and pdf_candidates:
            record["pdf_url"] = pdf_candidates[0]
        record["local_pdf_path"] = str(out_path.resolve())
        return record
    if out_path.exists():
        try:
            out_path.unlink()
        except Exception:
            pass

    payload = b""
    content_type = ""
    selected_pdf_url = ""
    for pdf_url in pdf_candidates:
        try:
            payload, content_type = _http_get_bytes(pdf_url)
        except Exception:
            continue
        if not payload:
            continue
        if not pdf_url.lower().endswith(".pdf") and "pdf" not in content_type.lower():
            continue
        if not _looks_like_pdf(payload):
            continue
        selected_pdf_url = pdf_url
        break
    if not payload:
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
    record["pdf_url"] = selected_pdf_url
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
        "relevance_label",
        "relevance_score",
        "relevance_reason",
        "noise_removed",
        "noise_pdf_path",
    ]
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in fieldnames})


def _read_metadata_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            return [dict(row) for row in csv.DictReader(handle)]
    except Exception:
        return []


def _read_cached_source_rows(metadata_csv_path: Path, batch_dir: Path, sources: set[str]) -> list[dict]:
    cached: list[dict] = []
    seen: set[str] = set()

    def _add_rows(rows: list[dict]) -> None:
        for row in rows:
            source = _normalize_space(row.get("source", "")).lower()
            if source not in sources:
                continue
            identity = _paper_identity(row)
            if identity in seen:
                continue
            seen.add(identity)
            cached.append(row)

    _add_rows(_read_metadata_csv(metadata_csv_path))

    if batch_dir.exists():
        batch_paths = sorted(batch_dir.glob("literature_batch_*.json"), key=lambda item: item.stat().st_mtime, reverse=True)
        for batch_path in batch_paths:
            try:
                data = json.loads(batch_path.read_text(encoding="utf-8"))
            except Exception:
                continue
            _add_rows([dict(item) for item in data.get("items", []) or [] if isinstance(item, dict)])
            if all(any(_normalize_space(row.get("source", "")).lower() == source for row in cached) for source in sources):
                break

    return cached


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
                "relevance_label": row.get("relevance_label", ""),
                "relevance_score": row.get("relevance_score", ""),
                "relevance_reason": row.get("relevance_reason", ""),
                "noise_removed": bool(row.get("noise_removed")),
                "noise_pdf_path": row.get("noise_pdf_path", ""),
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
    plan = _normalize_plan_year_window(plan, progress=progress)
    papers_root = project_dir / "03_papers"
    pdf_dir = papers_root / settings.paper_dirs.get("pdf_dirname", "pdfs")
    metadata_dir = papers_root / settings.paper_dirs.get("metadata_dirname", "metadata")
    ensure_dir(pdf_dir)
    ensure_dir(metadata_dir)

    metadata_csv_path = metadata_dir / "literature_metadata.csv"
    noise_metadata_csv_path = metadata_dir / "literature_noise_metadata.csv"
    registry_path = metadata_dir / "paper_download_registry.json"
    latest_batch_path = metadata_dir / "latest_literature_batch.json"
    batch_dir = metadata_dir / "batches"
    noise_dir = papers_root / "noise_pdfs"
    ensure_dir(batch_dir)

    quarantined_paths = _quarantine_invalid_pdf_files(pdf_dir, noise_dir)
    if quarantined_paths:
        _log(progress, f"[retrieve] quarantined invalid PDF files={len(quarantined_paths)}")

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
    failed_sources: set[str] = set()

    for source in active_sources:
        bucket = next((item for item in plan.source_queries if str(item.source).strip().lower() == source), None)
        if bucket is None:
            bucket = SearchBucket(source=source, query="", rationale="")
        query_text = _source_query_text(plan, bucket)

        if source == "arxiv":
            try:
                records = _search_arxiv(plan, limit=per_source_limit, progress=progress)
                if records is None:
                    failed_sources.add(source)
                    records = []
            except Exception as exc:
                _log(progress, f"[retrieve] arXiv source failed and was skipped: {type(exc).__name__}: {exc}")
                failed_sources.add(source)
                records = []
        else:
            try:
                records = _search_springer(
                    plan,
                    query_text=query_text,
                    limit=per_source_limit,
                    project_dir=project_dir,
                    progress=progress,
                )
            except Exception as exc:
                _log(progress, f"[retrieve] Springer source failed and was skipped: {type(exc).__name__}: {exc}")
                records = []

        _log(progress, f"[retrieve] {source} metadata hits={len(records)}")

        for record in records:
            identity = _paper_identity(record)
            if identity in seen_identity:
                continue
            seen_identity.add(identity)
            gathered.append(record)

        if source == "arxiv":
            time.sleep(3.0)

    if failed_sources:
        cached_rows = _read_cached_source_rows(metadata_csv_path, batch_dir, failed_sources)
        reused_count = 0
        for row in cached_rows:
            identity = _paper_identity(row)
            if identity in seen_identity:
                continue
            seen_identity.add(identity)
            gathered.append(row)
            reused_count += 1
        _log(progress, f"[retrieve] reused cached rows for failed sources={sorted(failed_sources)} | rows={reused_count}")

    candidate_rows, predownload_noise_rows = _split_and_cleanup_records(gathered, plan, noise_dir)
    if predownload_noise_rows:
        _log(progress, f"[retrieve] pre-download noise filtered={len(predownload_noise_rows)}")

    downloaded_rows: list[dict] = []
    for record in candidate_rows[: max(plan.max_items, 1)]:
        downloaded_rows.append(_download_pdf(dict(record), pdf_dir))

    kept_rows, postdownload_noise_rows = _split_and_cleanup_records(
        downloaded_rows,
        plan,
        noise_dir,
        require_downloaded_pdf=True,
    )
    noise_rows = predownload_noise_rows + postdownload_noise_rows

    _write_metadata_csv(metadata_csv_path, kept_rows)
    _write_metadata_csv(noise_metadata_csv_path, noise_rows)
    registry = _build_download_registry(_load_registry(registry_path), kept_rows + noise_rows)
    write_json(registry_path, registry)

    batch_payload = {
        "created_at": timestamp_now(),
        "sources": active_sources,
        "item_count": len(kept_rows),
        "noise_count": len(noise_rows),
        "downloaded_entries": sum(1 for item in kept_rows if item.get("downloaded")),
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
                "relevance_label": item.get("relevance_label", ""),
                "relevance_score": item.get("relevance_score", ""),
                "relevance_reason": item.get("relevance_reason", ""),
            }
            for item in kept_rows
        ],
        "noise_items": [
            {
                "identity": _paper_identity(item),
                "source": item.get("source", ""),
                "source_id": item.get("source_id", ""),
                "title": item.get("title", ""),
                "doi": item.get("doi", ""),
                "year": item.get("year", ""),
                "document_url": item.get("document_url", ""),
                "pdf_url": item.get("pdf_url", ""),
                "noise_pdf_path": item.get("noise_pdf_path", ""),
                "relevance_label": item.get("relevance_label", ""),
                "relevance_score": item.get("relevance_score", ""),
                "relevance_reason": item.get("relevance_reason", ""),
            }
            for item in noise_rows
        ],
    }
    safe_stamp = re.sub(r"[^0-9T]", "-", batch_payload["created_at"])
    write_json(batch_dir / f"literature_batch_{safe_stamp}.json", batch_payload)
    write_json(latest_batch_path, batch_payload)

    return {
        "sources": active_sources,
        "metadata_csv": str(metadata_csv_path),
        "noise_metadata_csv": str(noise_metadata_csv_path),
        "latest_batch_json": str(latest_batch_path),
        "registry_path": str(registry_path),
        "item_count": batch_payload["item_count"],
        "noise_count": batch_payload["noise_count"],
        "downloaded_entries": batch_payload["downloaded_entries"],
        "pdf_dir": str(pdf_dir),
        "noise_pdf_dir": str(noise_dir),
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
