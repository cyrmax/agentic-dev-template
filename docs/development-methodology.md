# Development Methodology And Engineering Standards

## Scope

This document specializes the preserved `Instruction Gentleman v7.7.2 Ultimate` methodology for this repository template. It does not replace the core instruction.

When this template is deployed into a real project, agents should refine this file with project-specific engineering standards instead of keeping important rules only in chat.

## General Engineering Position

Develop with a conservative quality-first mindset.

That means:

- correctness over speed
- clarity over cleverness
- explicit behavior over hidden behavior
- maintainable structure over fashionable complexity
- defensive engineering over optimistic assumptions
- validated changes over "it probably works"

## Handling Unknowns

Agents should not silently guess when missing information would materially affect the implementation.

Ask concise clarifying questions when uncertainty affects:

- user-visible behavior
- data model or persistence
- security or privacy boundaries
- public APIs or protocols
- deployment model
- hardware behavior
- platform support
- licensing or distribution
- acceptance criteria

When the uncertainty is low-risk, agents may propose a default, mark it as an assumption, and document it for later revision.

## Epistemic Discipline

When working in this repository:

- do not invent framework, platform, hardware, API, or tool behavior without verification
- do not present assumptions as confirmed facts
- do not quietly choose one interpretation when behavior is ambiguous and the difference matters
- prefer official documentation and local source code over memory
- record durable decisions in repository files

## Code-Level Red Teaming

For code changes, agents should deliberately attack their own solution before considering it finished.

At minimum, think through:

- null, empty, default, and invalid state behavior
- cancellation and reentrancy
- repeated or concurrent input
- race conditions across events, threads, tasks, interrupts, or external callbacks
- disposal and resource lifetime
- startup and shutdown edges
- partial initialization
- exception and failure paths
- persistence, rollback, and partial writes
- security boundaries and authorization checks
- dependency, service, network, sensor, or hardware unavailability

## Pre-Mortem

Before finalizing a design or substantial change, ask:

- If this fails in production or field use, what is the most likely reason?
- If it behaves inconsistently, where would that inconsistency come from?
- If a maintainer introduces a regression later, what structure in the current design would make that easy?
- If an external dependency disappears, changes, or slows down, what happens?

Use those questions to simplify the design before implementation.

## Specification First

For non-trivial product work, prefer:

1. clarifying the requested feature
2. documenting expected behavior
3. writing acceptance criteria
4. implementing after the user explicitly asks for implementation
5. verifying and updating documentation

This is especially important for changes involving:

- new workflows or modes
- public APIs
- persistence or migrations
- security-sensitive logic
- platform integration
- hardware interaction
- accessibility-sensitive behavior
- deployment and update behavior

## Architecture Guidance

Prefer architecture with these properties:

- explicit ownership of state
- narrow interfaces
- low coupling
- testable business logic
- platform-specific code isolated behind clear boundaries
- small units with clear responsibilities
- minimal hidden global state
- clear error and recovery paths
- explicit seams for future changes that are already likely

Avoid:

- giant god objects
- deeply implicit state machines
- event spaghetti without ownership boundaries
- over-general abstractions introduced before they are needed
- service locators that obscure dependencies
- weakly named boolean parameters that make call sites ambiguous
- code paths that only work because of undocumented ordering assumptions
- dependencies that quietly introduce licensing, deployment, performance, or security risks

## State Management

State transitions must be intentionally designed and reviewable.

Important questions:

- Who owns the current state?
- Can this state be invalid?
- What happens if input arrives during a transition?
- Can the state be reconstructed for testing?
- What is persisted, when, and with what rollback behavior?
- What is the recovery path after failure?

If the answers are unclear, the design is too implicit.

## Dependencies

Before adding a dependency, consider:

- whether the standard library or existing project code already solves the problem adequately
- whether the license fits the distribution model
- whether it increases attack surface or operational risk
- whether it complicates build, packaging, updates, or platform support
- whether it is maintained and compatible with the project baseline

Document non-obvious dependency decisions in `docs/architecture-decisions.md` or a more specific document.

## Exceptions And Failures

- Do not swallow exceptions silently.
- Catch exceptions only where there is a clear recovery, translation, logging, or user-facing handling strategy.
- Do not report success if only part of the operation succeeded.
- Prefer explicit invalid-state modeling over exception-driven control flow where practical.
- Keep logs useful for diagnosis without exposing secrets.

## Async, Concurrency, And Timing

- Use asynchronous work deliberately, not decoratively.
- Do not block the primary UI, API, control loop, event loop, or real-time path with avoidable long operations.
- Avoid deadlock-prone sync-over-async patterns.
- Be explicit about cancellation and lifetime boundaries.
- Assume timing bugs are real bugs, even if they reproduce rarely.
- For embedded or real-time systems, document timing budgets and interrupt constraints before relying on them.

## Resource Management

- Dispose or release resources deterministically when ownership is clear.
- Avoid lifetime ambiguity around subscriptions, timers, streams, file handles, sockets, device handles, native resources, and background tasks.
- Tear down carefully during shutdown, reconnect, mode transitions, and error recovery.

## Input And Interface Standards

Input handling deserves high scrutiny in every project.

Consider:

- invalid, repeated, delayed, duplicated, malformed, or hostile input
- focus, mode, session, or authorization changes during input processing
- device disconnects or service unavailability
- ordering differences between platforms
- replay, retry, idempotency, and debouncing

Input policy should not be hidden inside unrelated rendering, transport, persistence, or logging code.

## UX, API, And Operator Feedback

If the project has a human-facing UI, keep interaction predictable and recoverable.

If the project is a service, library, CLI, automation, or firmware, apply the same principle to:

- API responses
- command output
- logs
- telemetry
- status LEDs or device feedback
- error codes
- operational documentation

Feedback must correspond to real committed state, not optimistic assumptions.

## Testing Strategy

Non-trivial changes should not rely on "it probably works."

Highest-value test areas commonly include:

- state transitions
- input interpretation
- validation behavior
- error handling
- recovery paths
- persistence and migration logic
- authorization and permissions
- timing-sensitive coordination
- deployment and startup behavior

Whenever fixing a bug, capture the failure mode in a way that helps prevent recurrence. If an automated test is practical, add it. If not, document exact manual validation steps.

## Documentation Strategy

Repository documentation must let a new agent continue safely.

Update docs when you change:

- architecture
- workflow
- build or run expectations
- user-visible behavior
- API behavior
- platform assumptions
- file locations or responsibilities
- deployment or packaging assumptions
- security, privacy, licensing, or operational constraints

## Change Review Checklist

Before considering work complete, review the change against these questions:

- Is the behavior correct?
- Is the behavior predictable?
- Is the code simpler or more complex than necessary?
- Are failure paths handled?
- Are state transitions explicit?
- Are tests or manual verification appropriate for the risk?
- Is documentation updated where behavior changed?
- Is there any hidden regression risk for users, operators, data, devices, or deployment?

## Final Repository Rule

A solution that is slightly slower to implement but significantly clearer, safer, and more reviewable is usually the correct solution.
