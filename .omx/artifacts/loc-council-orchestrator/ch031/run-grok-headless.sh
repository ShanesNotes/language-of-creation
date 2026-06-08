#!/usr/bin/env bash
set -euo pipefail
cd /home/ark/language-of-creation
grok --cwd /home/ark/language-of-creation --permission-mode bypassPermissions --disable-web-search --prompt-file .omx/artifacts/loc-council-study-launch/ch031/prompt-grok.md --output-format plain 2>&1 | tee .omx/artifacts/loc-council-orchestrator/ch031/grok-headless.log
echo GROK_HEADLESS_DONE
sleep 600
