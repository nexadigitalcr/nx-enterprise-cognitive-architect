#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from nxeca.security import scan_for_secrets  # noqa: E402


REQUIRED = (
    ".codex-plugin/plugin.json",
    "MVP_TECHNICAL_DEFINITION.md",
    "README.md",
    "SECURITY.md",
    "DECISIONS.md",
    "OPEN_QUESTIONS.md",
    "CHANGELOG.md",
    "pyproject.toml",
    "src/nxeca/cli.py",
    "schemas/canonical/company-model.schema.json",
    "docs/security/THREAT_MODEL.md",
)


def verify_structure() -> dict:
    issues: list[str] = []
    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            issues.append(f"missing required file: {relative}")

    json_count = 0
    for path in ROOT.rglob("*.json"):
        if ".git" in path.parts:
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
            json_count += 1
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            issues.append(f"invalid JSON {path.relative_to(ROOT)}: {error}")

    skills_validated = 0
    for skill_file in sorted((ROOT / "skills").glob("*/SKILL.md")):
        content = skill_file.read_text(encoding="utf-8")
        if not content.startswith("---\n"):
            issues.append(f"missing Skill frontmatter: {skill_file.relative_to(ROOT)}")
            continue
        frontmatter = content.split("---", 2)[1]
        if "\nname:" not in f"\n{frontmatter}":
            issues.append(f"missing Skill name: {skill_file.relative_to(ROOT)}")
        if "\ndescription:" not in f"\n{frontmatter}":
            issues.append(f"missing Skill description: {skill_file.relative_to(ROOT)}")
        skills_validated += 1

    manifest_path = ROOT / ".codex-plugin" / "plugin.json"
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("name") != "nx-enterprise-cognitive-architect":
            issues.append("plugin name does not match repository identity")
        if manifest.get("version") != "0.1.0":
            issues.append("plugin version does not match release baseline")

    for forbidden in ("generated", "client-packages"):
        if (ROOT / forbidden).exists():
            issues.append(f"forbidden client-output directory exists: {forbidden}")

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.stat().st_size > 2_000_000:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if ("[TODO" + ":") in content:
            issues.append(f"unresolved TODO placeholder: {path.relative_to(ROOT)}")
        if scan_for_secrets(content):
            issues.append(f"secret-like content: {path.relative_to(ROOT)}")

    return {
        "repository": str(ROOT),
        "issues": sorted(set(issues)),
        "json_validated": json_count,
        "skills_validated": skills_validated,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    result = verify_structure()
    if not args.quick and not result["issues"]:
        process = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
            cwd=ROOT,
            env={**dict(__import__("os").environ), "PYTHONPATH": str(ROOT / "src")},
            text=True,
            capture_output=True,
            check=False,
        )
        result["tests"] = {
            "returncode": process.returncode,
            "stdout": process.stdout,
            "stderr": process.stderr,
        }
        if process.returncode:
            result["issues"].append("unit test suite failed")
    print(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True))
    return 0 if not result["issues"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
