# Patristics Archive Subproject Plan

Date: 2026-05-26  
Status: current source-spec-first Ultragoal has completed G001–G020; G021 documentation handoff is in progress before G022 final quality gate.

This tracked plan is the subproject-readable pointer for the `patristics/` + `received_texts/` archive-prep lane. It should travel with `patristics/` if the archive is later split into a clean-room repository.

## Canonical current plan

- Tracked subproject copy: `patristics/NEXT_LONG_RUNNING_ULTRAGOAL_PLAN.md`
- Runtime brief: `.omx/plans/patristics-next-long-running-ultragoal-2026-05-26.md`
- Durable ledger: `.omx/ultragoal/ledger.jsonl`
- Current handoff: `patristics/final_handoff.md`

## Current verified baseline

| Metric | Value |
|---|---:|
| Manifested cleaned works | 167 |
| Patristics manifested works | 154 |
| Received-text manifested works | 13 |
| Primary Markdown files | 4966 |
| Cleaned body chars | 40747577 |
| Candidate rows | 175 |
| Download-log rows / bytes | 184 / 774398549 |
| `patristics/source_manifest.jsonl` rows | 300 |
| `received_texts/source_manifest.jsonl` rows | 42 |
| Source-depth anchors | 27 |
| Raw inventory references | 624 |
| Content QA | 0 errors / 2 warnings |
| Export dry-run | 5435 files / raw excluded |

Retained content warnings:

- `huge_file`: 1 — Gregory of Nyssa, *Answer to Eunomius' Second Book*, chapter 2; split only if source-visible internal divisions are proven.
- `tiny_body`: 1 — Cyprian of Carthage, *Treatises*, chapter 186; source-visible short proof-text section, do not pad or hide.

## Completed current-run stories

- G001 baseline lock and invariant capture.
- G002 raw/source-reference policy hardening; `EXPORT_INVENTORY.raw_inventory[].included_in_bundle` must be exactly `false` and `src.texts/` is source-inventory/provenance only.
- G003 source-spec schema/template hardening for direct, CCEL, indexed, Wikisource, Gutenberg, Tertullian/Roger Pearse, DCO/Patrologia/source-edition, and local raw-sidecar declarations.
- G004 queued/pending backlog audit of 44 rows.
- G005 candidate replenishment to 175 rows.
- G006 wave-A source-spec declarations.
- G007 wave-A campaign execution: 15 new manifested works and 3 checkpoint bundles.
- G008 local/downloaded raw inventory for Philokalia, Desert Fathers, John Climacus, Isaac, Maximus, and Evagrius.
- G009 local-first/source-depth declaration specs.
- G010 priority local-first source-depth attestation; 10 manifests advanced, 41 local raw sidecars attested.
- G011 Desert Fathers collection policy and one conservative false page-break cleanup.
- G012 John Climacus/Isaac/Syriac inventory and caveats.
- G013 Maximus/Evagrius source-edition anchors and caveats.
- G014 received-text parity wave II: Shepherd of Hermas, Martyrdom of Polycarp, Epistle to Diognetus, Fragments of Papias, and Apostolic Constitutions.
- G015 source-depth anchors wave II: 14 source-page-set anchors; total anchors now 27.
- G016 QA warning precision: false-positive Chrysostom NPNF/ANF section-marker warnings cleared; retained warnings reduced from 4 to 2.
- G017 script consolidation inventory: 37 helper scripts categorized; zero safe-to-delete scripts without replay proof.
- G018 checkpoint-bundle automation hardening: self-audit added; 13/13 checkpoint bundles audited PASS.
- G019 clean-room export proof v2: safe tarball unpacked to scratch and validated with 624 externalized raw paths.
- G020 split-readiness refresh: status is export/import split-ready, migration deferred; no split repo created.

## Remaining current-run stories

1. G021 — documentation and operator handoff refresh (this consolidation pass).
2. G022 — final verification, ai-slop-cleaner, verification again, code-review, and aggregate completion only if review is clean.

## Split-readiness status

Decision: **export/import split-ready, migration deferred**. See:

- `patristics/CLEAN_ROOM_EXPORT_PROOF_G019.md`
- `patristics/SPLIT_READINESS_DECISION_G020.md`
- `patristics/CLEAN_ROOM_SPLIT_READINESS.md`
- `patristics/READ_ONLY_IMPORT_CONTRACT.md`

Do not create a split repo until G022 is clean and a human explicitly chooses sibling repo, submodule, or recurring tarball import. Downstream graph/R1/embedding/retrieval/chunk work remains prohibited until a later governed memo.

## Hard boundaries

This remains archive preparation only. Do not perform embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream ingestion, semantic/retrieval chunking, canon promotion, or split-repo creation in this run.

`src.texts/` may be referenced only as an explicit source-inventory/provenance exception, not as a raw-ingestion loophole. Raw downloads remain under `.local/patristics_raw/` or `.local/patristics_pending/` and are not committed.
