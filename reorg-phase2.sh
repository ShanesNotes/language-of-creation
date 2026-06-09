#!/usr/bin/env bash
# reorg-phase2.sh — Phase 2 reorganization for language-of-creation.
#
# Run this LOCALLY (a real terminal / Git Bash) where git works. This is the one
# step cowork could not do from its sandbox: the mount blocked file deletion and
# left a stale .git/index.lock, so git mv / commit have to happen on your machine.
#
# The new language/ files and the rewritten docs are ALREADY in your working tree
# (cowork wrote them directly into this folder) — you do NOT need to pull them.
# This script only: clears the lock, kills the CRLF noise, moves Phase 1 machinery
# into archive/, and stages everything. It never commits; you review, then commit.
#
# Usage:
#   bash reorg-phase2.sh          # DRY RUN — prints every action, changes nothing
#   bash reorg-phase2.sh --go     # execute moves + staging (stops before commit)
#
# This script is untracked and will not commit itself; delete it when done.

set -uo pipefail

GO=0
[ "${1:-}" = "--go" ] && GO=1

cd "$(git rev-parse --show-toplevel)" || { echo "not inside the git repo — cd into it first"; exit 1; }

BRANCH="$(git branch --show-current)"
echo "repo:   $(pwd)"
echo "branch: $BRANCH"
[ "$BRANCH" = "claude/awesome-wozniak-UYfP2" ] || echo "WARNING: expected branch claude/awesome-wozniak-UYfP2"
[ "$GO" = "1" ] && echo "MODE:   EXECUTE (--go)" || echo "MODE:   dry-run (pass --go to execute)"
echo

run() { echo "  \$ $*"; if [ "$GO" = "1" ]; then "$@"; fi; }

gmv() {  # guarded git mv: only if source still exists (re-runnable)
  local src="$1" dst="$2"
  if [ -e "$src" ] || [ -L "$src" ]; then
    [ "$GO" = "1" ] && mkdir -p "$(dirname "$dst")"
    run git mv "$src" "$dst"
  else
    echo "  - skip (absent): $src"
  fi
}

echo "== 1. clear stale git lock + cowork's stray test file =="
run rm -f .git/index.lock
run rm -f .git/.write_test_xyz
echo

echo "== 2. .gitattributes — collapses the 2268-file CRLF working-tree noise =="
echo "      (blobs are already LF; this makes git stop flagging the EOL flip,"
echo "       so the reorg commit stays clean instead of burying a 500k-line diff)"
if [ "$GO" = "1" ]; then
  cat > .gitattributes <<'ATTR'
* text=auto eol=lf
*.png  binary
*.jpg  binary
*.jpeg binary
*.gif  binary
*.webp binary
*.pdf  binary
ATTR
fi
run git add .gitattributes
echo

echo "== 3. Phase 1 machinery -> archive/phase-1-study/ (history preserved) =="
[ "$GO" = "1" ] && mkdir -p archive/phase-1-study/docs/adr archive/phase-1-study/skills archive/phase-1-study/schemas
gmv loc_core archive/phase-1-study/loc_core
gmv tools    archive/phase-1-study/tools
gmv tests    archive/phase-1-study/tests
gmv docs/adr/0001-clean-room-boundary.md                      archive/phase-1-study/docs/adr/0001-clean-room-boundary.md
gmv docs/adr/0002-phase1-core-seams-and-gated-capture.md      archive/phase-1-study/docs/adr/0002-phase1-core-seams-and-gated-capture.md
gmv docs/adr/0003-emergent-connections-no-fixed-checkpoint.md archive/phase-1-study/docs/adr/0003-emergent-connections-no-fixed-checkpoint.md
gmv docs/agent-prompts                              archive/phase-1-study/docs/agent-prompts
gmv docs/g001-preflight-regression-harness.md       archive/phase-1-study/docs/g001-preflight-regression-harness.md
gmv docs/g002-contracts-manifests-adapters-seams.md archive/phase-1-study/docs/g002-contracts-manifests-adapters-seams.md
gmv docs/loc-council-orchestrator.runbook.md        archive/phase-1-study/docs/loc-council-orchestrator.runbook.md
gmv docs/pageau-study-protocol.provisional.yaml     archive/phase-1-study/docs/pageau-study-protocol.provisional.yaml
gmv docs/agent_contract.yaml                         archive/phase-1-study/docs/agent_contract.yaml
# Judgment call (not named explicitly in PHASE-2-PLAN §3.1): the lone top-level
# capture-seed schema is Phase 1 capture machinery. Veto by deleting this line.
gmv schemas/loose_capture.seed.yaml archive/phase-1-study/schemas/loose_capture.seed.yaml
echo "  (KEEP in place: docs/agents/, docs/adr/0004, wiki/, agent_wikis/, corpus/, sources/, omx_wiki/)"
echo

echo "== 4. deactivate LOC study skills (snapshot into the archive) =="
for s in loc-agent-study-journal loc-chapter-study-session loc-council-study-launch loc-council-synthesis loc-study-wiki; do
  gmv ".codex/skills/$s" "archive/phase-1-study/skills/codex/$s"
done
for s in loc-agent-study-journal loc-council-synthesis wiki; do
  gmv ".claude/skills/$s" "archive/phase-1-study/skills/claude/$s"
done
for s in loc-agent-study-journal loc-council-study-launch loc-council-synthesis wiki; do
  gmv ".grok/skills/$s" "archive/phase-1-study/skills/grok/$s"
done
echo

echo "== 5. archive README (records the suite-status placeholder) =="
if [ "$GO" = "1" ]; then
  cat > archive/phase-1-study/README.md <<'ARC'
# archive/phase-1-study/

Phase 1 study **machinery**, archived during the Phase 2 transition (ADR-0004).
This is *how the study ran*; the study's *findings* stay live in `wiki/`,
`agent_wikis/`, `corpus/`, `sources/`, and `omx_wiki/`.

`pyproject.toml` has no build backend (imports are by path), so the suite still
runs from inside this directory:

    python3 -m pytest archive/phase-1-study/tests -q

Suite status at archival time: NOT YET RECORDED — run the line above and note the
pass/fail result here.

Contents: `loc_core/`, `tools/`, `tests/`, method ADRs 0001-0003,
`docs/agent-prompts/`, the G001/G002 build docs, the council orchestrator runbook,
the provisional study protocol, the superseded `agent_contract.yaml`, the capture
seed schema, and a snapshot of the LOC study skills under `skills/{codex,claude,grok}/`.
ARC
fi
echo "  (wrote archive/phase-1-study/README.md)"
echo

echo "== 6. stage the new Phase 2 surface + doc edits =="
run git add -u   # content edits to tracked files (CONTEXT, AGENTS, pyproject, omx_wiki/*) + the moves
run git add .gitattributes language README.md docs/adr/0004-phase-2-language-composition.md omx_wiki/phase-2-decisions.md
[ -d archive ] && run git add archive
echo

echo "== summary =="
if [ "$GO" = "1" ]; then
  git status --short | sed 's/^/  /'
  echo
  echo "Review the staged set above (and: git diff --cached --stat), then commit:"
else
  echo "  dry run — nothing changed. Re-run with --go to execute, then commit."
fi
cat <<'MSG'

  git commit -m "Phase 2: scaffold language/ grammar; archive Phase 1 machinery (ADR-0004)"
  git push

MSG
