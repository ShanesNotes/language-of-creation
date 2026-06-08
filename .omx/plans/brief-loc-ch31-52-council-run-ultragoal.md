# Ultragoal brief — LOC council study run, Chapters 31–52

Prepare a durable Ultragoal plan for running the LOC council study workflow chapter-by-chapter from Pageau Chapter 31 through Chapter 52 inclusive.

This is a plan for study execution, not orchestrator implementation. Use the existing implemented orchestrator:

- `python3 tools/run_council_loop.py status --end 52`
- `python3 tools/run_council_loop.py --start N --end N --config .omx/council-orchestrator.json --timeout-minutes 20 --allow-pending-reader`
- default scribe strategy is supervised `manual_gate` unless local config specifies `scribe_pane`.

Create exactly 22 durable stories, one per chapter:

1. Chapter 31 council study loop
2. Chapter 32 council study loop
3. Chapter 33 council study loop
4. Chapter 34 council study loop
5. Chapter 35 council study loop
6. Chapter 36 council study loop
7. Chapter 37 council study loop
8. Chapter 38 council study loop
9. Chapter 39 council study loop
10. Chapter 40 council study loop
11. Chapter 41 council study loop
12. Chapter 42 council study loop
13. Chapter 43 council study loop
14. Chapter 44 council study loop
15. Chapter 45 council study loop
16. Chapter 46 council study loop
17. Chapter 47 council study loop
18. Chapter 48 council study loop
19. Chapter 49 council study loop
20. Chapter 50 council study loop
21. Chapter 51 council study loop
22. Chapter 52 council study loop

Each story objective must use this chapter-specific completion contract:

- Confirm prior chapter gate where applicable via valid `wiki/sources/council-synthesis-chNNN.md`.
- Run or resume the orchestrated council loop for that exact chapter only.
- Ensure independent first-pass journals exist and validate for `codex`, `claude`, and `grok`:
  - `agent_wikis/codex/chNNN-first-pass.md`
  - `agent_wikis/claude/chNNN-first-pass.md`
  - `agent_wikis/grok/chNNN-first-pass.md`
- Ensure the user-designated scribe creates and completes `wiki/sources/council-synthesis-chNNN.md`.
- Validate final synthesis with `loc_core.capture.validate_council_synthesis_file` or `python3 tools/run_council_loop.py status --end N --json`.
- Do not mark the story complete while the orchestrator is only `waiting_for_journals`, `waiting_for_scribe`, or `waiting_for_synthesis`.
- Do not write placeholder synthesis files mechanically; final `wiki/sources/` synthesis remains scribe-owned.
- Preserve first-pass independence and clean-room boundaries.
- If panes/readers/scribe are blocked, checkpoint the story as failed/blocked with concrete recovery evidence rather than skipping ahead.

Global constraints:

- Stop after Chapter 52 validates.
- Do not import old symbolic schemas, maps, embeddings, graph annotations, verse indexes, or external commentary.
- Do not add dependencies or implementation code unless a real blocker requires a later separate plan.
- Full live Claude/Grok/tmux behavior is operator/environment dependent; each chapter story is file-gated by journals and synthesis, not terminal optimism.
- Chapter progression is sequential: do not start Chapter N+1 until Chapter N synthesis validates.

Quality gate for the final Chapter 52 story:

- `python3 tools/run_council_loop.py status --end 52 --json` reports completion through Chapter 52.
- `python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter 52 --check-only --json` passes for all council agents.
- `wiki/sources/council-synthesis-ch052.md` validates and contains no scaffold placeholders.
- No Chapter 53 work is started by this plan.
