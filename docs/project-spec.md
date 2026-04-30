# Project Specification

## Purpose

This document is the project-specific product or system specification. In a new repository, replace placeholders with concrete facts before major implementation work begins.

If a placeholder is still unresolved and would materially affect design, agents must ask a clarifying question and record the answer here.

## Repository Mode

Current mode:

- `template`

Mode meanings:

- `template`: this repository is still a reusable documentation template. Placeholders are expected and should remain where only a downstream project can provide the real value.
- `project`: this repository has been created from the template for a concrete project. Critical placeholders must be replaced with real facts before behavior-changing implementation begins.

To switch to `project` mode, replace the current mode above, fill the minimum project identity and operating constraints, and update related documents so future agents do not depend on chat history.

## Initial Requirements Source

When a new project starts from this template:

- If root-level `SPEC.md` exists, agents should read it after the mandatory `AGENTS.md` reading chain and extract durable requirements into this document and related docs.
- If `SPEC.md` does not exist, agents should begin an interactive clarification session and write durable answers into repository documents.
- `SPEC.md` may remain as an input artifact, but accepted project facts should not live only there if they affect implementation, architecture, UX, distribution, security, privacy, or testing.

## Project Summary

- Project name: `[PROJECT_NAME]`
- Product or system type: `[PRODUCT_OR_SYSTEM_TYPE]`
- Primary purpose: `[PRIMARY_PURPOSE]`
- Target users or operators: `[TARGET_USERS_OR_OPERATORS]`
- Target platforms or environments: `[TARGET_PLATFORMS_OR_ENVIRONMENTS]`
- Primary implementation stack: `[PRIMARY_STACK]`
- Baseline runtime, SDK, toolchain, or hardware: `[BASELINE]`
- Current maturity: `[prototype | internal | beta | production | other]`

## Target Users And Stakeholders

Describe who the system is for.

Potential categories:

- end users
- administrators or operators
- maintainers
- developers integrating with the system
- support staff
- auditors or reviewers
- hardware technicians

Record important user constraints, such as language, accessibility needs, device limitations, connectivity, security context, field conditions, or skill level.

## Product Goals

Record the outcomes this project must achieve.

- `[GOAL_1]`
- `[GOAL_2]`
- `[GOAL_3]`

## Explicit Non-Goals

Record what this project intentionally does not try to solve now.

- `[NON_GOAL_1]`
- `[NON_GOAL_2]`
- `[NON_GOAL_3]`

Non-goals prevent agents from overbuilding, inventing scope, or importing assumptions from unrelated projects.

## Operating Context

Describe where and how the system runs.

Examples:

- desktop application
- mobile application
- web application
- backend service
- command-line tool
- embedded firmware
- microcontroller project
- automation script
- library or SDK
- data pipeline

For each relevant context, record constraints such as offline operation, network availability, battery, memory, CPU, storage, latency, permissions, sensors, peripherals, cloud services, or deployment environment.

## Functional Expectations

List expected capabilities at a high level. Keep this section stable and product-oriented; detailed behavior belongs in feature specs under `docs/features/`.

- `[CAPABILITY_1]`
- `[CAPABILITY_2]`
- `[CAPABILITY_3]`

## Behavioral Constraints

Record behavior that must remain true across features.

Suggested defaults:

- Do not surprise users or operators with unexplained state changes.
- Do not discard user data, progress, configuration, or device state silently.
- Do not report success before the operation is actually complete.
- Do not hide partial failures.
- Do not make recovery depend on undocumented knowledge.
- Do not assume ideal input, perfect connectivity, or permanently available external services.

## Quality Bar

Regressions in the following areas should be treated as serious unless the project explicitly says otherwise:

- correctness of core behavior
- data integrity
- startup and shutdown reliability
- error handling and recovery
- responsiveness of primary control paths
- security and privacy boundaries
- compatibility with target platforms
- observability and diagnosability
- deployment or update reliability

Add project-specific high-risk areas here:

- `[HIGH_RISK_AREA_1]`
- `[HIGH_RISK_AREA_2]`

## Technical Constraints

Record constraints that affect implementation.

- Required stack: `[REQUIRED_STACK]`
- Supported platforms: `[SUPPORTED_PLATFORMS]`
- Minimum versions: `[MINIMUM_VERSIONS]`
- Required integrations: `[REQUIRED_INTEGRATIONS]`
- Forbidden or risky technologies: `[FORBIDDEN_OR_RISKY_TECHNOLOGIES]`
- Performance constraints: `[PERFORMANCE_CONSTRAINTS]`
- Security constraints: `[SECURITY_CONSTRAINTS]`
- Data constraints: `[DATA_CONSTRAINTS]`

If these are unknown, agents should identify the missing facts before making irreversible architecture choices.

## Documentation Constraint

This repository must remain understandable from files in the repository alone. Another agent must be able to continue work safely without relying on prior chat context.

## Change Management Guidance

When proposing or implementing changes, ask:

- Does this align with the documented project purpose?
- Does this reduce or increase ambiguity?
- Does this improve or weaken reliability?
- Does this preserve the documented platform and deployment constraints?
- Does this make the system easier or harder to reason about?
- Does this introduce a security, privacy, data-loss, accessibility, or operational risk?
- Are tests, documentation, and acceptance criteria sufficient for the risk level?

If the answer is unclear, the change requires more clarification, more validation, or a simpler design.
