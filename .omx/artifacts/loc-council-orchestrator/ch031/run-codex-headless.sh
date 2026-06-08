#!/usr/bin/env bash
set -euo pipefail
cd /home/ark/language-of-creation
prompt=$(cat .omx/artifacts/loc-council-study-launch/ch031/prompt-codex.md)
codex exec -C /home/ark/language-of-creation --dangerously-bypass-approvals-and-sandbox "$prompt" 2>&1 | tee .omx/artifacts/loc-council-orchestrator/ch031/codex-headless.log
echo CODEX_HEADLESS_DONE
sleep 600
