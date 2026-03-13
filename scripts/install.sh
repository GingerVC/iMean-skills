#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CLAUDE_DIR="${CLAUDE_DIR:-$HOME/.claude/skills}"
AGENTS_DIR="${AGENTS_DIR:-$HOME/.agents/skills}"
CUSTOM_DIR="${CUSTOM_DIR:-$AGENTS_DIR}"

INSTALL_CLAUDE=false
INSTALL_AGENTS=false
INSTALL_CUSTOM=false
DRY_RUN=false

usage() {
    cat <<'EOF'
Usage: ./scripts/install.sh [--all] [--claude] [--agents] [--custom] [--dry-run]

Options:
  --all      Install all buckets (default when no bucket is specified)
  --claude   Install skills/claude to $CLAUDE_DIR
  --agents   Install skills/agents to $AGENTS_DIR
  --custom   Install skills/custom to $CUSTOM_DIR
  --dry-run  Print actions without copying files
  --help     Show this message

Environment overrides:
  CLAUDE_DIR  Default: $HOME/.claude/skills
  AGENTS_DIR  Default: $HOME/.agents/skills
  CUSTOM_DIR  Default: $AGENTS_DIR
EOF
}

count_skills() {
    local bucket_dir="$1"
    find "$bucket_dir" -mindepth 1 -maxdepth 1 -type d -exec test -f "{}/SKILL.md" \; -print | wc -l | tr -d ' '
}

copy_bucket() {
    local bucket="$1"
    local source_dir="$ROOT_DIR/skills/$bucket"
    local target_dir="$2"
    local count

    count="$(count_skills "$source_dir")"
    echo "Bucket: $bucket ($count skills)"
    echo "Source: $source_dir"
    echo "Target: $target_dir"

    if [ "$DRY_RUN" = true ]; then
        return
    fi

    mkdir -p "$target_dir"
    while IFS= read -r skill_dir; do
        cp -R "$skill_dir" "$target_dir/"
    done < <(find "$source_dir" -mindepth 1 -maxdepth 1 -type d -exec test -f "{}/SKILL.md" \; -print | sort)
}

while [ "$#" -gt 0 ]; do
    case "$1" in
        --all)
            INSTALL_CLAUDE=true
            INSTALL_AGENTS=true
            INSTALL_CUSTOM=true
            ;;
        --claude)
            INSTALL_CLAUDE=true
            ;;
        --agents)
            INSTALL_AGENTS=true
            ;;
        --custom)
            INSTALL_CUSTOM=true
            ;;
        --dry-run)
            DRY_RUN=true
            ;;
        --help)
            usage
            exit 0
            ;;
        *)
            echo "Unknown option: $1" >&2
            usage >&2
            exit 1
            ;;
    esac
    shift
done

if [ "$INSTALL_CLAUDE" = false ] && [ "$INSTALL_AGENTS" = false ] && [ "$INSTALL_CUSTOM" = false ]; then
    INSTALL_CLAUDE=true
    INSTALL_AGENTS=true
    INSTALL_CUSTOM=true
fi

echo "imeanai-skills installer"
echo "Root: $ROOT_DIR"
echo "Dry run: $DRY_RUN"

if [ "$INSTALL_CLAUDE" = true ]; then
    copy_bucket "claude" "$CLAUDE_DIR"
fi

if [ "$INSTALL_AGENTS" = true ]; then
    copy_bucket "agents" "$AGENTS_DIR"
fi

if [ "$INSTALL_CUSTOM" = true ]; then
    copy_bucket "custom" "$CUSTOM_DIR"
fi

if [ "$DRY_RUN" = false ]; then
    echo "Install complete."
fi
