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

No project-specific architecture decisions are accepted yet.

Add decisions below as they become real.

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
