#!/usr/bin/env bash
# SCOPE: structural documentation check only (sections and relative links).
set -euo pipefail

SCRIPT_PATH=${BASH_SOURCE[0]}
if [[ "$SCRIPT_PATH" == */* ]]; then
  SCRIPT_DIR=${SCRIPT_PATH%/*}
else
  SCRIPT_DIR=.
fi
REPO_ROOT=$(cd "$SCRIPT_DIR/.." && pwd)
README="$REPO_ROOT/lens/README.md"
SKILL="$REPO_ROOT/.claude/skills/loc-lens/SKILL.md"

[[ -f "$README" ]] || { echo "missing: lens/README.md" >&2; exit 1; }
[[ -f "$SKILL" ]] || { echo "missing: .claude/skills/loc-lens/SKILL.md" >&2; exit 1; }

required_h2=(
  "## Quickstart"
  "## How to read the output"
  "## Worked examples"
  "## Cross-repo usage"
  "## Governance"
  "## Known limits"
)

for heading in "${required_h2[@]}"; do
  grep -Fxq -- "$heading" "$README" || {
    echo "missing heading in lens/README.md: $heading" >&2
    exit 1
  }
done

check_relative_links() {
  local file=$1
  local file_dir target path

  file_dir=${file%/*}

  while IFS= read -r target; do
    [[ -n "$target" ]] || continue
    case "$target" in
      http://*|https://*|mailto:*|\#*|/*) continue ;;
    esac

    path=${target%%#*}
    path=${path%%\?*}
    [[ -e "$file_dir/$path" ]] || {
      echo "unresolved relative link in ${file#"$REPO_ROOT/"}: $target" >&2
      return 1
    }
  done < <(grep -Eo '\]\([^ )]+\)' "$file" | sed -e 's/^](//' -e 's/)$//' || true)
}

check_repo_paths() {
  local file=$1
  local path

  while IFS= read -r path; do
    path=${path#\`}
    path=${path%\`}
    case "$path" in
      /*) continue ;;
    esac

    [[ -e "$REPO_ROOT/$path" ]] || {
      echo "unresolved repo-relative path in ${file#"$REPO_ROOT/"}: $path" >&2
      return 1
    }
  done < <(grep -Eo '`[^`[:space:]]+/[^`[:space:]]*`' "$file" || true)
}

check_relative_links "$README"
check_relative_links "$SKILL"
check_repo_paths "$README"
check_repo_paths "$SKILL"

echo "check_docs: OK"
