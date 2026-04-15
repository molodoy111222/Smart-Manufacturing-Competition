from __future__ import annotations

from pathlib import Path

from .models import AgentSettings, ExternalToolPaths
from .simple_yaml import safe_load


def load_settings(config_path: Path | None = None, root: Path | None = None) -> AgentSettings:
    base_root = root or Path.cwd()
    cfg_path = config_path or (base_root / "configs" / "default_agent.yaml")

    if not cfg_path.exists():
        return AgentSettings()

    data = safe_load(cfg_path.read_text(encoding="utf-8")) or {}
    external = data.get("external_tools", {}) or {}
    llm = data.get("llm", {}) or {}

    return AgentSettings(
        projects_dirname=str(data.get("projects_dirname", "projects")),
        default_year_from=int(data.get("default_year_from", 2023)),
        default_year_to=int(data.get("default_year_to", 2026)),
        default_max_items=int(data.get("default_max_items", 40)),
        default_sources=list(data.get("default_sources", ["arxiv", "springer"])),
        external_tools=ExternalToolPaths(
            ieee_pipeline=str(external.get("ieee_pipeline", "")),
            ieee_config=str(external.get("ieee_config", "")),
            mineru_convert=str(external.get("mineru_convert", "")),
        ),
        llm_base_url=str(llm.get("base_url", "https://api.siliconflow.cn/v1")),
        llm_model=str(llm.get("model", "Pro/deepseek-ai/DeepSeek-V3.2")),
        llm_timeout_s=int(llm.get("timeout_s", 180)),
        paper_dirs=dict(
            data.get(
                "paper_dirs",
                {
                    "pdf_dirname": "pdfs",
                    "metadata_dirname": "metadata",
                    "parsed_dirname": "parsed_markdown",
                },
            )
        ),
    )
