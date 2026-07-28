# Canonical Company Model Standard

The canonical model is JSON conforming to schema version `1.0`. Markdown files are projections and operational explanations.

Required domains:

- Company identity, industry, and markets.
- Stakeholders, roles, and authority.
- Documents and evidence.
- Processes and capabilities.
- Governance and approval levels.

Every entity has a stable lowercase kebab-case ID. IDs are unique across the model. Unknown facts remain absent or explicitly classified; they are never invented. Schema changes require a new version, migration notes, tests, and adapter compatibility review.
