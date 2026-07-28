from __future__ import annotations

from typing import Any


class DecisionInputError(ValueError):
    """Raised when a capability cannot be evaluated safely."""


def decide_capability(capability: dict[str, Any]) -> dict[str, Any]:
    required = {
        "id",
        "objective",
        "frequency",
        "procedure_defined",
        "ordered_states",
        "external_action",
        "scheduled",
        "risk",
        "requires_persistent_specialization",
        "temporary_delegation",
    }
    missing = sorted(required - capability.keys())
    if missing:
        raise DecisionInputError(f"missing capability fields: {', '.join(missing)}")

    risk = str(capability["risk"]).lower()
    domain = str(capability.get("domain", "")).lower()
    execution_requested = bool(capability.get("execution_requested"))
    if (
        risk in {"critical", "prohibited"}
        or domain in {"legal_judgment", "medical_judgment"}
        or (domain == "financial" and execution_requested)
    ):
        return {
            "capability_id": capability["id"],
            "primary_component": "human_only",
            "components": ["human_only"],
            "approval": "human_only",
            "rationale": "High-impact execution remains under exclusive human authority.",
            "alternatives_rejected": [
                "automation",
                "specialized_agent",
                "external_tool_execution",
            ],
        }

    components: list[str] = []
    rationale: list[str] = []
    if capability["procedure_defined"] and capability["frequency"] in {
        "recurring",
        "frequent",
    }:
        components.append("skill")
        rationale.append("The work is repeatable and has a defined procedure.")
    elif not capability["procedure_defined"]:
        components.append("knowledge_and_instruction")
        rationale.append("The procedure is not mature enough for automation.")

    if capability["ordered_states"]:
        components.append("workflow")
        rationale.append("Ordered states or handoffs require a workflow.")
    if capability["external_action"]:
        components.append("tool_or_connector")
        rationale.append("External I/O requires a governed tool or connector.")
    if capability["scheduled"]:
        components.append("automation")
        rationale.append("A deterministic schedule or event trigger is required.")
    if capability["temporary_delegation"]:
        components.append("subagent")
        rationale.append("Temporary isolated delegation is justified.")
    if capability["requires_persistent_specialization"]:
        components.append("specialized_agent")
        rationale.append("Persistent specialization across capabilities is required.")

    if not components:
        components.append("human_process")
        rationale.append("No repeatable or tool-supported implementation is justified.")

    primary = components[0]
    return {
        "capability_id": capability["id"],
        "primary_component": primary,
        "components": components,
        "approval": "explicit_approval" if risk in {"high", "critical"} else "review",
        "rationale": " ".join(rationale),
        "alternatives_rejected": (
            ["specialized_agent"]
            if "specialized_agent" not in components
            else ["single_skill_only"]
        ),
    }
