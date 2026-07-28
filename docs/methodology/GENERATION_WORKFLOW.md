# Controlled Generation Workflow

1. Validate the canonical company model.
2. Confirm explicit architecture approval.
3. Confirm that the target is outside the Architect repository.
4. Scan input for secret-like values and unresolved blocking risks.
5. Generate deterministic platform-neutral artifacts.
6. Generate adapter output without modifying canonical data.
7. Write canonical and adapter digests.
8. Validate required files, model integrity, secrets, and adapter preservation.
9. Produce evidence and handoff instructions.

Repeated generation with identical canonical input must produce identical content. Existing valuable client packages must be reviewed through a diff before replacement.
