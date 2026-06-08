# G009 / Chapter 61 retry instructions

Current gate: Chapter 61 is blocked only by the missing Claude first-pass journal.

Do **not** run `omx ultragoal complete-goals --retry-failed` while later pending stories exist; current OMX scheduling starts the next pending story before retrying the failed one. This already caused an accidental G010 start, which was corrected in `.omx/ultragoal/ledger.jsonl`.

After the Claude reset shown by the latest Claude CLI output (`12:10pm America/Detroit` on 2026-05-31), run only:

```bash
.omx/artifacts/retry_g009_ch061_after_claude_reset.sh
```

If the script succeeds:

1. Call `get_goal`.
2. Save the active aggregate snapshot under `.omx/ultragoal/codex-goal-g009-active.json`.
3. Checkpoint G009 complete with evidence naming G009 and `.omx/ultragoal/goals.json` or `.omx/ultragoal/ledger.jsonl`:

```bash
omx ultragoal checkpoint \
  --goal-id G009-chapter-61-council-study-loop \
  --status complete \
  --evidence "G009-chapter-61-council-study-loop complete: Claude retry filled agent_wikis/claude/ch061-first-pass.md; Codex/Grok journals already existed; wiki/sources/council-synthesis-ch061.md validates; wiki lint and council status passed; .omx/ultragoal/goals.json and .omx/ultragoal/ledger.jsonl track the aggregate run." \
  --codex-goal-json .omx/ultragoal/codex-goal-g009-active.json \
  --json > .omx/ultragoal/g009-checkpoint.json
```

Only after that, run normal `omx ultragoal complete-goals` to start G010 / Chapter 62.
