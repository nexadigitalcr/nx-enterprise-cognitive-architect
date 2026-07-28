# Update and Recovery

## Update

1. Preserve the current tagged version and record its commit.
2. Review `CHANGELOG.md`, schema changes, migrations, adapter compatibility, and dependency changes.
3. Run the complete test and validation suite.
4. Update the plugin cachebuster only when an installed Codex plugin must be refreshed.
5. Reinstall or reconnect only after explicit approval.

## Core recovery

1. Restore the authorized repository or tagged source archive.
2. Verify Git history and release/version metadata.
3. Run `python -m unittest discover -s tests -v`.
4. Run plugin and Skill validators.
5. Validate fictional fixtures before using real company data.

## Client-system recovery

1. Restore the isolated client package.
2. Validate `MANIFEST.json` and the canonical digest.
3. Run `nxeca validate`.
4. Review permissions and secrets.
5. Reconnect external integrations manually with explicit approval.

Client data and credentials are not recoverable from the Architect core because they must never be stored here.
