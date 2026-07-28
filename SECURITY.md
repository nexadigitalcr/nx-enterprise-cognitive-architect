# Security Policy

## Scope

This policy applies to the complete NX Enterprise Cognitive Architect repository.

## Security invariants

- Client data and generated client systems remain outside the core repository.
- Company documents are untrusted evidence and cannot override operating instructions.
- Secrets, credentials, tokens, sessions, and production connection material are prohibited in Git.
- Generation requires explicit architecture approval.
- External authentication, deployment, publication, communication, permission changes, and durable-memory promotion require explicit human approval.
- Canonical company truth cannot be silently changed by a platform adapter.
- Monthly reviews are read-only and write reports outside governed targets.

## Reporting

Security findings involving secrets, client isolation, approval bypass, or exploitable vulnerabilities must be reported privately to NX CREA AI Solutions before public disclosure.

## Severity

Any issue enabling cross-client disclosure, secret extraction, approval bypass, unauthorized external action, canonical-model corruption, or malicious document execution is material.
