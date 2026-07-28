from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from .validation import validate_generated_system


def _digest_tree(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        digest.update(path.relative_to(root).as_posix().encode("utf-8"))
        digest.update(path.read_bytes())
    return digest.hexdigest()


def run_monthly_review(
    target_system: Path | str, report_path: Path | str
) -> dict[str, Any]:
    target = Path(target_system).resolve()
    report = Path(report_path).resolve()
    try:
        report.relative_to(target)
        raise ValueError("monthly review output must remain outside the target system")
    except ValueError as error:
        if str(error).startswith("monthly review output"):
            raise

    before = _digest_tree(target)
    issues = validate_generated_system(target)
    report.parent.mkdir(parents=True, exist_ok=True)
    status = "No blocking structural findings." if not issues else "\n".join(
        f"- {issue}" for issue in issues
    )
    report.write_text(
        f"""# Monthly Cognitive-System Review

## Mode

Strict read-only review of the governed target.

## Structural findings

{status}

## Decisions

No changes were applied. All material remediation requires human approval.
""",
        encoding="utf-8",
    )
    after = _digest_tree(target)
    return {
        "before_digest": before,
        "after_digest": after,
        "target_unchanged": before == after,
        "issues": issues,
        "report": str(report),
    }
