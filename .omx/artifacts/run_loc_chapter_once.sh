#!/usr/bin/env bash
set -euo pipefail
chapter="$1"
prev=$((chapter-1))
slug=$(printf 'ch%03d' "$chapter")
prevslug=$(printf 'ch%03d' "$prev")
root="/home/ark/language-of-creation"
cd "$root"
run_dir=".omx/artifacts/loc-council-orchestrator/${slug}"
launch_root=".omx/artifacts/loc-council-study-launch"
mkdir -p "$run_dir"

echo "== chapter ${chapter}: prior gate ${prevslug} =="
python3 - <<PY
from pathlib import Path
from loc_core.capture import validate_council_synthesis_file
chapter = ${prev}
path = Path('wiki/sources') / f'council-synthesis-ch{chapter:03d}.md'
result = validate_council_synthesis_file(path, Path.cwd())
print(result)
raise SystemExit(0 if result['status'] == 'passed' else 1)
PY

echo "== chapter ${chapter}: build prompts =="
python3 .codex/skills/loc-council-study-launch/scripts/build_study_invocations.py \
  --chapter "$chapter" --agents codex,claude,grok --output-root "$launch_root" --allow-pending-reader > "${run_dir}/launch.json"
python3 - <<PY
import json
p = json.load(open('${run_dir}/launch.json'))
print({k:p.get(k) for k in ('status','chapter','chapter_slug','warnings')})
if p.get('status') not in ('ready','ready_with_warnings'):
    raise SystemExit(1)
PY

echo "== chapter ${chapter}: run study agents =="
(
  set -euo pipefail
  prompt=$(cat "${launch_root}/${slug}/prompt-codex.md")
  codex exec -C "$root" --dangerously-bypass-approvals-and-sandbox "$prompt" > "${run_dir}/codex-headless.log" 2>&1
  echo done > "${run_dir}/codex.done"
) & codex_pid=$!
(
  set -euo pipefail
  prompt=$(cat "${launch_root}/${slug}/prompt-claude.md")
  claude -p --permission-mode bypassPermissions --dangerously-skip-permissions --effort xhigh --output-format text "$prompt" > "${run_dir}/claude-headless.log" 2>&1
  echo done > "${run_dir}/claude.done"
) & claude_pid=$!
(
  set -euo pipefail
  grok --cwd "$root" --permission-mode bypassPermissions --disable-web-search --prompt-file "${launch_root}/${slug}/prompt-grok.md" --output-format plain > "${run_dir}/grok-headless.log" 2>&1
  echo done > "${run_dir}/grok.done"
) & grok_pid=$!

fail=0
for pair in "codex:$codex_pid" "claude:$claude_pid" "grok:$grok_pid"; do
  agent=${pair%%:*}; pid=${pair##*:}
  if ! wait "$pid"; then
    echo "agent failed: $agent" >&2
    tail -n 120 "${run_dir}/${agent}-headless.log" >&2 || true
    fail=1
  fi
done
if [[ "$fail" != 0 ]]; then
  exit 1
fi

echo "== chapter ${chapter}: journal gate =="
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter "$chapter" --agents codex,claude,grok --check-only --json | tee "${run_dir}/journal-gate.json"
python3 - <<PY
import json
p=json.load(open('${run_dir}/journal-gate.json'))
raise SystemExit(0 if p.get('status') == 'passed' else 1)
PY

echo "== chapter ${chapter}: scribe prompt =="
python3 tools/run_council_loop.py --start "$chapter" --end "$chapter" --config .omx/council-orchestrator.json --timeout-minutes 0 --allow-pending-reader --json > "${run_dir}/orchestrator-before-scribe.json" || true
if [[ ! -f "${run_dir}/scribe-prompt.md" ]]; then
  echo "missing scribe prompt: ${run_dir}/scribe-prompt.md" >&2
  cat "${run_dir}/orchestrator-before-scribe.json" >&2 || true
  exit 1
fi

echo "== chapter ${chapter}: run scribe =="
prompt=$(cat "${run_dir}/scribe-prompt.md")
codex exec -C "$root" --dangerously-bypass-approvals-and-sandbox "$prompt" > "${run_dir}/scribe-codex.log" 2>&1

echo "== chapter ${chapter}: validate synthesis =="
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter "$chapter" --agents codex,claude,grok --check-only --json | tee "${run_dir}/final-journal-gate.json"
python3 - <<PY | tee "${run_dir}/synthesis-validation.txt"
from pathlib import Path
from loc_core.capture import validate_council_synthesis_file
chapter = ${chapter}
result = validate_council_synthesis_file(Path('wiki/sources') / f'council-synthesis-ch{chapter:03d}.md', Path.cwd())
print(result)
raise SystemExit(0 if result['status'] == 'passed' else 1)
PY
python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py | tee "${run_dir}/wiki-lint.txt"
python3 tools/run_council_loop.py --start "$chapter" --end "$chapter" --config .omx/council-orchestrator.json --timeout-minutes 0 --allow-pending-reader --json | tee "${run_dir}/orchestrator-final.json"

echo "== chapter ${chapter}: complete =="
