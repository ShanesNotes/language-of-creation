# Patristics Archive Prep Lane

Purpose: local-first archive of Eastern Orthodox patristic source texts for saint-authored, saint-attributed, and received collections.

Scope lock for this phase:

- source discovery;
- normal public/direct download only;
- provenance/rights manifests;
- cleaned Markdown preparation;
- no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.

Primary workflow: `.codex/skills/patristics-archive-builder/SKILL.md`. Operator runbook: `patristics/OPERATIONS_RUNBOOK.md`.
Tracked subproject plan: `patristics/ARCHIVE_PLAN.md`. Next long-running Ultragoal plan: `patristics/NEXT_LONG_RUNNING_ULTRAGOAL_PLAN.md`. Runtime plan mirror: `.omx/plans/patristics-next-long-running-ultragoal-2026-05-26.md`.

## Current baseline

- Manifested cleaned works: 167 (154 patristics, 13 received_texts).
- Primary Markdown files: 4966.
- Cleaned body chars: 40747577.
- Candidate rows: 175.
- Download-log rows: 184 / 774398549 bytes (includes 41 local raw attestation rows plus received-text HTML raw-manifest rows).
- Source manifests: `patristics/source_manifest.jsonl` = 300 rows; `received_texts/source_manifest.jsonl` = 42 rows.
- Source-depth anchors: 27 provenance anchors in `patristics/source_depth_anchors.jsonl`.
- Content QA: 0 errors, 2 retained warnings (`huge_file` Gregory of Nyssa; `tiny_body` Cyprian proof-text chapter).
- Clean-room export proof: G019 PASS, 5434 tar members, 624 raw inventory rows externalized, 0 raw-like/forbidden/unsafe/link members.
- Split readiness: export/import split-ready, migration deferred until G022 and human split-mechanism decision.

## Corpus layout

```text
patristics/{saint_slug}/{work_slug}/
  manifest.yaml
  text.md | chapters/
  notes.md              # source/editor/translator apparatus
  scripture_refs.jsonl  # optional cleanup byproduct only

received_texts/...      # same manifest/notes/QA discipline for corporate received texts
```

Raw downloads stay under `.local/patristics_raw/` or `.local/patristics_pending/` and are not committed.
`src.texts/` is the only committed source-inventory/provenance exception: manifests may reference it to explain a historical/source file already present in this repo, but it is not a raw-ingestion loophole and clean-room exports still mark it `included_in_bundle: false` in raw inventory metadata.

## Automation surfaces

- `patristics/source_specs/*.yaml` — repeatable source-campaign declarations.
- `patristics/scripts/run_source_campaign.py` — spec-driven campaign runner.
- `patristics/scripts/run_archive_qa_gate.py` — structural + content QA gate with warning/error deltas by check and new/cleared class reporting.
- `patristics/scripts/summarize_archive.py` — manifest/ledger metrics.
- `patristics/scripts/export_archive_bundle.py` — clean-room export inventory/bundle builder; raw files remain excluded and represented through `EXPORT_INVENTORY.json`.
- `patristics/scripts/write_campaign_checkpoint.py` — standard checkpoint bundle writer with G018 self-audit output (`bundle_audit.json`).
- `patristics/scripts/audit_campaign_checkpoints_g018.py` — audits all campaign checkpoint bundles for missing/mismatched components.
- `patristics/scripts/segment_huge_files.py` — manifest-stable source-anchor segmentation for reviewed huge files; archive-prep layout only, not semantic chunking.
- `patristics/scripts/backfill_source_depth_anchors.py` and `backfill_source_depth_anchors_g015.py` — record original-language/source-edition/page-set provenance anchors in manifests and `patristics/source_depth_anchors.jsonl`; raw material stays `.local/`.
- `patristics/scripts/audit_local_priority_raw_g008.py` — inventory-only G008 mapper for Philokalia, Desert Fathers, John Climacus, Isaac, Maximus, and Evagrius local raw/downloaded files with checksums and work mappings.
- `patristics/scripts/execute_priority_local_first_g010.py` — reviewed G009 local-first declarations, preserved existing cleaned text bodies, recorded G010 source-depth mappings in 10 existing manifests, attested local raw sidecars, and deferred non-manifest source-map targets.
- `patristics/scripts/normalize_desert_fathers_g011.py` — audits the Desert Fathers Alphabetical Collection layout, documents the collection policy, and applies only conservative source-visible false page-break cleanup to reviewed slices.
- `patristics/scripts/audit_ascetical_sources_g012.py` — inventories John Climacus, Isaac/Syriac, and related Syriac backlog material; records manifest/candidate caveats and notes-boundary/proofreading classifications without rewriting bodies.
- `patristics/scripts/audit_maximus_evagrius_g013.py` — audits Maximus/Evagrius source-depth mappings, records source-edition anchors, and classifies segmentation/source caveats without rewriting bodies.
- `patristics/CLEAN_ROOM_EXPORT_PROOF_G019.md` and `patristics/SPLIT_READINESS_DECISION_G020.md` — current clean-room proof and split decision.

Last execution update: 2026-05-26 — source-spec-first Ultragoal has completed G001 baseline through G020 split-readiness refresh; G021 documentation handoff is the final pre-G022 consolidation.
