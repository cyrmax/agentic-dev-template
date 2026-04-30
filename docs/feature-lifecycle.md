# Feature Lifecycle

## Purpose

This document defines the repository workflow for turning an idea into:

- a clarified feature or change specification
- an implemented change
- an accepted change with documented behavior

The goal is to reduce ambiguity before coding and to keep the repository usable by future agents without relying on chat history.

## Core Rule

For this repository, non-trivial work should normally follow this order:

1. idea capture
2. clarification
3. specification
4. implementation by explicit user command
5. verification
6. acceptance or revision

Agents should not jump directly from a vague idea to code unless the user explicitly asks for that and the ambiguity is genuinely trivial.

## What Counts As A Feature

In this template, "feature" means any meaningful user-facing, operator-facing, API-facing, hardware-facing, or architecture-relevant change.

Examples:

- UI screen or workflow
- CLI command
- API endpoint
- background job
- data import or export
- embedded device behavior
- hardware integration
- infrastructure automation
- library capability
- security or permission behavior
- deployment or update workflow

## Feature Status Model

Each feature should have one of the following statuses:

- `idea`
- `clarifying`
- `specified`
- `in-progress`
- `implemented`
- `revision-needed`
- `accepted`

## Status Meanings

`idea`

- the user has described the change
- it has not yet been clarified enough for implementation

`clarifying`

- the agent is converting the idea into a precise behavior description
- open questions, assumptions, and unresolved edges are still present

`specified`

- the feature is documented well enough to implement without guessing core behavior
- acceptance criteria are written
- important ambiguities are resolved or explicitly recorded

`in-progress`

- implementation has started by explicit user command

`implemented`

- the agent believes the feature is coded and documented sufficiently for user testing
- user verification is still required

`revision-needed`

- user testing found issues, regressions, UX problems, operational problems, or unmet requirements
- the next iteration must address documented feedback

`accepted`

- the user has verified the feature and confirmed that it is complete enough for the current scope

## Required Workflow

### 1. Idea Capture

The user describes a product, system, or engineering change.

The agent should record it as a distinct feature candidate rather than keeping it only in chat memory when the change is non-trivial or likely to continue across sessions.

### 2. Clarification

The agent acts as technical writer, product analyst, and scope controller.

The agent should:

- restate the feature clearly
- identify ambiguity
- ask targeted follow-up questions when needed
- propose defaults when ambiguity is low-risk and reviewable
- explicitly separate confirmed behavior from assumptions
- document unresolved placeholders

### 3. Specification

Before implementation, the feature should be documented in a form that minimizes guessing.

At minimum, a feature specification should include:

- feature ID
- title
- status
- user or operator value
- scope
- out of scope
- primary behavior or flow
- inputs and outputs
- error and recovery behavior
- acceptance criteria
- open questions or resolved decisions

Add project-specific sections when relevant, such as accessibility, security, privacy, API compatibility, hardware behavior, migration behavior, performance, or deployment.

### 4. Implementation

A feature should be implemented after the user explicitly asks to implement it or when the current task unambiguously requires implementation.

Acceptable examples:

- "Implement this feature."
- "Start coding this mode."
- "Proceed with implementation."
- "Fix this bug."
- "Add the endpoint described in the spec."

Until then, the agent should remain in specification mode for ambiguous product work.

### 5. Verification

After implementation, the agent must report:

- what was implemented
- what was verified
- what still needs user verification
- any known limitations or risks
- recommended test steps when manual testing is needed

### 6. Acceptance Or Revision

If the user confirms the feature works as intended:

- the feature status becomes `accepted`
- repository documentation should reflect final behavior where appropriate

If the user reports problems:

- the feature status becomes `revision-needed`
- the reported issues should be documented
- the next iteration should work from those specific findings rather than from vague memory

## Feature Documentation Model

The repository should distinguish between:

- not-yet-implemented features
- implemented but not yet accepted features
- accepted features

Agents should keep this distinction explicit.

## Storage Decision

Feature cards should normally be stored in:

- `docs/features/`

Default pattern:

- one feature per file
- stable feature ID in the filename
- repository template used for consistency
- use `docs/features/MINI-TEMPLATE.md` for small, low-risk changes where the full template is unnecessary
- use `docs/features/TEMPLATE.md` for substantial, cross-cutting, UX-sensitive, security-sensitive, API, hardware, deployment, or data-model changes

The repository should not default to one giant backlog file unless the user explicitly requests that format later.

## Writing Rules For Feature Specs

Feature specifications should be written so another agent can implement them without relying on the chat where they were discussed.

That means:

- behavior should be explicit
- terminology should be consistent
- inputs, outputs, commands, screens, states, protocols, or hardware signals should be stated clearly when relevant
- edge cases should be recorded when known
- security, accessibility, data, and recovery behavior should not be left as implication alone

## Clarification Guidance

Ask questions when missing information would materially change:

- user-visible behavior
- operator workflow
- API contract
- data model
- security or privacy behavior
- state transitions
- hardware behavior
- deployment behavior
- acceptance criteria

Propose defaults instead of asking unnecessary questions when:

- the risk is low
- the assumption is easy to revise later
- the repository already points strongly toward one option

## Acceptance Criteria Rule

Every non-trivial feature should have acceptance criteria before implementation begins.

Acceptance criteria should be concrete enough that the user can test them.

Good criteria specify:

- what input or condition is used
- what output or state is expected
- what happens on invalid input or failure
- what persists or does not persist
- what is logged, exposed, or returned
- what compatibility or accessibility constraints must hold

## Documentation Update Rule

When a feature reaches `accepted`, update whichever documents are needed so the accepted behavior is preserved outside chat.

Possible update targets include:

- product specification
- architecture decisions
- accessibility and UX requirements
- product and distribution requirements
- dedicated feature or mode documents
- API or protocol documentation
- runbook or deployment documentation

## Minimal Operating Principle

The default repository behavior should be:

- specify first
- implement second
- verify third
- accept fourth

This is the normal path unless the user explicitly chooses otherwise or the task is a small, unambiguous fix.
