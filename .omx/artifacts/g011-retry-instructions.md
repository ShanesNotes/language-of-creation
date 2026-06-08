# G011 / Chapter 63 retry instructions

Current gate: Chapter 63 is blocked only by the missing Claude first-pass journal.

Do **not** run `omx ultragoal complete-goals --retry-failed` while later pending stories exist; use the targeted retry helper so Chapter 64 cannot start early.

After the Claude reset shown by the latest Claude CLI output (`11:50pm America/Detroit` on 2026-05-31), run only:

```bash
.omx/artifacts/retry_missing_claude_then_scribe.sh 63
```

If the script succeeds, call `get_goal`, save the active aggregate snapshot to `.omx/ultragoal/codex-goal-g011-active.json`, then checkpoint `G011-chapter-63-council-study-loop` complete with evidence naming G011 and `.omx/ultragoal/goals.json` or `.omx/ultragoal/ledger.jsonl`.

Only after that, run normal `omx ultragoal complete-goals` to start G012 / Chapter 64.
