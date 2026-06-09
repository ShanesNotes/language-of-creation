---
name: wiki
description: LOC project Karpathy-style study wiki skill. In /home/ark/language-of-creation, use wiki/ for Pageau and Scripture study synthesis, recurrence tracking, concept pages, source pages, questions, query, ingest, lint, or promote operations; keep omx_wiki for coding/project workflow memory only.
---

# LOC Karpathy Study Wiki

This project-local skill defines the LOC Karpathy study wiki routing for Claude.

## Decision

Use `wiki/` for study synthesis and recurrence detection. Do **not** use `omx_wiki/` for Pageau/Scripture concept accumulation. `omx_wiki/` remains for project-development decisions, coding workflow, and skill/runtime notes.

## Directory roles

- `wiki/` — Karpathy-style study wiki: committed `sources/` council history plus local `concepts/`, `entities/`, `questions/`, `SCHEMA.md`, `index.md`, and `log.md`.
- `agent_wikis/{agent_id}/` — committed independent first-pass journals.
- `captures/pageau/loose/` — optional scribe-owned structured distillation after synthesis.
- `omx_wiki/` — project-development wiki only.

## Chapter count

Pageau has 84 numbered chapters. The corpus has 85 packages because it includes the Introduction as `chapter_number: 0` plus chapters `1..84`.

## Start every wiki operation

1. Read `wiki/SCHEMA.md`.
2. Read `wiki/index.md`.
3. Read recent `wiki/log.md`.
4. Search `wiki/concepts/`, `wiki/entities/`, and `wiki/questions/` before creating pages.

If `wiki/SCHEMA.md`, `wiki/index.md`, or `wiki/log.md` is missing, initialize local workshop files using the Codex script if available:

```bash
python3 .codex/skills/loc-study-wiki/scripts/init_study_wiki.py
```

## Persistence policy

Commit `wiki/sources/` council synthesis pages. Keep concept/entity/question/index/log workshop files local until promoted. Council source pages are chapter gates and contain non-rebuildable scribe/user/council decisions.

## Recurrence detection

Council synthesis source pages live at:

```text
wiki/sources/council-synthesis-chNNN.md
```

Concept pages live at:

```text
wiki/concepts/<kebab-case-thread>.md
```

Create or update concept pages when tracking a connection helps future reading. Concept pages are recurrence trackers, not final symbolic vocabulary.

Maturity:

- `emerging` — useful enough to track, with evidence and uncertainty preserved.
- `stable` — recurrent, tested, and useful across chapters.
- `promoted` — lifted into committed reusable artifact/protocol/eval.

## Source policy

- Do not copy full Pageau text, Scripture dumps, or long quotations into `wiki/`.
- Point to local source-private paths when needed.
- Preserve contradictions and council disagreements.
- Do not import old symbolic schemas, maps, embeddings, graphs, verse indexes, or old chapter analyses.

## Trigger handling

When the user says "wiki query", "what does the wiki say", "lint the wiki", "ingest this observation", "track recurrence", "promote this concept", or similar inside LOC:

- use `wiki/` for Pageau/Scripture study knowledge;
- use `agent_wikis/claude/` for Claude first-pass journals;
- use `omx_wiki/` only for project-dev decisions or runtime workflow records.
