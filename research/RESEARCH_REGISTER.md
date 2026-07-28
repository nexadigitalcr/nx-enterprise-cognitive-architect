# Technical Research Register

## R-001 — Codex plugin and Skill packaging

- **Date reviewed:** 2026-07-27
- **Source type:** Installed official Codex system Skills and references.
- **Sources:** `plugin-creator` manifest specification; `skill-creator` Skill and `openai.yaml` specification.
- **Verified facts:** Plugin metadata uses `.codex-plugin/plugin.json`; Skills require `SKILL.md` with name and description; `agents/openai.yaml` is optional UI metadata; manifests use semantic versions.
- **Architectural consequence:** The repository is a plugin root, exposes modular Skills, and keeps deterministic Python runtime local with no MCP or app manifest until a real integration exists.

## R-002 — Runtime baseline

- **Date reviewed:** 2026-07-27
- **Local versions:** Python 3.11.15; Git 2.55.0; Node 26.5.0.
- **Architectural consequence:** Version 0.1.0 targets Python 3.11 standard library and does not require external runtime packages.

## R-003 — Platform capability volatility

- **Status:** Open before operational installation.
- **Required:** Refresh official Codex capability, plugin installation, automation, memory, subagent, and MCP documentation before connecting a production environment.
- **Architectural consequence:** The adapter manifest labels environment-dependent features rather than claiming them as configured or functional.

## R-004 — Git-backed Codex marketplace distribution

- **Date reviewed:** 2026-07-27.
- **Primary source:** `https://developers.openai.com/plugins/build/plugins`.
- **Verified facts:** Codex supports GitHub shorthand with `codex plugin marketplace add owner/repo --ref main`; repo marketplaces use `.agents/plugins/marketplace.json`; installed Skills become available in a new session.
- **Architectural consequence:** Public version `0.1.0` includes a Git-backed `nxcrea-public` marketplace and does not claim universal-directory publication.
