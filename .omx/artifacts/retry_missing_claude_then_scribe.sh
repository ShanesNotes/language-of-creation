#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 1 ]]; then
  echo "usage: $0 CHAPTER" >&2
  exit 2
fi
chapter="$1"
if ! [[ "$chapter" =~ ^[0-9]+$ ]]; then
  echo "chapter must be numeric" >&2
  exit 2
fi
prev=$((chapter-1))
slug=$(printf 'ch%03d' "$chapter")
prevslug=$(printf 'ch%03d' "$prev")
root="/home/ark/language-of-creation"
run_dir=".omx/artifacts/loc-council-orchestrator/${slug}"
launch_root=".omx/artifacts/loc-council-study-launch"
cd "$root"
mkdir -p "$run_dir"

echo "== ${slug}: prior gate ${prevslug} =="
python3 - <<PY
from pathlib import Path
from loc_core.capture import validate_council_synthesis_file
chapter = ${prev}
path = Path('wiki/sources') / f'council-synthesis-ch{chapter:03d}.md'
result = validate_council_synthesis_file(path, Path.cwd())
print(result)
raise SystemExit(0 if result['status'] == 'passed' else 1)
PY

if [[ ! -f "${launch_root}/${slug}/prompt-claude.md" ]]; then
  echo "== ${slug}: rebuild prompts =="
  python3 .codex/skills/loc-council-study-launch/scripts/build_study_invocations.py \
    --chapter "$chapter" --agents codex,claude,grok --output-root "$launch_root" --allow-pending-reader > "${run_dir}/launch-retry.json"
fi

if [[ ! -s "agent_wikis/claude/${slug}-first-pass.md" ]]; then
  echo "== ${slug}: run missing Claude journal =="
  prompt=$(cat "${launch_root}/${slug}/prompt-claude.md")
  ts=$(date -u +%Y%m%dT%H%M%SZ)
  claude -p --permission-mode bypassPermissions --dangerously-skip-permissions --effort xhigh --output-format text "$prompt" \
    > "${run_dir}/claude-headless-retry-${ts}.log" 2>&1
  echo done > "${run_dir}/claude.retry.done"
else
  echo "== ${slug}: Claude journal already exists =="
fi

echo "== ${slug}: journal gate =="
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py \
  --chapter "$chapter" --agents codex,claude,grok --check-only --json | tee "${run_dir}/journal-gate-retry.json"
python3 - <<PY
import json
p=json.load(open('${run_dir}/journal-gate-retry.json'))
raise SystemExit(0 if p.get('status') == 'passed' else 1)
PY

echo "== ${slug}: scribe prompt =="
python3 tools/run_council_loop.py --start "$chapter" --end "$chapter" --config .omx/council-orchestrator.json \
  --timeout-minutes 0 --allow-pending-reader --json > "${run_dir}/orchestrator-before-scribe-retry.json" || true
if [[ ! -f "${run_dir}/scribe-prompt.md" ]]; then
  echo "missing scribe prompt: ${run_dir}/scribe-prompt.md" >&2
  cat "${run_dir}/orchestrator-before-scribe-retry.json" >&2 || true
  exit 1
fi

echo "== ${slug}: run scribe =="
prompt=$(cat "${run_dir}/scribe-prompt.md")
ts=$(date -u +%Y%m%dT%H%M%SZ)
codex exec -C "$root" --dangerously-bypass-approvals-and-sandbox "$prompt" \
  > "${run_dir}/scribe-codex-retry-${ts}.log" 2>&1

echo "== ${slug}: validate synthesis =="
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py \
  --chapter "$chapter" --agents codex,claude,grok --check-only --json | tee "${run_dir}/final-journal-gate-retry.json"
python3 - <<PY | tee "${run_dir}/synthesis-validation-retry.txt"
from pathlib import Path
from loc_core.capture import validate_council_synthesis_file
chapter = ${chapter}
result = validate_council_synthesis_file(Path('wiki/sources') / f'council-synthesis-ch{chapter:03d}.md', Path.cwd())
print(result)
raise SystemExit(0 if result['status'] == 'passed' else 1)
PY
python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py | tee "${run_dir}/wiki-lint-retry.txt"
python3 tools/run_council_loop.py --start "$chapter" --end "$chapter" --config .omx/council-orchestrator.json \
  --timeout-minutes 0 --allow-pending-reader --json | tee "${run_dir}/orchestrator-final-retry.json"

echo "== ${slug}: retry complete; checkpoint the matching ultragoal story from Codex with fresh get_goal =="
