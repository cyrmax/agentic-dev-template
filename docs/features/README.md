# Features Directory

## Purpose

This directory stores feature cards for product, system, API, hardware, infrastructure, or workflow changes that should not live only in chat history.

The repository uses one feature file per feature by default.

## Storage Decision

Accepted approach:

- store features in `docs/features/`
- use one Markdown file per feature
- keep each feature independently reviewable
- use `TEMPLATE.md` as the starting point for substantial features
- use `MINI-TEMPLATE.md` for small, low-risk changes where the full template would add unnecessary ceremony

Rejected default approach:

- one large shared backlog file containing every feature in the project

## Why One File Per Feature

- easier to review and edit without merge-heavy conflicts
- easier for future agents to work on one feature without scanning a giant file
- easier to keep status explicit per feature
- easier to move a feature through clarification, implementation, revision, and acceptance
- easier to attach feature-specific notes and decisions

## Naming Convention

Feature files should use a stable ID-first naming scheme.

Recommended pattern:

- `F-0001-short-feature-title.md`
- `F-0002-import-workflow.md`
- `F-0003-device-pairing.md`
- `F-0004-public-api-endpoint.md`

Current feature cards:

- none yet

## Required Contents

Each feature file should be based on:

- `docs/features/TEMPLATE.md`
- `docs/features/MINI-TEMPLATE.md`

Agents should copy the template and replace placeholders rather than inventing ad hoc formats.

## Status Ownership

Feature status should be recorded inside the feature file itself.

Workflow statuses are defined in:

- `docs/feature-lifecycle.md`

## Scope Notes

Feature files are the primary place for:

- feature intent
- clarified behavior
- acceptance criteria
- revision notes
- feature-specific risks
- feature-specific verification steps

Broader architecture, product rules, or repository-wide workflow rules should remain in the main `docs/` documents rather than being duplicated inside every feature file.
