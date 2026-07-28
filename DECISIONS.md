# Architecture Decisions

## ADR-001 — Ownership and distribution

- **Status:** Accepted
- **Decision:** NX CREA AI Solutions owns the complete core. The repository is publicly visible for evaluation, controlled testing, installation, and collaboration under proprietary controlled-use terms.

## ADR-009 — Public evaluation distribution

- **Status:** Accepted
- **Decision:** Publish version `0.1.0` through a public GitHub repository and Git-backed Codex marketplace. Public visibility does not grant open-source or unrestricted commercial rights.

## ADR-002 — Canonical language

- **Status:** Accepted
- **Decision:** Core documentation, schemas, Skills, modules, templates, adapters, manifests, tests, and AI-facing instructions use English.

## ADR-003 — Core and client isolation

- **Status:** Accepted
- **Decision:** Every generated company system lives outside the Architect core in an independent folder, workspace, package, or repository.

## ADR-004 — Canonical representation

- **Status:** Accepted
- **Decision:** Machine-readable JSON contracts are canonical. Markdown files are governed human-readable projections and specifications.

## ADR-005 — First adapter

- **Status:** Accepted
- **Decision:** Codex is the first adapter. Codex-specific behavior must not enter the canonical model.

## ADR-006 — Explainable decision engine

- **Status:** Accepted
- **Decision:** Version 0.1.0 uses deterministic, explainable rules and decision records. It does not use opaque scoring or autonomous model training.

## ADR-007 — Supervised evolution

- **Status:** Accepted
- **Decision:** Pattern detection and recommendations may be autonomous. Memory promotion, permissions, integrations, agents, deployment, and material changes require human approval.

## ADR-008 — No runtime dependencies

- **Status:** Accepted
- **Decision:** The initial deterministic runtime uses Python 3.11 standard-library capabilities so it can run locally without installing external packages.
