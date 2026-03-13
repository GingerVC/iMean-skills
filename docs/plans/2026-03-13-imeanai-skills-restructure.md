# imeanai-skills Repository Restructure Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Turn the mixed backup-style workspace into a publishable `imeanai-skills` repository with source buckets, install tooling, and generated catalog assets.

**Architecture:** Keep skills split by source bucket under `skills/`, move non-skill assets to `extras/`, and generate machine-readable plus human-readable indexes from the filesystem. Avoid manual counting and remove local-only symlink artifacts.

**Tech Stack:** Bash, Python 3, Markdown

---

### Task 1: Re-home repository content

**Files:**
- Create: `skills/agents/`
- Create: `skills/claude/`
- Create: `skills/custom/`
- Create: `extras/`
- Modify: repository root layout

**Step 1: Move custom root skills**

Move the custom skill folders from repository root into `skills/custom/`.

**Step 2: Move source buckets**

Move `skills_agents` into `skills/agents/` and `skills_claude` into `skills/claude/`.

**Step 3: Remove duplicate wrappers**

Delete root-level duplicate skill folders that only duplicate `skills_agents` content and contain local absolute symlinks.

### Task 2: Add repository automation

**Files:**
- Create: `scripts/build_catalog.py`
- Create: `scripts/validate_skills.py`
- Modify: `scripts/install.sh`

**Step 1: Build generated manifest support**

Scan `skills/*/*/SKILL.md`, parse frontmatter, and emit `manifests/skills.json` plus `docs/CATALOG.md`.

**Step 2: Add validation**

Check for missing `SKILL.md`, missing frontmatter fields, local symlinks, and long skill files.

**Step 3: Replace installer**

Install by source bucket with dynamic counts and optional dry-run.

### Task 3: Rewrite repository docs

**Files:**
- Modify: `README.md`
- Create: `docs/INSTALL.md`
- Create: `docs/CONTRIBUTING.md`
- Create: `docs/PROVENANCE.md`

**Step 1: Document the new layout**

Explain the bucketed structure and generated catalog workflow.

**Step 2: Document provenance**

Record what came from root custom skills, `~/.agents/skills`, `~/.claude/skills`, and `extras/mcp-configs`.

**Step 3: Regenerate docs**

Run the build script to create `docs/CATALOG.md` and `manifests/skills.json`.
