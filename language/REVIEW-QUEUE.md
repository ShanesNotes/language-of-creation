# Review Queue — decisions only Shane can make

Cap: 7 open items (charter §3 queue-cap). Loop pauses composition at cap.
Close items by recording the decision inline; runs fold decisions in.

## Open

1. **Ratify CHARTER.md v0.1.0.** It is the single canonical directive file for
   all Phase 2 runs. Especially confirm: §1 layered-architecture ruling,
   §4 pass cycle, §5 portability ruling, §6 v0 harden-by-attack ruling.
   → On ratify: set `status: ratified`, `ratified_by_user: true`,
   `charter_ratified: true` in STATE.yaml.

2. **Tag the three v0 exemplars** (`lowering-meaning-raising-matter`,
   `meta-cognitive-reading`, `microcosm-re-presentation`): keep / attack /
   discard. Default per charter §6 is **attack** (P1 adversarial audit).

3. **Sanity-read grammar.md + controls.md** (10 min). They encode the spine and
   restraint rules every future run obeys. Flag anything that reads as drift.

4. **Commit the reorg locally** (2026-06-09: Claude executed all moves from the
   Cowork sandbox; the script is deleted — only staging/commit remain, since the
   mount cannot write to `.git`):

       git add -A
       git status            # expect ~82 renames (R) + 7 new files, no M noise
       git commit -m "Phase 2: archive Phase 1 machinery; add goal charter (ADR-0004)"
       git push

   Charter §0 demotion of CLAUDE.md/AGENTS.md/CONTEXT.md to pointers happens
   *after* this commit and after item 1 ratifies the charter.

5. **Confirm review-queue protocol**: ≤7 items, you clear between runs, loop
   pauses at cap. Adjust cap if it doesn't fit your tempo.

## Closed

*(none yet)*
