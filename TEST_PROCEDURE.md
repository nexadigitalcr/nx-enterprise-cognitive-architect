# Test Procedure

## Complete local gate

```powershell
python -m compileall -q src scripts
python scripts/verify_repository.py
```

The verifier checks required files, JSON parsing, Skill structure, plugin identity, client-output exclusions, placeholders, secret-like content, and the complete unit-test suite.

## Official package checks

Run the installed official plugin validator against the repository root and the official Skill validator against each directory under `skills/`.

## Controlled scenario checks

The suite covers:

- fictional hospitality;
- fictional regulated healthcare;
- fictional manufacturing;
- fictional creative services;
- sanitized NX CREA operations;
- malicious document instructions;
- secret-like values;
- unnecessary-agent rejection;
- high-risk human-only decisions;
- Codex canonical preservation;
- idempotent generation;
- client isolation;
- package tampering;
- read-only monthly review.

Real client data and external services are not part of this test procedure.
