from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .models import canonical_digest, validate_company_model
from .security import scan_for_secrets


_REQUIRED_FILES = (
    "README.md",
    "MANIFEST.json",
    "canonical/company-model.json",
    "company/COMPANY_PROFILE.md",
    "capabilities/CAPABILITY_MAP.md",
    "agents/PRIMARY_AGENT.md",
    "memory/MEMORY_POLICY.md",
    "governance/APPROVAL_MATRIX.md",
    "security/SECURITY_POLICY.md",
    "validation/VALIDATION_PLAN.md",
    "continuity/RECOVERY.md",
    "continuity/MONTHLY_REVIEW.md",
    "adapters/codex/AGENTS.md",
    "adapters/codex/adapter-manifest.json",
)


def _content_digest(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        relative = path.relative_to(root).as_posix()
        if relative == "MANIFEST.json":
            continue
        digest.update(relative.encode("utf-8"))
        digest.update(path.read_bytes())
    return digest.hexdigest()


def validate_generated_system(root: Path | str) -> list[str]:
    package = Path(root)
    issues = [
        f"missing required file: {relative}"
        for relative in _REQUIRED_FILES
        if not (package / relative).is_file()
    ]
    if issues:
        return issues
    try:
        model = validate_company_model(
            json.loads(
                (package / "canonical" / "company-model.json").read_text(
                    encoding="utf-8"
                )
            )
        )
        adapter = json.loads(
            (package / "adapters" / "codex" / "adapter-manifest.json").read_text(
                encoding="utf-8"
            )
        )
        manifest = json.loads(
            (package / "MANIFEST.json").read_text(encoding="utf-8")
        )
        if adapter.get("canonical_digest") != canonical_digest(model):
            issues.append("adapter canonical digest does not match")
        if manifest.get("canonical_digest") != canonical_digest(model):
            issues.append("manifest canonical digest does not match")
        if manifest.get("content_digest") != _content_digest(package):
            issues.append("package content digest does not match manifest")
    except (ValueError, json.JSONDecodeError) as error:
        issues.append(f"invalid canonical package: {error}")

    for path in package.rglob("*"):
        if path.is_file() and path.stat().st_size <= 2_000_000:
            try:
                findings = scan_for_secrets(path.read_text(encoding="utf-8"))
            except UnicodeDecodeError:
                continue
            if findings:
                issues.append(f"secret-like content: {path.relative_to(package)}")
    return issues
