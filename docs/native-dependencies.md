# Native Dependencies

## Purpose

This document records how native, platform-specific, binary, hardware, or external runtime dependencies are stored and consumed in this repository.

If the project does not use native dependencies, keep this file and state that explicitly.

## Current Status

Current project-specific native dependency status:

- Template repository status: `none`
- Instantiated project status: `[none | unknown | list dependencies below]`

Agents must not assume native binaries, headers, firmware blobs, SDKs, drivers, or platform tools are present unless they are documented here or discoverable in the repository.

## Layout

If native or binary dependencies are committed to the repository, document the layout.

- Public headers: `[HEADER_DIRECTORY]`
- Binary artifacts: `[BINARY_DIRECTORY]`
- Firmware images: `[FIRMWARE_DIRECTORY]`
- Toolchain files: `[TOOLCHAIN_DIRECTORY]`
- License files: `[LICENSE_DIRECTORY]`

## Dependencies

Record each dependency using this format:

- Name:
- Version:
- Source:
- License:
- Target platforms or architectures:
- Used by:
- Runtime requirement:
- Build requirement:
- Update process:
- Verification method:

## Policy

- Do not hide native dependency assumptions in chat only.
- If a new native dependency is added, update this document.
- If a public header, binary artifact, firmware image, driver, or toolchain requirement is added, document its source and license.
- If a dependency must not be committed to the repository, document how a developer or CI system obtains it.
- If a dependency is platform-specific, document fallback behavior for unsupported platforms.
