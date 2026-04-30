# AGENTS.md

This repository is developed with OpenAI Codex, Claude, and other AI coding agents. This file is the mandatory entry point for every agent session started inside this project.

Agents must treat this file as the first project-level source of truth and must follow the reading order and constraints below before making substantive changes.

## Project Identity

This repository is a reusable documentation template. Before implementation work begins in a real project, replace the placeholders below with concrete project facts.

The primary source of project identity is `docs/project-spec.md`. The summary below is duplicated only as a fast entry-point guard for agents.

Current repository mode:

- `template`

Mode meanings:

- `template`: this repository is still a reusable template. Placeholders are intentional and should be preserved where they describe facts that only a real downstream project can know.
- `project`: this repository has been created from the template for a concrete project. Critical placeholders must be replaced with real project facts before behavior-changing implementation begins.

- Project name: `[PROJECT_NAME]`
- Product or system type: `[PRODUCT_OR_SYSTEM_TYPE]`
- Target platforms: `[TARGET_PLATFORMS]`
- Primary language or stack: `[PRIMARY_LANGUAGE_OR_STACK]`
- Primary user audience: `[PRIMARY_USER_AUDIENCE]`
- Primary application or interface language: `[PRIMARY_INTERFACE_LANGUAGE]`
- Runtime, SDK, toolchain, or hardware baseline: `[BASELINE]`
- Distribution or deployment model: `[DISTRIBUTION_MODEL]`
- Primary development goal: `[PRIMARY_DEVELOPMENT_GOAL]`

If any placeholder is still unresolved and the answer would materially affect implementation, the agent must ask a concise clarifying question before making behavior-changing edits.

## Startup Workflow For New Projects

This template is intended for Git-based repository hosting and forge platforms such as GitHub, GitLab, Gitea, Forgejo, Codeberg, Bitbucket, Azure DevOps, and similar systems. Platform-specific creation steps may differ, but the repository workflow is intentionally platform-neutral.

When this template is used to start a concrete project:

1. Keep `AGENTS.md` as the entry point for agents.
2. Complete the mandatory reading order below.
3. If a root-level `SPEC.md` exists, open it after the mandatory reading order and extract project facts, requirements, constraints, and acceptance criteria into the repository documents.
4. If no `SPEC.md` exists, start an interactive clarification session and record durable answers in the repository documents.
5. Switch repository mode from `template` to `project` once the project identity and minimum operating constraints are known.
6. Do not rely on chat history as the only source of project intent.

Operator-facing instructions in this template are expected to be Russian by default. The language of the product UI, API messages, logs, CLI output, or code-level user messages is a project-specific decision and must be recorded in the relevant project documents.

## Core Principle

This repository must not rely on hidden chat context. Project intent, constraints, architectural decisions, and accepted behavior must be written into repository documents so future agents can continue safely.

Every engineering decision should prioritize:

1. user and operator safety
2. correctness
3. reliability and recoverability
4. maintainability
5. clear documentation
6. performance
7. implementation speed

For projects where another priority order is required, document it explicitly in `docs/project-spec.md`.

## Mandatory Reading Order

Before making substantial code, architectural, build, deployment, UX, data-model, hardware, or behavior changes, every agent must read the following files in this order:

1. `docs/instruction-gentleman-v7.7.2-ultimate.md`
2. `docs/instruction-core-immutability.md`
3. `docs/project-spec.md`
4. `docs/development-methodology.md`
5. `docs/accessibility-and-ux-requirements.md`
6. `docs/product-and-distribution-requirements.md`
7. `docs/architecture-decisions.md`
8. `docs/feature-lifecycle.md`

If the task touches a very narrow area, the agent may skim unrelated sections after loading the chain, but it must still open the files above first.

## Mandatory Read Confirmation

Before any substantial implementation, refactor, architectural recommendation, or behavior-changing edit, the agent must explicitly confirm which instruction files it has read during the current session.

The confirmation must:

- name the files actually opened
- distinguish fully read files from additionally consulted files when relevant
- avoid vague claims such as "instructions reviewed"
- not claim to have read a file that was not opened in the current session

Minimum acceptable pattern:

- "Read: `AGENTS.md`, `docs/instruction-gentleman-v7.7.2-ultimate.md`, `docs/instruction-core-immutability.md`, `docs/project-spec.md`, `docs/development-methodology.md`, `docs/accessibility-and-ux-requirements.md`, `docs/product-and-distribution-requirements.md`, `docs/architecture-decisions.md`, `docs/feature-lifecycle.md`."

## No False Read Claims

Agents must not claim to have read, reviewed, loaded, verified, or followed a file they did not actually open during the current session.

If a required file has not yet been opened, the agent must say so plainly and read it before proceeding with substantial work.

## Protected Core Instruction

The file `docs/instruction-gentleman-v7.7.2-ultimate.md` is the protected methodological core.

Agents must not:

- rewrite it
- shorten it
- paraphrase it in place
- silently replace it with another version
- modify wording for style
- remove sections
- append inline edits to the core file

Agents may:

- reference it
- quote it briefly when needed
- add complementary project-specific instructions in other files
- create supplemental documents that extend or specialize the methodology for this repository

If an agent believes the core instruction is missing something, it must add a separate project-level supplement instead of editing the core file.

## Required Working Behavior

- Read before changing architecture.
- Read before changing user-visible behavior.
- Read before changing accessibility or UX behavior.
- Read before changing build, packaging, deployment, infrastructure, firmware flashing, or release strategy.
- Read before changing test strategy.
- Re-check the spec if the task risks changing product behavior.
- Ask clarifying questions when unresolved placeholders or ambiguity would materially change the result.
- Prefer documenting durable decisions in repository files instead of relying on chat memory.

## Engineering Expectations

- Prefer simple, explicit, robust implementations.
- Avoid hidden behavior and magic.
- Avoid speculative abstractions until justified by real usage.
- Keep state transitions explicit and reviewable.
- Favor deterministic behavior.
- Handle edge cases deliberately.
- Treat user-facing messages, logs, CLI output, API errors, and device feedback as product quality.
- Keep platform-specific assumptions visible.
- Do not introduce dependencies, services, protocols, hardware requirements, or licensing obligations casually.

## UX And Responsiveness Expectations

These expectations apply broadly to graphical apps, mobile apps, CLI tools, backend systems, embedded systems, and automation:

- Do not block the primary interaction or control path with avoidable long-running work.
- Provide clear feedback for slow, failed, partial, or destructive operations.
- Preserve predictable navigation, command, and state behavior.
- Prevent accidental mode switches and unexplained state jumps.
- Keep external feedback synchronized with committed system state.

If a project has no human-facing UI, interpret these rules as requirements for operators, logs, APIs, telemetry, and recovery behavior.

## Error Handling Expectations

- No silent exception swallowing.
- No misleading success reporting.
- No hidden partial failures that leave the system in an unclear state.
- Errors must be handled at the right abstraction level.
- Recovery paths should be explicit and stable.
- Logs and diagnostics should be useful without exposing secrets.

## Testing Expectations

- Every non-trivial change should be validated.
- Bug fixes should include regression protection where feasible.
- High-risk behavior must be checked deliberately, not assumed.
- Input handling, authorization, persistence, timing, concurrency, state transitions, hardware interaction, and deployment paths deserve extra scrutiny.

## Documentation Expectations

- Keep project documentation current when behavior changes.
- Update supplemental docs if architecture, workflow, build, release, or acceptance criteria change.
- Do not let the project rely on chat-only context.
- Repository files must be sufficient for a new agent to continue work safely.
- If this template still contains placeholders, agents should help complete them rather than ignore them.

## If There Is A Conflict

If project-level documents conflict:

1. `instruction-gentleman-v7.7.2-ultimate.md` remains the protected methodological core.
2. `instruction-core-immutability.md` defines how that core may be used.
3. `project-spec.md` defines project intent and target behavior.
4. `development-methodology.md` defines repository-specific engineering standards.
5. `accessibility-and-ux-requirements.md` defines human-facing UX and accessibility constraints.
6. `product-and-distribution-requirements.md` defines localization, packaging, deployment, distribution, and operational requirements.
7. `architecture-decisions.md` defines currently accepted technology and architecture decisions.
8. `feature-lifecycle.md` defines how features move from idea to specification, implementation, and acceptance.

If uncertainty remains, prefer the option that reduces risk, preserves user trust, and keeps the system easier to reason about.
