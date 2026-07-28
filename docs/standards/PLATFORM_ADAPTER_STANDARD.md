# Platform Adapter Standard

An adapter translates canonical artifacts into a platform format without changing company truth.

Every adapter declares:

- Adapter and canonical-schema versions.
- Instruction, Skill, memory, agent, subagent, tool, connector, MCP, automation, filesystem, authentication, and deployment support.
- Permission limitations and known constraints.
- Unsupported capabilities and approved degradation paths.
- Canonical digest and adapter validation evidence.

Unsupported functionality is declared explicitly. A platform limitation never silently rewrites the canonical model.
