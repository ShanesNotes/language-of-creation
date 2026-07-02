# Patristics Ingestion Pipeline Deepening Plan

This tracked plan mirrors the active Ultragoal plan created on 2026-05-24 for deepening the patristics/source-text archive-prep process.

Runtime plan: `.omx/plans/patristics-ingestion-pipeline-deepening-ultragoal-2026-05-24.md`.
Ultragoal state: `.omx/ultragoal/goals.json`.

## Ordered stories

### Architecture deepening candidates

1. **Source Campaign Module** — source-spec YAML plus reusable campaign runner.
2. **Source Adapter Module** — adapters for direct public pages, CCEL TOCs, Wikisource/Gutenberg/Tertullian-style public HTML, and future source families.
3. **QA Gate Module** — one checkpoint-facing gate for structural validation, content QA, warning deltas, and hard-prohibition evidence.
4. **Manifest/Ledger Module** — central metrics and ledger summaries while preserving `manifest.yaml` as authority.
5. **Clean-room Export Module** — export/import readiness without creating a split repo yet.

### Backlog completion items

1. Review and disposition the retained content-QA warnings.
2. Run a breadth-first source expansion through the new source-spec pipeline.
3. Finish durable repeatable source-spec YAML documentation/examples.
4. Add original-language/source-edition depth for an already promoted work.
5. Improve and expand `received_texts/` with the same discipline as `patristics/`.
6. Standardize the source-campaign checkpoint bundle.
7. Refresh clean-room split documentation and complete the final verification/cleanup/review gate.

## Non-negotiable archive-prep prohibitions

No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.

## Completion status — 2026-05-24

All twelve Ultragoal stories for this deepening pass have been implemented or are in the final quality gate.

- G001-G005 deepened the architecture surfaces.
- G006 completed retained warning review and reduced content warnings from 65 to 27.
- G007 ran the first source-spec expansion wave.
- G008 added queued repeatable source specs.
- G009 added Didache Greek original-language source depth.
- G010 brought `received_texts/` to parity and expanded it with creeds/definitions.
- G011 standardized checkpoint bundles.
- G012 documents that clean-room splitting is export-ready but still deferred until a sibling import proof exists.

Next long-horizon work should start from source-specific cleanup fixtures and another non-CCEL source-family campaign, not from new architecture scaffolding.
