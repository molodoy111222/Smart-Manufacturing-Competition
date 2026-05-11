from __future__ import annotations

from .models import InteractionRound, ResearchBrief, SearchPlan


def build_stage_status() -> dict[str, str]:
    return {
        "00_intake": "ready",
        "01_scoping": "pending",
        "02_search": "pending",
        "03_papers": "pending",
        "04_reading": "pending",
        "05_synthesis": "pending",
        "06_ideation": "pending",
        "07_code": "pending",
        "08_writing": "pending",
    }


def build_interaction_rounds(brief: ResearchBrief) -> list[InteractionRound]:
    return [
        InteractionRound(
            name="round_01_scope_lock",
            goal="Lock the real research target before broad paper search.",
            user_should_provide=[
                "Which outcome matters most right now",
                "What is definitely out of scope",
                "Any must-keep keywords or venues",
            ],
            agent_should_deliver=[
                "Refined scope statement",
                "Priority keyword buckets",
                "Search plan adjustments",
            ],
        ),
        InteractionRound(
            name="round_02_literature_filter",
            goal="Cut the initial paper pool down to the most useful directions.",
            user_should_provide=[
                "Which directions look promising",
                "Which directions feel wrong or too expensive",
            ],
            agent_should_deliver=[
                "Ranked paper shortlist",
                "Method families",
                "Gap candidates",
            ],
        ),
        InteractionRound(
            name="round_03_direction_choice",
            goal="Turn literature findings into 1 to 3 candidate research routes.",
            user_should_provide=[
                "Preferred level of novelty versus feasibility",
                "Data, compute, or time constraints",
            ],
            agent_should_deliver=[
                "Route comparison",
                "Risk map",
                "Recommended primary route",
            ],
        ),
        InteractionRound(
            name="round_04_code_blueprint",
            goal="Converge from research route to an implementable code plan.",
            user_should_provide=[
                "Preferred implementation complexity",
                "Any framework or language preference",
            ],
            agent_should_deliver=[
                "MVP module graph",
                "Data flow",
                "Evaluation checklist",
            ],
        ),
        InteractionRound(
            name="round_05_writing_handoff",
            goal="Freeze what should later become paper material.",
            user_should_provide=[
                "Final chosen route",
                "Any preferred paper style or target venue",
            ],
            agent_should_deliver=[
                "Writing packet",
                "Contribution framing",
                "Open evidence gaps",
            ],
        ),
    ]


def build_material_requirements_markdown(brief: ResearchBrief) -> str:
    lines = ["# Material Requirements", ""]
    lines.append("## Minimum")
    lines.append("")
    for item in ["domain", "problem_statement", "initial_idea", "desired_outcomes"]:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("## Recommended")
    lines.append("")
    for item in [
        "keywords_positive",
        "keywords_negative",
        "candidate_methods",
        "available_assets",
        "seed_papers",
        "evaluation_targets",
    ]:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("## Current Intake Snapshot")
    lines.append("")
    lines.append(f"- project_name: {brief.project_name}")
    lines.append(f"- domain: {brief.domain or '(missing)'}")
    lines.append(f"- desired_outcomes_count: {len(brief.desired_outcomes)}")
    lines.append(f"- methods_count: {len(brief.candidate_methods)}")
    lines.append("")
    return "\n".join(lines)


def build_interaction_contract_markdown(brief: ResearchBrief, plan: SearchPlan) -> str:
    lines = ["# Interaction Contract", ""]
    lines.append("## Human Responsibilities")
    lines.append("")
    for item in [
        "Provide an intake brief.",
        "Approve or reject major research directions.",
        "Add constraints when the direction becomes clearer.",
    ]:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("## Agent Responsibilities")
    lines.append("")
    for item in [
        "Translate vague ideas into searchable literature questions.",
        "Organize papers into reusable note cards and gap maps.",
        "Propose code blueprints before paper drafting.",
        "Preserve a document trail instead of relying only on chat history.",
    ]:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("## Stage Gate")
    lines.append("")
    lines.append(f"- project: {brief.project_name}")
    lines.append(f"- search window: {plan.year_from} to {plan.year_to}")
    lines.append(f"- max_items_per_round: {plan.max_items}")
    lines.append("")
    lines.append("## Handoff Rule")
    lines.append("")
    lines.append("- `08_writing/writing_packet.md` is the main downstream handoff artifact.")
    lines.append("")
    return "\n".join(lines)


def render_rounds_markdown(rounds: list[InteractionRound]) -> str:
    lines = ["# Planned Interaction Rounds", ""]
    for item in rounds:
        lines.append(f"## {item.name}")
        lines.append("")
        lines.append(f"- goal: {item.goal}")
        lines.append("- user_should_provide:")
        for value in item.user_should_provide:
            lines.append(f"  - {value}")
        lines.append("- agent_should_deliver:")
        for value in item.agent_should_deliver:
            lines.append(f"  - {value}")
        lines.append("")
    return "\n".join(lines)

