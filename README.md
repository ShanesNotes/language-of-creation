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
| `PHASE-2-PLAN.md` | The Phase 2 charter + reorg spec. |
| `CONTEXT.md`, `AGENTS.md` | Phase 2 direction + agent contract. |

## Status

- **Phase 1 (the study): complete.** 84 Pageau chapters + Introduction read by a
  three-agent council; 84 council syntheses, ~27 concept trackers — everything
  deliberately left `emerging`.
- **Phase 2 (now): composing the grammar.** First pass scaffolds `language/`,
  writes three worked exemplar primitives, and seeds the eval set across
  biblical, non-biblical, and system cases. See `PHASE-2-PLAN.md` §4.

## Reading it

Follow the reading order in `language/grammar.md`, run the guardrails in
`language/controls.md` (C0 first), and cite the relevant primitive's evidence
ledger and falsifier. To extend the grammar, port a stub in
`language/primitives/` from its source concept in `wiki/concepts/`.
