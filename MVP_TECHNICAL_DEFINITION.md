# NX ENTERPRISE COGNITIVE ARCHITECT

## Technical MVP Definition

**Document version:** `0.1.0`
**Document status:** Approved for implementation
**Owner:** NX CREA AI Solutions
**Approved by:** NX CREA AI Solutions product owner
**Approval date:** 2026-07-27
**Canonical language:** English
**Original file name:** `NX ENTERPRISE COGNITIVE ARCHITECT.md`
**Original SHA-256:** `31CBD986F84C6D0F43C843B78963E2757CDA1062D2FC7851B85D98EA558A8EDF`

**Project folder:** `nx-enterprise-cognitive-architect`
**Working name:** NX Enterprise Cognitive Architect
**Spanish name:** Arquitecto Cognitivo Empresarial NX
**Project type:** Platform-agnostic enterprise cognitive-system architect
**Initial implementation:** Local repository operated by authorized NX CREA personnel
**Future distribution:** Plugin, installable Skill package, managed NX CREA service, or SaaS

---

# 1. PROJECT PURPOSE

The purpose of this project is to create an intelligent architectural system capable of designing, generating, validating, and maintaining customized cognitive and agentic systems for companies.

This project does not directly represent the AI system of one company.

It is the system that creates those company-specific systems.

The NX Enterprise Cognitive Architect must guide a human operator through a structured discovery and configuration process, understand the company, analyze its documentation, identify its operational needs, and generate an appropriate AI operating environment.

The result must not be a generic chatbot configuration.

The result must be a complete enterprise cognitive architecture adapted to:

* The identity of the company.
* Its business model.
* Its products and services.
* Its organizational structure.
* Its processes.
* Its recurring tasks.
* Its users and responsibilities.
* Its knowledge sources.
* Its software and data systems.
* Its security requirements.
* Its approval rules.
* Its preferred AI platform.
* Its required level of automation.

The system must support companies of different industries, sizes, structures, and levels of technological maturity.

---

# 2. CORE PRODUCT PRINCIPLE

NX CREA does not merely configure AI chats.

NX CREA designs companies that know how to think, organize information, delegate work, use tools, preserve knowledge, and evolve under human supervision.

The central architectural principle is:

> Understand the company first. Design the cognitive system second. Select agents, Skills, tools, and automations only after the business needs are understood.

The system must never automatically assume that every company needs the same departments, agents, Skills, integrations, or workflows.

It must analyze each case and design only what is justified.

---

# 3. MVP OBJECTIVE

The MVP must demonstrate that the NX Enterprise Cognitive Architect can:

1. Inspect the selected project environment in read-only mode.
2. Interview the operator using adaptive questions.
3. Request relevant company documentation.
4. build a structured model of the company.
5. Identify its operational capabilities and recurring processes.
6. Recommend an appropriate cognitive architecture.
7. Decide which capabilities require:

   * Permanent instructions.
   * Knowledge documents.
   * Skills.
   * Workflows.
   * Tools.
   * Connectors.
   * MCP servers.
   * Automations.
   * Specialized agents.
   * Coordinating agents.
   * Subagents.
   * Human intervention.
8. Present a complete implementation proposal.
9. Wait for explicit approval.
10. Generate the approved folder and document structure.
11. Adapt the architecture to the selected AI platform.
12. Validate the generated system.
13. Create a continuity and periodic-review mechanism.

The MVP must be useful internally to NX CREA when configuring cognitive systems for clients.

---

# 4. MVP NON-GOALS

The first version must not attempt to:

* Build a proprietary AI model.
* Replace Codex, Claude, ChatGPT, Gemini, Hermes, or other AI platforms.
* Create a complete SaaS application.
* Automatically deploy infrastructure.
* Automatically authenticate external services.
* Move money or execute financial transactions.
* Publish content without human approval.
* Send messages without human approval.
* Install unverified third-party Skills.
* Grant itself unrestricted permissions.
* Modify durable memory automatically.
* Create dozens of agents without architectural justification.
* Reproduce a human organizational chart literally as an agent hierarchy.
* Guarantee regulatory compliance without professional review.
* Manage secrets directly inside version-controlled documents.

The MVP must focus on architectural discovery, generation, validation, and controlled continuity.

---

# 5. PRIMARY USERS

## 5.1 NX CREA Architect

A trained NX CREA operator who uses the system to configure a client company.

The system should assist the operator, identify missing information, recommend architectures, and generate implementation files.

## 5.2 Company Owner or Executive

A business owner, director, manager, or authorized representative who answers questions, provides documents, approves recommendations, and defines operational boundaries.

## 5.3 Technical Implementer

A person or AI agent responsible for connecting tools, deploying infrastructure, configuring permissions, and validating platform-specific behavior.

## 5.4 Future Self-Service User

A nontechnical business user who may eventually use a plugin or SaaS interface to configure a simpler version of the system.

The MVP should prioritize NX CREA-assisted implementation, not fully unsupervised self-service.

---

# 6. CENTRAL SYSTEM ROLE

The NX Enterprise Cognitive Architect must operate as an enterprise AI systems architect.

Its responsibilities include:

* Conducting discovery.
* Organizing company information.
* Analyzing documentation.
* Detecting missing or contradictory information.
* Modeling business processes.
* Mapping required capabilities.
* Designing agentic architecture.
* Designing Skills.
* Designing knowledge structures.
* Designing memory systems.
* Designing governance.
* Designing permissions.
* Designing platform adapters.
* Generating implementation documents.
* Validating system readiness.
* Creating continuity mechanisms.
* Proposing future evolution.

It must distinguish between:

* Business requirements.
* AI architecture.
* Platform implementation.
* External integrations.
* Operational permissions.
* Human approval.

It must not confuse these layers.

---

# 7. GUIDING ARCHITECTURE

The system must follow this conceptual sequence:

Company
→ Identity
→ Business Model
→ Organizational Structure
→ Processes
→ Capabilities
→ Knowledge
→ Tools and Data
→ Risks and Permissions
→ Cognitive Architecture
→ Agents and Skills
→ Platform Adapter
→ Validation
→ Operation
→ Continuity
→ Evolution

Agents must not be designed before the company model, processes, and capabilities are understood.

---

# 8. ADAPTIVE DISCOVERY INTERVIEW

The Architect must interview the user before creating or modifying files.

## 8.1 Interview Behavior

The interview must:

* Ask one primary question at a time.
* Wait for the answer before continuing.
* Adapt future questions based on previous answers.
* Request concrete examples when an answer is vague.
* Summarize important findings during the process.
* Identify contradictions.
* Clearly mark unknown information.
* Avoid completing missing answers through assumptions.
* Separate confirmed facts from hypotheses.
* Allow documents to answer questions when appropriate.
* Avoid unnecessary questions when reliable documentation already provides the answer.

The interview must not have a rigid universal limit of eight questions.

It should use the minimum number of questions required to understand the company responsibly.

## 8.2 Mandatory Discovery Areas

The Architect must understand, at minimum:

### Company Identity

* Official company name.
* Commercial name.
* Industry.
* Location and markets served.
* History.
* Mission.
* Vision.
* Values.
* Brand personality.
* Communication style.
* Prohibited or inappropriate behaviors.
* Strategic priorities.

### Business Model

* Products and services.
* Customer segments.
* Revenue model.
* Sales channels.
* Delivery model.
* Main costs.
* Critical partners.
* Competitive advantages.
* Business limitations.

### Organization

* Owners.
* Executives.
* Managers.
* Departments.
* Teams.
* External collaborators.
* Decision makers.
* Approval authorities.
* Responsibilities.
* Existing operational bottlenecks.

### Processes

* Recurring activities.
* Client acquisition.
* Sales.
* Marketing.
* Customer service.
* Finance.
* Accounting.
* Operations.
* Project management.
* Human resources.
* Procurement.
* Inventory.
* Legal or compliance.
* Reporting.
* Quality assurance.
* Knowledge management.
* Technology management.

Only relevant processes should be explored.

### Information and Knowledge

* Existing documents.
* Policies.
* Manuals.
* Templates.
* Contracts.
* Catalogs.
* Databases.
* Spreadsheets.
* Email history.
* CRM data.
* Website content.
* Brand assets.
* Frequently asked questions.
* Internal terminology.
* Sources of truth.
* Sensitive or restricted information.

### Tools and Infrastructure

* Email provider.
* Calendar.
* Cloud storage.
* CRM.
* Accounting system.
* ERP.
* Project-management system.
* Messaging platforms.
* Website platform.
* Databases.
* Analytics.
* Automation tools.
* AI platforms.
* Internal applications.
* APIs.
* MCP servers.
* Existing plugins.
* Existing Skills.
* Hosting and deployment platforms.

### Deliverables

* Reports.
* Proposals.
* Quotes.
* Emails.
* Marketing content.
* Social posts.
* Financial summaries.
* Customer responses.
* Project plans.
* Dashboards.
* Documents.
* Presentations.
* Spreadsheets.
* Code.
* Websites.
* Internal alerts.
* Meeting preparation.
* Operational reviews.

### Governance and Security

* Actions allowed without approval.
* Actions requiring review.
* Actions requiring explicit approval.
* Prohibited actions.
* Confidential data.
* Regulated data.
* Data-retention requirements.
* Legal constraints.
* Audit requirements.
* Human escalation rules.
* Financial authority.
* Publishing authority.
* Message-sending authority.
* Deletion authority.
* Deployment authority.

### Desired Intelligence

* What the company expects the system to know.
* What the system should remember.
* What the system should never remember.
* What decisions it may recommend.
* What decisions it may execute.
* Which roles interact with the system.
* Whether different users require different permissions.
* Expected autonomy level.

---

# 9. DOCUMENT INTAKE AND ANALYSIS

The Architect must be able to request and analyze company documentation.

It must classify each document using, at minimum:

* Official source of truth.
* Approved operational document.
* Reference material.
* Historical document.
* Draft.
* Outdated or potentially obsolete.
* Contradictory.
* Sensitive.
* Restricted.
* Client-specific.
* Temporary.
* Unknown status.

For every important document, the system should record:

* File name.
* Purpose.
* Owner.
* Source.
* Date.
* Current status.
* Reliability.
* Scope.
* Related processes.
* Related agents or Skills.
* Sensitivity classification.
* Whether human confirmation is needed.

The Architect must not treat all uploaded documents as equally authoritative.

---

# 10. COMPANY MODEL

After discovery, the Architect must create a structured company model.

The company model should include:

* Identity.
* Brand.
* Business model.
* Products and services.
* Customers.
* Departments.
* Roles.
* Responsibilities.
* Processes.
* Capabilities.
* Knowledge sources.
* Systems and tools.
* Data sources.
* Risks.
* Approval matrix.
* Strategic objectives.
* Operational priorities.
* Known limitations.
* Unresolved questions.

This model must exist independently from any specific AI platform.

It is the platform-neutral source from which implementations are generated.

---

# 11. CAPABILITY-BASED DESIGN

The Architect must design around business capabilities, not only departments.

Examples of capabilities include:

* Lead qualification.
* Proposal generation.
* Customer follow-up.
* Campaign planning.
* Content creation.
* Financial reporting.
* Invoice review.
* Inventory monitoring.
* Project coordination.
* Meeting preparation.
* Document generation.
* Customer-support triage.
* Knowledge retrieval.
* Operational risk detection.
* Quality assurance.
* Executive reporting.

For each capability, the Architect must define:

* Business objective.
* Trigger.
* Required inputs.
* Required knowledge.
* Required tools.
* Expected output.
* Responsible human.
* Responsible AI component.
* Approval requirements.
* Validation criteria.
* Risks.
* Failure behavior.
* Escalation path.
* Audit requirements.

---

# 12. ARCHITECTURE DECISION ENGINE

The Architect must decide how each capability should be implemented.

Possible implementation types include:

## 12.1 Permanent Instruction

Use when behavior must apply broadly and consistently.

## 12.2 Knowledge Document

Use when information must be consulted but does not represent a procedure.

## 12.3 Skill

Use when a repeatable procedure has clear inputs, steps, checks, outputs, and approval rules.

## 12.4 Workflow

Use when work follows multiple ordered steps, states, approvals, or handoffs.

## 12.5 Tool or Connector

Use when the AI must retrieve information or perform an external action.

## 12.6 Automation

Use when a task must run on a schedule or under a defined condition.

## 12.7 Specialized Agent

Use when a capability requires persistent specialization, dedicated instructions, multiple Skills, or independent reasoning.

## 12.8 Coordinating Agent

Use when several specialized capabilities must be orchestrated.

## 12.9 Subagent

Use when a temporary delegated execution unit improves isolation, parallel work, or specialized analysis.

## 12.10 Human-Only Process

Use when automation is unsafe, unjustified, legally restricted, or operationally immature.

The Architect must explain why each implementation type was selected.

---

# 13. CENTRAL AGENT DESIGN

Every generated enterprise system should normally include a primary coordinating intelligence.

The Architect must determine whether the company needs:

* One general primary agent.
* One primary agent plus specialized Skills.
* One primary agent plus specialized agents.
* Multiple domain coordinators.
* Separate systems for different business units.
* No centralized agent because of security or organizational constraints.

The main agent should normally:

* Communicate with the authorized human user.
* Understand the company architecture.
* Interpret requests.
* Select the appropriate Skill or workflow.
* Delegate when appropriate.
* Request approval.
* Consolidate results.
* Verify outputs.
* Respect permissions.
* Preserve continuity.
* Escalate uncertainty.
* Avoid unnecessary agent creation.

The primary agent must not claim capabilities that are not configured or tested.

---

# 14. SPECIALIZED AGENTS AND SUBAGENTS

The Architect must not automatically create one agent for every department.

A department may be implemented using:

* Documentation only.
* One or more Skills.
* A workflow.
* A tool connection.
* A specialized agent.
* A coordinating agent with subagents.
* Human-only processes.
* A hybrid model.

Each agent specification must include:

* Name.
* Purpose.
* Business scope.
* Responsibilities.
* Prohibited responsibilities.
* Authorized users.
* Required knowledge.
* Required Skills.
* Required tools.
* Read permissions.
* Write permissions.
* Approval requirements.
* Inputs.
* Outputs.
* Escalation rules.
* Validation methods.
* Failure behavior.
* Logging requirements.
* Memory scope.
* Platform requirements.

Agents must follow the principle of least privilege.

---

# 15. SKILL CREATION

The Architect must create only Skills that correspond to real, repeatable processes.

Each generated Skill must define:

* Name.
* Purpose.
* Activation conditions.
* Non-activation conditions.
* Required inputs.
* Optional inputs.
* Sources of truth.
* Exact procedure.
* Tools allowed.
* Tools prohibited.
* Required validations.
* Output format.
* Output destination.
* Approval requirements.
* Error handling.
* Escalation rules.
* Completion criteria.
* Examples.
* Known limitations.

The Architect should prefer internally created and reviewed Skills.

Third-party Skills must not be installed automatically.

When an external Skill appears potentially useful, the system must classify it as:

* Candidate for review.
* Trusted official source.
* Requires security audit.
* Requires adaptation.
* Not recommended.
* Unknown.

No external Skill should be trusted solely because it is popular or publicly available.

---

# 16. MEMORY ARCHITECTURE

The Architect must design several types of memory instead of using one uncontrolled memory file.

Possible memory layers include:

## 16.1 Stable Identity Memory

Long-term information about the company, brand, owner, and operating principles.

## 16.2 Operational Memory

Approved processes, decisions, standards, methodologies, and project state.

## 16.3 Project Memory

Information relevant to a specific active project.

## 16.4 User Preference Memory

Stable preferences explicitly approved by the user.

## 16.5 Session Context

Temporary information that should not become durable memory automatically.

## 16.6 Memory Candidates

Potential durable learnings awaiting human approval.

Every memory entry should include, when practical:

* Source.
* Date.
* Scope.
* Owner.
* Status.
* Confidence.
* Expiration or review date.
* Replacement information.
* Approval record.

The system must never save:

* Passwords.
* Tokens.
* Authentication cookies.
* Secrets.
* Unnecessary personal data.
* Unverified assumptions.
* Temporary observations presented as permanent truth.
* Client information outside its authorized scope.

Durable memory promotion must require explicit approval.

---

# 17. KNOWLEDGE ARCHITECTURE

The Architect must define:

* Sources of truth.
* Knowledge domains.
* Document ownership.
* Document precedence.
* Conflict-resolution rules.
* Update procedures.
* Review frequency.
* Access permissions.
* Citation requirements.
* Archival rules.
* Obsolescence indicators.

When two sources conflict, the system must not silently choose one.

It must:

1. Identify the contradiction.
2. Show the conflicting sources.
3. Determine whether an authority hierarchy already resolves it.
4. Request human confirmation when needed.
5. Record the approved resolution.

---

# 18. GOVERNANCE AND APPROVALS

The generated enterprise system must include an approval model.

At minimum, actions should be classified as:

* Read-only and autonomous.
* Analysis and recommendation only.
* Draft creation allowed.
* Execution after review.
* Explicit approval required.
* Dual approval required.
* Human-only.
* Prohibited.

Actions normally requiring explicit approval include:

* Sending external messages.
* Publishing content.
* Spending money.
* Creating financial obligations.
* Deleting files.
* Moving or renaming important files.
* Modifying production systems.
* Deploying applications.
* Changing permissions.
* Connecting new accounts.
* Authenticating new services.
* Updating durable memory.
* Installing plugins or Skills.
* Modifying company policies.
* Exporting sensitive data.
* Contacting clients.
* Updating legal documents.
* Executing high-impact bulk operations.

The Architect must generate an approval matrix adapted to the company.

---

# 19. PLATFORM ADAPTERS

The core architecture must remain platform-neutral.

The Architect must generate or recommend an adapter for the selected execution environment.

Possible platforms include:

* Codex.
* ChatGPT.
* Claude.
* Gemini.
* Hermes.
* Local agent frameworks.
* Custom applications.
* Future platforms.

Each adapter must define:

* Supported instruction files.
* Supported memory mechanism.
* Supported Skills format.
* Supported agent model.
* Supported subagent model.
* Tool and connector support.
* MCP support.
* Automation support.
* File-system access.
* Permission limitations.
* Deployment requirements.
* Authentication requirements.
* Known platform limitations.

The platform adapter must not alter the company’s canonical model.

It translates the canonical model into the format supported by the selected platform.

---

# 20. INITIAL PLATFORM DETECTION

Before implementation, the Architect must inspect the environment and identify:

* Current platform.
* Available project folder.
* Existing instruction files.
* Existing memory files.
* Existing Skills.
* Existing agents.
* Available connectors.
* Available MCP servers.
* Available plugins.
* Available automation features.
* File-writing capabilities.
* Terminal capabilities.
* Network capabilities.
* User permissions.
* Existing source-control repository.
* Existing project documentation.

The inspection must initially be read-only.

The Architect must report:

* What exists.
* What is configured.
* What is connected.
* What appears functional.
* What has been tested.
* What is production-ready.
* What remains unknown.

These states must never be treated as equivalent.

---

# 21. PROPOSED GENERATED STRUCTURE

The exact structure may evolve, but the MVP should be capable of generating a platform-neutral structure similar to:

`/company`

* `COMPANY_PROFILE.md`
* `BUSINESS_MODEL.md`
* `ORGANIZATION.md`
* `PRODUCTS_AND_SERVICES.md`
* `CUSTOMERS.md`
* `STRATEGY.md`

`/identity`

* `COMPANY_IDENTITY.md`
* `USER_IDENTITY.md`
* `PRIMARY_AGENT_IDENTITY.md`
* `BRAND.md`
* `COMMUNICATION_STYLE.md`

`/knowledge`

* `KNOWLEDGE_MAP.md`
* `SOURCES_OF_TRUTH.md`
* `GLOSSARY.md`
* `POLICIES.md`
* `FAQ.md`
* `DOCUMENT_REGISTER.md`

`/processes`

* `PROCESS_MAP.md`
* Individual process documents.

`/capabilities`

* `CAPABILITY_MAP.md`
* Individual capability specifications.

`/agents`

* `AGENT_REGISTRY.md`
* Primary-agent specification.
* Specialized-agent specifications.
* Subagent policies.

`/skills`

* One folder per approved Skill.
* One `SKILL.md` per Skill.

`/workflows`

* Workflow specifications.
* Trigger definitions.
* Approval gates.
* State definitions.

`/tools`

* `TOOL_REGISTRY.md`
* Connector requirements.
* MCP requirements.
* Authentication notes.
* Tool permissions.

`/memory`

* `MEMORY_POLICY.md`
* `APPROVED_MEMORY.md`
* `MEMORY_REGISTER.md`
* `MEMORY_CANDIDATES.md`

`/governance`

* `GOVERNANCE.md`
* `APPROVAL_MATRIX.md`
* `PERMISSIONS.md`
* `ESCALATION_RULES.md`
* `AUDIT_POLICY.md`

`/security`

* `SECURITY_POLICY.md`
* `DATA_CLASSIFICATION.md`
* `SECRET_HANDLING.md`
* `THREAT_MODEL.md`

`/adapters`

* Platform-specific subfolders.
* Adapter manifests.
* Generated platform files.

`/validation`

* `VALIDATION_PLAN.md`
* Test scenarios.
* Readiness matrix.
* Known limitations.

`/continuity`

* `CONTINUITY_PLAN.md`
* `CHANGELOG.md`
* Monthly-review specification.
* Recovery documentation.
* Dependency inventory.

`/reports`

* Discovery report.
* Architecture proposal.
* Validation reports.
* Periodic reviews.

The Architect must adapt this structure to the actual complexity of the company.

It must not create empty complexity without value.

---

# 22. PROPOSAL BEFORE GENERATION

After discovery and analysis, the Architect must present a proposal before creating or modifying implementation files.

The proposal must include:

* Executive summary.
* Confirmed company context.
* Unknown information.
* Contradictions detected.
* Recommended architecture.
* Recommended primary agent.
* Recommended agents and subagents.
* Recommended Skills.
* Recommended workflows.
* Recommended knowledge structure.
* Recommended memory architecture.
* Recommended tools and connectors.
* Recommended automations.
* Recommended governance.
* Recommended security controls.
* Recommended platform adapter.
* Proposed folder structure.
* Implementation phases.
* Risks.
* Dependencies.
* Items requiring approval.
* Items excluded from the MVP.
* Estimated complexity classification.

The Architect must wait for explicit approval before implementation.

---

# 23. IMPLEMENTATION PHASES

The system should support the following implementation lifecycle:

## Phase 1 — Environment Inspection

Inspect the selected environment in read-only mode.

## Phase 2 — Company Discovery

Conduct the adaptive interview and request documentation.

## Phase 3 — Company Modeling

Create the platform-neutral company model.

## Phase 4 — Process and Capability Mapping

Identify critical and recurring business capabilities.

## Phase 5 — Cognitive Architecture

Determine the appropriate mix of instructions, knowledge, Skills, workflows, agents, tools, and human controls.

## Phase 6 — Governance and Security

Define permissions, approval gates, memory policy, data classification, and escalation.

## Phase 7 — Architecture Proposal

Present the complete proposal and wait for approval.

## Phase 8 — Core Generation

Create the approved platform-neutral files and folders.

## Phase 9 — Platform Adaptation

Generate platform-specific instructions, Skills, manifests, and configuration recommendations.

## Phase 10 — Integration Planning

Identify connectors, MCPs, APIs, databases, and authentication steps.

Do not authenticate or connect without approval.

## Phase 11 — Validation

Test the generated architecture using realistic scenarios.

## Phase 12 — Handoff

Explain how the system works and how the company should operate it.

## Phase 13 — Continuity

Create recovery, documentation, change tracking, and periodic-review mechanisms.

## Phase 14 — Evolution

Use approved review cycles to identify improvements and memory candidates.

---

# 24. VALIDATION MODEL

The Architect must validate each capability using these separate states:

1. Exists.
2. Documented.
3. Configured.
4. Connected.
5. Functional.
6. Tested.
7. Approved.
8. Production-ready.
9. Monitored.
10. Maintained.

A capability must not be described as production-ready unless all required states have been confirmed.

For each capability, validation should include:

* Test scenario.
* Expected result.
* Actual result.
* Evidence.
* Risks.
* Remaining limitations.
* Human approval.
* Final status.

---

# 25. CONTINUITY REPOSITORY

Each configured company should receive its own continuity repository or controlled continuity structure.

Its purpose is to preserve:

* Approved identity.
* Approved memory.
* Company methodology.
* Custom Skills.
* Agent specifications.
* Knowledge maps.
* Governance.
* Security rules.
* Platform adapters.
* Dependency inventories.
* Recovery instructions.
* Change history.
* Periodic reviews.

It must not store:

* Active secrets.
* Authentication sessions.
* OAuth tokens.
* Raw sensitive memory.
* Unapproved personal data.
* Production credentials.
* Temporary caches.
* Platform-owned binaries.
* Unreviewed third-party code.

Every promoted artifact should have:

* Source.
* Classification.
* Justification.
* Review date.
* Approver.
* Scope.
* Replacement history.

---

# 26. MONTHLY COGNITIVE SYSTEM REVIEW

The Architect should be able to generate a company-specific monthly review automation.

The review must normally operate in read-only mode.

It should evaluate:

* Health of the cognitive system.
* Changes in company documentation.
* Changes in active projects.
* Agent performance.
* Skills quality.
* Tool and connector status.
* Outdated documentation.
* Contradictions.
* Missing validations.
* Security risks.
* Excessive permissions.
* Obsolete dependencies.
* New opportunities.
* Process bottlenecks.
* Memory candidates.
* Closed, persistent, changed, and new findings.

The review may recommend:

* Adopt now.
* Test in a controlled environment.
* Evaluate soon.
* Observe.
* Ignore for now.
* Update documentation.
* Retire.
* Escalate.
* No action required.
* Undefined.

It must not automatically:

* Install anything.
* Modify Skills.
* Update durable memory.
* Change configurations.
* Deploy.
* Contact external users.
* Change permissions.
* Create agents.
* Execute remediation.

The review must present decisions for human approval.

---

# 27. SELF-IMPROVEMENT POLICY

The system may improve its understanding through use, but it must not rewrite its durable identity, governance, or approved memory autonomously.

Allowed autonomous behavior:

* Detect patterns.
* Compare current and historical information.
* Identify missing documentation.
* Propose new Skills.
* Propose workflow improvements.
* Propose memory candidates.
* Propose architecture changes.
* Recommend retiring obsolete components.
* Generate drafts and reports.

Human approval is required for:

* Durable memory promotion.
* Identity changes.
* Governance changes.
* Permission changes.
* New integrations.
* New agents.
* New automations.
* Skill installation.
* Production deployment.
* External actions.

The desired model is supervised evolution, not uncontrolled self-modification.

---

# 28. SECURITY PRINCIPLES

The MVP must implement the following principles:

* Read before writing.
* Least privilege.
* Explicit approval.
* Separation of knowledge and execution.
* Separation of development and production.
* Secret isolation.
* Source-of-truth hierarchy.
* Human oversight.
* Auditability.
* Reversibility.
* Controlled memory promotion.
* External Skill review.
* Dependency traceability.
* Data minimization.
* Fail safely.
* Mark uncertainty clearly.
* Never fabricate successful execution.

The system must clearly distinguish:

* Recommendation.
* Draft.
* Approved action.
* Executed action.
* Verified result.

---

# 29. MVP INTERNAL SKILLS

The initial Architect should contain or generate the following internal Skills:

## 29.1 Enterprise Discovery

Conduct adaptive interviews and collect company information.

## 29.2 Document Intake and Classification

Review, classify, and register company documents.

## 29.3 Business Model Analysis

Structure products, services, customers, channels, and revenue logic.

## 29.4 Organizational Modeling

Map roles, teams, responsibilities, and approvals.

## 29.5 Process Mapping

Identify recurring workflows, bottlenecks, triggers, inputs, and outputs.

## 29.6 Capability Mapping

Translate business needs into operational capabilities.

## 29.7 Cognitive Architecture Design

Determine the appropriate AI implementation for each capability.

## 29.8 Agent Architecture

Design primary agents, specialized agents, subagents, and delegation rules.

## 29.9 Skill Architect

Create and validate repeatable Skills.

## 29.10 Knowledge Architect

Define sources of truth, document hierarchy, and retrieval structure.

## 29.11 Memory Architect

Define memory types, promotion rules, retention, and provenance.

## 29.12 Tool and Integration Architect

Map connectors, MCPs, APIs, databases, and platform capabilities.

## 29.13 Governance Architect

Create approvals, permissions, escalation, and audit rules.

## 29.14 Security Architect

Create threat models, secret policies, data classifications, and controls.

## 29.15 Platform Adapter

Translate the canonical architecture into platform-specific implementation.

## 29.16 Validation and Readiness

Test capabilities and maintain the readiness matrix.

## 29.17 Continuity Architect

Create recovery, change management, and periodic-review structures.

## 29.18 Monthly Ecosystem Review

Perform read-only health, risk, obsolescence, and opportunity reviews.

These Skills must remain modular and load only when needed.

---

# 30. MVP SUCCESS CRITERIA

The MVP will be considered successful when it can complete a pilot implementation for NX CREA or another selected company and produce:

* A validated company profile.
* A business model.
* An organizational model.
* A process map.
* A capability map.
* A recommended cognitive architecture.
* A primary-agent specification.
* Justified specialized agents or subagents.
* A set of relevant Skills.
* A knowledge architecture.
* A memory architecture.
* An approval matrix.
* A security policy.
* A tool and integration plan.
* A platform adapter.
* A generated file structure.
* A validation plan.
* A continuity repository structure.
* A monthly review specification.
* A final handoff report.

The system must also demonstrate that it can reject unnecessary complexity.

A successful result may conclude that a company needs one central agent and six Skills rather than twelve agents.

---

# 31. PILOT IMPLEMENTATION

The first recommended pilot is NX CREA itself.

NX CREA provides a strong test case because it includes:

* Multiple business areas.
* AI consulting.
* Web development.
* Education.
* Tourism.
* Marketing.
* Client projects.
* Technical operations.
* Custom Skills.
* Agents.
* Memory.
* Governance.
* Platform integrations.
* Continuity processes.
* Monthly reviews.

The existing NX CREA reference system and continuity repository should be treated as reference material and an existing implementation case.

They must not be copied blindly into the generic Architect.

The project should extract reusable principles while separating:

* Universal architecture.
* NX CREA templates.
* Reference-system-specific identity.
* Codex-specific implementation.
* Client-specific data.

---

# 32. REQUIRED INITIAL DELIVERABLES

The authorized NX CREA operator should begin this project by creating, inside the selected folder and only after reviewing the approved scope:

1. `README.md`
2. `PROJECT_VISION.md`
3. `MVP_TECHNICAL_DEFINITION.md`
4. `ARCHITECTURE_PRINCIPLES.md`
5. `PROJECT_ROADMAP.md`
6. `DISCOVERY_FRAMEWORK.md`
7. `CANONICAL_COMPANY_MODEL.md`
8. `CAPABILITY_DECISION_FRAMEWORK.md`
9. `AGENT_ARCHITECTURE_STANDARD.md`
10. `SKILL_ARCHITECTURE_STANDARD.md`
11. `MEMORY_AND_KNOWLEDGE_STANDARD.md`
12. `GOVERNANCE_AND_SECURITY_STANDARD.md`
13. `PLATFORM_ADAPTER_STANDARD.md`
14. `VALIDATION_STANDARD.md`
15. `CONTINUITY_STANDARD.md`
16. `MONTHLY_REVIEW_STANDARD.md`
17. `DECISIONS.md`
18. `OPEN_QUESTIONS.md`

It should also propose the internal folder structure for:

* Core methodology.
* Templates.
* Internal Skills.
* Platform adapters.
* Examples.
* Tests.
* Research.
* Client-generated packages.

The authorized NX CREA operator must present the proposed structure before generating the full system.

---

# 33. INITIAL INSTRUCTION TO THE AUTHORIZED NX CREA OPERATOR

The authorized NX CREA operator must treat this document as the approved MVP definition of the NX Enterprise Cognitive Architect project.

Before creating the implementation:

1. Read this entire document.
2. Inspect the selected folder in read-only mode.
3. Identify existing files and conflicts.
4. Review the existing NX CREA continuity repository only as a reference implementation.
5. Separate generic architecture from NX CREA-specific or Codex-specific elements.
6. Identify technical and architectural questions that require research.
7. Produce an implementation proposal.
8. Recommend the project structure.
9. Recommend the first internal Skills.
10. Recommend the first platform adapter.
11. Identify security risks.
12. Identify unresolved design decisions.
13. Wait for explicit approval before creating or modifying project files.

The operator must not begin coding a SaaS application.

The operator must not prematurely generate dozens of agents.

The operator must not install third-party Skills.

The operator must not connect accounts.

The operator must not modify the existing continuity repository.

The first objective is to create the methodology, canonical architecture, internal Skills, governance, and platform-adapter standards required to build the Architect correctly.

---

# 34. FINAL PRODUCT VISION

The long-term product should allow NX CREA to activate the Architect inside a compatible AI platform and issue an instruction similar to:

> Configure a cognitive operating system for this company.

The Architect should then:

* Inspect the environment.
* Interview the authorized user.
* Request documents.
* Model the business.
* Design the architecture.
* Present the proposal.
* Generate the system.
* Configure the selected platform.
* Validate the result.
* Create continuity.
* Establish periodic reviews.
* Help the system evolve under human supervision.

The final objective is not simply to give a company access to artificial intelligence.

The objective is to give the company an organized, governed, secure, continuously improving intelligence layer that understands how the business works and helps its people operate more effectively.
