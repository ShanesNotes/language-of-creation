# Patristics Archive Operations Runbook

Date: 2026-05-26
Status: G001–G020 complete for the active source-spec-first Ultragoal; G021 documentation handoff refreshed before G022 final gate.

This runbook is the first-stop guide for operating the `patristics/` and `received_texts/` archive-prep lanes. It is intentionally archive-prep only: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream ingestion, semantic/retrieval chunking, or split-repo creation.

## 0. Current state snapshot

| Metric | Value |
|---|---:|
| Manifested cleaned works | 167 |
| Patristics manifested works | 154 |
| Received-text manifested works | 13 |
| Candidate rows | 175 |
| Primary Markdown files | 4966 |
| Cleaned body chars | 40747577 |
| Download-log rows / bytes | 184 / 774398549 |
| `patristics/source_manifest.jsonl` rows | 300 |
| `received_texts/source_manifest.jsonl` rows | 42 |
| Source-depth anchors | 27 |
| Content QA | 0 errors / 2 warnings |
| Exact duplicate body groups | 0 |
| Near-duplicate body groups | 0 |

Retained warnings:

- `huge_file`: 1 — Gregory of Nyssa, *Answer to Eunomius' Second Book*, chapter 2. Do not split until source-visible internal divisions are proven.
- `tiny_body`: 1 — Cyprian, *Treatises*, `chapter_186.md`; source-visible short proof-text section retained rather than padded or hidden.

## 1. Invariants

1. Preserve source wording. Do not paraphrase or modernize primary text.
2. Separate primary saint/received text from translator/editor/source-apparatus notes in `notes.md`.
3. `manifest.yaml` is authoritative; JSONL ledgers are indexes rebuilt from manifests.
4. Raw files stay under `.local/patristics_raw/` or `.local/patristics_pending/` and are not committed.
5. `src.texts/` is allowed only as a committed source-inventory/provenance exception for historical/source files already in this repo; it is not a raw-ingestion lane.
6. Clean-room bundles exclude raw/source files and represent raw provenance in `EXPORT_INVENTORY.json` with `raw_files_included=false` and every `raw_inventory[].included_in_bundle=false`.
7. Pending/unclear-rights full text must not live in committed corpus lanes.
8. Every corpus-changing campaign must end with ledgers rebuilt, structural validation, content QA gate, and a checkpoint bundle.
9. Archive-prep hard prohibitions always apply: no embeddings, graph/DuckDB/R1/retrieval wiring, downstream ingestion, or semantic/retrieval chunking.

## 2. Baseline commands

Run these before and after meaningful changes:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/qa_patristics_content.py . \
  --json-out patristics/content_qa_report.json \
  --report patristics/content_qa_report.md
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_archive_qa_gate.py . \
  --gate-id <GATE-ID> \
  --baseline-json <prior-content-qa-json> \
  --json-out .omx/ultragoal/<gate>.json \
  --report .omx/ultragoal/<gate>.md
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/summarize_archive.py . \
  --json-out .omx/ultragoal/<summary>.json \
  --report .omx/ultragoal/<summary>.md
PYTHONDONTWRITEBYTECODE=1 pytest -q tests/test_patristics_archive_pipeline.py
```

Expected current root validator after G007 of the next run: `162` manifests, `655` JSONL rows, `5057` Markdown files, `0` structural errors/warnings.
Expected current root validator after G010 of the next run: `162` manifests, `696` JSONL rows, `5061` Markdown files, `0` structural errors/warnings.
Expected current root validator after G014 of the next run: `167` manifests, `706` JSONL rows, `5176` Markdown files, `0` structural errors/warnings.

## 3. Source-spec campaign workflow

Source specs live in `patristics/source_specs/*.yaml`; see `patristics/source_specs/README.md` for adapter keys.

1. Add or update a source spec with stable candidate IDs, lane-safe `target_dir`, source URLs, trust/authorship/rights fields, and adapter-specific selectors.
   - Direct adapters require exact pages or a direct URL.
   - CCEL and indexed adapters require positive selectors (`include_prefixes`, `href_regex`, `title_regex`, or manually inspected `select_all_links: true` for indexed public HTML).
   - `sort_numeric_regex` must include capture group 1.
   - `pdf_raw`/`pdf_raws` sidecars are allowed only under `.local/patristics_raw/` or `.local/patristics_pending/`.
2. Validate all specs:

   ```bash
   PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_source_campaign.py . --validate-only
   ```

3. List selected pages for the target campaign:

   ```bash
   PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_source_campaign.py . \
     --campaign-id <CAMPAIGN-ID> \
     --list
   ```

4. Run only after the list looks correct:

   ```bash
   PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_source_campaign.py . \
     --campaign-id <CAMPAIGN-ID>
   ```

5. Rebuild ledgers and run QA/validation.
6. Write a standard checkpoint bundle.
7. Update `patristics/progress.md`, `patristics/final_handoff.md`, and any source-family docs.

Current source-spec campaigns and declarations:

- `G006-WAVE-A-ANF02-CLEMENT-THEOPHILUS-CCEL` — executed in G007; 4 manifested works. Stromata selector refined after execution to exclude editorial/source appendices moved to notes.
- `G006-WAVE-A-ANF05-HIPPOLYTUS-CYPRIAN-CCEL` — executed in G007; 4 manifested works.
- `G006-WAVE-A-ANF06-METHODIUS-ALEXANDRIANS-CCEL` — executed in G007; 7 manifested works.
- `G009-WAVE-B-MAXIMUS-LOCAL-SOURCE-DEPTH` — list-only declaration executed in G010 only as source-depth attestation for four existing Maximus manifests; do not run as a body-writing cleanup campaign.
- `G009-WAVE-B-EVAGRIUS-LOCAL-SOURCE-DEPTH` — list-only declaration executed in G010 only as source-depth attestation for three existing Evagrius manifests; do not run as a body-writing cleanup campaign.
- `G009-WAVE-B-ASCETICAL-COLLECTION-LOCAL-SOURCE-DEPTH` — list-only declaration executed in G010 only as source-depth attestation for John Climacus, Isaac, and Desert Fathers existing manifests; `CAND-0139` Philokalia anthology source-map remains deferred until a later collection policy story.
- `G019-SPEC-LEO-GREGORY-CCEL`
- `G020-RECEIVED-CREEDS-DEFINITIONS-CCEL`
- `G021-DIDACHE-GREEK-WIKISOURCE`
- `G022-GREGORY-THAUMATURGUS-TERTULLIAN`
- `G023-IRENAEUS-WIKISOURCE`
- `G024-RECEIVED-EARLY-LITURGIES-CCEL`
- `G014-RECEIVED-APOSTOLIC-FATHERS-ANF01-CCEL` — executed in current G014; 3 received-text works.
- `G014-RECEIVED-SHEPHERD-HERMAS-ANF02-CCEL` — executed in current G014; Shepherd of Hermas.
- `G014-RECEIVED-APOSTOLIC-CONSTITUTIONS-ANF07-CCEL` — executed in current G014; Apostolic Constitutions with general notice moved to notes.

## 4. Standard checkpoint bundle workflow

Use this for every source campaign wave:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/write_campaign_checkpoint.py . \
  --bundle-id <bundle-id> \
  --campaign-id <campaign-id> \
  --out-dir .omx/ultragoal/checkpoints/<bundle-id>
```

Required bundle contents:

- `candidate_rows.jsonl`
- `download_log_rows.jsonl`
- `source_manifest_rows.jsonl`
- `manifest_evidence.json`
- `qa_gate.json` / `qa_gate.md`
- `archive_summary.json` / `archive_summary.md`
- `validate_patristics.json`
- `bundle.json` / `bundle.md`
- `bundle_audit.json`

Known campaign bundles audited in G018: 13/13 PASS. The current inventory is maintained in `patristics/CAMPAIGN_CHECKPOINTS.md`; the historical bundle set includes:

- `.omx/ultragoal/checkpoints/g011-standard-campaign-bundle/`
- `.omx/ultragoal/checkpoints/g008-gregory-thaumaturgus-tertullian/`
- `.omx/ultragoal/checkpoints/g009-irenaeus-wikisource/`
- `.omx/ultragoal/checkpoints/g011-received-liturgies/`
- `.omx/ultragoal/checkpoints/g014-received-apostolic-fathers-anf01/`
- `.omx/ultragoal/checkpoints/g014-received-shepherd-hermas-anf02/`
- `.omx/ultragoal/checkpoints/g014-received-apostolic-constitutions-anf07/`

## 5. QA and warning-delta workflow

The content QA scanner covers:

- empty/heading-only primary bodies;
- tiny/huge primary files;
- exact and conservative near-duplicate bodies;
- source chrome and page markers;
- note-boundary leakage;
- language-boundary anomalies;
- `.local`/absolute path leaks;
- manifest cleaned-file existence and SHA-256 consistency.

The combined gate reports total deltas and new/cleared/changed warning/error classes. A stable total warning count is not enough: inspect new/cleared class lists before checkpointing.

Current warning discipline:

- No DCO/Patrologia source-chrome warnings remain.
- The only `huge_file` warning is intentionally deferred.
- The only `tiny_body` warning is source-visible and intentionally retained.
- Do not hide retained warnings; document any future warning-class change with source evidence and a QA-gate delta.

## 6. Warning repair workflow

Never run broad cleanup without fixtures and a source-specific characterization record.

DCO/Patrologia repair:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/repair_dco_patrologia_warnings.py . --dry-run
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/repair_dco_patrologia_warnings.py .
```

Historical result: G004 moved 26 reviewed source-apparatus paragraphs from 19 files into `notes.md` and reduced warnings from 27 to 8.

Athanasius note-boundary repair helper is covered by tests via `repair_content_qa_warnings.py`; use only after source/context review.

After any repair:

1. Confirm primary wording preservation.
2. Refresh manifest hashes.
3. Rebuild ledgers.
4. Run content QA + combined gate.
5. Update progress/handoff docs.

## 7. Huge-file segmentation workflow

Segmentation is layout normalization, not semantic chunking.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/segment_huge_files.py . --dry-run --target <path>
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/segment_huge_files.py . --target <path>
```

Rules:

- Split only at source-visible boundaries.
- Prove normalized body preservation.
- Refresh `file_layout`, `cleaned_files`, hashes, notes, and cleanup operations.
- Do not split Gregory of Nyssa's retained huge file until source-visible internal divisions are proven.

Historical result: G006 split five reviewed works into 435 source-anchor section files and reduced huge-file warnings from 6 to 1.

## 8. Source-depth workflow

Original-language/source-edition anchors are provenance sidecars, not ingestion.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/backfill_source_depth_anchors.py . --dry-run
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/backfill_source_depth_anchors.py .
```

Current anchors: Athanasius, Basil, John Damascene, Clement, Ignatius, and Polycarp. See `patristics/SOURCE_DEPTH_ANCHORS.md` and `patristics/source_depth_anchors.jsonl`.

G010 local-first source-depth execution is separate from the six-row `source_depth_anchors.jsonl` backfill. It records `source_depth.g010_local_first_cleanup_wave` directly in existing manifests for already-cleaned priority works and preserves body files unchanged:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/execute_priority_local_first_g010.py . --dry-run
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/execute_priority_local_first_g010.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/write_campaign_checkpoint.py . \
  --bundle-id g010-priority-local-first \
  --campaign-id G010-PRIORITY-LOCAL-FIRST
```

Current G010 result: 10 existing manifests updated with source-depth mappings, 41 local raw sidecars attested in `patristics/download_log.jsonl`, and 1 non-manifest Philokalia anthology source-map target deferred rather than creating a monolithic/pseudo-work manifest.

## 9. Candidate backlog workflow

G012 added `patristics/scripts/expand_candidate_backlog_g012.py` for candidate-only expansion. G005 added `patristics/scripts/expand_candidate_backlog_g005.py` for the current 47-row replenishment wave. Use them as patterns for future backlog waves, but do not treat either as a generic ingestion tool.

G004 added `patristics/scripts/audit_candidate_backlog_g004.py` for queued/pending classification. Run it before converting old candidates into source specs:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/audit_candidate_backlog_g004.py . --apply \
  --json-out .omx/ultragoal/g004-backlog-audit.json \
  --report patristics/CANDIDATE_BACKLOG_AUDIT_G004.md
```

The audit is classification-only: it reads ledgers, manifests, and local raw inventory, but does not download or ingest text. Current G004 buckets: 20 `ready_source_spec`, 8 `local_raw_available`, 5 `duplicate_or_superseded`, 9 `candidate_only_keep`, and 2 `needs_source_lookup`.

G005 replenishment is also candidate-only: it records 12 local source-depth candidates, 13 public-domain source-spec candidates, 12 received-text backlog candidates, and 10 source-lookup candidates. It performs live URL access checks but does not save source bodies.

G008 added `patristics/scripts/audit_local_priority_raw_g008.py` for the user-approved priority local/raw corpora. Run it before G009/G011/G012/G013 local-first work:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/audit_local_priority_raw_g008.py . \
  --json-out .omx/ultragoal/g008-local-priority-raw-inventory.json \
  --md-out patristics/LOCAL_PRIORITY_RAW_INVENTORY_G008.md
```

The G008 audit is inventory-only: it maps candidates, manifests, source-depth anchors, and `.local/` raw/pending files for Philokalia, Desert Fathers, John Climacus, Isaac, Maximus, and Evagrius. Current evidence: 787 unique local files mapped, 0 missing raw files, 0 checksum/byte mismatches, and all six priority groups classified as ready for local-first source-spec/source-depth review.

G010 used the G008/G009 evidence only for safe source-depth attestation. It did not ingest Philokalia, Desert Fathers, Climacus, Isaac, Maximus, or Evagrius source bodies; later stories must still do story-specific collection normalization or cleanup before writing new primary text.

## 10. Desert Fathers collection normalization workflow

The Alphabetical Collection is a received collection, not a single named-author treatise. Preserve this layout unless a later source-specific policy supersedes it:

- one work directory: `patristics/desert-fathers/sayings-alphabetical-collection/`;
- `chapters/chapter_001_prologue.md` plus alphabet chapter files as primary body;
- H1 = chapter title, H2 = abba/amma/name group, numbered sayings remain paragraph-leading decimal markers;
- publisher/editor/frontmatter/context stays in `notes.md` or `editorial_headnotes.md`;
- false page-break blanks may be collapsed only when source-visible evidence shows a sentence was split; never paraphrase or renumber sayings.

Commands:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/normalize_desert_fathers_g011.py . \
  --json-out .omx/ultragoal/g011-desert-fathers-normalization.json \
  --report patristics/DESERT_FATHERS_COLLECTION_POLICY_G011.md
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/normalize_desert_fathers_g011.py . \
  --dry-run \
  --apply-target chapters/chapter_001_prologue.md
```

G011 safely normalized the prologue page-break split “greatest / pains,” refreshed the manifest hash, and left 30 remaining candidate false page-break blanks for later reviewed slices.

## 11. John Climacus and Isaac/Syriac ascetical inventory workflow

G012 is classification-first. The Ladder and Isaac/Nineveh works are manifested and source-depth-attested, but still pre-downstream because source notes and OCR/register residue need later reviewed cleanup.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/audit_ascetical_sources_g012.py . --dry-run
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/audit_ascetical_sources_g012.py . \
  --json-out .omx/ultragoal/g012-ascetical-source-inventory.json \
  --report patristics/ASCETICAL_SOURCES_G012.md
```

Current G012 classifications:

- John Climacus, *The Ladder of Divine Ascent*: 30/30 step files, source-depth sidecars present, but inline source footnotes require later movement to `notes.md` and step-boundary spotproof.
- Isaac/Nineveh, *Mystic Treatises*: 79/79 treatise files, source-depth sidecars present, but OCR defects, source/register residue, and Syriac/Bedjan source caveats require later review.
- Syriac-related backlog: keep failed Isaac mirror non-blocking; review Ephrem/Nisibene in a future public-domain source-spec wave; keep Aphrahat pending Orthodox reception/section-scope review.

## 12. Maximus and Evagrius source-depth deepening workflow

G013 is a source-depth/caveat campaign, not body cleanup. It verifies the G009 Maximus/Evagrius source specs, existing G010 manifest mappings, local PG91/DCO sidecars, and source-visible segmentation status before recording compact anchors.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/audit_maximus_evagrius_g013.py . --dry-run
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/audit_maximus_evagrius_g013.py . \
  --json-out .omx/ultragoal/g013-maximus-evagrius-deepening.json \
  --report patristics/MAXIMUS_EVAGRIUS_DEEPENING_G013.md
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_source_campaign.py . \
  --spec patristics/source_specs/g009-wave-b-maximus-local-source-depth.yaml \
  --spec patristics/source_specs/g009-wave-b-evagrius-local-source-depth.yaml \
  --list
```

Current G013 result: 7 source-edition anchors recorded, 18/18 local raw sidecars verified, 7/7 G010 mappings present, and bodies preserved unchanged. Maximus Ambigua/Epistles remain source-visible-anchor segmented; Maximus Mystagogia/Pyrrho are single-file boundary-review candidates; Evagrius DCO texts remain short single files with Orthodox-reception caveats.

Required row fields:

- `source_trust_tier`
- `authorship_tier`
- `rights_status`
- `source_url`
- `confidence`
- `status`

Candidate-only changes still require ledger rebuild, schema audit, validation, and QA gate proving no content regression.

## 13. Clean-room export/import workflow

Inventory or bundle:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/export_archive_bundle.py . \
  --json-out .omx/ultragoal/<inventory>.json \
  --bundle .local/patristics_exports/<bundle>.tar.gz
```

Scratch proof:

```bash
rm -rf .omx/ultragoal/scratch/<scratch-id>
mkdir -p .omx/ultragoal/scratch/<scratch-id>
tar -xzf .local/patristics_exports/<bundle>.tar.gz -C .omx/ultragoal/scratch/<scratch-id>
cd .omx/ultragoal/scratch/<scratch-id>
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/qa_patristics_content.py . --json-out scratch-content-qa.json --report scratch-content-qa.md
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/summarize_archive.py . --json-out scratch-summary.json --report scratch-summary.md
```

Current clean-room proof: G019 generated `.local/patristics_exports/g019-clean-room.tar.gz`, unpacked it to `.local/patristics_export_scratch/g019-clean-room`, and passed scratch validation/content QA/summary/export audits with 624 externalized raw paths and 0 raw-like bundle members. See `patristics/CLEAN_ROOM_EXPORT_PROOF_G019.md`.

Read-only import contract: `patristics/READ_ONLY_IMPORT_CONTRACT.md`. Split-readiness decision: `patristics/SPLIT_READINESS_DECISION_G020.md`. Do not create the sibling repo until G022 is clean and a human chooses the split mechanism.

## 14. Ultragoal checkpoint workflow

For intermediate aggregate stories:

1. Finish exactly one OMX story.
2. Run targeted verification.
3. Call `get_goal` and save the active snapshot to `.omx/ultragoal/gNN-codex-goal.json`.
4. Checkpoint:

   ```bash
   omx ultragoal checkpoint \
     --goal-id <goal-id> \
     --status complete \
     --evidence "<concise evidence>" \
     --codex-goal-json .omx/ultragoal/gNN-codex-goal.json \
     --json | tee .omx/ultragoal/gNN-checkpoint.json
   ```

Do not call `update_goal` until the final G022 quality gate is clean.

## 15. Next queue

1. G021 — documentation/operator handoff refresh with final counts, source families, warning classes, bundle audit, clean-room proof, and next queue.
2. G022 — final verification, ai-slop-cleaner, verification again, code-review, final handoff, then complete the aggregate only if review is clean.

Do not create a split repo during this Ultragoal; G020 refreshed split readiness as export/import split-ready but migration-deferred, and G022 completes the aggregate only if review is clean.
