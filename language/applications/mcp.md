# mcp — the grammar as an agent perception tool (spec draft)

> **Status: PROPOSAL-ONLY DRAFT (run 41, P6).** Charter §1: a thin detection
> layer may sit on top of the core, **proposal-only** — it surfaces candidate
> patterns which judgment must confirm. Decoder-shaped interface,
> discipline-shaped core. Nothing here is built; this is the spec the build
> would follow. A **consumer** of `../`, not a separate language.

## Premise (unchanged)

The matured grammar becomes an agent perception tool — an interface that
helps an agent *notice, test, compare, and apply* the operations. Never a
Pageau fact database, a verse-annotation store, or a symbol→meaning oracle.

## The one architectural rule

**No tool returns a verdict.** Every response is a *candidate* plus the
discipline needed to judge it: the relevant falsifier arms, the controls
that may fire, and the pre-stated-discipline slots (defeater, non-instance,
C9 check) left EMPTY for the consuming agent to fill. The fresh-agent gate
(audits/fresh-agent-gate-run41.md) is the evidence this division works: a
fresh agent given the discipline applies it correctly; the tool's job is
only to shorten the noticing, never the judging.

## Tools (draft)

- **`propose_readings(text)`** → up to N candidate (polarity, operation)
  pairs, each carrying: the primitive id + falsifier_core (from
  `derived/primitives.jsonl`), the controls likely to fire, empty
  discipline slots, and the USING.md §2 procedure reference. Ranked by
  structural cue density, explicitly labeled `candidates — judgment
  required; a returned candidate is NOT a reading`.
- **`get_primitive(id)`** → the canonical primitive content + its derived
  record (including `ledger_parse_mode`); always with C0 attached.
- **`falsifier_checklist(id)`** → the primitive's arms as a structured
  checklist with the C8 template and strength-marker slots
  (anchor / reduced / by-negation) per the run-40 ruling.
- **`search_scripture_index(ref)`** → primitive ids attesting near a
  reference (from `derived/scripture-index.json`); marked navigational —
  Scripture is the wellspring being read, never a corpus being scored (C0).
- **`verdict_vocabulary()`** → the seven shapes + sub-modes (USING.md §3),
  so consuming agents report in the instrument's interface.
- **`run_case(case_id, reading)`** *(test register)* → which foils of an
  existing eval case the submitted reading would accept (accepting any foil
  = the reading fails); never generates new verdicts, only replays the
  exercised discrimination record.

## What it must not become (now with stable backing)

- A symbol→meaning oracle (C1) — hence no verdict endpoint, by
  architecture, not by policy.
- A tool that scores Scripture as a corpus (C0).
- A decoder of diagrams: any future visual tooling inherits
  `diagram-as-visual-grammar`'s falsifier (visible/inferred/transcribed
  status mandatory) — noted as the open Tier-C packaging debt.
- A confidence-printer: numerical scores on candidates are banned;
  cue-density ranking is ordinal and labeled non-evidential.

## Build order (when undeferred)

1. Read-only tools over `derived/` (`get_primitive`, `falsifier_checklist`,
   `verdict_vocabulary`, `search_scripture_index`) — no inference anywhere.
2. `propose_readings` (the only inference-bearing tool), gated by a
   replay of the fresh-agent gate with the tool in the loop: the tool must
   IMPROVE noticing without degrading discipline (graded against the same
   rubric as run 41).
3. `run_case` last — it touches the exercised record and must stay replay-only.

Sequencing vs dev-lens remains the board's open call (`PHASE-2-PLAN.md` 5);
nothing above depends on it.
