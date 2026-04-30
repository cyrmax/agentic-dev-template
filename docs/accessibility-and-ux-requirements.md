# Accessibility And UX Requirements

## Purpose

This document captures accessibility, usability, operator experience, and human-facing communication requirements for the project.

In a new project, replace placeholders with concrete requirements. If the project has no direct UI, apply these rules to APIs, CLI output, logs, telemetry, device feedback, documentation, and support workflows.

## Target Experience

The system should feel:

- reliable
- understandable
- predictable
- recoverable
- respectful of user or operator time
- appropriate for the target audience and context

It should not feel:

- fragile
- misleading
- surprising without explanation
- dependent on hidden knowledge
- hostile to mistakes
- impossible to diagnose

## Audience And Context

- Primary users or operators: `[PRIMARY_USERS_OR_OPERATORS]`
- Template operator-facing language: `Russian`
- Primary language for product user-facing communication: `[PRIMARY_INTERFACE_LANGUAGE]`
- Accessibility requirements: `[ACCESSIBILITY_REQUIREMENTS]`
- Relevant assistive technologies: `[ASSISTIVE_TECHNOLOGIES]`
- Environmental constraints: `[ENVIRONMENTAL_CONSTRAINTS]`
- Skill level assumptions: `[SKILL_LEVEL_ASSUMPTIONS]`

If these are unknown and the answer would affect UX, wording, navigation, API behavior, or supportability, agents must ask before implementing.

Template documentation is Russian by default because the expected operator environment is Russian-speaking. This does not force the concrete product's UI, CLI, API messages, logs, errors, or code-level user messages to be Russian. Record the product language decision explicitly for each instantiated project.

## Accessibility Principles

Accessibility is a design-time constraint, not a polishing pass.

Depending on project type, consider:

- keyboard access
- screen reader support
- touch target size
- color contrast
- captions or transcripts
- reduced-motion behavior
- language clarity
- predictable focus
- semantic structure
- error recovery without visual-only cues
- hardware indicators that are perceivable in the target environment
- API and CLI output that can be parsed and understood reliably

For backend, embedded, and automation projects, accessibility includes the ability for operators to understand state, diagnose failure, and recover without undocumented procedures.

## Understandable Language

Messages should be:

- clear
- concise
- consistent in terminology
- appropriate for the user's skill level
- localized when the project requires localization
- free of unnecessary blame, jargon, and ambiguity

Treat wording as product quality. Error messages, logs intended for operators, status labels, prompts, and API error descriptions all shape the user experience.

## Predictable Navigation And State

Users or operators must be able to understand:

- where they are
- what state the system is in
- what input or action is expected
- what just happened
- what failed
- what they can do next
- how to recover or exit safely

If the system has modes, sessions, jobs, workflows, screens, dialogs, firmware states, or deployment phases, entering and leaving them must be explicit and understandable.

## UX Constraints

Default constraints:

- Do not create unexplained silence after user or operator action.
- Do not provide contradictory feedback.
- Do not make success or failure visible only through one fragile channel.
- Do not activate commands in the wrong context.
- Do not hide long-running work without progress or status where status matters.
- Do not require users to infer state from implementation details.
- Do not make recovery depend on chat history or undocumented tribal knowledge.

Add project-specific forbidden outcomes here:

- `[FORBIDDEN_OUTCOME_1]`
- `[FORBIDDEN_OUTCOME_2]`

## Error Experience

Errors should:

- explain what failed
- avoid misleading certainty
- avoid blameful wording
- describe recovery when known
- preserve relevant user data or device state where possible
- log diagnostic detail at the right level without leaking secrets

For destructive, irreversible, or safety-sensitive actions, require explicit confirmation or safeguards appropriate to the project.

## Feedback Timing

Feedback should be timely enough to be useful, but not so noisy that it becomes exhausting or operationally useless.

Repeated actions, retries, reconnects, or polling loops should not generate chaotic, contradictory, or unbounded output.

## Validation Questions

Before accepting a UX-sensitive change, ask:

- Would the target user or operator understand what happened?
- Would they know what to do next?
- Is failure clear without being alarmist?
- Is success reported only after real completion?
- Does the behavior remain understandable after repeated actions or errors?
- Does the wording match the documented audience and language?
- Are accessibility requirements preserved or improved?
