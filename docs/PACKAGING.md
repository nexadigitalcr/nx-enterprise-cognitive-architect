# Packaging

The repository root is the proprietary plugin source.

- `.codex-plugin/plugin.json` declares plugin identity and Skills.
- `skills/` contains modular Codex procedures.
- `src/nxeca/` contains the dependency-free deterministic runtime.
- `pyproject.toml` exposes the optional `nxeca` local command.
- `scripts/verify_repository.py` is the release gate.

Version `0.1.0` supports public GitHub evaluation distribution through the repository marketplace. It does not include universal-directory submission, authentication, external deployment, or automatic production connection.
