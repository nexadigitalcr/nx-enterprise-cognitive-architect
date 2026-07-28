# Installation

## Requirements

- Python 3.11 or later.
- Codex for the first platform adapter.
- No runtime Python dependencies.

## Install from the Git-backed Codex marketplace

```powershell
codex plugin marketplace add nexadigitalcr/nx-enterprise-cognitive-architect --ref main
codex plugin add nx-enterprise-cognitive-architect@nxcrea-public
```

Start a new Codex session after installation.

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

The plugin does not install an external account, MCP server, connector, or remote service.
