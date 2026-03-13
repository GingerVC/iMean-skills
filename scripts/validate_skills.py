#!/usr/bin/env python3

from __future__ import annotations

import argparse
from pathlib import Path

from build_catalog import ROOT, SKILLS_ROOT, collect_entries


def find_symlinks(base: Path) -> list[Path]:
    return sorted(path for path in base.rglob("*") if path.is_symlink())


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate repository skill structure.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as failures.",
    )
    args = parser.parse_args()

    entries = collect_entries()
    errors: list[str] = []
    warnings: list[str] = []

    if not SKILLS_ROOT.exists():
        errors.append("missing skills/ root")

    for bucket in ("custom", "agents", "claude"):
        bucket_dir = SKILLS_ROOT / bucket
        if not bucket_dir.exists():
            errors.append(f"missing bucket directory: {bucket_dir.relative_to(ROOT)}")

    for entry in entries:
        skill_dir = ROOT / entry.relative_path
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.exists():
            errors.append(f"missing SKILL.md: {entry.relative_path}")
        if not entry.has_frontmatter:
            errors.append(f"missing or malformed frontmatter: {entry.relative_path}")
        for warning in entry.warnings:
            warnings.append(f"{warning}: {entry.relative_path}")

    for symlink in find_symlinks(SKILLS_ROOT):
        errors.append(f"symlink not allowed in skills tree: {symlink.relative_to(ROOT)}")

    print(f"Validated {len(entries)} skill entries.")
    if warnings:
        print(f"Warnings: {len(warnings)}")
        for warning in warnings:
            print(f"  WARN  {warning}")
    if errors:
        print(f"Errors: {len(errors)}")
        for error in errors:
            print(f"  ERROR {error}")

    if errors:
        return 1
    if args.strict and warnings:
        return 1

    print("Validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
