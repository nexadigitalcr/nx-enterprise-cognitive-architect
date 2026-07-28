# NX Enterprise Cognitive Architect

NX Enterprise Cognitive Architect is proprietary software owned by NX CREA AI Solutions. It discovers, models, designs, generates, adapts, validates, and maintains isolated cognitive systems for client companies under human supervision.

## Current version

`0.1.0`

## Product boundaries

- The core is platform-agnostic.
- Codex is the first supported adapter.
- Client systems are generated outside this repository.
- External authentication, deployment, publication, financial actions, permission changes, and durable-memory promotion require explicit human approval.
- The project does not include third-party licensing or public distribution rights.

## Repository map

- `MVP_TECHNICAL_DEFINITION.md`: approved product definition.
- `PROJECT_VISION.md`: product direction and success definition.
- `PROJECT_ROADMAP.md`: phased implementation roadmap.
- `DECISIONS.md`: accepted architecture decisions.
- `OPEN_QUESTIONS.md`: non-blocking and blocking unknowns.
- `CHANGELOG.md`: version history.
- `docs/`: methodology and technical standards.
- `schemas/`: machine-readable canonical contracts.
- `src/`: deterministic runtime.
- `skills/`: installable cognitive procedures.
- `adapters/`: platform-specific translation.
- `templates/`: generated-company templates.
- `tests/`: behavioral and security tests.

## Safety

Never place client data, credentials, authentication state, secrets, generated client packages, or raw operational memory in this repository.
