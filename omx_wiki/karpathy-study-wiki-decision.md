---
title: "Karpathy Study Wiki Decision"
tags: ["wiki", "karpathy", "study", "recurrence"]
created: 2026-05-24T15:20:00.000Z
updated: 2026-05-24T15:48:00.000Z
sources: ["https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f"]
links: ["study-artifact-split.md", "artifact-maturation-ladder.md", "chapter-progression-gate.md"]
category: decision
confidence: high
schemaVersion: 1
---

# Karpathy Study Wiki Decision

Decision: LOC study synthesis uses top-level `wiki/` in a Karpathy-style pattern. `omx_wiki/` remains project-development memory.

Rationale: the study goal is compounding learning and recurrence detection. Karpathy's pattern explicitly separates raw sources, an LLM-maintained wiki, and schema guidance. That better matches Pageau/Scripture discovery than the flat OMX project wiki.

Directory contract:

- `wiki/sources/` — council synthesis source pages, especially `council-synthesis-chNNN.md`.
- `wiki/concepts/` — useful emergent symbolic threads tracked for future reading; maturity begins as `emerging`.
- `wiki/entities/` — recurring named figures/texts/places/tools when useful.
- `wiki/questions/` — open questions that guide future reading.
- `wiki/index.md` and `wiki/log.md` — navigation and chronological maintenance.

Pageau count: 84 numbered chapters. The extracted corpus has 85 packages because it includes the Introduction as `chapter_number: 0` plus chapters 1-84.

Boundary: `wiki/sources/` is committed because council synthesis pages are chapter gates and non-rebuildable scribe/user/council history. `wiki/concepts/`, `wiki/entities/`, `wiki/questions/`, `wiki/index.md`, `wiki/log.md`, and `wiki/SCHEMA.md` remain local workshop surfaces until promoted to committed docs, skills, evals, or schemas.
