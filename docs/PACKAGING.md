# Packaging

The repository root is the proprietary plugin source.

- `.codex-plugin/plugin.json` declares plugin identity and Skills.
- `skills/` contains modular Codex procedures.
- `src/nxeca/` contains the dependency-free deterministic runtime.
- `pyproject.toml` exposes the optional `nxeca` local command.
- `scripts/verify_repository.py` is the release gate.

Version `0.1.0` is prepared for private source distribution and local execution. No marketplace entry, remote repository, plugin installation, authentication, deployment, or public release is part of this preparation.
