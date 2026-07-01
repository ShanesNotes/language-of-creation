---
artifact: adr
id: ADR-0005
status: accepted
date: 2026-06-27
---

# ADR-0005: Orthodox witness source-prep archive

## Decision

Add an isolated Orthodox witness source-prep archive under
`sources/orthodox/`, with generated navigation under `corpus/orthodox/`.

This archive may include source-private patristic texts, received texts,
liturgical texts, hymnographic candidates, OSB study/reference companions,
prayers, and iconography provenance work. It remains second-order material below
the OSB Scripture mirror.

## Scope

Allowed now:

- copying validated source-prep lanes from `orthodoxphronema`;
- preserving legacy `orthodoxphronema/Fathers` extractions as clearly marked
  source witnesses;
- copying selected public Orthodox/patristic `classics` Work Records as
  parallel source witnesses;
- manifest-first navigation and backlog organization;
- source validation, checksums, provenance receipts, and expansion ledgers;
- local/private use of source-private material.

Still excluded:

- old OPA Pageau symbolic maps, old Pageau chapter analyses, graph annotations,
  embeddings, R1 extraction outputs, DuckDB materializations, and generated
  symbolic schemas;
- automatic use of Orthodox witness material as a governing symbolic vocabulary;
- production retrieval registration or semantic chunking during source prep.

## Rationale

Phase 1 Pageau council synthesis is complete, and the user explicitly directed
the project to prepare the Orthodox witness layer as foundational infrastructure.
The correct next step is source custody and agent navigation, not interpretation.

## Consequences

- `sources/orthodox/` is private-remote source substrate like Scripture/Pageau.
- `corpus/orthodox/manifest_index.jsonl` is a browse index, not a retrieval
  chunk ledger.
- Raw downloads remain externalized through `EXPORT_INVENTORY.json`.
- Future study workflows must consciously decide when and how to bring Orthodox
  witnesses into interpretation.
