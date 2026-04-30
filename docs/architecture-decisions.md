# Architecture Decisions

## Purpose

This document records concrete architecture and technology decisions that have already been accepted for this repository.

It exists so future agents and maintainers do not need chat history to understand:

- what architectural direction was chosen
- which technologies were accepted
- which alternatives were rejected
- how responsibilities are divided between major components
- which decisions are still open

## Decision Status

The decisions in this document are current repository-level decisions unless explicitly superseded by a later repository change.

They should be treated as stronger guidance than brainstorming notes, but weaker than the protected methodological core and explicit user instructions.

## How To Record A Decision

Use this structure for each meaningful decision:

- ID: `ADR-XXXX`
- Status: `proposed | accepted | superseded | rejected`
- Date: `YYYY-MM-DD`
- Context:
- Decision:
- Consequences:
- Alternatives considered:
- Follow-up work:

Agents should add or update decisions when architecture, platform, dependency, deployment, persistence, public API, hardware, security, or operational behavior changes.

## Current Architecture Summary

This template has no project-specific architecture yet.

Replace this section with a concise description of the selected architecture after the project direction is known.

- Architecture style: `[ARCHITECTURE_STYLE]`
- Primary modules or services: `[PRIMARY_MODULES_OR_SERVICES]`
- Data ownership model: `[DATA_OWNERSHIP_MODEL]`
- Interface model: `[INTERFACE_MODEL]`
- Deployment model: `[DEPLOYMENT_MODEL]`
- Platform integration points: `[PLATFORM_INTEGRATIONS]`

If these facts are unknown, agents must not invent them. Ask for clarification or propose options with clear tradeoffs.

## Accepted Decisions

Template-level decisions are accepted below. Project-specific architecture decisions are still absent until this template is instantiated for a concrete project.

### ADR-0001 Protected Core Is Immutable

- ID: `ADR-0001`
- Status: `accepted`
- Date: `2026-04-30`
- Context: The repository includes a protected methodological core in `docs/instruction-gentleman-v7.7.2-ultimate.md`.
- Decision: Preserve the core file exactly and add project-specific extensions in separate documents.
- Consequences: Agents may reference the core, but must not edit, shorten, translate in place, reformat, replace, delete, or silently upgrade it.
- Alternatives considered: Editing the core directly for local needs; rejected because it would mix stable methodology with project-specific guidance.
- Follow-up work: Keep supplemental rules narrow and reviewable.

### ADR-0002 Repository Documents Are The Source Of Truth

- ID: `ADR-0002`
- Status: `accepted`
- Date: `2026-04-30`
- Context: Agent sessions may be restarted, compacted, or handed off.
- Decision: Durable project intent, constraints, decisions, and accepted behavior must be written into repository documents.
- Consequences: Chat history can clarify work in progress, but must not be the only record for requirements or architecture.
- Alternatives considered: Relying on agent memory or chat context; rejected because it is fragile across sessions.
- Follow-up work: Update relevant docs whenever behavior, workflow, architecture, distribution, security, privacy, or acceptance criteria change.

### ADR-0003 Specification First Workflow

- ID: `ADR-0003`
- Status: `accepted`
- Date: `2026-04-30`
- Context: AI agents can overbuild or implement ambiguous requests too early.
- Decision: Non-trivial product, API, UX, architecture, hardware, deployment, or data-model work should be clarified and specified before implementation.
- Consequences: Feature cards and acceptance criteria are expected for meaningful changes.
- Alternatives considered: Direct implementation from vague prompts; rejected for non-trivial work because it increases rework and hidden assumptions.
- Follow-up work: Use `docs/features/TEMPLATE.md` or `docs/features/MINI-TEMPLATE.md` depending on change size and risk.

### ADR-0004 One Feature File Per Feature

- ID: `ADR-0004`
- Status: `accepted`
- Date: `2026-04-30`
- Context: Feature work needs to remain independently reviewable and easy for future agents to resume.
- Decision: Store feature cards as individual Markdown files under `docs/features/`.
- Consequences: Feature status, scope, acceptance criteria, and revision notes stay close to each feature.
- Alternatives considered: A single backlog file; rejected as the default because it is harder to review and more conflict-prone.
- Follow-up work: Name feature files using `F-0001-short-title.md`.

### ADR-0005 Git History Replaces A Separate Changelog

- ID: `ADR-0005`
- Status: `accepted`
- Date: `2026-04-30`
- Context: This template is maintained as a Git repository.
- Decision: Do not add a separate `CHANGELOG.md` for the template. Use Git history as the change record.
- Consequences: Commits should be meaningful enough to reconstruct template evolution.
- Alternatives considered: Maintaining a dedicated changelog; rejected because it duplicates Git for this template.
- Follow-up work: Reconsider only if releases or external distribution require curated release notes.

### ADR-0006 Git Platform Neutrality

- ID: `ADR-0006`
- Status: `accepted`
- Date: `2026-04-30`
- Context: The template may be used through GitHub, GitLab, Gitea, Forgejo, Codeberg, Bitbucket, Azure DevOps, or similar platforms.
- Decision: Keep repository structure and onboarding platform-neutral. Platform-specific differences belong in onboarding text, not in divergent template structure.
- Consequences: The workflow assumes ordinary Git repository semantics, not one provider's proprietary feature set.
- Alternatives considered: Optimizing the template for one forge; rejected because portability is a core use case.
- Follow-up work: Add provider-specific notes only when they materially affect adoption.

### ADR-0007 Template License Is MIT

- ID: `ADR-0007`
- Status: `accepted`
- Date: `2026-04-30`
- Context: The template is intended to be copied, modified, and used in public, private, commercial, and internal repositories.
- Decision: License this repository under MIT and preserve third-party MIT attribution for the imported Instruction Gentleman core.
- Consequences: Downstream projects can reuse the template with minimal licensing friction while keeping required copyright and license notices.
- Alternatives considered: Apache-2.0; rejected as unnecessary for this template because the simpler MIT terms fit the intended copying workflow.
- Follow-up work: Keep `LICENSE`, `THIRD_PARTY_NOTICES.md`, and `licenses/instruction-gentleman-MIT.txt` current if imported material changes.

## Rejected Directions

No project-specific directions are rejected yet.

Record rejected options when the reason matters for future agents.

## Module Or Component Boundaries

Define component responsibilities here once the project has enough shape.

Suggested format:

`[ComponentName]`

- responsibility:
- owns:
- does not own:
- dependencies:
- failure behavior:
- testing approach:

Avoid mixing unrelated responsibilities in one component just because it is faster in the short term.

## Data And State Ownership

Record:

- source of truth for important state
- persistence boundaries
- cache rules
- migration strategy
- concurrency model
- recovery behavior after partial failure

If state ownership is unclear, implementation should pause for clarification before complexity grows.

## Integration Boundaries

Record assumptions about:

- external APIs
- databases
- queues
- filesystems
- devices
- sensors
- native libraries
- operating system services
- cloud services
- third-party SDKs

Each integration should have documented ownership, failure behavior, timeout or retry expectations, and testing strategy where relevant.

## Logging And Observability Strategy

Record how the system can be diagnosed.

- Log location or sink: `[LOG_LOCATION_OR_SINK]`
- Log levels: `[LOG_LEVEL_POLICY]`
- Metrics: `[METRICS_POLICY]`
- Tracing: `[TRACING_POLICY]`
- Crash or error reporting: `[ERROR_REPORTING_POLICY]`
- Sensitive data restrictions: `[SENSITIVE_DATA_RESTRICTIONS]`

Logs should help reconstruct what the system saw, decided, and attempted without exposing secrets.

## Open Architecture Questions

Use this section to guide future clarification instead of letting agents guess.

- `[OPEN_QUESTION_1]`
- `[OPEN_QUESTION_2]`
- `[OPEN_QUESTION_3]`
