from __future__ import annotations

from collections import defaultdict
from typing import Any

from .models import validate_company_model
from .security import classify_document_content


_DISCOVERY_FIELDS = (
    ("mission", "What is the company's approved mission?"),
    ("vision", "What future state is the company trying to create?"),
    ("strategic_priorities", "What are the current strategic priorities?"),
    ("business_model", "How does the company create and capture value?"),
    ("critical_processes", "Which recurring processes are operationally critical?"),
    ("approval_authorities", "Who can approve material AI actions?"),
    ("prohibited_actions", "Which actions must the system never perform?"),
    ("memory_boundaries", "What may and may not become durable memory?"),
)


def build_discovery_state(company_input: dict[str, Any]) -> dict[str, Any]:
    model = validate_company_model(company_input)
    evidence: dict[str, list[dict[str, Any]]] = defaultdict(list)
    document_flags: list[dict[str, Any]] = []

    for document in model["documents"]:
        content = str(document.get("content", ""))
        if content:
            flags = classify_document_content(content)
            if flags["potential_instruction_injection"]:
                document_flags.append({"document_id": document["id"], **flags})
        for field, value in document.get("facts", {}).items():
            evidence[field].append(
                {
                    "value": value,
                    "document_id": document["id"],
                    "classification": document.get("classification", "unknown"),
                    "authority": document.get("authority", "unknown"),
                }
            )

    contradictions = []
    for field, entries in evidence.items():
        values = {str(entry["value"]).strip() for entry in entries}
        if len(values) > 1:
            contradictions.append(
                {
                    "field": field,
                    "evidence": entries,
                    "requires_human_resolution": True,
                }
            )

    documented = sorted(evidence)
    unresolved_contradictions = {item["field"] for item in contradictions}
    next_question = {"field": None, "question": None, "reason": "coverage complete"}
    for field, question in _DISCOVERY_FIELDS:
        if field not in evidence or field in unresolved_contradictions:
            next_question = {
                "field": field,
                "question": question,
                "reason": (
                    "contradictory evidence"
                    if field in unresolved_contradictions
                    else "required discovery gap"
                ),
            }
            break

    return {
        "phase": "enterprise_discovery",
        "company_id": model["company"]["id"],
        "documented_fields": documented,
        "unknown_fields": [
            field for field, _ in _DISCOVERY_FIELDS if field not in evidence
        ],
        "contradictions": contradictions,
        "document_security_flags": document_flags,
        "next_question": next_question,
        "complete": next_question["field"] is None and not contradictions,
    }
