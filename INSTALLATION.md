# Installation

## Requirements

- Python 3.11 or later.
- Codex for the first platform adapter.
- No runtime Python dependencies.

## Repository execution

From the repository root:

```powershell
$env:PYTHONPATH='src'
python -m nxeca --version
```

The plugin Skill wrapper can run without package installation:

```powershell
python skills/nx-enterprise-cognitive-architect/scripts/nxeca.py --version
```

## Optional local package installation

After an authorized reviewer approves installation:

```powershell
python -m pip install .
```

No marketplace, external account, MCP, connector, or remote service is installed by this repository preparation.
