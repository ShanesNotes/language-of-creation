# CLAUDE.md — Language of Creation (session bootstrap)

> **Canonical directive source: `language/CHARTER.md`** (ratified). This file
> is a pointer, not a directive surface (charter §0). If anything here seems
> to conflict with the charter, the charter wins.

## Boot sequence (token-lean — do not load more than this)

1. `language/CHARTER.md` — the rules (§3) and run protocol (§4)
2. `language/STATE.yaml` — current pass, per-primitive matrix, commit gate
3. `language/RUNLOG.md` — read ONLY the top entry's "Next run" line
4. `language/index.yaml` — agent entry point; per-job `load_order`
5. Declare the slice, work it, close per charter §4. Queue is
   `language/REVIEW-QUEUE.md` (≤7 open).

## The hierarchy (never invert — full text in charter §2)

The Language of Creation is the generative order of reality itself; Scripture
is its sacred, authoritative encoding — the wellspring, never a test corpus.
The composed instrument in `language/` is downstream and fallible. Council
passes (`wiki/`) are fallible approximations used as evidence, not authority.

## Governance

Shane = board (veto; `promoted`; mission/hierarchy amendments). Claude =
meta-arbiter (rulings with recorded rationale; optimize-and-implement;
`emerging → stable` only at the eval bar). Charter §2.5–2.6.

## Hard operational constraints (learned the hard way)

- **Never run git WRITE ops from the sandbox** (add/commit/mv/checkout) — the
  mount corrupts `.git` (rename-over-existing zeroes files). Read-only git
  with `GIT_OPTIONAL_LOCKS=0` only. The board commits; every run ends by
  handing the board a commit command (charter commit-cadence).
- **No run starts on uncommitted prior-run work.** Check `commit_gate` in
  STATE.yaml.
- After file-tool writes, sandbox bash may serve **stale reads** — verify
  host-side content with the Read tool, not bash.
- **Budget discipline (charter §3):** compose in-session; subagent fan-outs
  only for scope-capped verification; route scout/grep/inventory subagents to
  **haiku**, mechanical drafting to **sonnet**, judgment and composition stay
  with the lead model; ~3 primitives per slice; targeted greps over full
  re-reads.

## Current state (2026-06-10, end of Run 27)

Phase 2, pass **P4-evals** in progress. **P1 complete** (19/19 primitives
composed); **Tier A complete** (10/10 stable); **11 stable** total including
four-scales-of-humanity. Seventeen eval cases exercised; `evals/FINDINGS.md`
composed (verdict-shape taxonomy, participation gradient, C8 resolution, P5
queue — consolidation only, P5 not opened). Derived layer current through run
26 (`e01b17c`); run 27 did not touch `primitives/`. `commit_gate` CLOSED
(run 27 at `9c6c4b1`).

**Next run (28):** Tier B coverage — open with the quality-quantity merge
ruling (P3 flag), then `spiritual-material-dimensions` pair. See RUNLOG top
entry and `spiritual-material-dimensions.md` / `quality-quantity-trade-off.md`
ledgers.
