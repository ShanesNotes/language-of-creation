---
name: loc-study-wiki
description: Maintain the LOC Karpathy-style study wiki at wiki/ for Pageau and Scripture learning; use for "wiki query", "what does the study wiki say", "ingest council synthesis", "track recurrence", "promote concept", "lint study wiki", or recurring symbolic thread work.
---

# LOC Study Wiki

Use this skill for the **study knowledge layer** of the Language of Creation project. This is the Karpathy-style compounding wiki for Pageau + Scripture learning. It is separate from `omx_wiki/`, which remains project-development memory.

## Directory roles

- `wiki/` — Karpathy-style LOC study wiki: committed `sources/` council history plus local gitignored concepts, entities, questions, index, and log.
- `agent_wikis/{agent_id}/` — committed independent first-pass journals.
- `captures/pageau/loose/` — optional scribe-owned structured distillation after synthesis.
- `omx_wiki/` — committed project/dev wiki: coding decisions, workflow decisions, skill inventory, runbooks.

## Chapter count

Pageau has **84 numbered chapters**. The corpus has **85 packages** because package `0` is the Introduction plus chapters `1..84`. Study sessions start at Chapter 1 unless the user explicitly asks for intro context.

## Start every wiki operation

1. Read `wiki/SCHEMA.md`.
2. Read `wiki/index.md`.
3. Read the last 20 lines of `wiki/log.md`.
4. Search existing `wiki/concepts/`, `wiki/entities/`, and `wiki/questions/` before creating pages.

If `wiki/SCHEMA.md`, `wiki/index.md`, or `wiki/log.md` is missing, run the idempotent initializer:

```bash
python3 .codex/skills/loc-study-wiki/scripts/init_study_wiki.py
```

## Persistence policy

- `wiki/sources/` is committed because council synthesis pages are not merely rebuildable summaries; they contain cross-agent comparison, scribe judgment, user dialogue carry-forward, and chapter progression gates.
- `wiki/concepts/`, `wiki/entities/`, `wiki/questions/`, `wiki/index.md`, and `wiki/log.md` remain local workshop surfaces until promoted.

## Recurrence tracking

Council synthesis pages are source pages under:

```text
wiki/sources/council-synthesis-chNNN.md
```

Treat `wiki/SCHEMA.md` as the source of truth for page thresholds. Current rule:

- Record first sightings in the source page under **Candidate recurring threads**.
- Create or update `wiki/concepts/<thread>.md` when tracking the connection would help future reading, even on first appearance if the thread is live and evidence-linked.
- New concept pages start with `maturity: emerging`; they are recurrence trackers, not final ontology.
- Keep `emerging` until repeated evidence makes the pattern testable.
- Use `stable` only after repeated evidence and user/council agreement.
- Use `promoted` only when lifted into a reusable committed artifact.

## Hard boundaries

- Do not copy Pageau full text, Scripture dumps, or long quotations into `wiki/`.
- Do not import old symbolic schemas, maps, embeddings, graph annotations, or old chapter analyses.
- Do not create concept pages for passing impressions that lack evidence or future-reading value.
- Do not crystallize vocabulary early; concept pages are recurrence trackers, not final ontology.
- Always preserve contradictions and productive disagreements.

## Commands

Initialize:

```bash
python3 .codex/skills/loc-study-wiki/scripts/init_study_wiki.py
```

Lint:

```bash
python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py
```

## Output

Report changed wiki files, recurrence updates, unresolved questions, and whether any concept changed maturity.
