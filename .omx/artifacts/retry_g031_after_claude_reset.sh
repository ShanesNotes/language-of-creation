#!/usr/bin/env bash
set -euo pipefail
root=/home/ark/language-of-creation
cd "$root"
run=.omx/artifacts/parts-i-v-zoom-out-after-ch082-run
out=.omx/artifacts/loc-council-study-launch/parts-i-v-zoom-out-after-ch082
mkdir -p "$run"
reset_epoch=$(TZ=America/Detroit date -d '2026-06-02 07:05:00' +%s)
now=$(date +%s)
if (( now < reset_epoch )); then
  echo "waiting $((reset_epoch-now)) seconds for Claude reset" | tee "$run/claude-retry-scheduled.txt"
  sleep $((reset_epoch-now))
fi
printf 'retry started %s\n' "$(date '+%F %T %Z')" | tee "$run/claude-retry-started.txt"
claude -p --permission-mode bypassPermissions --dangerously-skip-permissions --effort xhigh --output-format text "$(cat "$out/prompt-claude.md")" > "$run/claude-headless-retry.log" 2>&1
if [[ ! -s agent_wikis/claude/parts-i-v-zoom-out-after-ch082.md ]]; then
  echo "Claude retry did not produce agent_wikis/claude/parts-i-v-zoom-out-after-ch082.md" >&2
  exit 1
fi
printf 'claude retry completed %s\n' "$(date '+%F %T %Z')" | tee "$run/claude-retry.done"
# Run scribe synthesis only after all three independent zoom-outs exist.
for f in \
  agent_wikis/codex/parts-i-v-zoom-out-after-ch082.md \
  agent_wikis/claude/parts-i-v-zoom-out-after-ch082.md \
  agent_wikis/grok/parts-i-v-zoom-out-after-ch082.md; do
  [[ -s "$f" ]] || { echo "missing zoom-out $f" >&2; exit 1; }
done
codex exec -C "$root" --dangerously-bypass-approvals-and-sandbox "$(cat "$out/scribe-prompt.md")" > "$run/scribe-codex-retry.log" 2>&1
if [[ ! -s wiki/sources/council-synthesis-parts-i-v.md ]]; then
  echo "scribe did not produce wiki/sources/council-synthesis-parts-i-v.md" >&2
  exit 1
fi
if grep -Ei '\[Scribe|TODO|placeholder|User-designated scribe' wiki/sources/council-synthesis-parts-i-v.md; then
  echo "scribe output appears to contain placeholders" >&2
  exit 1
fi
python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py > "$run/wiki-lint-after-scribe.txt" 2>&1
python3 tools/validate_phase1.py > "$run/validate-phase1-after-scribe.txt" 2>&1
printf 'g031 retry artifacts ready %s\n' "$(date '+%F %T %Z')" | tee "$run/g031-ready-for-checkpoint.done"
