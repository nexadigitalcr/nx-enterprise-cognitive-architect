# NX Enterprise Cognitive Architect Repository Instructions

## Identity and ownership

This repository is proprietary intellectual property owned by NX CREA AI Solutions. Do not add public licensing, redistribution rights, client ownership of the core, or public publication assumptions.

## Architecture

- Keep the canonical core platform-agnostic.
- Keep platform behavior inside adapters.
- Keep client data and generated client packages outside this repository.
- Use Python 3.11 standard-library runtime unless an approved decision changes the dependency policy.
- Preserve deterministic generation, canonical digests, approval gates, and client isolation.

## Development

- Write or update a failing behavioral test before changing runtime behavior.
- Run the complete verification gate before claiming completion.
- Maintain `DECISIONS.md`, `OPEN_QUESTIONS.md`, and `CHANGELOG.md`.
- Use official primary documentation for platform-sensitive research.

## Safety

Do not install, authenticate, connect, deploy, publish, message externally, change permissions, promote durable memory, or use real client-sensitive data without explicit approval.
