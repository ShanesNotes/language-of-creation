# Ultragoal brief — implement LOC council orchestrator

Implement the approved plan in `.omx/plans/prd-loc-council-orchestrator.md` and verify against `.omx/plans/test-spec-loc-council-orchestrator.md`.

Create a compact implementation plan with 5 durable stories, not one goal per acceptance bullet:

1. Preflight and contracts: inspect existing launch/synthesis/capture scripts, current wiki state, dirty tree boundaries, and create the orchestrator contract/API shape.
2. Core orchestrator + CLI: add dependency-free `loc_core/council_orchestrator.py` and `tools/run_council_loop.py` with status, dry-run, range/resume, configurable tmux panes/spawn, file gates, state, logs, manual_gate and scribe_pane. Hard invariant: never write placeholder final synthesis files under `wiki/sources/`.
3. Test coverage: add `tests/test_council_orchestrator.py` with fake adapters covering range detection, resume/skip, launch wrapper, tmux adapter, scribe modes, journal/synthesis gates, state/logging, compaction hooks, and independence boundary.
4. Operator docs/config: add `docs/loc-council-orchestrator.runbook.md`, include config template, persistent vs spawn behavior, compaction, recovery, manual live pilot, clean-room/source-private constraints, and optional small context note only if safe with existing user edits.
5. Final quality gate: run targeted tests, CLI smoke checks, dependency/static checks, ai-slop-cleaner on changed files, rerun verification, then code-review. Only mark Codex goal complete after clean final gate.

Constraints:
- Standard library only; no new dependencies or daemons.
- Do not write actual Chapter 31–52 journals or syntheses during implementation.
- Preserve first-pass independence as prompt/procedure enforced, not machine-proven.
- Store orchestrator state/logs under `.omx/artifacts/loc-council-orchestrator/`; log paths/status only, not prompt bodies or source-private text.
- Existing repo user edits are not ours; avoid overwriting unrelated dirty files.
