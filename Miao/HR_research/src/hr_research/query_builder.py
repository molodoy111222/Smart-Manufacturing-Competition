from __future__ import annotations

from dataclasses import replace
import json
import re
from typing import Any

from .io_utils import dedupe_keep_order
from .llm_client import OpenAICompatClient
from .models import AgentSettings, ResearchBrief, SearchBucket, SearchPlan


TERM_LIMITS = {
    "topic_terms": 4,
    "task_terms": 4,
    "method_terms": 4,
    "exclusion_terms": 8,
}

BRIEF_KEYWORD_LIMITS = {
    "positive": 8,
    "negative": 8,
}

POSITIVE_KEYWORD_CANONICALS = {
    "intelligent fault diagnosis": "fault diagnosis",
    "cross-working-condition diagnosis": "cross-condition diagnosis",
    "cross working condition diagnosis": "cross-condition diagnosis",
    "target-domain adaptation": "domain adaptation",
    "target domain adaptation": "domain adaptation",
    "vibration signal analysis": "vibration analysis",
    "time-frequency representation": "time-frequency analysis",
    "industrial equipment monitoring": "condition monitoring",
    "mechanical health monitoring": "condition monitoring",
    "predictive maintenance": "condition monitoring",
    "robust diagnosis": "fault diagnosis",
    "generative model": "generative modeling",
}

NEGATIVE_KEYWORD_CANONICALS = {
    "image art generation": "artistic style transfer",
    "neural art": "artistic style transfer",
    "computer vision art": "artistic style transfer",
    "natural image synthesis": "natural image generation",
    "text-to-image generation": "natural image generation",
    "face style transfer": "face generation",
    "portrait generation": "face generation",
    "disease diagnosis": "medical diagnosis",
    "pure signal denoising": "signal denoising",
    "anomaly detection without fault labels": "unlabeled anomaly detection",
    "visual object detection": "object detection",
    "non-industrial applications": "",
}


TASK_KEYWORD_MARKERS = (
    "cross",
    "working condition",
    "operating condition",
    "condition variation",
    "domain adaptation",
    "domain generalization",
    "transfer learning",
    "few-shot",
    "zero-shot",
)

METHOD_KEYWORD_MARKERS = (
    "style transfer",
    "generative",
    "generation",
    "augmentation",
    "feature",
    "semantic",
    "time-frequency",
    "adversarial",
    "alignment",
)


def _ascii_ratio(text: str) -> float:
    if not text:
        return 0.0
    ascii_count = sum(1 for char in text if ord(char) < 128)
    return ascii_count / max(len(text), 1)


def _normalize_term(term: str) -> str:
    cleaned = str(term or "").strip().strip("\"'")
    cleaned = cleaned.replace("\u201c", '"').replace("\u201d", '"')
    cleaned = cleaned.replace("\u2018", "'").replace("\u2019", "'")
    cleaned = cleaned.replace("\u2013", "-").replace("\u2014", "-")
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned.strip()


def _is_ieee_query_term(term: str) -> bool:
    cleaned = _normalize_term(term)
    if not cleaned:
        return False
    if len(cleaned) > 64:
        return False
    if _ascii_ratio(cleaned) < 0.85:
        return False
    if re.search(r"[^\w\s+\-()/]", cleaned):
        return False
    token_count = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9+/_-]*", cleaned))
    if token_count == 0 or token_count > 6:
        return False
    return True


def _compact_keyword_values(
    values: list[str] | tuple[str, ...] | None,
    *,
    max_items: int,
    canonical_map: dict[str, str],
) -> list[str]:
    compacted: list[str] = []
    seen: set[str] = set()
    for value in values or []:
        cleaned = _normalize_term(value)
        if not cleaned:
            continue
        canonical = canonical_map.get(cleaned.lower(), cleaned)
        canonical = _normalize_term(canonical)
        key = canonical.lower()
        if canonical and key not in seen and _is_ieee_query_term(canonical):
            seen.add(key)
            compacted.append(canonical)
    return compacted[:max_items]


def compact_brief_keywords(brief: ResearchBrief) -> ResearchBrief:
    """Collapse verbose generated keyword lists into search-sized buckets."""

    positive = _compact_keyword_values(
        brief.keywords_positive,
        max_items=BRIEF_KEYWORD_LIMITS["positive"],
        canonical_map=POSITIVE_KEYWORD_CANONICALS,
    )
    negative = _compact_keyword_values(
        brief.keywords_negative,
        max_items=BRIEF_KEYWORD_LIMITS["negative"],
        canonical_map=NEGATIVE_KEYWORD_CANONICALS,
    )
    if positive == list(brief.keywords_positive) and negative == list(brief.keywords_negative):
        return brief
    return replace(brief, keywords_positive=positive, keywords_negative=negative)


def _positive_keyword_buckets(keywords: list[str]) -> tuple[list[str], list[str], list[str]]:
    topic_terms: list[str] = []
    task_terms: list[str] = []
    method_terms: list[str] = []

    for term in keywords:
        lowered = term.lower()
        if any(marker in lowered for marker in METHOD_KEYWORD_MARKERS):
            method_terms.append(term)
        elif any(marker in lowered for marker in TASK_KEYWORD_MARKERS):
            task_terms.append(term)
        else:
            topic_terms.append(term)

    return (
        dedupe_keep_order(topic_terms),
        dedupe_keep_order(task_terms),
        dedupe_keep_order(method_terms),
    )


def _sanitize_terms(values: list[str] | tuple[str, ...] | None, max_items: int, fallback: list[str] | None = None) -> list[str]:
    safe_terms: list[str] = []
    for value in values or []:
        cleaned = _normalize_term(value)
        if _is_ieee_query_term(cleaned):
            safe_terms.append(cleaned)
    merged: list[str] = []
    seen: set[str] = set()
    for item in safe_terms + list(fallback or []):
        key = item.lower()
        if key in seen:
            continue
        seen.add(key)
        merged.append(item)
    return merged[:max_items]


def _extract_json_block(text: str) -> dict[str, Any] | None:
    fenced = re.search(r"```json\s*(\{.*?\})\s*```", text, flags=re.S)
    if fenced:
        try:
            return json.loads(fenced.group(1))
        except json.JSONDecodeError:
            return None

    direct = re.search(r"(\{.*\})", text, flags=re.S)
    if direct:
        try:
            return json.loads(direct.group(1))
        except json.JSONDecodeError:
            return None
    return None


def _search_query_from_terms(topic_terms: list[str], task_terms: list[str], method_terms: list[str], exclusion_terms: list[str]) -> str:
    def or_group(terms: list[str]) -> str:
        if not terms:
            return ""
        quoted = [f'"{term}"' if " " in term else term for term in terms]
        return "(" + " OR ".join(quoted) + ")"

    parts: list[str] = []
    topic = or_group(topic_terms)
    control = or_group(task_terms)
    method = or_group(method_terms)

    if topic:
        parts.append(topic)
    if control and method:
        parts.append(f"({control} AND {method})")
    elif control:
        parts.append(control)
    elif method:
        parts.append(method)

    query = " AND ".join(parts)
    if exclusion_terms:
        query = f"{query} NOT {or_group(exclusion_terms)}" if query else f"NOT {or_group(exclusion_terms)}"
    return query


def _fallback_search_plan(
    brief: ResearchBrief,
    settings: AgentSettings,
    current_plan: SearchPlan | None = None,
    feedback_text: str = "",
) -> SearchPlan:
    fallback_topic = [
        "mechanical fault diagnosis",
        "bearing fault",
        "cross-condition diagnosis",
    ]
    fallback_task = [
        "cross-condition diagnosis",
        "domain generalization",
        "operating condition variation",
    ]
    fallback_method = [
        "style transfer",
        "conditional generation",
        "feature alignment",
        "physics-guided generation",
    ]

    topic_candidates = list(current_plan.topic_terms if current_plan else [])
    task_candidates = list(current_plan.task_terms if current_plan else [])
    method_candidates = list(current_plan.method_terms if current_plan else [])
    exclusion_candidates = list(current_plan.exclusion_terms if current_plan else [])

    positive_topic, positive_task, positive_method = _positive_keyword_buckets(brief.keywords_positive)
    topic_candidates.extend(positive_topic)
    task_candidates.extend(positive_task)
    method_candidates.extend(positive_method + brief.candidate_methods[:8])
    exclusion_candidates.extend(brief.keywords_negative[:8])

    if feedback_text:
        feedback_bits = re.split(r"[\n,;，；]+", feedback_text)
        for bit in feedback_bits:
            lowered = bit.lower()
            if any(flag in lowered for flag in ["exclude", "avoid", "without", "排除", "不要"]):
                exclusion_candidates.append(bit)
            elif any(flag in lowered for flag in ["gan", "vae", "diffusion", "film", "cross-attention", "style", "transfer", "physics", "domain"]):
                method_candidates.append(bit)
            else:
                topic_candidates.append(bit)
                task_candidates.append(bit)

    year_matches = re.findall(r"\b(20\d{2})\b", feedback_text or "")
    years = [int(item) for item in year_matches if 2010 <= int(item) <= 2100]

    topic_terms = _sanitize_terms(topic_candidates, TERM_LIMITS["topic_terms"], fallback=fallback_topic)
    task_terms = _sanitize_terms(task_candidates, TERM_LIMITS["task_terms"], fallback=fallback_task)
    method_terms = _sanitize_terms(method_candidates, TERM_LIMITS["method_terms"], fallback=fallback_method)
    exclusion_terms = _sanitize_terms(exclusion_candidates, TERM_LIMITS["exclusion_terms"], fallback=[])

    base_query = _search_query_from_terms(topic_terms, task_terms, method_terms, exclusion_terms)
    source_queries = _build_source_queries(base_query, settings)

    reading_questions = dedupe_keep_order(
        brief.questions_for_agent
        + [
            "Has a closely related problem formulation already been published?",
            "How do recent papers define content, condition, and fault pattern transfer?",
            "Which datasets, metrics, and validation setups are standard?",
            "What novelty gap still remains credible after reviewing the literature?",
            "What is the lightest implementable MVP for code validation?",
        ]
    )

    year_from = min(years) if years else (current_plan.year_from if current_plan else settings.default_year_from)
    year_to = current_plan.year_to if current_plan else settings.default_year_to
    max_items = current_plan.max_items if current_plan else settings.default_max_items

    return SearchPlan(
        topic_terms=topic_terms,
        task_terms=task_terms,
        method_terms=method_terms,
        exclusion_terms=exclusion_terms,
        reading_questions=reading_questions,
        source_queries=source_queries,
        year_from=year_from,
        year_to=year_to,
        max_items=max_items,
    )


def _build_source_queries(base_query: str, settings: AgentSettings) -> list[SearchBucket]:
    source_queries: list[SearchBucket] = []
    for source in settings.default_sources:
        rationale = {
            "ieee": "Legacy source retained for backward compatibility; the active retrieval bridge now targets arXiv and Springer by default.",
            "arxiv": "Runnable source. Use the LLM-shaped term buckets to query arXiv and download openly accessible PDFs directly.",
            "springer": "Runnable source. Prefer Springer pages with accessible PDF links, using the Springer API when an API key is configured.",
            "semantic_scholar": "Planning-only reference at the moment; no runnable Semantic Scholar bridge is implemented yet.",
            "crossref": "Planning-only reference at the moment; no runnable Crossref bridge is implemented yet.",
        }.get(source, "General literature source.")
        source_queries.append(SearchBucket(source=source, query=base_query, rationale=rationale))
    return source_queries


def _llm_prompt_payload(brief: ResearchBrief, current_plan: SearchPlan | None, feedback_text: str) -> str:
    payload = {
        "brief": brief.to_dict(),
        "current_search_plan": current_plan.to_dict() if current_plan else {},
        "user_feedback": feedback_text,
    }
    return json.dumps(payload, ensure_ascii=False)


def _llm_search_plan_terms(
    brief: ResearchBrief,
    settings: AgentSettings,
    client: OpenAICompatClient | None = None,
    current_plan: SearchPlan | None = None,
    feedback_text: str = "",
) -> dict[str, Any] | None:
    if client is None or not client.available:
        return None

    system_prompt = (
        "You generate search term buckets for literature retrieval across arXiv and Springer.\n"
        "The downstream runner reshapes these buckets into source-specific queries, but the base structure is:\n"
        "TOPIC_TERMS AND (CONTROL_TERMS AND METHOD_TERMS)\n\n"
        "Your job is to infer concise English keyword buckets directly from the research brief and optional user feedback.\n"
        "If the input contains long Positive/Negative Keyword lists, merge overlapping synonyms before searching.\n"
        "Do not translate Chinese input word-by-word. Infer professional search language used in papers.\n"
        "Do not output database names, whole sentences, or long natural-language phrases.\n"
        "Every term must be an English search phrase of 1 to 5 words, suitable for academic search queries.\n"
        "Prefer domain-specific phrases that researchers would actually search.\n"
        "Return JSON only with these keys:\n"
        "topic_terms, task_terms, method_terms, exclusion_terms, year_from, year_to.\n\n"
        "Bucket meaning:\n"
        "- topic_terms: object/domain/problem nouns.\n"
        "- task_terms: task setup, scenario, operating condition, transfer setting, validation context.\n"
        "- method_terms: technical methods, modeling assumptions, constraints, representation cues.\n"
        "- exclusion_terms: short phrases that should be excluded.\n\n"
        "Target sizes:\n"
        "- topic_terms: 3 to 4\n"
        "- task_terms: 2 to 4\n"
        "- method_terms: 2 to 4\n"
        "- exclusion_terms: 0 to 8\n"
        "Use only English ASCII-friendly terms."
    )
    user_prompt = _llm_prompt_payload(brief, current_plan, feedback_text)
    try:
        raw = client.chat(system_prompt, user_prompt, temperature=0.1, max_tokens=700)
    except Exception:
        return None

    data = _extract_json_block(raw)
    if not isinstance(data, dict):
        return None
    return data


def _coerce_search_plan(
    data: dict[str, Any],
    brief: ResearchBrief,
    settings: AgentSettings,
    current_plan: SearchPlan | None = None,
) -> SearchPlan | None:
    topic_terms = _sanitize_terms(
        data.get("topic_terms"),
        TERM_LIMITS["topic_terms"],
        fallback=list(current_plan.topic_terms if current_plan else []),
    )
    task_terms = _sanitize_terms(
        data.get("task_terms"),
        TERM_LIMITS["task_terms"],
        fallback=list(current_plan.task_terms if current_plan else []),
    )
    method_terms = _sanitize_terms(
        data.get("method_terms"),
        TERM_LIMITS["method_terms"],
        fallback=list(current_plan.method_terms if current_plan else []),
    )
    exclusion_terms = _sanitize_terms(
        data.get("exclusion_terms"),
        TERM_LIMITS["exclusion_terms"],
        fallback=list(current_plan.exclusion_terms if current_plan else []),
    )

    if not topic_terms or not (task_terms or method_terms):
        return None

    year_from = data.get("year_from", current_plan.year_from if current_plan else settings.default_year_from)
    year_to = data.get("year_to", current_plan.year_to if current_plan else settings.default_year_to)
    max_items = current_plan.max_items if current_plan else settings.default_max_items

    try:
        year_from = int(year_from)
    except Exception:
        year_from = current_plan.year_from if current_plan else settings.default_year_from
    try:
        year_to = int(year_to)
    except Exception:
        year_to = current_plan.year_to if current_plan else settings.default_year_to

    reading_questions = dedupe_keep_order(
        brief.questions_for_agent
        + [
            "Has a closely related problem formulation already been published?",
            "Which papers are the strongest evidence that this idea is or is not novel enough?",
            "What operating-condition transfer setup is used in the most relevant papers?",
            "What representations and constraints appear repeatedly in successful methods?",
            "What is the smallest code prototype that can validate the claim?",
        ]
    )

    base_query = _search_query_from_terms(topic_terms, task_terms, method_terms, exclusion_terms)
    source_queries = _build_source_queries(base_query, settings)

    return SearchPlan(
        topic_terms=topic_terms,
        task_terms=task_terms,
        method_terms=method_terms,
        exclusion_terms=exclusion_terms,
        reading_questions=reading_questions,
        source_queries=source_queries,
        year_from=year_from,
        year_to=year_to,
        max_items=max_items,
    )


def build_search_plan(
    brief: ResearchBrief,
    settings: AgentSettings,
    client: OpenAICompatClient | None = None,
    feedback_text: str = "",
    current_plan: SearchPlan | None = None,
) -> SearchPlan:
    brief = compact_brief_keywords(brief)
    llm_data = _llm_search_plan_terms(
        brief=brief,
        settings=settings,
        client=client,
        current_plan=current_plan,
        feedback_text=feedback_text,
    )
    llm_plan = _coerce_search_plan(llm_data, brief, settings, current_plan=current_plan) if llm_data else None
    if llm_plan is not None:
        return llm_plan
    return _fallback_search_plan(brief, settings, current_plan=current_plan, feedback_text=feedback_text)


def render_search_queries_markdown(plan: SearchPlan) -> str:
    lines = ["# Search Queries", ""]
    lines.append("## Search Buckets")
    lines.append("")
    lines.append(f"- topic_terms: {', '.join(plan.topic_terms) or '(empty)'}")
    lines.append(f"- task_terms: {', '.join(plan.task_terms) or '(empty)'}")
    lines.append(f"- method_terms: {', '.join(plan.method_terms) or '(empty)'}")
    lines.append(f"- exclusion_terms: {', '.join(plan.exclusion_terms) or '(empty)'}")
    lines.append("")
    lines.append("## Query Shape")
    lines.append("")
    lines.append("- base format: `TOPIC_TERMS AND (CONTROL_TERMS AND METHOD_TERMS)`")
    lines.append("- note: source-specific runners will reshape this into arXiv- or Springer-friendly retrieval queries.")
    lines.append("")
    lines.append("## Source Queries")
    lines.append("")
    for bucket in plan.source_queries:
        lines.append(f"### {bucket.source}")
        lines.append("")
        lines.append(f"- rationale: {bucket.rationale}")
        lines.append(f"- query: `{bucket.query}`")
        lines.append("")
    lines.append("## Reading Questions")
    lines.append("")
    for question in plan.reading_questions:
        lines.append(f"- {question}")
    lines.append("")
    return "\n".join(lines)
