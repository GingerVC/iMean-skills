#!/usr/bin/env python3

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = ROOT / "skills"
MANIFEST_PATH = ROOT / "manifests" / "skills.json"
CATALOG_PATH = ROOT / "docs" / "CATALOG.md"
BUCKETS = ("custom", "agents", "claude")


@dataclass
class SkillEntry:
    bucket: str
    folder: str
    skill_name: str
    description: str
    relative_path: str
    line_count: int
    has_frontmatter: bool
    warnings: list[str]


def parse_frontmatter(text: str) -> tuple[dict[str, str], bool]:
    if not text.startswith("---\n"):
        return {}, False

    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        return {}, False

    metadata: dict[str, str] = {}
    block = parts[0][4:]
    for line in block.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        metadata[key.strip()] = value.strip().strip("\"'")
    return metadata, True


def iter_skill_dirs() -> Iterable[tuple[str, Path]]:
    for bucket in BUCKETS:
        bucket_dir = SKILLS_ROOT / bucket
        if not bucket_dir.exists():
            continue
        for path in sorted(bucket_dir.iterdir()):
            if path.is_dir() and (path / "SKILL.md").exists():
                yield bucket, path


def collect_entries() -> list[SkillEntry]:
    entries: list[SkillEntry] = []
    for bucket, path in iter_skill_dirs():
        skill_file = path / "SKILL.md"
        text = skill_file.read_text(encoding="utf-8", errors="ignore")
        metadata, has_frontmatter = parse_frontmatter(text)
        warnings: list[str] = []

        folder = path.name
        skill_name = metadata.get("name", folder)
        description = metadata.get("description", "").strip()
        line_count = text.count("\n") + 1

        if not metadata.get("name"):
            warnings.append("missing-name")
        if not description:
            warnings.append("missing-description")
        if skill_name != folder:
            warnings.append("name-folder-mismatch")
        entries.append(
            SkillEntry(
                bucket=bucket,
                folder=folder,
                skill_name=skill_name,
                description=description,
                relative_path=str(path.relative_to(ROOT)),
                line_count=line_count,
                has_frontmatter=has_frontmatter,
                warnings=warnings,
            )
        )

    return sorted(entries, key=lambda item: (BUCKETS.index(item.bucket), item.folder))


def build_manifest(entries: list[SkillEntry]) -> dict:
    bucket_counts = Counter(entry.bucket for entry in entries)
    duplicates = defaultdict(list)
    for entry in entries:
        duplicates[entry.folder].append(f"{entry.bucket}/{entry.folder}")

    duplicate_folders = {
        name: paths for name, paths in sorted(duplicates.items()) if len(paths) > 1
    }

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "entry_count": len(entries),
            "unique_folder_count": len({entry.folder for entry in entries}),
            "bucket_counts": dict(bucket_counts),
            "warning_count": sum(1 for entry in entries if entry.warnings),
        },
        "duplicate_folders": duplicate_folders,
        "entries": [asdict(entry) for entry in entries],
    }


def render_catalog(entries: list[SkillEntry], manifest: dict) -> str:
    lines = [
        "# Skills Catalog",
        "",
        f"Generated at `{manifest['generated_at']}`.",
        "",
        "## Summary",
        "",
        f"- Packaged skill entries: `{manifest['summary']['entry_count']}`",
        f"- Unique skill folder names: `{manifest['summary']['unique_folder_count']}`",
        f"- Entries with warnings: `{manifest['summary']['warning_count']}`",
        "",
        "## Bucket Counts",
        "",
    ]

    for bucket in BUCKETS:
        count = manifest["summary"]["bucket_counts"].get(bucket, 0)
        lines.append(f"- `{bucket}`: `{count}`")

    if manifest["duplicate_folders"]:
        lines.extend(
            [
                "",
                "## Duplicate Folder Names Across Buckets",
                "",
            ]
        )
        for folder, paths in manifest["duplicate_folders"].items():
            rendered = ", ".join(f"`{path}`" for path in paths)
            lines.append(f"- `{folder}`: {rendered}")

    for bucket in BUCKETS:
        bucket_entries = [entry for entry in entries if entry.bucket == bucket]
        lines.extend(
            [
                "",
                f"## {bucket.title()}",
                "",
                "| Folder | Skill Name | Lines | Notes | Description |",
                "| --- | --- | ---: | --- | --- |",
            ]
        )
        for entry in bucket_entries:
            notes = ", ".join(entry.warnings) if entry.warnings else "-"
            description = entry.description.replace("|", "\\|")
            lines.append(
                f"| `{entry.folder}` | `{entry.skill_name}` | {entry.line_count} | {notes} | {description} |"
            )

    lines.append("")
    return "\n".join(lines)


def main() -> int:
    entries = collect_entries()
    manifest = build_manifest(entries)

    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    CATALOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    MANIFEST_PATH.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    CATALOG_PATH.write_text(render_catalog(entries, manifest), encoding="utf-8")

    print(
        f"Generated {MANIFEST_PATH.relative_to(ROOT)} and {CATALOG_PATH.relative_to(ROOT)} "
        f"for {manifest['summary']['entry_count']} entries."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
