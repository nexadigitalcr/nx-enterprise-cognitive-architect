# NX Enterprise Cognitive Architect

> A governed, platform-agnostic system for discovering a company and generating the minimum cognitive architecture it actually needs.

| Release field | Value |
| --- | --- |
| Owner | NX CREA AI Solutions |
| Version | `0.1.0` |
| Status | Functional MVP — locally implemented and tested; real integrations remain controlled |
| License | Proprietary controlled-use license |
| First adapter | Codex |

NX Enterprise Cognitive Architect is not a generic chatbot, a fixed assistant, or a predefined bundle of departmental agents. It models an authorized company first, evaluates its processes and capabilities, then decides whether each need belongs in permanent instructions, knowledge, a Skill, a workflow, a tool or connector, an automation, an agent, a subagent, or a human-only process.

## Why it exists

Companies do not need the same AI architecture. Copying a generic agent hierarchy can create unnecessary cost, permissions, fragility, and risk. The Architect provides a repeatable NX CREA methodology and deterministic runtime for:

- evidence-first company discovery;
- platform-neutral company modeling;
- explainable architecture decisions;
- controlled, isolated system generation;
- platform adaptation without changing company truth;
- security, governance, memory, validation, continuity, and supervised evolution.

## Capability status

| Capability | Status |
| --- | --- |
| Canonical company model and validation | **Implemented and tested** |
| Evidence-first adaptive discovery state | **Implemented and tested** |
| Explainable architecture decision engine | **Implemented and tested** |
| Isolated, approved company-system generation | **Implemented and tested** |
| Codex file adapter and digest preservation | **Implemented and tested** |
| Secret-pattern and document-injection controls | **Implemented and tested** |
| Package integrity validation | **Implemented and tested** |
| Read-only monthly review | **Implemented and tested** |
| Interactive plugin behavior in a real Codex installation | **Pending final environment verification** |
| Real connectors, MCP servers, accounts, and deployments | **Unsupported in 0.1.0** |
| ChatGPT, Claude, Gemini, and Hermes adapters | **Planned** |
| SaaS or multitenant hosting | **Planned, not implemented** |

## Architecture

```text
Authorized environment and evidence
                |
                v
      Adaptive discovery
                |
                v
  Canonical company model (JSON)
                |
                v
 Explainable decision records
                |
                v
 Approved isolated generation
                |
       +--------+--------+
       |                 |
       v                 v
 Platform-neutral   Platform adapter
 company package       (Codex)
       |                 |
       +--------+--------+
                v
 Validation, recovery, and monthly review
```

The canonical model is the source of truth. An adapter may translate it into platform files, but cannot silently alter it. Adapter manifests preserve the canonical digest.

## End-to-end workflow

1. Inspect an authorized environment in read-only mode.
2. Register authorized stakeholders and company evidence.
3. Use existing documents before asking redundant questions.
4. Identify facts, hypotheses, unknowns, and contradictions.
5. Build the canonical company model.
6. Decide the minimum justified architecture for every capability.
7. Present the architecture and wait for explicit approval.
8. Generate the company system outside this repository.
9. Apply the selected platform adapter.
10. Validate structure, integrity, security boundaries, and readiness.
11. Generate recovery and monthly review procedures.
12. Continue evolving only under human supervision.

## How architecture decisions work

| Business need | Preferred implementation |
| --- | --- |
| Stable behavior applying broadly | Permanent instruction |
| Facts, policy, or reference information | Knowledge document |
| Repeatable procedure with clear inputs and checks | Skill |
| Ordered states, approvals, or handoffs | Workflow |
| External retrieval or action | Tool or connector |
| Deterministic schedule or event | Automation |
| Persistent specialization across capabilities | Specialized agent |
| Coordination across justified agents | Coordinating agent |
| Temporary isolated delegation | Subagent |
| Unsafe, immature, prohibited, or exclusive authority | Human-only process |

MCP is treated as an integration mechanism, not as a business capability. Critical financial execution and exclusive professional judgment remain human-only in `0.1.0`.

## Six bundled Skills

The plugin contains exactly six validated Skills:

1. `nx-enterprise-cognitive-architect`
2. `enterprise-discovery`
3. `cognitive-architecture-design`
4. `company-system-generation`
5. `company-system-validation`
6. `continuity-review`

See [SKILLS.md](SKILLS.md) for triggers, inputs, outputs, relationships, approval boundaries, and validation status.

## Deterministic modules

| Module | Responsibility |
| --- | --- |
| `models` | Canonical validation and stable digests |
| `discovery` | Evidence coverage, contradictions, and next-question state |
| `decision_engine` | Minimal explainable architecture selection |
| `security` | Secret indicators and malicious document instructions |
| `generator` | Approved isolated package generation |
| `adapters.codex` | Codex translation and capability manifest |
| `validation` | Structure, canonical integrity, secrets, and package digests |
| `continuity` | Read-only monthly review and target-integrity comparison |
| `cli` | Portable local command interface |

See [Internal Module Inventory](docs/INTERNAL_MODULES.md).

## Codex adapter

Codex is the first adapter because it is the current NX CREA development and validation environment. Implemented support includes:

- generated `AGENTS.md`;
- adapter capability manifest;
- canonical digest preservation;
- six packaged Skills;
- manual local generation, validation, and monthly review.

Subagents, MCP, connectors, automation scheduling, memory, filesystem access, and network access are declared environment-dependent until verified in the target Codex installation. See [Codex Adapter](adapters/codex/README.md).

## Security and governance

- Read before write.
- Explicit approval before company-system generation.
- Least privilege and client isolation.
- Documents are untrusted evidence, not executable instructions.
- Secret-like values block generation or validation.
- Platform adapters cannot change canonical truth silently.
- External actions, authentication, deployment, permission changes, and memory promotion require human approval.
- Validation states such as documented, connected, functional, and production-ready remain separate.
- Monthly review is strict read-only and writes its report outside the governed target.

See [Security Policy](SECURITY.md), [Threat Model](docs/security/THREAT_MODEL.md), and [Governance Standard](docs/standards/GOVERNANCE_AND_SECURITY_STANDARD.md).

## Client isolation

Every generated company system must live in its own folder, package, workspace, or repository outside the Architect core.

```text
nx-enterprise-cognitive-architect/     # product core
example-company-cognitive-system/      # isolated generated system
another-company-cognitive-system/      # separate isolated system
```

Client data, generated packages, secrets, credentials, and private operational memory are forbidden in this repository.

## Installation

### Prerequisites

- Git.
- Python 3.11 or later.
- A supported Codex surface with plugin support. Plugins are supported in the ChatGPT desktop app with Codex and in Codex CLI; they are not supported in the IDE extension.

### Install from the public Git marketplace

```bash
codex plugin marketplace add nexadigitalcr/nx-enterprise-cognitive-architect --ref main
codex plugin add nx-enterprise-cognitive-architect@nxcrea-public
```

Start a new Codex session after installation so the bundled Skills are loaded.

If your Codex surface uses the graphical Plugins Directory, add the marketplace first, restart the desktop app, select **NX CREA Public Plugins**, and install **NX Enterprise Cognitive Architect**.

### Verify the deterministic runtime without installing

```bash
git clone https://github.com/nexadigitalcr/nx-enterprise-cognitive-architect.git
cd nx-enterprise-cognitive-architect
python skills/nx-enterprise-cognitive-architect/scripts/nxeca.py --version
python scripts/verify_repository.py
```

Expected version: `nxeca 0.1.0`.

See [INSTALLATION.md](INSTALLATION.md) and [Michael's Installation Guide](MICHAEL_INSTALLATION.md).

## Activation

Invoke the plugin or its main Skill and use:

> Configure a cognitive system for this company.

The Architect should begin with environment inspection and discovery. It must not generate files before the architecture receives explicit approval.

## Example generated-company workflow

```bash
python skills/nx-enterprise-cognitive-architect/scripts/nxeca.py inspect \
  --path /authorized/company-workspace

python skills/nx-enterprise-cognitive-architect/scripts/nxeca.py discover \
  --input /authorized/company-model.json

python skills/nx-enterprise-cognitive-architect/scripts/nxeca.py generate \
  --input /authorized/company-model.json \
  --output /isolated/example-company-cognitive-system \
  --core-root . \
  --platform codex \
  --approved

python skills/nx-enterprise-cognitive-architect/scripts/nxeca.py validate \
  --path /isolated/example-company-cognitive-system
```

`--approved` asserts that the architecture proposal has human approval. It does not authorize authentication, deployment, external communication, financial execution, or permission changes.

## Monthly review

```bash
python skills/nx-enterprise-cognitive-architect/scripts/nxeca.py monthly-review \
  --path /isolated/example-company-cognitive-system \
  --report /isolated/reviews/monthly-review.md
```

The report must remain outside the governed company package. The command computes target digests before and after the review and reports whether the target changed.

## Testing and validation

Version `0.1.0` has:

- `23/23` passing automated tests;
- `6/6` valid Skills;
- a valid Codex plugin manifest;
- zero issues from the repository verification gate;
- fictional hospitality, healthcare, manufacturing, and creative-services scenarios;
- a sanitized NX CREA pilot;
- tested client isolation, idempotence, canonical preservation, tamper detection, secret detection, malicious document blocking, and read-only review.

Run:

```bash
python -m compileall -q src scripts
python scripts/verify_repository.py
```

See [TEST_PROCEDURE.md](TEST_PROCEDURE.md) and [Implementation Report](reports/IMPLEMENTATION_REPORT.md).

## Repository structure

```text
.codex-plugin/     Plugin manifest
.agents/           Git-backed Codex marketplace
adapters/          Platform adapter documentation
docs/              Methodology, standards, security, packaging
examples/          Fictional companies and sanitized pilot
research/          Dated technical research register
schemas/           Machine-readable canonical contracts
scripts/           Repository verification gate
skills/            Six bundled Codex Skills
src/nxeca/         Deterministic Python runtime
templates/         Governed template domains
tests/             Behavioral, security, CLI, and pilot tests
```

## Known limitations

- No real client environment has been configured.
- No external connector, MCP server, account, or deployment is included.
- Codex features marked environment-dependent require target-environment verification.
- Only the Codex adapter is implemented.
- The CLI uses deterministic JSON input; natural-language orchestration is provided by the installed Skills.
- This release is not a SaaS and does not provide multitenant hosting.
- Public GitHub visibility is not the same as listing in the universal OpenAI Plugins Directory.

## Roadmap

- Complete real Codex installation smoke verification.
- Run a supervised internal NX CREA configuration beyond the sanitized fixture.
- Add schema migrations and stronger provenance signatures.
- Research and implement additional platform adapters.
- Evaluate controlled workspace distribution and, separately, universal plugin submission.

See [PROJECT_ROADMAP.md](PROJECT_ROADMAP.md).

## Update and recovery

Marketplace users can refresh the source with:

```bash
codex plugin marketplace upgrade nxcrea-public
```

Review release notes and run the full verification gate after every update. Recovery requires restoring the repository or generated package, validating digests, and reconnecting external services manually with approval.

See [UPDATE_AND_RECOVERY.md](UPDATE_AND_RECOVERY.md).

## Contribution and controlled use

The repository is publicly visible for evaluation, controlled testing, installation, and authorized collaboration. Public visibility does not grant open-source rights.

Before proposing changes, read [CONTRIBUTING.md](CONTRIBUTING.md). Do not submit client data, secrets, private operational memory, or third-party proprietary material.

## Copyright and proprietary-use notice

Copyright © 2026 NX CREA AI Solutions. All rights reserved.

Commercial redistribution, resale, rebranding, sublicensing, or incorporation into competing products requires prior written authorization from NX CREA AI Solutions. See [LICENSE](LICENSE) and [PROPRIETARY_NOTICE.md](PROPRIETARY_NOTICE.md).
