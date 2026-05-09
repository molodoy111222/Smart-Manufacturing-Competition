from __future__ import annotations

import re
from pathlib import Path
from typing import Callable

from .io_utils import ensure_dir, write_text
from .llm_client import OpenAICompatClient
from .project import load_project_manifest


DIRECT_BODY_CHAR_LIMIT = 18000
CHUNK_TARGET_CHARS = 9000
CHUNK_HARD_LIMIT = 11000
ASSESSMENT_CARD_CHAR_LIMIT = 1600
ASSESSMENT_BATCH_CHAR_LIMIT = 12000
REQUIRED_NOTE_SECTIONS = [
    "Citation",
    "Read Coverage",
    "Problem",
    "Method",
    "Key Contributions",
    "Data / Experimental Setup",
    "Useful Ideas For Our Project",
    "Limitations",
]


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _paper_group_key(parsed_dir: Path, path: Path) -> Path:
    relative = path.relative_to(parsed_dir)
    parts = relative.parts
    if not parts:
        return path.parent
    if len(parts) >= 2 and parts[0] == parts[1]:
        return Path(parts[0])
    return Path(parts[0])


def _paper_source_label(parsed_dir: Path, path: Path) -> str:
    return path.relative_to(parsed_dir).as_posix()


def _select_primary_parsed_files(parsed_dir: Path) -> tuple[list[Path], int]:
    candidates = sorted(
        [path for path in parsed_dir.rglob("*") if path.is_file() and path.suffix.lower() in {".md", ".txt"}]
    )
    if not candidates:
        return [], 0

    grouped: dict[Path, list[Path]] = {}
    for path in candidates:
        grouped.setdefault(_paper_group_key(parsed_dir, path), []).append(path)

    selected: list[Path] = []
    for _, files in sorted(grouped.items(), key=lambda item: str(item[0])):
        full_candidates = [path for path in files if path.stem.lower() == "full"]
        if full_candidates:
            selected.append(sorted(full_candidates, key=lambda item: str(item.relative_to(parsed_dir)))[0])
            continue

        # Fallback: keep the largest parsed text in the folder as the primary paper body.
        largest = max(files, key=lambda path: path.stat().st_size if path.exists() else 0)
        selected.append(largest)

    # Also handle rare top-level files not grouped as expected.
    selected = sorted(set(selected))
    return selected, len(candidates)


def _first_heading(text: str, fallback: str) -> str:
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("#"):
            return re.sub(r"^#+\s*", "", line).strip()
        if 6 <= len(line) <= 120:
            return line
    return fallback


def _normalize_paper_text(text: str) -> str:
    cleaned = text.replace("\x00", " ")
    cleaned = re.sub(r"[ \t]+", " ", cleaned)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def _cut_before_references(text: str) -> str:
    pattern = re.compile(
        r"(?im)^[ \t]*#*\s*(?:[ivxlcdm\d$().\-]+\s+)?(references|acknowledgment[s]?|acknowledgement[s]?|appendix)\s*$"
    )
    candidates = [match.start() for match in pattern.finditer(text) if match.start() > 2000]
    if candidates:
        return text[: min(candidates)].strip()
    return text.strip()


def _normalize_heading(text: str) -> str:
    lowered = text.lower().strip()
    lowered = re.sub(r"^#+\s*", "", lowered)
    lowered = re.sub(r"^[ivxlcdm\d]+[\s.\-:)]*", "", lowered)
    lowered = re.sub(r"[^a-z0-9\s]", " ", lowered)
    lowered = re.sub(r"\s+", " ", lowered)
    return lowered.strip()


def _extract_heading_blocks(text: str) -> list[tuple[str, str]]:
    cleaned = _cut_before_references(_normalize_paper_text(text))
    blocks: list[tuple[str, str]] = []
    current_heading = "front_matter"
    current_lines: list[str] = []

    for line in cleaned.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            content = "\n".join(current_lines).strip()
            if content:
                blocks.append((current_heading, content))
            current_heading = re.sub(r"^#+\s*", "", stripped).strip() or "untitled_section"
            current_lines = []
            continue
        current_lines.append(line)

    content = "\n".join(current_lines).strip()
    if content:
        blocks.append((current_heading, content))
    return blocks


def _find_block_content(blocks: list[tuple[str, str]], markers: list[str]) -> str:
    for heading, content in blocks:
        normalized = _normalize_heading(heading)
        if any(marker in normalized for marker in markers):
            return content.strip()
    return ""


def _extract_abstract(text: str, blocks: list[tuple[str, str]]) -> str:
    for _, content in blocks[:3]:
        match = re.search(
            r"(?is)\babstract\b\s*[-—:]?\s*(.+?)(?=\bkeywords\b\s*[-—:]|\n\s*#\s*[ivxlcdm\d.\- ]*introduction\b|\n\s*#)",
            content,
        )
        if match:
            return match.group(1).strip()

    return _find_block_content(blocks, ["abstract", "summary"])


def _trim_section(text: str, limit: int) -> str:
    cleaned = _normalize_paper_text(text)
    return cleaned[:limit].strip()


def _window_around_markers(text: str, markers: list[str], max_chars: int) -> str:
    lowered = text.lower()
    for marker in markers:
        idx = lowered.find(marker)
        if idx != -1:
            start = max(0, idx - 250)
            return text[start : start + max_chars].strip()
    return ""


def _canonical_section_name(heading: str, index: int) -> str:
    normalized = _normalize_heading(heading)
    if index == 0 and len(heading.strip()) >= 12:
        return "Title and Abstract"
    section_specs = [
        ("Abstract", ["abstract", "summary"]),
        ("Introduction", ["introduction", "background"]),
        ("Background", ["few shot learning", "theoretical background", "preliminar", "background knowledge"]),
        ("Related Work", ["related work", "literature review"]),
        ("Problem Setup", ["problem description", "problem setting", "problem formulation"]),
        (
            "Method",
            [
                "method",
                "methodology",
                "proposed method",
                "proposed approach",
                "approach",
                "framework",
                "model",
                "algorithm",
                "implementing deep learning model",
                "model architecture",
            ],
        ),
        ("Dataset", ["dataset", "data set", "data description", "prepared dataset"]),
        ("Preprocessing", ["data preprocessing", "preprocess", "histogram equalization", "gamma correction"]),
        ("Data Augmentation", ["data augmentation", "augmentation"]),
        ("Baselines", ["competitor", "baseline", "comparison method"]),
        (
            "Experiments",
            [
                "experiment",
                "experimental result",
                "results",
                "evaluation",
                "case study",
                "validation",
                "ablation",
                "feature visualization",
                "confusion matrix",
                "adaptability",
                "robustness",
            ],
        ),
        ("Discussion", ["discussion"]),
        ("Conclusion", ["conclusion", "conclusions"]),
    ]
    for label, markers in section_specs:
        if any(marker in normalized for marker in markers):
            return label
    cleaned_heading = re.sub(r"^#+\s*", "", heading).strip()
    return cleaned_heading[:80] if cleaned_heading else "Untitled Section"


def _summarize_detected_sections(cleaned: str, blocks: list[tuple[str, str]]) -> list[str]:
    detected: list[str] = []
    if _extract_abstract(cleaned, blocks):
        detected.append("Abstract")
    for index, (heading, _) in enumerate(blocks[1:], 1):
        label = _canonical_section_name(heading, index)
        if label not in detected:
            detected.append(label)
    return detected


def _split_large_section(display_heading: str, content: str) -> list[str]:
    prefix = f"## {display_heading}\n"
    block = prefix + content.strip()
    if len(block) <= CHUNK_HARD_LIMIT:
        return [block]

    paragraphs = [part.strip() for part in re.split(r"\n\s*\n", content) if part.strip()]
    if len(paragraphs) <= 1:
        paragraphs = [part.strip() for part in content.splitlines() if part.strip()]

    pieces: list[str] = []
    current = ""
    for paragraph in paragraphs:
        candidate = f"{current}\n\n{paragraph}".strip() if current else paragraph
        if len(prefix) + len(candidate) <= CHUNK_HARD_LIMIT or not current:
            current = candidate
            continue
        pieces.append(prefix + current)
        current = paragraph

    if current:
        pieces.append(prefix + current)

    if not pieces:
        pieces = [block]

    final_pieces: list[str] = []
    for piece in pieces:
        if len(piece) <= CHUNK_HARD_LIMIT:
            final_pieces.append(piece)
            continue
        body = piece[len(prefix) :]
        step = max(2000, CHUNK_HARD_LIMIT - len(prefix) - 200)
        for start in range(0, len(body), step):
            final_pieces.append(prefix + body[start : start + step].strip())
    return [piece.strip() for piece in final_pieces if piece.strip()]


def _render_body_units(text: str) -> tuple[str, list[str], list[tuple[list[str], str]]]:
    cleaned = _cut_before_references(_normalize_paper_text(text))
    blocks = _extract_heading_blocks(cleaned)
    if not cleaned.strip():
        return "", [], []

    section_names = _summarize_detected_sections(cleaned, blocks)
    units: list[tuple[list[str], str]] = []
    for index, (heading, content) in enumerate(blocks):
        normalized_content = content.strip()
        if not normalized_content:
            continue
        section_label = _canonical_section_name(heading, index)
        if index == 0:
            display_heading = "Title and Abstract"
            rendered_content = f"Paper title: {heading.strip()}\n\n{normalized_content}"
        else:
            display_heading = heading.strip() or section_label
            rendered_content = normalized_content
        pieces = _split_large_section(display_heading, rendered_content)
        for piece in pieces:
            units.append(([section_label], piece))

    if not units:
        body_text = cleaned.strip()
        return body_text, section_names, [(["Body"], body_text[:CHUNK_HARD_LIMIT])]

    body_text = "\n\n".join(piece for _, piece in units).strip()
    return body_text, section_names, units


def _chunk_body_units(units: list[tuple[list[str], str]]) -> list[tuple[list[str], str]]:
    chunks: list[tuple[list[str], str]] = []
    current_sections: list[str] = []
    current_parts: list[str] = []
    current_length = 0

    for unit_sections, unit_text in units:
        projected = current_length + len(unit_text) + 2
        if current_parts and projected > CHUNK_TARGET_CHARS:
            chunks.append((current_sections[:], "\n\n".join(current_parts).strip()))
            current_sections = []
            current_parts = []
            current_length = 0

        current_parts.append(unit_text)
        current_length += len(unit_text) + 2
        for label in unit_sections:
            if label not in current_sections:
                current_sections.append(label)

    if current_parts:
        chunks.append((current_sections[:], "\n\n".join(current_parts).strip()))
    return chunks


def _paper_reading_packet(text: str) -> tuple[str, list[str], str, list[tuple[list[str], str]]]:
    body_text, section_names, units = _render_body_units(text)
    if not body_text:
        return "", [], "empty", []
    if len(body_text) <= DIRECT_BODY_CHAR_LIMIT:
        return body_text, section_names, "full_body", [([label for label in section_names], body_text)]
    return body_text, section_names, "chunked_body", _chunk_body_units(units)


def _project_reading_context(project_dir: Path) -> str:
    manifest = load_project_manifest(project_dir) or {}
    brief = manifest.get("brief", {}) or {}
    search_plan = manifest.get("search_plan", {}) or {}

    lines = []
    domain = (brief.get("domain") or "").strip()
    problem = (brief.get("problem_statement") or "").strip()
    idea = (brief.get("initial_idea") or "").strip()
    questions = [str(item).strip() for item in brief.get("questions_for_agent", []) if str(item).strip()]
    topic_terms = [str(item).strip() for item in search_plan.get("topic_terms", []) if str(item).strip()]
    task_terms = [str(item).strip() for item in search_plan.get("task_terms", []) if str(item).strip()]
    method_terms = [str(item).strip() for item in search_plan.get("method_terms", []) if str(item).strip()]

    if domain:
        lines.append(f"Domain: {domain}")
    if problem:
        lines.append(f"Problem statement: {problem}")
    if idea:
        lines.append(f"Initial idea: {idea}")
    if topic_terms:
        lines.append(f"Topic terms: {', '.join(topic_terms[:8])}")
    if task_terms:
        lines.append(f"Task terms: {', '.join(task_terms[:8])}")
    if method_terms:
        lines.append(f"Method terms: {', '.join(method_terms[:8])}")
    if questions:
        lines.append("Open questions:")
        for item in questions[:5]:
            lines.append(f"- {item}")
    return "\n".join(lines).strip() or "No project brief available."


def _strip_wrapping_fence(text: str) -> str:
    stripped = text.strip()
    match = re.match(r"^```[a-zA-Z0-9_-]*\n(.*)\n```$", stripped, flags=re.DOTALL)
    if match:
        return match.group(1).strip()
    return stripped


def _expected_paper_title(text: str, fallback: str) -> str:
    first = _first_heading(text, fallback).strip()
    return re.sub(r"\s+", " ", first)


def _extract_quantitative_hints(text: str, max_items: int = 10) -> list[str]:
    cleaned = _cut_before_references(_normalize_paper_text(text))
    prose = re.sub(r"\n+", " ", cleaned)
    candidates = re.split(r"(?<=[.!?])\s+", prose)
    hints: list[str] = []
    for sentence in candidates:
        candidate = sentence.strip()
        if not candidate or len(candidate) < 20 or len(candidate) > 260:
            continue
        lowered = candidate.lower()
        if not re.search(r"\d", candidate):
            continue
        strong_patterns = [
            r"\d+\s*(?:rpm|khz|hz|db)\b",
            r"(?:accuracy|avg|average|result|results|sampling frequency|sample|samples|train|test|task|tasks)\b",
            r"\d+\s*%",
            r"\d+\s*\\%",
            r"\b(?:snr)\b",
        ]
        if not any(re.search(pattern, lowered) for pattern in strong_patterns):
            continue
        if re.match(r"^(in\s*\[\d+\]|reference\s*\[\d+\])", lowered):
            continue
        if "$$" in candidate or "\\frac" in candidate or "\\sum" in candidate:
            continue
        if re.search(r"shown in\s*\(\d+\)|as shown in\s*\(\d+\)", lowered):
            continue
        if lowered.startswith("fig.") or lowered.startswith("table "):
            continue
        if candidate.count("$") > 4 and not re.search(r"rpm|khz|hz|db|accuracy|sample|train|test", lowered):
            continue
        if re.fullmatch(r"[a-z0-9\s().,%\\-]+", lowered) is None and candidate.count("|") > 2:
            continue
        normalized = re.sub(r"\s+", " ", candidate)
        if normalized not in hints:
            hints.append(normalized)
        if len(hints) >= max_items:
            break
    return hints


def _normalize_match_key(text: str) -> str:
    lowered = text.lower()
    lowered = re.sub(r"[^a-z0-9]+", "", lowered)
    return lowered


def _note_source_file_value(text: str) -> str:
    match = re.search(r"(?im)^[-*]\s*(?:\*\*)?source_file(?:\*\*)?\s*:\s*(.+)$", _strip_wrapping_fence(text))
    return match.group(1).strip() if match else ""


def _note_title_value(text: str) -> str:
    match = re.search(r"(?im)^[-*]\s*(?:\*\*)?title(?:\*\*)?\s*:\s*(.+)$", _strip_wrapping_fence(text))
    return match.group(1).strip() if match else ""


def _note_mentions_quantitative_results(text: str) -> bool:
    stripped = _strip_wrapping_fence(text)
    return bool(re.search(r"(?i)(accuracy|snr|rpm|khz|%\b|>\s*\d)", stripped))


def _note_has_required_sections(text: str) -> bool:
    stripped = _strip_wrapping_fence(text)
    return all(re.search(rf"(?im)^##\s+{re.escape(section)}\s*$", stripped) for section in REQUIRED_NOTE_SECTIONS)


def _note_has_unwanted_assessment_sections(text: str) -> bool:
    stripped = _strip_wrapping_fence(text)
    banned_patterns = [
        r"(?im)^#\s+paper assessment\b",
        r"(?im)^##\s+assessment score\b",
        r"(?im)^##\s+structured notes\b",
        r"(?im)^###\s+summary\b",
        r"(?im)^###\s+critical strengths\b",
        r"(?im)^###\s+limitations\s*&\s*open questions\b",
    ]
    return any(re.search(pattern, stripped) for pattern in banned_patterns)


def _note_has_ambiguous_inference(text: str) -> bool:
    stripped = _strip_wrapping_fence(text)
    patterns = [
        r"(?i)e\.g\.,?\s*\d+\s*-\s*\d+\s+shared classes",
        r"(?i)not specified in chunks",
        r"(?i)likely contain",
        r"(?i)probably",
        r"(?i)may indicate",
    ]
    return any(re.search(pattern, stripped) for pattern in patterns)


def _note_needs_refinement(
    text: str,
    expected_title: str,
    quantitative_hints: list[str],
) -> bool:
    stripped = _strip_wrapping_fence(text)
    if not _note_has_required_sections(stripped):
        return True
    if _note_has_unwanted_assessment_sections(stripped):
        return True
    if _note_has_ambiguous_inference(stripped):
        return True

    title_value = _note_title_value(stripped)
    if expected_title and _normalize_match_key(title_value) != _normalize_match_key(expected_title):
        return True

    if quantitative_hints and any(re.search(r"(?i)(accuracy|%|snr|db)", item) for item in quantitative_hints):
        if not _note_mentions_quantitative_results(stripped):
            return True
    return False


def _repair_note_structure(
    client: OpenAICompatClient,
    draft: str,
    source_label: str,
    project_context: str,
    expected_title: str,
    quantitative_hints: list[str],
) -> str:
    stripped = _strip_wrapping_fence(draft)
    if not _note_needs_refinement(stripped, expected_title, quantitative_hints):
        return stripped

    system = (
        "You are revising a research note card draft into a strict, evidence-grounded markdown schema. "
        "Return plain markdown only, with no code fences. Do not add any assessment scores, novelty scores, or extra headings. "
        "Use exactly this structure: "
        "# Paper Note Card, then ## Citation, ## Read Coverage, ## Problem, ## Method, ## Key Contributions, "
        "## Data / Experimental Setup, ## Useful Ideas For Our Project, ## Limitations. "
        "Inside Citation, use bullet fields exactly: title, source_file, venue, year. "
        "Inside Read Coverage, use bullet fields exactly: mode, sections_seen, evidence_quality. "
        "Use the expected paper title exactly as given. "
        "If venue or year are missing, write 'Evidence incomplete'. "
        "If quantitative evidence hints are available, include the most important reported numbers in Data / Experimental Setup instead of omitting them. "
        "Do not write inferred ranges, guesses, or phrases like 'not specified in chunks'. "
        "Keep only evidence already present in the draft or in the provided evidence hints. Do not invent missing facts."
    )
    hints_block = "\n".join(f"- {item}" for item in quantitative_hints) if quantitative_hints else "- none"
    user = (
        f"Current project context:\n{project_context}\n\n"
        f"Expected exact title: {expected_title or 'unknown'}\n"
        f"Source file: {source_label}\n\n"
        f"Quantitative evidence hints:\n{hints_block}\n\n"
        f"Draft note to normalize:\n{stripped}"
    )
    repaired = _strip_wrapping_fence(
        client.chat(system, user, temperature=0.1, max_tokens=1400, timeout_s=max(client.timeout_s, 180))
    )
    return repaired if not _note_needs_refinement(repaired, expected_title, quantitative_hints) else stripped


def _summarize_chunks_to_note(
    client: OpenAICompatClient,
    source_label: str,
    section_names: list[str],
    read_chunks: list[tuple[list[str], str]],
    project_context: str,
    expected_title: str,
    quantitative_hints: list[str],
    progress: Callable[[str], None] | None = None,
    progress_prefix: str = "",
    title: str = "",
) -> tuple[str, list[str]]:
    chunk_summaries: list[str] = []
    for chunk_idx, (chunk_sections, chunk_text) in enumerate(read_chunks, 1):
        if progress:
            progress(
                f"{progress_prefix}summarizing chunk {chunk_idx}/{len(read_chunks)}: "
                + (", ".join(chunk_sections) if chunk_sections else "unknown")
            )
        try:
            chunk_summary = _llm_chunk_summary(
                client,
                source_label,
                chunk_sections,
                chunk_text,
                chunk_idx,
                len(read_chunks),
            )
        except Exception as chunk_exc:
            if progress:
                progress(
                    f"{progress_prefix}chunk {chunk_idx}/{len(read_chunks)} summary failed ({type(chunk_exc).__name__}), retrying with shorter body"
                )
            try:
                chunk_summary = _llm_chunk_summary(
                    client,
                    source_label,
                    chunk_sections,
                    chunk_text[:6500],
                    chunk_idx,
                    len(read_chunks),
                )
            except Exception as retry_chunk_exc:
                if progress:
                    progress(
                        f"{progress_prefix}chunk {chunk_idx}/{len(read_chunks)} failed again ({type(retry_chunk_exc).__name__}), using fallback chunk summary"
                    )
                chunk_summary = _fallback_chunk_summary(chunk_sections, chunk_text)
        chunk_summaries.append(chunk_summary)

    merge_inputs = chunk_summaries
    if len(chunk_summaries) > 6:
        merge_inputs = _compress_chunk_summaries_for_merge(
            client,
            source_label,
            chunk_summaries,
            progress=progress,
            progress_prefix=progress_prefix,
            title=title,
        )

    if progress:
        label = title or source_label
        progress(f"{progress_prefix}merging {len(merge_inputs)} chunk summaries: {label}")

    note = _llm_note_from_chunk_summaries(
        client,
        source_label,
        section_names,
        merge_inputs,
        project_context,
        expected_title,
        quantitative_hints,
    )
    note = _repair_note_structure(client, note, source_label, project_context, expected_title, quantitative_hints)
    return note, chunk_summaries


def _fallback_note(
    path: Path,
    text: str,
    source_label: str,
    body_text: str,
    section_names: list[str],
    read_mode: str,
) -> str:
    title = _first_heading(text, path.stem)
    snippet = body_text[:2200] if body_text.strip() else _normalize_paper_text(text)[:2200]
    section_line = ", ".join(section_names) if section_names else "fallback window"
    return (
        f"# Paper Note Card\n\n"
        f"## Citation\n\n"
        f"- title: {title}\n"
        f"- source_file: {source_label}\n\n"
        f"## Read Coverage\n\n- mode: {read_mode}\n- sections_seen: {section_line}\n\n"
        f"## Problem\n\n- (auto fallback, please refine manually)\n\n"
        f"## Method\n\n- (auto fallback, please refine manually)\n\n"
        f"## Key Contributions\n\n- {snippet[:700].replace(chr(10), ' ')}\n\n"
        f"## Useful Ideas For Our Project\n\n- review manually from parsed markdown\n\n"
        f"## Limitations\n\n- pending\n"
    )


def _llm_note(
    path: Path,
    text: str,
    client: OpenAICompatClient,
    source_label: str,
    body_text: str,
    section_names: list[str],
    read_mode: str,
    project_context: str,
    expected_title: str,
    quantitative_hints: list[str],
) -> str:
    system = (
        "You are a research reading assistant. Read the provided paper main body carefully and convert it into a concise markdown note card. "
        "The text is the paper body after removing acknowledgments, references, and appendices when detected. "
        "Do not rely only on the abstract: extract method details, datasets, experimental settings, and quantitative results from the body whenever evidence exists. "
        "Return plain markdown only. Do not wrap the answer in code fences. Do not output assessment scores, novelty scores, or extra top-level sections. "
        "Start with '# Paper Note Card'. Then use sections exactly: Citation, Read Coverage, Problem, Method, Key Contributions, Data / Experimental Setup, Useful Ideas For Our Project, Limitations. "
        "Inside Citation, use bullet fields exactly: title, source_file, venue, year. "
        "Inside Read Coverage, use bullet fields exactly: mode, sections_seen, evidence_quality. "
        "If some section is missing in the body text, say that the evidence is incomplete instead of inventing details. "
        "Use the expected paper title exactly as given. Mention concrete dataset names, operating conditions, sample counts, baselines, and best quantitative results when present. "
        "In Data / Experimental Setup, include an explicit bullet for the most important reported quantitative results when evidence exists. "
        "Do not replace exact facts with vague ranges or approximations unless the paper itself does so. "
        "In Useful Ideas For Our Project, do not give generic advice. Explain why each idea is relevant, partially relevant, or weakly relevant to the current project context. "
        "Keep each section concise: one short paragraph or 2-4 bullets."
    )
    hints_block = "\n".join(f"- {item}" for item in quantitative_hints) if quantitative_hints else "- none"
    user = (
        f"Current project context:\n{project_context}\n\n"
        f"Expected exact title: {expected_title}\n"
        f"Source file: {source_label}\n"
        f"Read mode: {read_mode}\n"
        f"Detected sections: {', '.join(section_names) if section_names else 'unknown'}\n\n"
        f"Quantitative evidence hints:\n{hints_block}\n\n"
        f"Paper main body:\n{body_text}"
    )
    draft = _strip_wrapping_fence(client.chat(system, user, temperature=0.2, max_tokens=1400))
    return _repair_note_structure(client, draft, source_label, project_context, expected_title, quantitative_hints)


def _fallback_chunk_summary(chunk_sections: list[str], chunk_text: str) -> str:
    snippet = chunk_text[:1400].replace("\n", " ")
    return (
        f"Sections: {', '.join(chunk_sections) if chunk_sections else 'unknown'}\n"
        f"Grounded evidence snippet: {snippet}"
    )


def _llm_chunk_summary(
    client: OpenAICompatClient,
    source_label: str,
    chunk_sections: list[str],
    chunk_text: str,
    chunk_index: int,
    total_chunks: int,
) -> str:
    system = (
        "You are reading one chunk of a research paper. Produce a grounded markdown chunk summary. "
        "Return plain markdown only, with no code fences. "
        "Use sections exactly: Chunk Coverage, Problem Evidence, Method Evidence, Experimental Evidence, Quantitative Results, Limitations / Caveats. "
        "Only use evidence from the provided chunk. If a category is not present, say evidence not found in this chunk. "
        "Prefer concrete entities such as module names, equations, datasets, conditions, baselines, and reported numbers over vague summaries."
    )
    user = (
        f"Source file: {source_label}\n"
        f"Chunk: {chunk_index}/{total_chunks}\n"
        f"Chunk sections: {', '.join(chunk_sections) if chunk_sections else 'unknown'}\n\n"
        f"Paper body chunk:\n{chunk_text}"
    )
    return _strip_wrapping_fence(client.chat(system, user, temperature=0.2, max_tokens=900))


def _fallback_chunk_batch_summary(batch_summaries: list[str]) -> str:
    parts: list[str] = []
    for idx, summary in enumerate(batch_summaries, 1):
        compact = summary.strip()
        if len(compact) > 1000:
            compact = compact[:1000].rstrip() + "..."
        parts.append(f"### Subsummary {idx}\n{compact}")
    return (
        "## Chunk Coverage\n"
        f"- merged_batch_size: {len(batch_summaries)}\n"
        "- merge_mode: fallback_compaction\n\n"
        + "\n\n".join(parts)
    ).strip()


def _llm_chunk_batch_summary(
    client: OpenAICompatClient,
    source_label: str,
    batch_summaries: list[str],
    batch_index: int,
    total_batches: int,
    merge_round: int,
) -> str:
    system = (
        "You are compressing a small batch of chunk summaries from one research paper into a tighter evidence digest "
        "for a later final note-card merge. Return plain markdown only, with no code fences. "
        "Use sections exactly: Chunk Coverage, Problem Evidence, Method Evidence, Experimental Evidence, "
        "Quantitative Results, Limitations / Caveats. "
        "Do not invent details. Preserve concrete datasets, baselines, operating conditions, and reported numbers."
    )
    user = (
        f"Source file: {source_label}\n"
        f"Merge round: {merge_round}\n"
        f"Batch: {batch_index}/{total_batches}\n\n"
        "Chunk summaries to compress:\n\n"
        + "\n\n---\n\n".join(batch_summaries)
    )
    return _strip_wrapping_fence(
        client.chat(system, user, temperature=0.15, max_tokens=1100, timeout_s=max(client.timeout_s, 180))
    )


def _compress_chunk_summaries_for_merge(
    client: OpenAICompatClient,
    source_label: str,
    chunk_summaries: list[str],
    progress: Callable[[str], None] | None = None,
    progress_prefix: str = "",
    title: str = "",
) -> list[str]:
    current = list(chunk_summaries)
    merge_round = 1
    label = title or source_label
    while len(current) > 4:
        grouped = [current[idx : idx + 4] for idx in range(0, len(current), 4)]
        if progress:
            progress(
                f"{progress_prefix}compressing merge round {merge_round}: "
                f"{len(current)} summaries -> {len(grouped)} grouped summaries: {label}"
            )
        reduced: list[str] = []
        for group_idx, group in enumerate(grouped, 1):
            start_item = (group_idx - 1) * 4 + 1
            end_item = start_item + len(group) - 1
            try:
                if progress:
                    progress(
                        f"{progress_prefix}merge round {merge_round} group {group_idx}/{len(grouped)} "
                        f"covering summaries {start_item}-{end_item}"
                    )
                reduced.append(
                    _llm_chunk_batch_summary(
                        client,
                        source_label,
                        group,
                        batch_index=group_idx,
                        total_batches=len(grouped),
                        merge_round=merge_round,
                    )
                )
            except Exception as exc:
                if progress:
                    progress(
                        f"{progress_prefix}merge round {merge_round} group {group_idx}/{len(grouped)} "
                        f"failed ({type(exc).__name__}), using compact fallback"
                    )
                reduced.append(_fallback_chunk_batch_summary(group))
        current = reduced
        merge_round += 1
    return current


def _llm_note_from_chunk_summaries(
    client: OpenAICompatClient,
    source_label: str,
    section_names: list[str],
    chunk_summaries: list[str],
    project_context: str,
    expected_title: str,
    quantitative_hints: list[str],
) -> str:
    system = (
        "You are a research reading assistant. Merge chunk summaries of a single paper into one concise markdown note card. "
        "Return plain markdown only. Do not wrap the answer in code fences. Do not output assessment scores, novelty scores, or extra top-level sections. "
        "Start with '# Paper Note Card'. Then use sections exactly: Citation, Read Coverage, Problem, Method, Key Contributions, Data / Experimental Setup, Useful Ideas For Our Project, Limitations. "
        "Inside Citation, use bullet fields exactly: title, source_file, venue, year. "
        "Inside Read Coverage, use bullet fields exactly: mode, sections_seen, evidence_quality. "
        "Synthesize across chunks without inventing details. Preserve quantitative findings, dataset/setup details, and method specifics whenever they appear in the chunk summaries. "
        "Use the expected paper title exactly as given. In Data / Experimental Setup, include an explicit bullet for the most important reported quantitative results when evidence exists. "
        "Do not replace exact facts with vague ranges or approximations unless the paper itself does so. "
        "In Useful Ideas For Our Project, do not give generic advice. Explain why each idea is relevant, partially relevant, or weakly relevant to the current project context. "
        "Keep each section concise: one short paragraph or 2-4 bullets."
    )
    hints_block = "\n".join(f"- {item}" for item in quantitative_hints) if quantitative_hints else "- none"
    user = (
        f"Current project context:\n{project_context}\n\n"
        f"Expected exact title: {expected_title}\n"
        f"Source file: {source_label}\n"
        f"Read mode: chunked_body\n"
        f"Detected sections: {', '.join(section_names) if section_names else 'unknown'}\n\n"
        f"Quantitative evidence hints:\n{hints_block}\n\n"
        "Chunk summaries:\n\n"
        + "\n\n---\n\n".join(chunk_summaries)
    )
    draft = _strip_wrapping_fence(
        client.chat(system, user, temperature=0.2, max_tokens=1500, timeout_s=max(client.timeout_s, 180))
    )
    return _repair_note_structure(client, draft, source_label, project_context, expected_title, quantitative_hints)


def _note_card_title(text: str, fallback: str) -> str:
    citation_match = re.search(r"^-\s*(?:\*\*)?title(?:\*\*)?\s*:\s*(.+)$", text, flags=re.MULTILINE)
    if citation_match:
        return citation_match.group(1).strip()
    heading_match = re.search(r"^#\s+Note Card:\s*(.+)$", text, flags=re.MULTILINE)
    if heading_match:
        return heading_match.group(1).strip()
    return _first_heading(text, fallback)


def _slugify_filename_part(text: str, max_len: int = 72) -> str:
    lowered = text.lower().strip()
    lowered = re.sub(r"[^a-z0-9]+", "-", lowered)
    lowered = re.sub(r"-{2,}", "-", lowered).strip("-")
    if not lowered:
        return "paper"
    if len(lowered) <= max_len:
        return lowered
    trimmed = lowered[:max_len].rstrip("-")
    pivot = trimmed.rfind("-")
    if pivot >= max(12, max_len // 2):
        trimmed = trimmed[:pivot].rstrip("-")
    return trimmed or "paper"


def _note_card_filename(idx: int, title: str, paper_key: str, used_names: set[str]) -> str:
    title_slug = _slugify_filename_part(title, max_len=72)
    key_slug = _slugify_filename_part(paper_key.replace("_", "-"), max_len=16)
    candidate = f"{idx:02d}_{title_slug}.md"
    if candidate.lower() not in used_names:
        used_names.add(candidate.lower())
        return candidate

    candidate = f"{idx:02d}_{title_slug}__{key_slug}.md"
    if candidate.lower() not in used_names:
        used_names.add(candidate.lower())
        return candidate

    suffix = 2
    while True:
        candidate = f"{idx:02d}_{title_slug}__{key_slug}_{suffix}.md"
        if candidate.lower() not in used_names:
            used_names.add(candidate.lower())
            return candidate
        suffix += 1


def summarize_parsed_papers(
    project_dir: Path,
    client: OpenAICompatClient | None = None,
    progress: Callable[[str], None] | None = None,
) -> tuple[int, Path]:
    parsed_dir = project_dir / "03_papers" / "parsed_markdown"
    cards_dir = project_dir / "04_reading" / "cards"
    digest_path = project_dir / "04_reading" / "reading_digest.md"

    ensure_dir(cards_dir)
    files, raw_count = _select_primary_parsed_files(parsed_dir)
    digest_lines = ["# Reading Digest", ""]
    project_context = _project_reading_context(project_dir)
    used_note_names = {
        path.name.lower()
        for path in cards_dir.glob("*.md")
        if path.is_file() and not path.name.startswith("_template")
    }
    existing_cards_by_source = _existing_note_cards_by_source(project_dir)

    if progress:
        progress(
            f"[Reading] detected {raw_count} parsed files under {parsed_dir}, selected {len(files)} primary files for reading"
        )

    covered_count = 0
    generated_count = 0
    for idx, path in enumerate(files, 1):
        if progress:
            progress(f"[Reading] {idx}/{len(files)} loading parsed text: {path.name}")
        text = _read_text(path)
        if not text.strip():
            if progress:
                progress(f"[Reading] {idx}/{len(files)} skipped empty file: {path.name}")
            continue

        title = _first_heading(text, path.stem)
        expected_title = _expected_paper_title(text, path.stem)
        source_label = _paper_source_label(parsed_dir, path)
        paper_key = _paper_group_key(parsed_dir, path).as_posix().replace("/", "_")
        existing_note_path = existing_cards_by_source.get(source_label)
        if existing_note_path is not None:
            existing_note = _read_text(existing_note_path)
            if existing_note.strip() and _note_has_required_sections(existing_note):
                if progress:
                    progress(
                        f"[Reading] {idx}/{len(files)} already covered by existing note card: {existing_note_path.name}"
                    )
                digest_lines.append(f"## {title}")
                digest_lines.append("")
                digest_lines.append(f"- source: {source_label}")
                digest_lines.append(f"- note_card: {existing_note_path.name}")
                digest_lines.append("- summary_excerpt:")
                for line in existing_note.strip().splitlines()[:14]:
                    digest_lines.append(f"  {line}")
                digest_lines.append("")
                covered_count += 1
                continue

        body_text, section_names, read_mode, read_chunks = _paper_reading_packet(text)
        quantitative_hints = _extract_quantitative_hints(text)
        if progress:
            coverage = ", ".join(section_names) if section_names else "unknown"
            suffix = f" | mode={read_mode}"
            if read_mode == "chunked_body":
                suffix += f" | chunks={len(read_chunks)}"
            progress(f"[Reading] {idx}/{len(files)} extracted sections: {coverage}{suffix}")
        chunk_summaries: list[str] = []
        if client and client.available:
            try:
                if read_mode == "chunked_body":
                    note, chunk_summaries = _summarize_chunks_to_note(
                        client,
                        source_label,
                        section_names,
                        read_chunks,
                        project_context,
                        expected_title,
                        quantitative_hints,
                        progress=progress,
                        progress_prefix=f"[Reading] {idx}/{len(files)} ",
                        title=title,
                    )
                else:
                    if progress:
                        progress(f"[Reading] {idx}/{len(files)} generating note card with LLM from main body: {title}")
                    note = _llm_note(
                        path,
                        text,
                        client,
                        source_label,
                        body_text,
                        section_names,
                        read_mode,
                        project_context,
                        expected_title,
                        quantitative_hints,
                    )
            except Exception as exc:
                try:
                    if read_mode == "chunked_body":
                        if progress:
                            progress(
                                f"[Reading] {idx}/{len(files)} final chunk merge failed ({type(exc).__name__}), retrying with condensed chunk summaries: {title}"
                            )
                        condensed = [summary[:2500] for summary in chunk_summaries[: min(len(chunk_summaries), 4)]]
                        if not condensed:
                            condensed = [body_text[:2500]]
                        note = _llm_note_from_chunk_summaries(
                            client,
                            source_label,
                            section_names,
                            condensed,
                            project_context,
                            expected_title,
                            quantitative_hints,
                        )
                    else:
                        if progress:
                            progress(
                                f"[Reading] {idx}/{len(files)} primary full-body note generation failed ({type(exc).__name__}), retrying via forced chunked reading: {title}"
                            )
                        _, _, forced_units = _render_body_units(text)
                        forced_chunks = _chunk_body_units(forced_units)
                        note, chunk_summaries = _summarize_chunks_to_note(
                            client,
                            source_label,
                            section_names,
                            forced_chunks if forced_chunks else [([label for label in section_names], body_text[:12000])],
                            project_context,
                            expected_title,
                            quantitative_hints,
                            progress=progress,
                            progress_prefix=f"[Reading] {idx}/{len(files)} fallback ",
                            title=title,
                        )
                except Exception as retry_exc:
                    if progress:
                        progress(
                            f"[Reading] {idx}/{len(files)} LLM note generation failed again ({type(retry_exc).__name__}), using fallback: {title}"
                        )
                    note = _fallback_note(path, text, source_label, body_text, section_names, read_mode)
        else:
            if progress:
                progress(f"[Reading] {idx}/{len(files)} using fallback note generator: {title}")
            note = _fallback_note(path, text, source_label, body_text, section_names, read_mode)

        note_filename = _note_card_filename(idx, expected_title, paper_key, used_note_names)
        note_path = cards_dir / note_filename
        write_text(note_path, note.strip() + "\n")
        existing_cards_by_source[source_label] = note_path
        if progress:
            progress(f"[Reading] {idx}/{len(files)} saved note card: {note_path.name}")
        digest_lines.append(f"## {title}")
        digest_lines.append("")
        digest_lines.append(f"- source: {source_label}")
        digest_lines.append(f"- note_card: {note_path.name}")
        digest_lines.append("- summary_excerpt:")
        for line in note.strip().splitlines()[:14]:
            digest_lines.append(f"  {line}")
        digest_lines.append("")
        covered_count += 1
        generated_count += 1

    write_text(digest_path, "\n".join(digest_lines).strip() + "\n")
    if progress:
        progress(
            f"[Reading] digest written: {digest_path} | covered={covered_count}/{len(files)} | generated_new={generated_count}"
        )
    return covered_count, digest_path


def _heading_section(text: str, heading: str) -> str:
    pattern = rf"^##\s+{re.escape(heading)}\s*$"
    lines = text.splitlines()
    capture = []
    active = False
    for line in lines:
        if re.match(pattern, line.strip(), flags=re.IGNORECASE):
            active = True
            continue
        if active and line.startswith("## "):
            break
        if active:
            capture.append(line)
    return "\n".join(capture).strip()


def _note_card_paths(project_dir: Path) -> list[Path]:
    cards_dir = project_dir / "04_reading" / "cards"
    return sorted(
        [path for path in cards_dir.glob("*.md") if path.is_file() and not path.name.startswith("_template")]
    )


def _citation_field(text: str, field: str) -> str:
    match = re.search(rf"(?im)^[-*]\s*(?:\*\*)?{re.escape(field)}(?:\*\*)?\s*:\s*(.+)$", text)
    return match.group(1).strip() if match else ""


def _primary_parsed_source_labels(project_dir: Path) -> list[str]:
    parsed_dir = project_dir / "03_papers" / "parsed_markdown"
    files, _ = _select_primary_parsed_files(parsed_dir)
    return [_paper_source_label(parsed_dir, path) for path in files]


def _existing_note_cards_by_source(project_dir: Path) -> dict[str, Path]:
    valid_sources = set(_primary_parsed_source_labels(project_dir))
    cards_by_source: dict[str, tuple[tuple[int, int, str], Path]] = {}
    for path in _note_card_paths(project_dir):
        text = _read_text(path)
        source_file = _note_source_file_value(text)
        if not source_file:
            continue
        if valid_sources and source_file not in valid_sources:
            continue
        quality = 1 if _note_has_required_sections(text) else 0
        cleanliness = 0 if _note_has_unwanted_assessment_sections(text) else 1
        score = (quality, cleanliness, path.name.lower())
        current = cards_by_source.get(source_file)
        if current is None or score > current[0]:
            cards_by_source[source_file] = (score, path)
    return {source_file: item[1] for source_file, item in cards_by_source.items()}


def parsed_paper_reading_progress(project_dir: Path) -> dict[str, int | bool | list[str]]:
    primary_sources = _primary_parsed_source_labels(project_dir)
    existing_sources = _existing_note_cards_by_source(project_dir)
    completed_sources = [source for source in primary_sources if source in existing_sources]
    pending_sources = [source for source in primary_sources if source not in existing_sources]
    return {
        "primary_parsed_count": len(primary_sources),
        "completed_primary_count": len(completed_sources),
        "pending_primary_count": len(pending_sources),
        "completed_source_files": completed_sources,
        "pending_source_files": pending_sources,
        "reading_complete": bool(primary_sources) and not pending_sources,
    }


def _note_card_label(index: int) -> str:
    return f"P{index:02d}"


def _note_card_entries(
    project_dir: Path,
    limit_cards: int | None = None,
    limit_chars_per_card: int = 1800,
    start_index: int = 0,
) -> list[dict[str, str]]:
    cards = sorted(_existing_note_cards_by_source(project_dir).values())
    sliced = cards[start_index:]
    if limit_cards is not None and limit_cards >= 0:
        sliced = sliced[:limit_cards]

    entries: list[dict[str, str]] = []
    for index, path in enumerate(sliced, start=start_index + 1):
        text = _read_text(path)
        if not text.strip():
            continue
        title = _note_card_title(text, path.stem)
        source_file = _citation_field(text, "source_file") or "Evidence incomplete"
        venue = _citation_field(text, "venue") or "Evidence incomplete"
        year = _citation_field(text, "year") or "Evidence incomplete"
        label = _note_card_label(index)
        preview = text[:limit_chars_per_card].strip()
        block = "\n".join(
            [
                f"## [{label}] {path.name}",
                f"- title: {title}",
                f"- source_file: {source_file}",
                f"- venue: {venue}",
                f"- year: {year}",
                "",
                preview,
            ]
        ).strip()
        entries.append(
            {
                "label": label,
                "path": path.name,
                "title": title,
                "source_file": source_file,
                "venue": venue,
                "year": year,
                "block": block,
            }
        )
    return entries


def collect_note_card_context(
    project_dir: Path,
    limit_cards: int = 5,
    limit_chars_per_card: int = 1800,
    start_index: int = 0,
) -> str:
    entries = _note_card_entries(
        project_dir,
        limit_cards=limit_cards,
        limit_chars_per_card=limit_chars_per_card,
        start_index=start_index,
    )
    return "\n\n".join(entry["block"] for entry in entries)


def collect_note_card_catalog(project_dir: Path, limit_cards: int | None = None) -> str:
    entries = _note_card_entries(
        project_dir,
        limit_cards=limit_cards,
        limit_chars_per_card=240,
    )
    if not entries:
        return ""

    lines = ["## Local Note Card Catalog", ""]
    for entry in entries:
        lines.append(
            f"- [{entry['label']}] {entry['title']} | source_file={entry['source_file']} | venue={entry['venue']} | year={entry['year']}"
        )
    return "\n".join(lines)


def _scored_note_card_entries(entries: list[dict[str, str]], query: str) -> list[tuple[dict[str, str], int]]:
    scored = [
        (entry, _note_card_retrieval_score(entry, query))
        for entry in entries
    ]
    scored.sort(key=lambda item: (-item[1], item[0]["label"]))
    return scored


def _query_terms_for_note_retrieval(query: str) -> list[str]:
    terms: list[str] = []
    seen: set[str] = set()

    for term in re.findall(r"[A-Za-z0-9_+\-]{2,}", query.lower()):
        if term not in seen:
            seen.add(term)
            terms.append(term)

    for term in re.findall(r"[\u4e00-\u9fff]{2,8}", query):
        if term not in seen:
            seen.add(term)
            terms.append(term)

    return terms


def _note_card_retrieval_score(entry: dict[str, str], query: str) -> int:
    if not query.strip():
        return 0

    haystack = "\n".join(
        [
            entry.get("title", ""),
            entry.get("source_file", ""),
            entry.get("venue", ""),
            entry.get("year", ""),
            entry.get("block", ""),
        ]
    ).lower()
    title = entry.get("title", "").lower()
    source_file = entry.get("source_file", "").lower()

    score = 0
    for term in _query_terms_for_note_retrieval(query):
        lowered = term.lower()
        if lowered in title:
            score += 6
        elif lowered in source_file:
            score += 5
        elif lowered in haystack:
            score += 2
    return score


def collect_relevant_note_card_context(
    project_dir: Path,
    query: str,
    max_cards: int = 12,
    limit_chars_per_card: int = 1100,
) -> str:
    entries = _note_card_entries(
        project_dir,
        limit_cards=None,
        limit_chars_per_card=limit_chars_per_card,
    )
    if not entries:
        return ""

    scored = _scored_note_card_entries(entries, query)

    if any(score > 0 for _, score in scored):
        selected = [entry for entry, score in scored if score > 0][:max_cards]
    else:
        selected = [entry for entry, _ in scored[:max_cards]]

    lines = ["## Focused Note Cards", ""]
    for entry in selected:
        lines.append(entry["block"])
        lines.append("")
    return "\n".join(lines).strip()


def _fit_blocks_to_budget(blocks: list[str], char_budget: int) -> list[str]:
    if char_budget <= 0:
        return []

    fitted: list[str] = []
    used = 0
    for block in blocks:
        clean = block.strip()
        if not clean:
            continue
        extra = len(clean) + (2 if fitted else 0)
        if fitted and used + extra > char_budget:
            break
        if not fitted and extra > char_budget:
            fitted.append(clean[:char_budget].rstrip())
            break
        fitted.append(clean)
        used += extra
    return fitted


def collect_layered_note_card_context(
    project_dir: Path,
    query: str,
    focus_max_cards: int = 16,
    focus_limit_chars_per_card: int = 1200,
    supplemental_max_cards: int = 28,
    supplemental_limit_chars_per_card: int = 380,
    total_char_budget: int = 24000,
) -> str:
    focus_entries = _note_card_entries(
        project_dir,
        limit_cards=None,
        limit_chars_per_card=focus_limit_chars_per_card,
    )
    if not focus_entries:
        return ""

    supplemental_entries = _note_card_entries(
        project_dir,
        limit_cards=None,
        limit_chars_per_card=supplemental_limit_chars_per_card,
    )
    focus_by_label = {entry["label"]: entry for entry in focus_entries}
    supplemental_by_label = {entry["label"]: entry for entry in supplemental_entries}
    ranked = _scored_note_card_entries(focus_entries, query)
    ranked_labels = [entry["label"] for entry, _ in ranked]
    matched_labels = [entry["label"] for entry, score in ranked if score > 0]
    retrieval_mode = "keyword_ranked" if matched_labels else "broad_fallback"

    if matched_labels:
        focus_labels = matched_labels[:focus_max_cards]
        if len(focus_labels) < focus_max_cards:
            for label in ranked_labels:
                if label not in focus_labels:
                    focus_labels.append(label)
                if len(focus_labels) >= focus_max_cards:
                    break
    else:
        focus_labels = ranked_labels[:focus_max_cards]

    supplemental_labels = [
        label for label in ranked_labels
        if label not in focus_labels
    ][:supplemental_max_cards]

    header = "\n".join(
        [
            "## Layered Note Card Context",
            "",
            f"- retrieval_mode: {retrieval_mode}",
            f"- total_note_cards: {len(focus_entries)}",
            f"- focus_cards_selected: {len(focus_labels)}",
            f"- supplemental_cards_selected: {len(supplemental_labels)}",
        ]
    ).strip()

    focus_budget = max(5000, int(total_char_budget * 0.72))
    supplemental_budget = max(2400, total_char_budget - focus_budget)
    focus_blocks = _fit_blocks_to_budget(
        [focus_by_label[label]["block"] for label in focus_labels if label in focus_by_label],
        focus_budget,
    )
    supplemental_blocks = _fit_blocks_to_budget(
        [supplemental_by_label[label]["block"] for label in supplemental_labels if label in supplemental_by_label],
        supplemental_budget,
    )

    sections = [header]
    if focus_blocks:
        sections.append("## Focused Note Cards\n\n" + "\n\n".join(focus_blocks))
    if supplemental_blocks:
        sections.append("## Supplemental Note Cards\n\n" + "\n\n".join(supplemental_blocks))
    return "\n\n".join(section for section in sections if section.strip()).strip()


def _note_card_evidence_index(entries: list[dict[str, str]]) -> str:
    lines = ["## Evidence Used", ""]
    for entry in entries:
        lines.append(
            f"- [{entry['label']}] {entry['title']} | card={entry['path']} | source_file={entry['source_file']}"
        )
    return "\n".join(lines)


def _note_card_batches(
    entries: list[dict[str, str]],
    max_chars: int = ASSESSMENT_BATCH_CHAR_LIMIT,
) -> list[list[dict[str, str]]]:
    batches: list[list[dict[str, str]]] = []
    current: list[dict[str, str]] = []
    current_chars = 0
    for entry in entries:
        block = entry["block"]
        projected = current_chars + len(block) + 2
        if current and projected > max_chars:
            batches.append(current)
            current = []
            current_chars = 0
        current.append(entry)
        current_chars += len(block) + 2
    if current:
        batches.append(current)
    return batches


def _llm_assessment_batch_summary(
    client: OpenAICompatClient,
    brief: dict,
    search_plan: dict,
    batch_entries: list[dict[str, str]],
    batch_idx: int,
    batch_total: int,
) -> str:
    batch_text = "\n\n".join(entry["block"] for entry in batch_entries)
    evidence_list = "\n".join(
        f"- [{entry['label']}] {entry['title']} ({entry['path']})" for entry in batch_entries
    )
    system = (
        "You are summarizing a subset of local paper note cards for a later research assessment. "
        "Use only the provided local evidence. Write concise markdown in Chinese. "
        "Every substantive claim must cite one or more local labels like [P01]. "
        "Do not make field-wide claims. Phrase conclusions as local-batch findings when needed. "
        "Use sections: Batch Coverage, Local Patterns, Signals Relevant To Our Idea, Risks / Missing Evidence."
    )
    user = (
        f"Project brief:\n{brief}\n\n"
        f"Search plan:\n{search_plan}\n\n"
        f"Batch {batch_idx}/{batch_total} evidence list:\n{evidence_list}\n\n"
        f"Batch {batch_idx}/{batch_total} note cards:\n{batch_text}"
    )
    return client.chat(system, user, temperature=0.1, max_tokens=1200).strip()


def _llm_merge_assessment(
    client: OpenAICompatClient,
    brief: dict,
    search_plan: dict,
    entries: list[dict[str, str]],
    batch_summaries: list[str],
) -> str:
    evidence_index = _note_card_evidence_index(entries)
    summaries = "\n\n".join(
        f"### Batch {idx}\n{summary.strip()}" for idx, summary in enumerate(batch_summaries, start=1)
    )
    system = (
        "You are preparing a paper-grounded research assessment from local note-card batch summaries. "
        "Base every claim only on the supplied local evidence. "
        "Do not claim the whole field is settled; phrase conclusions as based on the currently read local note cards. "
        "Every substantive claim must cite one or more local evidence labels like [P01]. "
        "Do not write over-strong phrases such as 'systematically proven' or 'the complete project materials already prove'. "
        "Write concise markdown in Chinese with exactly these sections: "
        "# Paper-Grounded Assessment, ## Coverage Statement, ## Idea Under Review, "
        "## What Local Papers Already Cover, ## Closest Prior Routes, ## Potential Gap, "
        "## Whether The Idea Seems Already Done, ## Potential Assessment, ## Main Risks, "
        "## Recommended Narrowing, ## Evidence Pointers, ## Evidence Used."
    )
    user = (
        f"Project brief:\n{brief}\n\n"
        f"Search plan:\n{search_plan}\n\n"
        f"Current local note-card count: {len(entries)}\n\n"
        f"Batch summaries:\n{summaries}\n\n"
        f"{evidence_index}\n"
    )
    return client.chat(system, user, temperature=0.15, max_tokens=1900).strip()


def _fallback_assessment(project_dir: Path, note_card_context: str) -> str:
    manifest = load_project_manifest(project_dir) or {}
    brief = manifest.get("brief", {}) or {}
    entries = _note_card_entries(project_dir, limit_cards=None, limit_chars_per_card=1200)

    titles = []
    methods = []
    limitations = []
    useful_ideas = []

    for entry in entries:
        path = project_dir / "04_reading" / "cards" / entry["path"]
        text = _read_text(path)
        titles.append(f"[{entry['label']}] {entry['title']}")
        method = _heading_section(text, "Method")
        limitation = _heading_section(text, "Limitations")
        useful = _heading_section(text, "Useful Ideas For Our Project")
        if method:
            methods.append(method.splitlines()[0][:220])
        if limitation:
            limitations.append(limitation.splitlines()[0][:220])
        if useful:
            useful_ideas.append(useful.splitlines()[0][:220])

    lines = [
        "# Paper-Grounded Assessment",
        "",
        "## Coverage Statement",
        "",
        f"- This assessment is based on {len(entries)} local note cards already read in this project.",
        "- This is a conservative fallback summary because the assessment LLM was not used successfully.",
        "- Treat the following claims as local-evidence judgments, not as a final conclusion about the whole field.",
        "",
        "## Idea Under Review",
        "",
        f"- domain: {brief.get('domain', '(missing)')}",
        f"- problem_statement: {brief.get('problem_statement', '(missing)')}",
        f"- initial_idea: {brief.get('initial_idea', '(missing)')}",
        "",
        "## What Local Papers Already Cover",
        "",
    ]

    if titles:
        for title in titles:
            lines.append(f"- nearby paper/topic: {title}")
    else:
        lines.append("- No note cards were found yet.")

    lines.extend(
        [
            "",
            "## Closest Technical Patterns Seen So Far",
            "",
        ]
    )
    if methods:
        for item in methods[:5]:
            lines.append(f"- {item}")
    else:
        lines.append("- Method details are still sparse in the current note cards.")

    lines.extend(
        [
            "",
            "## Preliminary Judgment On Novelty",
            "",
            "- The current idea is likely adjacent to existing work if local papers already combine similar fault objects, operating-condition shifts, and generated-sample methods.",
            "- The strongest novelty is unlikely to come from the phrase itself; it will more likely come from the exact fault representation, constraint design, and evaluation setting.",
            "- Before claiming innovation, compare your intended route against the closest local papers one by one.",
            "",
            "## Potential Research Gap",
            "",
            "- A promising gap is where current papers generate or transfer samples, but do not explicitly preserve fault-frequency structure, operating-condition alignment, or diagnosis utility under cross-condition testing.",
            "- Another useful gap is where related work exists but uses weak evaluation or lacks evidence that generated samples improve downstream diagnosis.",
            "",
            "## Potential Assessment",
            "",
            "- This direction has potential if you can tie sample generation to a measurable diagnostic benefit instead of only visual similarity.",
            "- This direction is weaker if it stays at the metaphor level of style transfer without a rigorous machine-fault interpretation.",
            "",
            "## Main Risks",
            "",
        ]
    )
    if limitations:
        for item in limitations[:5]:
            lines.append(f"- observed limitation from local papers: {item}")
    else:
        lines.append("- The current local evidence base is still thin, so the risk map is incomplete.")

    lines.extend(
        [
            "",
            "## Useful Signals For Our Project",
            "",
        ]
    )
    if useful_ideas:
        for item in useful_ideas[:5]:
            lines.append(f"- {item}")
    else:
        lines.append("- Use the local note cards to identify reusable representations, constraints, and baselines.")

    if note_card_context.strip():
        lines.extend(
            [
                "",
                "## Local Evidence Snapshot",
                "",
                note_card_context[:2400],
                "",
            ]
        )

    if entries:
        lines.extend(["", _note_card_evidence_index(entries), ""])

    return "\n".join(lines).strip() + "\n"


def _finalize_assessment_markdown(assessment: str, entries: list[dict[str, str]]) -> str:
    text = _strip_wrapping_fence(assessment).strip()
    if not text:
        text = "# Paper-Grounded Assessment"

    coverage_block = "\n".join(
        [
            "## Coverage Statement",
            "",
            f"- This assessment is based on {len(entries)} local note cards already read in this project.",
            "- Interpret the following judgments as current local-evidence judgments, not as a final conclusion about the whole field.",
            "- Check substantive claims against the cited local evidence labels when narrowing the research route.",
        ]
    )
    if "## Coverage Statement" not in text:
        if text.startswith("# Paper-Grounded Assessment"):
            text = text.replace("# Paper-Grounded Assessment", "# Paper-Grounded Assessment\n\n" + coverage_block, 1)
        else:
            text = "# Paper-Grounded Assessment\n\n" + coverage_block + "\n\n" + text

    evidence_block = _note_card_evidence_index(entries)
    if "## Evidence Used" not in text:
        text = text.rstrip() + "\n\n" + evidence_block

    replacements = {
        "系统性证实": "基于当前本地已读卡片初步支持",
        "完整项目材料已经证明": "当前本地材料初步支持",
        "完整项目材料": "当前本地材料",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)
    return text.strip() + "\n"


def build_paper_grounded_assessment(
    project_dir: Path,
    client: OpenAICompatClient | None = None,
    progress: Callable[[str], None] | None = None,
) -> Path | None:
    assessment_path = project_dir / "05_synthesis" / "paper_grounded_assessment.md"
    entries = _note_card_entries(
        project_dir,
        limit_cards=None,
        limit_chars_per_card=ASSESSMENT_CARD_CHAR_LIMIT,
    )
    if not entries:
        if progress:
            progress("[Reading] no note cards found, skipped paper-grounded assessment")
        return None

    manifest = load_project_manifest(project_dir) or {}
    brief = manifest.get("brief", {}) or {}
    search_plan = manifest.get("search_plan", {}) or {}
    note_card_context = "\n\n".join(entry["block"] for entry in entries[:6])
    if progress:
        progress(f"[Reading] building paper-grounded assessment from {len(entries)} note cards")

    if client and client.available:
        try:
            batches = _note_card_batches(entries)
            if progress:
                progress(f"[Reading] generating assessment with LLM across {len(batches)} evidence batches")
            batch_summaries: list[str] = []
            for batch_idx, batch in enumerate(batches, start=1):
                if progress:
                    start_label = batch[0]["label"]
                    end_label = batch[-1]["label"]
                    progress(
                        f"[Reading] assessment batch {batch_idx}/{len(batches)} covering {start_label}..{end_label}"
                    )
                batch_summaries.append(
                    _llm_assessment_batch_summary(
                        client,
                        brief,
                        search_plan,
                        batch,
                        batch_idx=batch_idx,
                        batch_total=len(batches),
                    )
                )
            assessment = _llm_merge_assessment(client, brief, search_plan, entries, batch_summaries)
        except Exception as exc:
            if progress:
                progress(
                    f"[Reading] LLM assessment failed ({type(exc).__name__}), using fallback assessment"
                )
            assessment = _fallback_assessment(project_dir, note_card_context)
    else:
        if progress:
            progress("[Reading] using fallback assessment generator")
        assessment = _fallback_assessment(project_dir, note_card_context)

    assessment = _finalize_assessment_markdown(assessment, entries)
    write_text(assessment_path, assessment)
    if progress:
        progress(f"[Reading] assessment written: {assessment_path}")
    return assessment_path
