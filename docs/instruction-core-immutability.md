# Instruction Core Immutability Policy

## Purpose

This repository deliberately separates:

- the protected methodological core
- repository-specific extensions
- changing product requirements

The protected methodological core is the file:

instruction-gentleman-v7.7.2-ultimate.md

That file is intentionally treated as immutable inside this repository.

## Why The Core Is Immutable

The project owner explicitly considers the full `Instruction Gentleman v7.7.2 Ultimate` text important in its entirety. The goal is not to locally reinterpret or optimize it. The goal is to preserve it exactly and build project-specific guidance around it.

This avoids several failure modes:

- gradual degradation of the instruction through well-meant local edits
- accidental shortening that drops important safeguards
- style edits that subtly change intent
- unreviewed migration to another version
- mixing stable methodology with changing product requirements

## Mandatory Rule

Agents are forbidden from modifying the protected core instruction file.

Forbidden actions include:

- editing any line in the core file
- reformatting the file
- translating the file in place
- normalizing punctuation or headings
- inserting project notes into the core file
- replacing the file with another revision
- deleting the file
- renaming the file without explicit user instruction

## Allowed Extension Pattern

When additional guidance is needed, agents must create or edit separate project documents instead, for example:

- `AGENTS.md`
- `docs/project-spec.md`
- `docs/development-methodology.md`
- `docs/accessibility-and-ux-requirements.md`
- other narrowly scoped documents under `docs/`

This repository therefore uses an additive model:

- preserve the core
- specialize elsewhere
- keep deltas explicit

## When An Agent Thinks The Core Should Change

If an agent believes the methodology should be adjusted for this repository, it must:

1. leave the core file unchanged
2. document the additional rule in a separate project file
3. explain why the project-specific extension is needed
4. keep the extension narrow, explicit, and reviewable

## Version Handling

The current protected core is fixed to:

- `Instruction Gentleman v7.7.2 Ultimate`

Upgrading to another version is a repository policy decision and must be done only by explicit user request. Until then, agents must not silently migrate, compare-and-replace, or auto-refresh this file.

## Operational Consequence

When working in this repository, agents should think in the following order:

1. apply the preserved core methodology
2. apply this repository's supplemental rules
3. apply the product specification
4. implement carefully within the actual code and platform constraints

The repository may evolve. The protected core does not.
