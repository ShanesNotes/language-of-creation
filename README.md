# Language of Creation

A clean-room, agent-native symbolic intelligence lab. The project composes a
usable, evidence-disciplined **grammar for *reading* the Language of Creation** —
disciplined enough to be trusted, broad enough to recognize the same patterns in
Scripture, other narratives, and built systems.

## The non-negotiable hierarchy

> **The Language of Creation is the generative order of reality itself, and
> Scripture is its sacred, authoritative encoding** — the wellspring, not a test
> corpus. What this repo composes is a downstream, fallible **instrument for
> reading** that order, always answerable to the source. Other narratives and
> built systems carry the same patterns **by participation**; finding them there
> confirms the patterns are real, with Scripture as the standard that lets us
> recognize them at all.

Never treat the composed vocabulary as "the language," or Scripture as "one
corpus among many." This is the single failure mode that matters
(`PHASE-2-PLAN.md` §2.1; `language/controls.md` C0).

## Where things are

| Path | What it is |
|---|---|
| `language/` | **Phase 2 working surface.** The reading grammar: schemas, primitives, controls, evals, consumers. Start at `language/README.md`. |
| `wiki/` | The study's **evidence base** — council syntheses (`sources/`), ~27 concept trackers (`concepts/`), the schema (`SCHEMA.md`). Every primitive cites it. |
| `agent_wikis/` | Phase 1 first-pass agent journals (evidence). |
| `corpus/`, `sources/` | Source-private substrate (Scripture mirror, Pageau extraction). |
| `archive/phase-1-study/` | The study **machinery** (extraction/council pipeline, study skills, method ADRs) — archived, not loaded by default. |
| `language/CHARTER.md` | **Live governance** — rules and run protocol (supersedes plan docs). |
| `language/STATE.yaml` | Machine-readable Phase 2 state (pass, primitives, commit gate). |
| `PHASE-2-PLAN.md` | Historical Phase 2 charter + reorg spec (executed; see ADR-0004). |
| `CONTEXT.md`, `AGENTS.md`, `CLAUDE.md` | Domain context + agent boot chain. |

## Status

- **Phase 1 (the study): complete.** 84 Pageau chapters + Introduction read by a
  three-agent council; 84 council syntheses, ~27 concept trackers.
- **Phase 2 (now): P4-evals in progress** (run 27). P1 complete — 19/19 primitives
  composed; **Tier A complete** (10/10 stable); 11 stable total; 17 eval cases
  exercised; `evals/FINDINGS.md` composed. Next: Tier B coverage. Agents boot
  via `CLAUDE.md` → `language/CHARTER.md` → `language/STATE.yaml`.

## Reading it

Follow the reading order in `language/grammar.md`, run the guardrails in
`language/controls.md` (C0 first), and cite the relevant primitive's evidence
ledger and falsifier. To extend the grammar, port a stub in
`language/primitives/` from its source concept in `wiki/concepts/`.
