from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Dict, List


@dataclass
class ResearchBrief:
    project_name: str
    domain: str
    problem_statement: str
    initial_idea: str
    desired_outcomes: List[str] = field(default_factory=list)
    keywords_positive: List[str] = field(default_factory=list)
    keywords_negative: List[str] = field(default_factory=list)
    candidate_methods: List[str] = field(default_factory=list)
    available_assets: List[str] = field(default_factory=list)
    seed_papers: List[str] = field(default_factory=list)
    preferred_venues: List[str] = field(default_factory=list)
    evaluation_targets: List[str] = field(default_factory=list)
    questions_for_agent: List[str] = field(default_factory=list)
    writing_goal: str = ""
    notes: str = ""

    def to_dict(self) -> Dict[str, object]:
        return asdict(self)


@dataclass
class SearchBucket:
    source: str
    query: str
    rationale: str

    def to_dict(self) -> Dict[str, str]:
        return asdict(self)


@dataclass
class SearchPlan:
    topic_terms: List[str] = field(default_factory=list)
    task_terms: List[str] = field(default_factory=list)
    method_terms: List[str] = field(default_factory=list)
    exclusion_terms: List[str] = field(default_factory=list)
    reading_questions: List[str] = field(default_factory=list)
    source_queries: List[SearchBucket] = field(default_factory=list)
    year_from: int = 2023
    year_to: int = 2026
    max_items: int = 40

    def to_dict(self) -> Dict[str, object]:
        data = asdict(self)
        data["source_queries"] = [item.to_dict() for item in self.source_queries]
        return data


@dataclass
class InteractionRound:
    name: str
    goal: str
    user_should_provide: List[str] = field(default_factory=list)
    agent_should_deliver: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, object]:
        return asdict(self)


@dataclass
class ExternalToolPaths:
    ieee_pipeline: str = ""
    ieee_config: str = ""
    mineru_convert: str = ""

    def to_dict(self) -> Dict[str, str]:
        return asdict(self)


@dataclass
class AgentSettings:
    projects_dirname: str = "projects"
    default_year_from: int = 2023
    default_year_to: int = 2026
    default_max_items: int = 40
    default_sources: List[str] = field(default_factory=lambda: ["arxiv", "springer"])
    external_tools: ExternalToolPaths = field(default_factory=ExternalToolPaths)
    llm_base_url: str = "https://api.siliconflow.cn/v1"
    llm_model: str = "Pro/deepseek-ai/DeepSeek-V3.2"
    llm_timeout_s: int = 180
    paper_dirs: Dict[str, str] = field(
        default_factory=lambda: {
            "pdf_dirname": "pdfs",
            "metadata_dirname": "metadata",
            "parsed_dirname": "parsed_markdown",
        }
    )

    def to_dict(self) -> Dict[str, object]:
        data = asdict(self)
        data["external_tools"] = self.external_tools.to_dict()
        return data


@dataclass
class ProjectManifest:
    project_slug: str
    project_dir: str
    created_at: str
    brief: Dict[str, object]
    search_plan: Dict[str, object]
    stage_status: Dict[str, str]
    settings: Dict[str, object]

    def to_dict(self) -> Dict[str, object]:
        return asdict(self)
