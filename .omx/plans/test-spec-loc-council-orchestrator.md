---
artifact: test_spec
slug: loc-council-orchestrator
status: revised_after_architect_iteration_2
created_utc: 2026-05-28T03:30:00Z
context: .omx/context/loc-council-orchestrator-20260528T031423Z.md
---

# Test Spec — LOC Council Study Orchestrator

## Verification strategy

Use standard-library unit tests with fake filesystem/subprocess/tmux adapters for deterministic coverage. Do not invoke real Claude, Grok, tmux panes, or source-private Pageau text in automated tests.

## Unit coverage

1. **Range detection**
   - Given valid `wiki/sources/council-synthesis-ch001.md` through `ch030.md`, `--start auto --end 52` selects Chapter 31 as next.
   - Given an invalid placeholder synthesis at Chapter N, Chapter N remains incomplete.

2. **Resume/skip**
   - Existing valid journals cause prompt dispatch skip for those agents.
   - Existing valid synthesis causes whole chapter skip.
   - Existing invalid journal/synthesis yields blocked state with path and validation errors.

3. **Launch integration wrapper**
   - Orchestrator calls `build_study_invocations.py` with expected `--chapter` and `--agents`.
   - Dry-run records generated prompt paths but sends no tmux input.
   - Nonzero launch readiness returns blocked state and no prompt dispatch.

4. **Tmux adapter**
   - Attach-only mode fails clearly when pane is absent.
   - Spawn-missing mode uses configured command template and records created pane.
   - Missing spawn command for missing agent yields `blocked_missing_agent_session`.
   - Teardown only targets panes created by the orchestrator.

5. **Scribe strategy**
   - `manual_gate` writes `scribe-prompt.md` and optional `synthesis-scaffold.md` only under `.omx/artifacts/loc-council-orchestrator/chNNN/`, records `waiting_for_scribe`, and does not claim completion.
   - `manual_gate` and orchestrator-owned scaffold generation never create `wiki/sources/council-synthesis-chNNN.md` placeholders.
   - `scribe_pane` sends exactly one synthesis prompt after journal gate passes.
   - Resume from `waiting_for_scribe` does not resend first-pass prompts.
   - Range-level scribe designation is recorded in state/config.

6. **Journal gate**
   - Synthesis check failure from missing journals keeps polling or blocks on timeout.
   - Invalid frontmatter is reported without overwriting files.
   - Gate success triggers scribe phase exactly once.

7. **Synthesis gate**
   - Placeholder scaffold with `[Scribe:` or `[User-designated scribe:` remains incomplete.
   - Valid provisional synthesis passes and advances chapter state.
   - A missing `wiki/sources/council-synthesis-chNNN.md` after `manual_gate` is `waiting_for_scribe`, not failure or completion.

8. **State/logging**
   - JSON state records current chapter, phase (`launching`, `waiting_for_journals`, `waiting_for_scribe`, `waiting_for_synthesis`, `completed`, `blocked`), pending agents, prompts, scribe strategy, and last error.
   - JSONL event log contains chapter_started, prompts_sent, journal_gate_passed, synthesis_gate_passed, chapter_completed.
   - Resume after interrupted journal phase does not resend prompts for already-valid journals unless explicitly forced by future design.

9. **Compaction hooks**
   - Disabled by default.
   - When enabled, hooks run only after synthesis gate passes.
   - Hook failure is logged and blocks or warns according to config; default should block before next chapter to avoid stale terminal ambiguity.

10. **Independence boundary**
   - Generated prompts preserve peer-journal exclusion language.
   - Orchestrator documentation states independence is prompt/procedure enforced, not machine-proven from external terminal behavior.
   - No orchestrator step reads peer journals before the journal gate/scribe phase.

## CLI smoke checks

- `python3 tools/run_council_loop.py status --end 52 --json`
- `python3 tools/run_council_loop.py --start 31 --end 31 --dry-run --json`
- `python3 -m pytest tests/test_council_orchestrator.py`
- Full regression if time allows: `python3 -m pytest`

## Manual live pilot

Before a full Chapter 31–52 run:

1. Configure or attach Claude and Grok panes.
2. Run `--start 31 --end 31 --dry-run` and verify prompts target expected panes.
3. Run one live chapter with `--end 31`.
4. Confirm all three first-pass journals exist and validate.
5. Confirm scribe synthesis has no placeholders and passes `validate_council_synthesis_file`.
6. Confirm optional compaction behavior matches operator intent.

## Acceptance criteria mapping

- File-gated progress: covered by range, journal, and synthesis gate tests.
- Terminal recoverability: covered by tmux adapter and blocked-state tests.
- Clean-room compliance: covered by design review and no raw source text in logs/prompts beyond existing prompt files.
- Dependency-free: checked by `pyproject.toml` remaining empty and no new dependency imports.

## Architect iteration additions

- Add tests proving scribe modes are explicit, default automation is supervised, and orchestrator-owned scaffold aids remain outside `wiki/sources/`.
- Add tests for newline-safe tmux paste adapter behavior at the command-construction/mocking layer.
- Add tests that configured panes are never killed during teardown, while orchestrator-created panes may be cleaned up.
