#!/usr/bin/env python3
"""Validate the documentation template structure.

The script intentionally uses only the Python standard library so it can run in
fresh repositories without installing project dependencies.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import List, Optional


REPO_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "AGENTS.md",
    "LICENSE",
    "README.md",
    "THIRD_PARTY_NOTICES.md",
    "docs/instruction-gentleman-v7.7.2-ultimate.md",
    "docs/instruction-core-immutability.md",
    "docs/project-spec.md",
    "docs/development-methodology.md",
    "docs/accessibility-and-ux-requirements.md",
    "docs/product-and-distribution-requirements.md",
    "docs/architecture-decisions.md",
    "docs/feature-lifecycle.md",
    "docs/native-dependencies.md",
    "docs/adoption-checklist.md",
    "docs/features/README.md",
    "docs/features/TEMPLATE.md",
    "docs/features/MINI-TEMPLATE.md",
    "licenses/instruction-gentleman-MIT.txt",
]

PROTECTED_CORE = Path("docs/instruction-gentleman-v7.7.2-ultimate.md")

PROJECT_MODE_PLACEHOLDER_FILES = [
    "AGENTS.md",
    "docs/project-spec.md",
    "docs/accessibility-and-ux-requirements.md",
    "docs/product-and-distribution-requirements.md",
    "docs/architecture-decisions.md",
    "docs/native-dependencies.md",
]

PLACEHOLDER_PATTERN = re.compile(r"`?\[[A-Z0-9_ |/.-]+\]`?")
MARKDOWN_LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FEATURE_FILE_PATTERN = re.compile(r"^F-\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def relative(path: Path) -> str:
    return path.relative_to(REPO_ROOT).as_posix()


def check_required_files(errors: List[str]) -> None:
    for file_name in REQUIRED_FILES:
        path = REPO_ROOT / file_name
        if not path.is_file():
            errors.append(f"Missing required file: {file_name}")


def check_repository_mode(expected_mode: str, errors: List[str]) -> None:
    agents = read_text(REPO_ROOT / "AGENTS.md")
    project_spec = read_text(REPO_ROOT / "docs/project-spec.md")

    agents_match = re.search(
        r"Current repository mode:\s*\n\s*\n-\s*`(?P<mode>template|project)`",
        agents,
        re.IGNORECASE,
    )
    spec_match = re.search(
        r"Current mode:\s*\n\s*\n-\s*`(?P<mode>template|project)`",
        project_spec,
        re.IGNORECASE,
    )

    if not agents_match:
        errors.append("Cannot find current repository mode in AGENTS.md")
    elif agents_match.group("mode").lower() != expected_mode:
        errors.append(
            f"AGENTS.md mode is {agents_match.group('mode')!r}, expected {expected_mode!r}"
        )

    if not spec_match:
        errors.append("Cannot find current mode in docs/project-spec.md")
    elif spec_match.group("mode").lower() != expected_mode:
        errors.append(
            "docs/project-spec.md mode is "
            f"{spec_match.group('mode')!r}, expected {expected_mode!r}"
        )


def check_feature_file_names(errors: List[str]) -> None:
    features_dir = REPO_ROOT / "docs/features"
    if not features_dir.is_dir():
        errors.append("Missing features directory: docs/features")
        return

    reserved = {"README.md", "TEMPLATE.md", "MINI-TEMPLATE.md"}
    for path in features_dir.glob("*.md"):
        if path.name in reserved:
            continue
        if not FEATURE_FILE_PATTERN.match(path.name):
            errors.append(
                "Feature file name must match "
                f"F-0001-short-title.md: {relative(path)}"
            )


def normalize_link(raw_target: str) -> Optional[str]:
    target = raw_target.strip()
    if not target:
        return None
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
        return None
    if target.startswith("#"):
        return None
    target = target.split("#", 1)[0]
    target = target.split("?", 1)[0]
    return target or None


def check_markdown_links(errors: List[str]) -> None:
    for md_file in REPO_ROOT.rglob("*.md"):
        if ".git" in md_file.parts:
            continue
        text = read_text(md_file)
        for match in MARKDOWN_LINK_PATTERN.finditer(text):
            target = normalize_link(match.group(1))
            if target is None:
                continue
            candidate = (md_file.parent / target).resolve()
            try:
                candidate.relative_to(REPO_ROOT)
            except ValueError:
                errors.append(
                    f"Markdown link escapes repository in {relative(md_file)}: {target}"
                )
                continue
            if not candidate.exists():
                errors.append(
                    f"Broken Markdown link in {relative(md_file)}: {target}"
                )


def check_project_placeholders(errors: List[str]) -> None:
    for file_name in PROJECT_MODE_PLACEHOLDER_FILES:
        path = REPO_ROOT / file_name
        if not path.is_file():
            continue
        for line_number, line in enumerate(read_text(path).splitlines(), start=1):
            for match in PLACEHOLDER_PATTERN.finditer(line):
                errors.append(
                    f"Unresolved placeholder in {file_name}:{line_number}: {match.group(0)}"
                )


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode",
        choices=("template", "project"),
        default="template",
        help="Validation mode. Project mode treats unresolved placeholders as errors.",
    )
    args = parser.parse_args(argv)

    errors: List[str] = []

    check_required_files(errors)
    if (REPO_ROOT / PROTECTED_CORE).is_file():
        check_repository_mode(args.mode, errors)
    else:
        errors.append(f"Protected core is missing: {PROTECTED_CORE.as_posix()}")

    check_feature_file_names(errors)
    check_markdown_links(errors)

    if args.mode == "project":
        check_project_placeholders(errors)

    if errors:
        print("Documentation validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Documentation validation passed in {args.mode} mode.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
