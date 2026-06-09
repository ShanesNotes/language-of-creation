---
title: "Phase 2 Decisions"
tags: ["decisions", "phase-2", "language-composition"]
created: 2026-06-08T00:00:00.000Z
updated: 2026-06-08T00:00:00.000Z
sources: []
links: ["phase-1-decisions.md", "clean-room-mission.md", "future-mcp-as-agent-perception-tool.md"]
category: decision
confidence: medium
schemaVersion: 1
---

# Phase 2 Decisions

Phase 1 (the study) is complete; Phase 2 composes a usable grammar for *reading*
the Language of Creation. Charter and reorg spec: `PHASE-2-PLAN.md`. Transition
ADR: `docs/adr/0004-phase-2-language-composition.md`.

Accepted decisions:

- **Working surface is `language/`** — the reading grammar on Pageau's
  alphabet→vocabulary→grammar→sentence spine. Sessions load `language/` by
  default and do not pull the Phase 1 extraction/council pipeline into context.
- **Reorganize by context engineering** — study *machinery* (pipeline, study
  skills, method ADRs 0001–0003, study protocol/prompts) moves to
  `archive/phase-1-study/`; study *findings* (`wiki/`, `agent_wikis/`, `corpus/`,
  `sources/`, `omx_wiki/`) stay in place as the cited evidence base.
- **Primitives carry evidence ledgers** — every vocabulary/grammar element states
  its sources, disagreements, a falsifier, and an over-application boundary, plus
  portability notes (narrative + system).
- **Maturity is transfer-gated** — `emerging → stable → promoted`; `stable`
  requires cross-narrative transfer without vague analogy or paraphrase;
  promotion is earned by the user's judgment, never automatic.
- **The Scripture-primacy hierarchy is non-negotiable** — the composed vocabulary
  is an instrument for reading the generative order, never the order itself;
  Scripture is the sacred wellspring, never a test corpus. Enforced as
  `language/controls.md` C0.
- **Clean-room retained** (from ADR-0001) — the grammar re-emerges from the
  study's own evidence; no old symbolic maps/embeddings/graphs/indexes imported.
  The committed source substrate stays committed.
- **Consumers deferred** — `dev-lens` and `mcp` consume `language/`; built after
  the core stabilizes. The Orthodox/Christological aperture stays deferred.

First pass (`PHASE-2-PLAN.md` §4): scaffold `language/`, write three worked
exemplar primitives (`meta-cognitive-reading`, `lowering-meaning-raising-matter`,
`microcosm-re-presentation`) with real ledgers from `wiki/`, seed `evals/cases/`
with one biblical, one non-biblical, and one system case, and index the remaining
concepts as stubs.

Open decisions carried forward (`PHASE-2-PLAN.md` §5): new-repo trigger for
`language/`; sequencing of dev-lens vs mcp; which primitive promotes to `stable`
first (lead candidate: `meta-cognitive-reading`); reach of "other narratives" in
v1; and when/how the Christological aperture enters.
