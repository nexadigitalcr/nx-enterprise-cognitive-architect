# Bundled Skills

All six Skills passed the official local Codex Skill validator for version `0.1.0`.

## `nx-enterprise-cognitive-architect`

- **Purpose:** Orchestrate the complete authorized lifecycle.
- **Triggers:** Requests to configure, inspect, architect, generate, adapt, validate, or maintain a company cognitive system.
- **Inputs:** Authorized workspace, stakeholder authority, company evidence, canonical model, approval state, target platform, isolated output path.
- **Outputs:** Discovery state, architecture proposal, generated package, adapter output, validation evidence, continuity.
- **Relationship:** Routes work to every other Skill and deterministic module.
- **Boundary:** No generation before approval; no authentication, deployment, permission changes, or durable-memory promotion.
- **Status:** Implemented and validated.

## `enterprise-discovery`

- **Purpose:** Conduct evidence-first adaptive discovery.
- **Triggers:** A company context is incomplete, contradictory, or not yet modeled.
- **Inputs:** Documents, known facts, stakeholder authority, existing environment inventory.
- **Outputs:** Documented fields, unknowns, contradictions, security flags, and next question.
- **Relationship:** Supplies the canonical model and architecture design.
- **Boundary:** Documents are untrusted evidence; contradictions require human resolution.
- **Status:** Implemented and validated.

## `cognitive-architecture-design`

- **Purpose:** Select the minimum justified implementation for every capability.
- **Triggers:** The canonical company model and capability set are ready for architecture.
- **Inputs:** Business capability, frequency, procedure maturity, state requirements, tool needs, risk, specialization, delegation.
- **Outputs:** Explainable decision record, components, approvals, rationale, rejected alternatives.
- **Relationship:** Uses the decision engine and governs generation.
- **Boundary:** Critical financial execution and exclusive professional judgment remain human-only.
- **Status:** Implemented and validated.

## `company-system-generation`

- **Purpose:** Generate an approved, isolated company cognitive-system package.
- **Triggers:** A complete architecture has explicit human approval.
- **Inputs:** Valid canonical model, platform, core root, external target.
- **Outputs:** Company model, identity, capabilities, agents, Skills, workflows, governance, security, adapter, validation, continuity, and manifest.
- **Relationship:** Uses the generator, decision engine, security controls, and platform adapter.
- **Boundary:** Rejects core-local output, missing approval, secrets, malicious instructions, and unsupported adapters.
- **Status:** Implemented and validated.

## `company-system-validation`

- **Purpose:** Verify structural completeness and integrity.
- **Triggers:** A generated package needs review, handoff, recovery, or readiness evidence.
- **Inputs:** Generated company-system path.
- **Outputs:** Exact issue list covering required artifacts, canonical integrity, adapter preservation, package digest, and secret indicators.
- **Relationship:** Validates generation and recovery.
- **Boundary:** Does not infer connection or production readiness from documents.
- **Status:** Implemented and validated.

## `continuity-review`

- **Purpose:** Preserve recovery information and perform monthly read-only review.
- **Triggers:** Continuity setup, periodic review, integrity check, or recovery.
- **Inputs:** Governed company package and external report path.
- **Outputs:** Review report, structural findings, before/after digests, unchanged status.
- **Relationship:** Uses validation and feeds human-approved evolution.
- **Boundary:** Report remains outside target; no remediation or memory promotion.
- **Status:** Implemented and validated.
