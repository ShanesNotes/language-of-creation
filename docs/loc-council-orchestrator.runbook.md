# LOC Council Orchestrator Runbook

Purpose: automate the current Pageau council loop while keeping the existing gates intact.

Loop per chapter:

1. Generate equal prompts for `codex`, `claude`, and `grok`.
2. Send prompts to configured/persistent tmux panes, or report a recoverable blocker.
3. Wait until all first-pass journals validate.
4. Invoke the user-designated scribe strategy.
5. Advance only after `wiki/sources/council-synthesis-chNNN.md` validates with no scaffold placeholders.

The orchestrator never writes final synthesis scaffolds to `wiki/sources/`.

## Commands

Inspect current progress:

```bash
python3 tools/run_council_loop.py status --end 52 --json
```

Dry-run the next chapter without tmux input or final synthesis writes:

```bash
python3 tools/run_council_loop.py --start auto --end 31 --dry-run --json
```

Live supervised run with existing panes:

```bash
python3 tools/run_council_loop.py --start 31 --end 52 --config .omx/council-orchestrator.json --timeout-minutes 20
```

Live run that may spawn missing panes from configured commands:

```bash
python3 tools/run_council_loop.py --start 31 --end 52 --config .omx/council-orchestrator.json --spawn-missing --timeout-minutes 20
```

If Pageau reader visual transcripts are still pending but the operator accepts fallback to `text.md`/pages, add:

```bash
--allow-pending-reader
```

Dry-run automatically allows pending readers so prompt intent can be inspected before readiness is complete.

## Local config template

Put machine-specific config under `.omx/`; it is ignored by git.

```json
{
  "agents": {
    "codex": {
      "pane": "%12",
      "compact_text": "/compact"
    },
    "claude": {
      "pane": "%13",
      "spawn_argv": [
        "claude",
        "--effort",
        "xhigh",
        "--dangerously-skip-permissions",
        "--name",
        "loc-council-claude"
      ],
      "compact_text": "/compact"
    },
    "grok": {
      "pane": "%14",
      "spawn_argv": ["<local-grok-command>"],
      "compact_text": "<optional compaction text>"
    }
  },
  "scribe": {
    "mode": "manual_gate",
    "agent_id": "codex",
    "pane": null
  },
  "compaction_failure_policy": "block"
}
```

Use `tmux list-panes -a -F '#{pane_id} #{pane_current_command} #{pane_title}'` to find pane ids.

## Scribe modes

### `manual_gate` default

After all journals validate, the orchestrator writes:

```text
.omx/artifacts/loc-council-orchestrator/chNNN/scribe-prompt.md
```

It records `waiting_for_scribe` and polls the final synthesis gate when `--timeout-minutes` is nonzero. Use this when the scribe is a human-supervised OMX/Codex pane.

### `scribe_pane`

Set:

```json
{
  "scribe": {"mode": "scribe_pane", "pane": "%15", "agent_id": "codex"}
}
```

The scribe prompt is sent via tmux buffer paste after journal validation. The run still advances only after the final synthesis file validates.

## Persistent vs spawned terminals

- Persistent panes match the current workflow and preserve per-agent context.
- Spawned panes are opt-in with `--spawn-missing` and per-agent `spawn_argv`.
- The orchestrator kills only panes it created through `spawn_argv`; configured panes are never torn down.
- Created pane ids are recorded in `.omx/artifacts/loc-council-orchestrator/state.json`. After an interruption, treat any still-open spawned pane as operator-owned unless a future teardown command explicitly targets it.
- Prompt delivery uses `tmux load-buffer` / `paste-buffer` / `delete-buffer` so multi-line prompts are not shell-quoted into `send-keys`.

## Compaction hooks

Compaction is disabled by default. Enable only after a validated synthesis:

```bash
python3 tools/run_council_loop.py --config .omx/council-orchestrator.json --compact-between-chapters --timeout-minutes 20
```

Each agent with `compact_text` receives that text via tmux buffer paste. Default failure policy is `block`, so stale/unknown terminal state stops before the next chapter.

## Auto-commit guardrail

Auto-commit is **on by default**. After a chapter's synthesis gate passes, the
orchestrator commits exactly that chapter's `wiki/sources/council-synthesis-chNNN.md`
and the three `agent_wikis/{agent}/chNNN-first-pass.md` journals, so an
autonomous run cannot leave chapter gates uncommitted (the failure mode that
stranded chapters 14-38 in the working tree before 2026-05-28).

- Only those pathspecs are committed (`git commit -- <paths>`); unrelated staged
  changes are left alone.
- If nothing changed for those paths, the commit is skipped.
- A `git` failure is recorded in the result and `events.jsonl` (`auto_commit`)
  but does **not** block chapter completion — the synthesis files are already on
  disk. Surface and resolve git failures from the event log.
- Disable with `--no-auto-commit` (e.g. when piloting or committing by hand).

```bash
python3 tools/run_council_loop.py --start 31 --end 31 --timeout-minutes 20   # auto-commit on
python3 tools/run_council_loop.py --start 31 --end 31 --no-auto-commit       # opt out
```

## State and recovery

State/logs live under:

```text
.omx/artifacts/loc-council-orchestrator/state.json
.omx/artifacts/loc-council-orchestrator/events.jsonl
```

They record phases, pane ids, prompt paths, created pane ids, and gate status. They do not record prompt bodies, raw command output, or source-private Pageau text.

Recovery rules:

- If blocked on a missing pane, update `.omx/council-orchestrator.json` or rerun with `--spawn-missing` after adding `spawn_argv`.
- If `waiting_for_journals`, let agents finish or rerun after fixing invalid journals.
- If `waiting_for_scribe`, use the generated `scribe-prompt.md` in the designated scribe pane.
- If interrupted, rerun with the same range. Existing valid journals and syntheses are skipped by file gates.

## Manual pilot before Chapter 31-52 batch

1. Run status and confirm `next_chapter`.
2. Run `--start 31 --end 31 --dry-run --json` and inspect prompt paths.
3. Configure panes for Claude/Grok and optional scribe pane.
4. Run one live chapter:

   ```bash
   python3 tools/run_council_loop.py --start 31 --end 31 --config .omx/council-orchestrator.json --timeout-minutes 20 --allow-pending-reader
   ```

5. Confirm all first-pass journals validate.
6. Confirm final synthesis validates and has no `[Scribe:` placeholders.
7. Only then run the Chapter 31-52 range.

## Clean-room boundaries

- Do not import old symbolic maps, embeddings, verse indexes, graph annotations, or fixed schemas.
- Do not add Orthodox commentary yet.
- Do not publish raw source dumps, full text, long quotations, or page images.
- Treat first-pass independence as prompt/procedure enforced; the orchestrator does not claim machine proof of what external CLIs read.
- Scribe designation is range-level only because the operator explicitly requested automation through Chapter 52.
