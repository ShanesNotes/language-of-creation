# Patristics Scripts

Durable corpus-local helpers for the archive-prep phase. For command sequencing, gates, and checkpoint context, start with `patristics/OPERATIONS_RUNBOOK.md`.

- `validate_patristics.py [repo-root]` validates manifests, ledgers, layouts, pending-rights placement, HTML artifacts, forbidden prep-phase outputs, raw/source-reference paths (`.local/patristics_raw/`, `.local/patristics_pending/`, and the explicit `src.texts/` source-inventory exception), and clean-room `EXPORT_INVENTORY.json` externalized raw-file metadata. `EXPORT_INVENTORY.json` must declare `raw_files_included: false`, and every `raw_inventory[]` row must declare `included_in_bundle: false`.
- `rebuild_ledgers.py [repo-root]` rebuilds `source_manifest.jsonl` indexes from authoritative per-work `manifest.yaml` files.
- `qa_patristics_content.py [repo-root]` runs the content-level QA gate for empty/heading-only bodies, suspicious size outliers, exact and conservative near-duplicate bodies, source-chrome residue, note-boundary leakage, language-boundary anomalies, path leakage, and manifest hash consistency.
- `repair_heading_only_chapters.py [repo-root]` prunes promoted heading-only chapter shells to notes and refreshes manifest/candidate ledger counts.
- `recover_john_damascus_holy_images_gutenberg.py [repo-root]` recovers John of Damascus, *On Holy Images*, from Project Gutenberg when the CCEL HTML/PDF layer exposes image-page shells instead of usable body text.

The project-local Codex skill also carries copies for agent use: `.codex/skills/patristics-archive-builder/scripts/`.
- `run_source_campaign.py [repo-root]` runs source-spec-driven archive campaigns from `patristics/source_specs/*.yaml` with `--validate-only`, `--list`, `--limit`, and JSON output support.
- `archive_pipeline/specs.py` enforces source-spec schema and adapter contracts, including direct/CCEL/indexed selector rules, regex compilation, `sort_numeric_regex` capture group 1, and `.local/`-only `pdf_raw`/`pdf_raws` sidecars.
- `run_archive_qa_gate.py [repo-root]` runs the checkpoint-facing QA gate: structural validator, content QA, warning/error deltas by check, new/cleared finding classes, and durable JSON/Markdown gate reports under `patristics/qa_gates/`.
- `summarize_archive.py [repo-root]` emits manifest/ledger-derived archive metrics for handoff/progress reports while keeping `manifest.yaml` authoritative.
- `export_archive_bundle.py [repo-root]` prepares a clean-room export inventory or optional safe tarball, excluding `.local/` raw downloads by default while preserving raw checksum inventory metadata and the current runtime plan pointer.
- `backfill_didache_greek.py [repo-root]` adds a Greek Wikisource original-language Didache sidecar under the existing received_texts Didache manifest and records candidate/download provenance.
- `write_campaign_checkpoint.py [repo-root] --bundle-id <id> --campaign-id <id>` writes a standard checkpoint bundle with candidate rows, download-log rows, manifests, rebuilt ledgers, QA gate, validator output, summary, handoff report, and bundle self-audit for missing/mismatched components.
- `audit_campaign_checkpoints_g018.py [repo-root]` audits all written campaign checkpoint bundles under `.omx/ultragoal/checkpoints/` for component presence, path consistency, and bundle/file count agreement without comparing old snapshots to later live-corpus drift.
- `segment_huge_files.py [repo-root] [--dry-run] [--target <path>]` segments reviewed huge primary files at source-visible `[000NN]` anchors, refreshes manifests/hashes, and records content-preservation evidence without semantic/retrieval chunking.
- `backfill_source_depth_anchors.py [repo-root] [--dry-run]` records original-language/source-edition provenance anchors for existing manifests, caches small public landing/metadata pages under `.local/`, and writes `patristics/source_depth_anchors.jsonl` without ingesting source text.
- `audit_candidate_backlog_g004.py [repo-root] [--apply]` classifies queued/pending candidate rows into ready source-spec, local-raw, duplicate/superseded, keep, lookup, or reject buckets without downloading or ingesting text.
- `expand_candidate_backlog_g005.py [repo-root] [--dry-run]` appends/replaces the 47-row G005 replenishment set with optional live URL access checks, writes a replenishment report, and never downloads or ingests source bodies.
- `audit_local_priority_raw_g008.py [repo-root]` inventories local/downloaded raw files for Philokalia, Desert Fathers, John Climacus, Isaac, Maximus, and Evagrius; it writes checksum/work-mapping JSON plus `patristics/LOCAL_PRIORITY_RAW_INVENTORY_G008.md` and never promotes or ingests text.
- `execute_priority_local_first_g010.py [repo-root] [--dry-run]` executes the safe part of G009 local-first declarations: existing clean text bodies are preserved, source-depth mappings are recorded in manifests, local raw sidecars are checksummed/attested, candidate rows are advanced, and non-manifest source-map targets are deferred.
- `normalize_desert_fathers_g011.py [repo-root] [--apply-target <path>] [--dry-run]` audits the Desert Fathers Alphabetical Collection structure, emits `patristics/DESERT_FATHERS_COLLECTION_POLICY_G011.md`, and applies only conservative false page-break cleanup to a reviewed target slice while refreshing manifest hashes.
- `audit_ascetical_sources_g012.py [repo-root] [--dry-run]` inventories the Ladder, Isaac/Nineveh Mystic Treatises, and Syriac-related backlog rows; it records manifest/candidate caveats and notes-boundary/proofreading classifications without downloading, ingesting, or rewriting primary bodies.
- `audit_maximus_evagrius_g013.py [repo-root] [--dry-run]` verifies Maximus/Evagrius G009/G010 source-depth sidecars, records G013 source-edition anchors in manifests and `source_depth_anchors.jsonl`, and classifies segmentation/source caveats without rewriting primary bodies.
- `backfill_source_depth_anchors_g015.py [repo-root] [--dry-run]` verifies existing local `raw_manifest.json` page-set sidecars, records G015 source-page-set anchors in manifests plus `patristics/source_depth_anchors.jsonl`, and refreshes `patristics/SOURCE_DEPTH_ANCHORS.md` without downloading or ingesting source bodies.
- `audit_script_consolidation_g017.py [repo-root]` categorizes helper scripts into durable core surfaces, backlog planners, source-depth provenance tools, cleanup/repair tools, and historical one-offs; it writes `patristics/SCRIPT_CONSOLIDATION_G017.md` and marks nothing safe to delete without replay proof.

## Regression fixtures

Run the deterministic archive-pipeline fixture harness before changing source-specs, adapters, QA classifiers, manifest hash handling, or warning-repair scripts:

```sh
PYTHONDONTWRITEBYTECODE=1 pytest -q tests/test_patristics_archive_pipeline.py
```

The fixture harness uses temporary roots and preseeded raw HTML cache files only; it must not perform live downloads or write corpus outputs outside pytest-managed temporary directories. As of G021 it covers near-duplicate detection, source chrome, note boundaries with source-section-marker precision, language boundaries, empty/tiny bodies, manifest hash coverage, source-depth page-set anchors, clean-room raw externalization, script-consolidation categorization, gate delta reporting, and checkpoint-bundle missing/mismatched component audits.

G009 Wave B declarations are source-spec/list-proof artifacts only: `patristics/source_specs/g009-wave-b-*.yaml` maps local source-depth sidecars for priority corpora. G010 reviewed them and executed only manifest/source-depth attestation for existing cleaned works; they still must not be run as body-writing cleanup campaigns unless a later story-specific review selects a safe target.

G011 Desert Fathers normalization policy: preserve the collection as one received-collection work with prologue/alphabet chapter files; H1 is the chapter, H2 is the abba/amma/name group, numbered sayings remain paragraph-leading decimal markers, and publisher/editor context stays in `notes.md` / `editorial_headnotes.md`.

G012 ascetical inventory policy: treat John Climacus and Isaac manifests as source-depth-attested but still pre-downstream; inline source footnotes, OCR/register residue, and exact step/treatise boundaries need later reviewed cleanup before any consumer workflow.

G013 Maximus/Evagrius deepening policy: treat G009 Maximus/Evagrius declarations as story-specific local source-depth inputs only. The G013 executor may record source-edition anchors and candidate caveats after verifying local sidecars; it must not run body-writing cleanup, generate translations, or semantic/retrieval chunks.

G014 received-texts parity policy: the G014 CCEL received-text specs are normal executable source campaigns, not source-depth declarations. They preserve CCEL TOC order with `sort_roman: false`; keep ANF introductions/elucidations out of primary bodies where selected; and record any source/editor notices moved after execution as manifest cleanup operations plus `notes.md` evidence.

G015 source-depth page-set policy: source-page-set anchors are provenance metadata over existing local raw manifests only. They may update `source_depth.source_edition_anchors`, candidate metadata, and source-depth docs; they must not fetch new bodies, rewrite cleaned text, or create downstream chunks.

G016 QA warning policy: source-visible NPNF/ANF section markers such as `[2.] Ver. 3` and `[7] And besides` are not note-boundary leakage. Retain huge/tiny warnings unless a fixture-backed, source-visible repair is available.

G017 script consolidation policy: use `patristics/SCRIPT_CONSOLIDATION_G017.md` before deleting, rerunning, or refactoring historical helpers. Prefer `patristics/source_specs/*.yaml` plus `archive_pipeline` adapters for repeatable sourcing; leave historical one-offs in place until replayability is proven.

G018 checkpoint bundle policy: future campaign checkpoints must be self-audited by `write_campaign_checkpoint.py`; existing bundle audits check snapshot-internal consistency, not whether old manifests/QA summaries still equal the live corpus after later accepted changes.
G019 clean-room proof policy: a split/export proof must create a tarball, audit tar members before extraction, unpack into scratch, run validator/content QA/summary/export from scratch, and prove raw files are excluded while raw inventory rows are externalized through `EXPORT_INVENTORY.json`.

G020 split-readiness policy: the archive is export/import split-ready but migration-deferred. Do not create a split repo from scripts; wait for a clean G022 final gate and an explicit human split-mechanism decision.

