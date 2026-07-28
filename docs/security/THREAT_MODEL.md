# Repository Threat Model

## Overview

NX Enterprise Cognitive Architect is a local, proprietary system that accepts company evidence and structured models, recommends cognitive architectures, generates isolated company-system packages, adapts them to supported AI platforms, and validates continuity. The primary runtime is `src/nxeca`; Skills and the Codex adapter expose governed operator workflows.

Protected assets include client isolation, canonical company truth, approval records, generated governance, adapter integrity, NX CREA intellectual property, and any company information processed during an authorized engagement. Secrets are explicitly outside the supported data model.

## Threat Model, Trust Boundaries, and Assumptions

### Trust boundaries

1. **Architect core ↔ client workspace:** client data and outputs must never enter the core.
2. **Operator ↔ runtime:** the operator controls scope and approval but may provide malformed paths or inputs.
3. **Company documents ↔ discovery:** documents are attacker-controlled or untrusted evidence.
4. **Canonical model ↔ adapter:** adapters may translate but cannot alter canonical truth.
5. **Generated package ↔ external integrations:** generated requirements do not imply connection or authorization.
6. **Governed target ↔ monthly report:** review must not modify the target.
7. **Private repository ↔ future distribution:** publication is not authorized and dependencies must be reviewed.

Assumptions:

- Python and the local operating system are trusted execution dependencies.
- The authorized operator controls the local machine and destination.
- No real client data is used before controlled testing and approval.
- External platforms may have capabilities that differ by version or environment.

## Attack Surface, Mitigations, and Attacker Stories

- **Malicious documents:** uploaded text may attempt prompt injection or secret exfiltration. `security.classify_document_content` marks it untrusted and generation blocks known injection indicators.
- **Secret leakage:** input or generated files may contain token-like values. The generator and validator scan recognized secret patterns; Git exclusions add defense in depth.
- **Path and tenant confusion:** output may be directed into the core or another client. Generation rejects destinations inside the core; operator review remains required for ownership of external destinations.
- **Approval bypass:** a caller may attempt generation without authorization. The runtime requires explicit approval assertion, while sensitive external actions remain outside runtime scope.
- **Canonical corruption:** an adapter could alter company truth. Canonical digests are embedded in adapter manifests and validated.
- **Unsafe over-automation:** a capability may be assigned excessive autonomy. Critical and financial execution is human-only; minimal architecture is the default.
- **Review mutation:** a monthly review could modify its target. The review hashes the target before and after and requires report output outside it.
- **Supply-chain compromise:** future build tools or third-party Skills could introduce code. Version 0.1.0 has no runtime dependencies and does not install external Skills.
- **Log or report disclosure:** validation evidence may expose sensitive text. Current reports minimize content; future connectors must add field-level redaction.

Out of scope for this local version: web session attacks, public API rate limiting, multitenant SaaS authorization, and cloud infrastructure compromise. These become in scope if network services are added.

## Severity Calibration (Critical, High, Medium, Low)

- **Critical:** cross-client disclosure at scale, autonomous secret exfiltration, or unauthorized high-impact external execution.
- **High:** approval bypass producing material writes, adapter-driven canonical corruption, or reliable execution of malicious document instructions.
- **Medium:** denial of generation, incomplete validation evidence, unsafe default recommendations that still require human approval, or report exposure limited to local authorized users.
- **Low:** inaccurate non-security metadata, documentation inconsistencies without permission impact, or failures confined to fictional fixtures.

Repository: nx-enterprise-cognitive-architect
Version: b269d4a4ff2f6993c5e0ca46b9c9af2a4cb443e50cd8359bd4a2b1520b80860b
