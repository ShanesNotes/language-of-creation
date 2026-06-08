---
artifact: ralplan_context_snapshot
slug: loc-council-orchestrator
created_utc: 2026-05-28T03:14:23Z
status: grounded
---

# Task statement

Plan automation for the LOC council study process from the current completed point through Pageau Chapter 52. The current manual workflow uses four terminal sessions: three independent first-pass study agents (`codex`, `claude`, `grok`) and one OMX scribe. For each chapter, the study agents run in parallel, write first-pass journals, then the scribe writes `wiki/sources/council-synthesis-chNNN.md`. User wants `$ralplan` before implementation.

# Desired outcome

A safe implementation plan for a tmux/file-gated orchestrator that can:

- run chapters sequentially up to `--end 52`;
- launch or reuse persistent study-agent terminals where possible;
- send per-agent equal prompts for each chapter;
- wait on journal and synthesis file gates, not elapsed time;
- preserve first-pass independence and clean-room boundaries;
- optionally compact persistent agent sessions between chapters;
- produce durable run logs and recovery/resume state.

# Known facts / evidence

- Current completed council synthesis appears through Chapter 30: `wiki/sources/council-synthesis-ch001.md` ... `ch030.md` exist from file listing on 2026-05-28. Therefore the likely automated run range is Chapter 31 through 52.
- Domain context defines council first-pass journals as `agent_wikis/{agent_id}/chNNN-first-pass.md`, and synthesis as `wiki/sources/council-synthesis-chNNN.md` with user-designated scribe (`CONTEXT.md:163-180`).
- Existing launch generator creates equal prompts for `codex`, `claude`, `grok`, validates Phase 1 and reader readiness, writes prompt files under `.omx/artifacts/loc-council-study-launch/chNNN/`, and includes harness-specific skill overrides (`.codex/skills/loc-council-study-launch/scripts/build_study_invocations.py:12-20`, `44-68`, `84-106`, `172-239`).
- Existing synthesis script validates journal frontmatter, scaffolds synthesis, updates study wiki navigation, and reports missing/invalid journals (`.codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py:13-18`, `61-95`, `192-217`, `220-266`).
- Existing capture module already validates whether a synthesis is complete enough to serve as a chapter gate and rejects scaffold placeholders (`loc_core/capture.py:98-145`).
- Project docs require the scribe to be user-designated and to preserve differences without privileging its own journal (`omx_wiki/user-designated-council-scribe.md:15-25`). The user’s requested automation can be treated as explicit range-level designation of the scribe pane for Chapters 31-52.
- `grill-with-docs --auto` has a proven pattern for opening a persistent Claude tmux pane via `tmux split-window ... claude --effort xhigh ...` (`/home/ark/.agents/skills/grill-with-docs/SKILL.md:120-145`), but the LOC orchestrator should make agent commands configurable because Grok CLI details may differ.
- Repo has no project dependencies in `pyproject.toml`; implementation should stay dependency-free.

# Constraints

- Preserve Phase 1 clean-room boundaries: no old schemas/maps/embeddings/graphs; no raw source dumps; no source-private publication.
- Preserve first-pass independence: study agents must not read peer same-chapter journals before writing their own.
- Use file gates, not a fixed six-minute sleep.
- Do not rely on terminal context for correctness; prompts must be chapter-local and paths explicit.
- Avoid destructive cleanup of journals/syntheses. Existing artifacts should cause skip/resume unless an explicit force mode is later designed.
- Terminal launch for Claude/Grok is the highest-risk integration. Support attaching to known panes first; support spawn via configurable command templates second.
- Persistent terminal sessions are preferred by current practice, but design must tolerate optional compaction or eventual ephemeral mode.

# Unknowns / open questions

- Exact Grok CLI command and readiness behavior.
- Whether all desired Chapter 31-52 readers are already strict-complete.
- Exact compaction commands for Claude and Grok. Treat compaction as configurable optional post-chapter hook.
- Whether scribe should always be Codex/OMX for the batch or user wants later rotation. Default plan: one explicit scribe pane for the automated range.

# Likely touchpoints

- New `loc_core/council_orchestrator.py` for state model, tmux adapter, prompt dispatch, file gates, chapter loop, and resume logic.
- New `tools/run_council_loop.py` CLI wrapper.
- Tests under `tests/test_council_orchestrator.py` using mocks/fake filesystem; no real tmux/Claude/Grok in unit tests.
- Possibly docs/runbook under `docs/` or `omx_wiki/` for operator setup, pane config, and recovery.
- Existing scripts reused, not duplicated: `build_study_invocations.py`, `build_council_synthesis.py`, `loc_core.capture.validate_council_synthesis_file`.

# Stop condition for planning

Ralplan complete when PRD, test spec, Architect review, Critic review, and consensus handoff are persisted. No implementation begins in this turn.
