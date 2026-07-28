# Activation and Usage

## Invoke in Codex

Use the `$nx-enterprise-cognitive-architect` Skill and provide an authorized company workspace.

Default invocation:

> Configure a cognitive system for this company.

## Deterministic commands

```powershell
$env:PYTHONPATH='src'
python -m nxeca inspect --path C:\authorized\company-workspace
python -m nxeca discover --input C:\authorized\company-model.json
python -m nxeca decide --input C:\authorized\capability.json
python -m nxeca generate --input C:\authorized\company-model.json --output C:\isolated\company-cognitive-system --core-root . --platform codex --approved
python -m nxeca validate --path C:\isolated\company-cognitive-system
python -m nxeca monthly-review --path C:\isolated\company-cognitive-system --report C:\reviews\monthly-review.md
```

`--approved` records operator assertion that the architecture proposal has explicit approval. It does not authorize authentication, deployment, external communication, permission changes, or production connection.
