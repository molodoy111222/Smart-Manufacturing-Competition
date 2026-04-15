from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .config import load_settings
from .interactive import run_interactive_session
from .intake import parse_research_brief, validate_brief
from .llm_client import OpenAICompatClient
from .project import bootstrap_project
from .query_builder import build_search_plan
from .writing import build_writing_packet


def _configure_stdio() -> None:
    for stream_name in ["stdin", "stdout", "stderr"]:
        stream = getattr(sys, stream_name, None)
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="HR_research project bootstrap CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init-project", help="Create a new research project scaffold")
    init_parser.add_argument("--brief", required=True, type=Path, help="Path to a research brief markdown file")
    init_parser.add_argument("--root", type=Path, default=Path.cwd(), help="HR_research root directory")
    init_parser.add_argument("--config", type=Path, default=None, help="Optional settings YAML path")

    writing_parser = subparsers.add_parser("prepare-writing", help="Build a writing packet from a project")
    writing_parser.add_argument("--project", required=True, type=Path, help="Path to a project directory")
    writing_parser.add_argument("--root", type=Path, default=Path.cwd(), help="HR_research root directory")
    writing_parser.add_argument("--config", type=Path, default=None, help="Optional settings YAML path")

    interactive_parser = subparsers.add_parser("interactive", help="Run interactive terminal research session")
    interactive_parser.add_argument("--root", type=Path, default=Path.cwd(), help="HR_research root directory")
    interactive_parser.add_argument("--brief", type=Path, default=None, help="Optional brief markdown path")
    interactive_parser.add_argument("--project", type=Path, default=None, help="Optional existing project path")
    interactive_parser.add_argument(
        "--fresh",
        action="store_true",
        help="Reset the chat trail, clear post-reading records, keep downloaded/read papers, and restart from the right downstream stage",
    )

    return parser


def cmd_init_project(args: argparse.Namespace) -> int:
    root = args.root.resolve()
    settings = load_settings(config_path=args.config, root=root)
    client = OpenAICompatClient.from_runtime(root, settings)
    brief = parse_research_brief(args.brief.resolve())
    missing = validate_brief(brief)
    search_plan = build_search_plan(brief, settings, client=client)
    project_dir = bootstrap_project(
        root=root,
        brief=brief,
        search_plan=search_plan,
        settings=settings,
        source_brief_path=args.brief.resolve(),
    )

    print(f"project_dir={project_dir}")
    print(f"project_name={brief.project_name}")
    print(f"domain={brief.domain}")
    print(f"missing_fields={missing if missing else 'none'}")
    print("created_files=normalized_brief, search_plan, interaction_contract, runtime bridge files")
    return 0


def cmd_prepare_writing(args: argparse.Namespace) -> int:
    root = args.root.resolve()
    settings = load_settings(config_path=args.config, root=root)
    client = OpenAICompatClient.from_runtime(root, settings)
    try:
        out_path = build_writing_packet(args.project.resolve(), client=client)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(f"writing_packet={out_path}")
    return 0


def cmd_interactive(args: argparse.Namespace) -> int:
    project_dir = run_interactive_session(
        root=args.root.resolve(),
        brief_path=args.brief.resolve() if args.brief else None,
        project_path=args.project.resolve() if args.project else None,
        fresh=bool(args.fresh),
    )
    print(f"interactive_project={project_dir}")
    return 0


def main() -> int:
    _configure_stdio()
    parser = _build_parser()
    args = parser.parse_args()

    if args.command == "init-project":
        return cmd_init_project(args)
    if args.command == "prepare-writing":
        return cmd_prepare_writing(args)
    if args.command == "interactive":
        return cmd_interactive(args)

    parser.error("Unknown command")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
