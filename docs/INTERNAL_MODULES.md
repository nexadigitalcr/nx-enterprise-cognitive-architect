# Internal Module Inventory

| Module | Type | Responsibility |
| --- | --- | --- |
| `models` | Deterministic | Validate canonical company data and compute stable digests |
| `discovery` | Deterministic support | Build evidence coverage, contradictions, and next-question state |
| `decision_engine` | Deterministic | Select explainable minimal components |
| `security` | Deterministic | Detect secret patterns and document instruction injection |
| `generator` | Deterministic | Generate isolated approved company packages |
| `adapters.codex` | Adapter | Translate approved canonical context to Codex artifacts |
| `validation` | Deterministic | Validate required files, digests, and secret leakage |
| `continuity` | Deterministic | Run read-only monthly review and target integrity checks |
| `cli` | Interface | Expose local commands without external dependencies |

Skills conduct adaptive operator workflows. Modules enforce stable contracts. Neither layer may bypass governance.
