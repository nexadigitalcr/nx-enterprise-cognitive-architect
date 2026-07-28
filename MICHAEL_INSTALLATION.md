# Installation and Test Guide for Michael

## Repository

`https://github.com/nexadigitalcr/nx-enterprise-cognitive-architect`

## Prerequisites

- Git.
- Python 3.11 or later.
- Codex CLI or the ChatGPT desktop app with Codex plugin support.
- Permission to add a Git-backed plugin marketplace in the Codex environment.

Plugins are not supported in the Codex IDE extension.

## Install through Codex CLI

```bash
codex plugin marketplace add nexadigitalcr/nx-enterprise-cognitive-architect --ref main
codex plugin add nx-enterprise-cognitive-architect@nxcrea-public
```

Start a new Codex session. Confirm that version `0.1.0` and these six Skills appear:

- `nx-enterprise-cognitive-architect`
- `enterprise-discovery`
- `cognitive-architecture-design`
- `company-system-generation`
- `company-system-validation`
- `continuity-review`

## Graphical installation

1. Add the marketplace using the CLI command above.
2. Restart the ChatGPT desktop app.
3. Open Codex → Plugins.
4. Select **NX CREA Public Plugins**.
5. Install and enable **NX Enterprise Cognitive Architect**.
6. Start a new task.

## Verify the repository and CLI

```bash
git clone https://github.com/nexadigitalcr/nx-enterprise-cognitive-architect.git
cd nx-enterprise-cognitive-architect
python skills/nx-enterprise-cognitive-architect/scripts/nxeca.py --version
python scripts/verify_repository.py
```

Expected:

- `nxeca 0.1.0`
- `23` tests passing
- zero repository issues
- six validated Skills

## Safe fictional test

Create a new empty workspace outside the cloned repository, for example:

```text
workspace/
├── architect/                  cloned product core
└── fictional-company-system/  generated output
```

In a new Codex task, invoke:

> Configure a cognitive system for this company.

Use `examples/fictional/cloud-hotel.json` as controlled evidence. The Architect should begin discovery, identify its phase, respect approval boundaries, and keep generated output outside the core.

## Update

```bash
codex plugin marketplace upgrade nxcrea-public
```

Start a new Codex session after updating.

## Uninstall

Use the Codex plugin browser and select **Uninstall plugin**, or run:

```bash
codex plugin marketplace remove nxcrea-public
```

The plugin itself should be removed through the supported plugin browser. Removing
the marketplace source must not delete separately generated company systems.

## Troubleshooting

- If the marketplace is missing, run `codex plugin marketplace list`.
- If Skills do not appear, confirm the plugin is enabled and start a new session.
- If installation is blocked, check workspace policy for external Git marketplaces.
- If Python commands fail, confirm Python 3.11+ and run from the repository root.
- If validation reports a digest mismatch, restore a clean package or regenerate from approved canonical input.

## Known limitations

- Codex is the only implemented adapter.
- Real integrations, authentication, deployment, and durable-memory promotion are not automatic.
- External-platform capabilities may depend on workspace policy and Codex version.
- This public repository is not a universal OpenAI Plugins Directory listing.
