---
artifact: adr
id: ADR-0004
status: accepted
date: 2026-06-08
supersedes: [ADR-0003]
builds_on: [ADR-0001]
---

# ADR-0004: Phase 2 — composing the reading grammar

## Context

Phase 1 read all 84 Pageau chapters plus the Introduction with a three-agent
council, producing 84 council syntheses and ~27 concept trackers, and
deliberately **refused to crystallize** any of them. That refusal was correct as
a *study posture* (ADR-0003: emergent connections, no fixed checkpoint), but it
was never the project's purpose. With the text fully read, that scaffold comes
down. The telos was always to compose an actual, usable language.

## Decision

Enter Phase 2: compose a usable, evidence-disciplined **grammar for *reading*** the
Language of Creation, on Pageau's own written-language spine (alphabet →
vocabulary → grammar → sentence). Specifically:

1. **Working surface `language/`** holds the grammar: `schemas/`, `primitives/`
   (Tiers A–C; Tier D as `attestations.md`), `controls.md`, `evals/`, and
   deferred `applications/` consumers (dev-lens, mcp).
2. **Each primitive carries an evidence ledger** (sources, disagreements,
   falsifier, over-application boundary) and portability notes. The ledger is both
   robustness and an act of subordination to the source.
3. **Maturity is transfer-gated.** `emerging → stable → promoted`; `stable`
   requires recognizing the pattern in a participatory instance (non-biblical
   narrative or system) without collapsing into vague analogy or paraphrase.
   Promotion is earned by the user's judgment, never automatic.
4. **Reorganize by context engineering** (`PHASE-2-PLAN.md` §3): study *machinery*
   moves to `archive/phase-1-study/`; study *findings* (`wiki/`, `agent_wikis/`,
   `corpus/`, `sources/`) stay in place as the cited evidence base.
5. **The Scripture-primacy hierarchy is non-negotiable** (`PHASE-2-PLAN.md` §2.1).
   The composed vocabulary is an instrument for reading the order, never the order
   itself; Scripture is the wellspring, never a test corpus. Enforced as
   `language/controls.md` C0.

## Consequences

- `language/` is loaded by default in Phase 2 sessions; the extraction/council
  pipeline is not pulled into context.
- The "no formalization" study posture of ADR-0003 is superseded; formalization
  now proceeds, disciplined by ledgers, controls, and the transfer-gated ladder
  rather than by a moratorium.
- ADR-0001's clean-room boundary is **retained**: the grammar re-emerges from the
  study's own evidence; no old symbolic maps/embeddings/graphs/indexes are
  imported.
- `dev-lens` and `mcp` are consumers of `language/`, deferred until the core
  primitives stabilize. The Orthodox/Christological aperture remains deliberately
  deferred (`PHASE-2-PLAN.md` §5).
- The committed source substrate stays committed (private-repo decision).

## Status note

This ADR is formalized as the reorg runs (machinery archived, `language/`
scaffolded, three exemplar primitives written, eval set seeded). The first pass
is `PHASE-2-PLAN.md` §4.
