# Product And Distribution Requirements

## Purpose

This document captures product, localization, deployment, packaging, distribution, licensing, and operational requirements that affect engineering choices.

Replace placeholders when this template is deployed into a real project. If any requirement is unknown and materially affects implementation, agents must ask a clarifying question and document the answer here.

## Template-Level Defaults

For this reusable template:

- Operator-facing template documentation and workflow instructions are Russian by default.
- The product interface language is not fixed by the template. UI text, CLI output, API messages, logs, errors, and code-level user messages must be defined by the concrete project.
- The repository is intended for Git-based hosting, template, fork, clone, or import workflows across GitHub, GitLab, Gitea, Forgejo, Codeberg, Bitbucket, Azure DevOps, and similar platforms.
- The template license is MIT.
- The template does not maintain a separate changelog; Git history is the change record.
- Third-party notices for imported material are recorded in `THIRD_PARTY_NOTICES.md`.

When a concrete project is created, replace these defaults only where project requirements differ.

## Product Baseline

- Product or system name: `[PROJECT_NAME]`
- Primary audience: `[PRIMARY_AUDIENCE]`
- Primary interface language: `[PRIMARY_INTERFACE_LANGUAGE]`
- Supported platforms or environments: `[SUPPORTED_PLATFORMS_OR_ENVIRONMENTS]`
- Baseline runtime, SDK, toolchain, or hardware: `[BASELINE]`
- Distribution model: `[DISTRIBUTION_MODEL]`
- Licensing model: `[LICENSING_MODEL]`
- Data sensitivity level: `[DATA_SENSITIVITY_LEVEL]`
- Operational ownership: `[WHO_RUNS_OR_MAINTAINS_IT]`

If these assumptions change later, repository documents must be updated explicitly.

## Localization And Content Requirements

Record the languages, regions, formats, and terminology rules that matter.

- Template operator language: `Russian`
- Primary product/interface language: `[PRIMARY_LANGUAGE]`
- Additional languages: `[ADDITIONAL_LANGUAGES]`
- Locale-sensitive formats: `[DATES_NUMBERS_CURRENCY_UNITS]`
- Terminology constraints: `[TERMINOLOGY_CONSTRAINTS]`
- Content ownership: `[WHO_APPROVES_COPY_OR_CONTENT]`

Agents should not overbuild localization infrastructure before real needs are documented, but they also should not hardcode product language, region, or units in places that are likely to change.

## Platform And Environment Scope

Current supported targets:

- `[TARGET_1]`
- `[TARGET_2]`

Explicitly unsupported targets:

- `[UNSUPPORTED_TARGET_1]`
- `[UNSUPPORTED_TARGET_2]`

Record platform-specific assumptions such as:

- OS version
- browser version
- mobile SDK version
- runtime version
- processor architecture
- memory, storage, or power budget
- peripheral or sensor requirements
- cloud provider or region
- network availability

## Distribution Model

Describe how the product reaches users, devices, servers, or operators.

Examples:

- app store
- installer
- package manager
- container image
- firmware image
- SaaS deployment
- on-premises deployment
- library package
- internal tool distribution

Current model:

- `[DISTRIBUTION_MODEL_DETAILS]`

Packaging decisions should prioritize:

- predictable installation or deployment
- stable startup
- minimal environmental surprises
- clear failure reporting
- rollback or recovery where appropriate
- documented prerequisites

## Licensing And Compliance

Record constraints that affect dependencies, distribution, and source availability.

- Source availability: `[open-source | closed-source | internal | mixed | unknown]`
- Commercial use: `[allowed | required | forbidden | unknown]`
- Dependency license constraints: `[DEPENDENCY_LICENSE_CONSTRAINTS]`
- Regulatory or compliance constraints: `[COMPLIANCE_CONSTRAINTS]`
- Export, cryptography, medical, financial, safety, or privacy constraints: `[SPECIAL_CONSTRAINTS]`

When adding dependencies, agents should evaluate technical fit and licensing/distribution risk.

## Security And Privacy Requirements

Record security and privacy assumptions explicitly.

- Authentication model: `[AUTH_MODEL]`
- Authorization model: `[AUTHZ_MODEL]`
- Secret handling: `[SECRET_HANDLING]`
- Data retention: `[DATA_RETENTION]`
- Logging restrictions: `[LOGGING_RESTRICTIONS]`
- Privacy expectations: `[PRIVACY_EXPECTATIONS]`
- Threat model status: `[THREAT_MODEL_STATUS]`

Agents must not invent a full security model unless requested, but they must avoid choices that make a future security model unnecessarily invasive.

## Update And Migration Requirements

Record how the product changes over time.

- Update channel: `[UPDATE_CHANNEL]`
- Rollback expectations: `[ROLLBACK_EXPECTATIONS]`
- Data migration expectations: `[MIGRATION_EXPECTATIONS]`
- Backward compatibility requirements: `[BACKWARD_COMPATIBILITY]`
- Device or service recovery expectations: `[RECOVERY_EXPECTATIONS]`

## Documentation Rule

Any future change that affects supported platforms, localization, distribution, packaging, licensing, compliance, security, privacy, update behavior, or operational assumptions must update this document or a more specific supplemental document.
