from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .continuity import run_monthly_review
from .decision_engine import decide_capability
from .discovery import build_discovery_state
from .generator import GenerationError, generate_company_system
from .models import ModelValidationError, validate_company_model
from .validation import validate_generated_system


def _read_json(path: str) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _print_json(value: Any) -> None:
    print(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True))


def inspect_environment(path: Path) -> dict[str, Any]:
    root = path.resolve()
    files = sorted(
        item.relative_to(root).as_posix()
        for item in root.iterdir()
        if item.name != ".git"
    )
    return {
        "mode": "read_only",
        "path": str(root),
        "version_control": {
            "git_repository": (root / ".git").is_dir(),
            "remote_checked": False,
        },
        "capabilities": {
            "filesystem_read": True,
            "filesystem_write": "requires_scope_and_approval",
            "terminal": True,
            "network": "environment_dependent",
            "mcp": "environment_dependent",
            "automations": "environment_dependent",
        },
        "top_level_entries": files,
        "status_note": (
            "Capability availability is not evidence of configuration, connection, "
            "testing, or production readiness."
        ),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="nxeca")
    parser.add_argument("--version", action="version", version="nxeca 0.1.0")
    commands = parser.add_subparsers(dest="command", required=True)

    inspect = commands.add_parser("inspect", help="Inspect an environment read-only")
    inspect.add_argument("--path", required=True)

    discover = commands.add_parser("discover", help="Build adaptive discovery state")
    discover.add_argument("--input", required=True)

    decide = commands.add_parser("decide", help="Decide one capability architecture")
    decide.add_argument("--input", required=True)

    generate = commands.add_parser("generate", help="Generate an approved client system")
    generate.add_argument("--input", required=True)
    generate.add_argument("--output", required=True)
    generate.add_argument("--core-root", required=True)
    generate.add_argument("--platform", default="codex")
    generate.add_argument("--approved", action="store_true")

    validate = commands.add_parser("validate", help="Validate a generated system")
    validate.add_argument("--path", required=True)

    review = commands.add_parser(
        "monthly-review", help="Run a read-only monthly review"
    )
    review.add_argument("--path", required=True)
    review.add_argument("--report", required=True)
    return parser


def main(arguments: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(arguments)
    try:
        if args.command == "inspect":
            _print_json(inspect_environment(Path(args.path)))
        elif args.command == "discover":
            _print_json(build_discovery_state(_read_json(args.input)))
        elif args.command == "decide":
            _print_json(decide_capability(_read_json(args.input)))
        elif args.command == "generate":
            result = generate_company_system(
                _read_json(args.input),
                args.output,
                core_root=args.core_root,
                approved=args.approved,
                platform=args.platform,
            )
            _print_json(result)
        elif args.command == "validate":
            issues = validate_generated_system(args.path)
            _print_json({"path": str(Path(args.path).resolve()), "issues": issues})
            return 0 if not issues else 2
        elif args.command == "monthly-review":
            _print_json(run_monthly_review(args.path, args.report))
        return 0
    except (
        GenerationError,
        ModelValidationError,
        ValueError,
        json.JSONDecodeError,
        OSError,
    ) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
