---
artifact: domain_context
status: active
phase: 2
supersedes_phase: 1
updated: 2026-06-10
---

# Context

## Project identity

`language-of-creation` is a clean-room, agent-native symbolic intelligence lab.
**Phase 1 (the study) is complete.** Phase 2 composes a usable, evidence-
disciplined **grammar for reading** the Language of Creation — broad enough to
recognize the same patterns in Scripture, other narratives, and built systems.

Live governance is `language/CHARTER.md` (supersedes `PHASE-2-PLAN.md` for ops).
The working surface is `language/`. Machine-readable state: `language/STATE.yaml`.
The study's findings in `wiki/` are the evidence base every primitive cites.

## The non-negotiable hierarchy

> The Language of Creation is the generative order of reality itself, and
> **Scripture is its sacred, authoritative encoding** — the wellspring, not a
> test corpus. What we compose is a downstream, fallible grammar for *reading*
> that order: an instrument, never the order itself, always answerable to the
> source. Other narratives and built systems carry the same patterns **by
> participation**; finding them there confirms the patterns are real, with
> Scripture as the standard that lets us recognize them at all.

If any output drifts toward a fixed symbol→meaning decoder or flattens Scripture
into data, stop and re-read `PHASE-2-PLAN.md` §2.1. This is enforced operationally
as `language/controls.md` C0.

## Retained from Phase 1 (the clean-room principle)

ADR-0001's clean-room boundary carries forward as a Phase 2 value:

```yaml
clean_room:
  meaning: The grammar re-emerges from the study's own evidence. Do NOT import old
    symbolic maps, embeddings, graphs, verse indexes, or old chapter analyses.
source_private:
  meaning: Full Scripture/Pageau text stays local substrate. The committed source
    substrate stays committed (private-repo decision); do not re-gitignore it.
orthodox_witness_layer:
  status: a permanent aperture deliberately excluded in Phase 1; enters only after
    the language stabilizes, and only marked, never imported prematurely.
```

## Phase 2 working terms

```yaml
reading_grammar:
  meaning: An instrument for reading the generative order — operations and
    relations, a perception discipline, NOT a dictionary of symbols.
primitive:
  meaning: One vocabulary/grammar element (one file in language/primitives/),
    validated by language/schemas/primitive.schema.yaml.
evidence_ledger:
  meaning: What every primitive carries — sources, disagreements, a falsifier, and
    an over-application boundary. Both robustness and an act of subordination.
maturity_ladder:
  values: [emerging, stable, promoted]
  rule: promotion is earned by recurrence + cross-narrative transfer + the user's
    judgment; never automatic, never by eagerness.
transfer_test:
  meaning: A primitive earns `stable` only by recognizing its pattern in a
    participatory instance (non-biblical narrative or system) WITHOUT collapsing
    into vague analogy or mere paraphrase of its scriptural attestation.
attestation:
  meaning: A Tier D instance (e.g. law-as-materialized-identity) where the source
    attests an operation. Instances attest operations; operations are the
    portable vocabulary. Attestations are not promoted into primitives.
consumers:
  meaning: language/applications/dev-lens.md and mcp.md CONSUME the grammar; they
    are not separate languages. Both deferred until the core stabilizes.
```

## Layout (post-reorg)

```yaml
working_surface: language/            # the grammar (schemas, primitives, controls, evals, applications)
evidence_base: [wiki/, agent_wikis/]  # cited by primitives; never imported wholesale
source_substrate: [corpus/, sources/] # source-private Scripture + Pageau
archived_machinery: archive/phase-1-study/   # study pipeline, study skills, method ADRs 0001-0003
direction_docs: [CLAUDE.md, README.md, CONTEXT.md, AGENTS.md, language/CHARTER.md]
project_memory: omx_wiki/             # development memory; live Phase 2 state in language/STATE.yaml
```

## Current pass (run 27)

Phase 2 scaffold and P1-evidence are **complete** (19/19 primitives composed).
**Tier A complete** (10/10 stable). Pass **P4-evals** active: 17 cases exercised,
`evals/FINDINGS.md` composed. Next: Tier B coverage (`spiritual-material-dimensions`
pair; quality-quantity merge ruling first). See `language/RUNLOG.md`.
