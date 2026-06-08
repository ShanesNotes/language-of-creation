#!/usr/bin/env bash
set -euo pipefail
root="/home/ark/language-of-creation"
cd "$root"
chapter=39
slug="ch039"
run_dir=".omx/artifacts/loc-council-orchestrator/${slug}"
launch_root=".omx/artifacts/loc-council-study-launch/${slug}"
mkdir -p "$run_dir"

target_epoch=$(TZ=America/Detroit date -d '2026-05-28 14:41:00' +%s)
now_epoch=$(date +%s)
sleep_seconds=$(( target_epoch - now_epoch ))
if (( sleep_seconds > 0 )); then
  echo "[$(date -Is)] waiting ${sleep_seconds}s for Claude reset target 2026-05-28 14:41:00 America/Detroit"
  sleep "$sleep_seconds"
fi

echo "[$(date -Is)] starting ch039 Claude retry"
if [[ ! -f "agent_wikis/claude/${slug}-first-pass.md" ]]; then
  prompt=$(cat "${launch_root}/prompt-claude.md")
  claude -p --permission-mode bypassPermissions --dangerously-skip-permissions --effort xhigh --output-format text "$prompt" > "${run_dir}/claude-retry-after-reset.log" 2>&1
else
  echo "Claude journal already exists; skipping Claude retry"
fi

echo "[$(date -Is)] checking ch039 journal gate"
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter "$chapter" --agents codex,claude,grok --check-only --json | tee "${run_dir}/journal-gate-after-reset.json"
python3 - <<PY
import json
p=json.load(open('${run_dir}/journal-gate-after-reset.json'))
raise SystemExit(0 if p.get('status') == 'passed' else 1)
PY

echo "[$(date -Is)] preparing scribe prompt"
python3 tools/run_council_loop.py --start "$chapter" --end "$chapter" --config .omx/council-orchestrator.json --timeout-minutes 0 --allow-pending-reader --json > "${run_dir}/orchestrator-before-scribe-after-reset.json" || true
if [[ ! -f "${run_dir}/scribe-prompt.md" ]]; then
  echo "missing scribe prompt: ${run_dir}/scribe-prompt.md" >&2
  cat "${run_dir}/orchestrator-before-scribe-after-reset.json" >&2 || true
  exit 1
fi

echo "[$(date -Is)] running ch039 Codex scribe"
prompt=$(cat "${run_dir}/scribe-prompt.md")
codex exec -C "$root" --dangerously-bypass-approvals-and-sandbox "$prompt" > "${run_dir}/scribe-after-reset.log" 2>&1

echo "[$(date -Is)] validating ch039 synthesis"
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter "$chapter" --agents codex,claude,grok --check-only --json | tee "${run_dir}/final-journal-gate-after-reset.json"
python3 - <<PY | tee "${run_dir}/synthesis-validation-after-reset.txt"
from pathlib import Path
from loc_core.capture import validate_council_synthesis_file
result = validate_council_synthesis_file(Path('wiki/sources/council-synthesis-ch039.md'), Path.cwd())
print(result)
raise SystemExit(0 if result['status'] == 'passed' else 1)
PY
python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py | tee "${run_dir}/wiki-lint-after-reset.txt"
python3 tools/run_council_loop.py --start "$chapter" --end "$chapter" --config .omx/council-orchestrator.json --timeout-minutes 0 --allow-pending-reader --json | tee "${run_dir}/orchestrator-final-after-reset.json"

echo "[$(date -Is)] ch039 retry artifacts complete; ultragoal checkpoint still requires fresh get_goal snapshot from active agent" | tee "${run_dir}/resume-after-reset.done"
