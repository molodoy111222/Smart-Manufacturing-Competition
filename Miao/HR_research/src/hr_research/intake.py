from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, Tuple

from .io_utils import split_lines_or_csv
from .models import ResearchBrief
from .simple_yaml import safe_load


FRONT_MATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.S)

SECTION_ALIASES = {
    "project_name": ["project_name", "title", "project", "项目名称", "标题"],
    "domain": ["domain", "field", "研究领域", "领域"],
    "problem_statement": ["problem_statement", "problem", "问题", "研究问题"],
    "initial_idea": ["initial_idea", "idea", "思路", "初步想法"],
    "desired_outcomes": ["desired_outcomes", "goals", "目标", "预期结果"],
    "keywords_positive": ["keywords_positive", "positive_keywords", "正向关键词", "关键词"],
    "keywords_negative": ["keywords_negative", "negative_keywords", "排除关键词"],
    "candidate_methods": ["candidate_methods", "methods", "候选方法"],
    "available_assets": ["available_assets", "assets", "已有资源"],
    "seed_papers": ["seed_papers", "seeds", "种子论文"],
    "preferred_venues": ["preferred_venues", "venues", "目标来源"],
    "evaluation_targets": ["evaluation_targets", "evaluation", "评测目标"],
    "questions_for_agent": ["questions_for_agent", "questions", "希望智能体回答的问题"],
    "writing_goal": ["writing_goal", "paper_goal", "写作目标"],
    "notes": ["notes", "备注", "补充说明"],
}

LIST_FIELDS = {
    "desired_outcomes",
    "keywords_positive",
    "keywords_negative",
    "candidate_methods",
    "available_assets",
    "seed_papers",
    "preferred_venues",
    "evaluation_targets",
    "questions_for_agent",
}


def _parse_front_matter(text: str) -> Tuple[Dict[str, object], str]:
    match = FRONT_MATTER_RE.match(text)
    if not match:
        return {}, text

    meta_text, body = match.groups()
    return safe_load(meta_text) or {}, body


def _parse_sections(text: str) -> Dict[str, str]:
    sections: Dict[str, str] = {}
    current_title = ""
    buffer = []

    for line in text.splitlines():
        if line.startswith("## "):
            if current_title and buffer:
                sections[current_title] = "\n".join(buffer).strip()
            current_title = line[3:].strip().lower()
            buffer = []
            continue
        buffer.append(line)

    if current_title and buffer:
        sections[current_title] = "\n".join(buffer).strip()

    return sections


def _pick_value(meta: Dict[str, object], sections: Dict[str, str], canonical_key: str) -> object:
    for alias in SECTION_ALIASES[canonical_key]:
        if alias in meta:
            return meta[alias]

    aliases = [alias.lower() for alias in SECTION_ALIASES[canonical_key]]
    for title, value in sections.items():
        if title in aliases:
            return value
    return ""


def _build_brief(meta: Dict[str, object], sections: Dict[str, str], body: str) -> ResearchBrief:
    data: Dict[str, object] = {}
    for key in SECTION_ALIASES:
        data[key] = _pick_value(meta, sections, key)

    if not data["initial_idea"]:
        data["initial_idea"] = body.strip()

    if not data["project_name"]:
        seed = str(data.get("domain") or data.get("problem_statement") or "research-project").strip()
        data["project_name"] = seed[:48]

    for key in LIST_FIELDS:
        data[key] = split_lines_or_csv(data.get(key))

    return ResearchBrief(
        project_name=str(data.get("project_name", "")).strip(),
        domain=str(data.get("domain", "")).strip(),
        problem_statement=str(data.get("problem_statement", "")).strip(),
        initial_idea=str(data.get("initial_idea", "")).strip(),
        desired_outcomes=list(data.get("desired_outcomes", [])),
        keywords_positive=list(data.get("keywords_positive", [])),
        keywords_negative=list(data.get("keywords_negative", [])),
        candidate_methods=list(data.get("candidate_methods", [])),
        available_assets=list(data.get("available_assets", [])),
        seed_papers=list(data.get("seed_papers", [])),
        preferred_venues=list(data.get("preferred_venues", [])),
        evaluation_targets=list(data.get("evaluation_targets", [])),
        questions_for_agent=list(data.get("questions_for_agent", [])),
        writing_goal=str(data.get("writing_goal", "")).strip(),
        notes=str(data.get("notes", "")).strip(),
    )


def parse_research_brief(path: Path) -> ResearchBrief:
    text = path.read_text(encoding="utf-8")
    meta, body = _parse_front_matter(text)
    sections = _parse_sections(body)
    return _build_brief(meta, sections, body)


def validate_brief(brief: ResearchBrief) -> list[str]:
    missing = []
    if not brief.domain:
        missing.append("domain")
    if not brief.problem_statement:
        missing.append("problem_statement")
    if not brief.initial_idea:
        missing.append("initial_idea")
    if not brief.desired_outcomes:
        missing.append("desired_outcomes")
    return missing
