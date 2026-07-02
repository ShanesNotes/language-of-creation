# Patristics Next Long-Running Ultragoal Plan — Source-Spec-First Expansion Wave

Date: 2026-05-26
Status: active long-running Ultragoal; G001–G020 complete, G021 documentation handoff refreshed, G022 final quality gate remains.

This plan is intentionally long-horizon. It is running as a durable `ultragoal` aggregate objective and is designed to continue expansion while converting the patristics/received-texts work from ad hoc corpus building into a source-spec-first archive factory.

Current execution note (G021 refresh): verified state is 167 manifested works, 175 candidate rows, 184 download-log rows, 4966 primary Markdown files, 40,747,577 body chars, 27 source-depth anchors, 13 audited checkpoint bundles, 0 content errors, 2 retained warnings, and a passed G019 clean-room scratch proof with 624 externalized raw paths.

Recommended launch after clearing the completed Codex goal:

```bash
omx ultragoal create-goals --brief-file .omx/plans/patristics-next-long-running-ultragoal-2026-05-26.md
omx ultragoal complete-goals
```

Do not start a new aggregate goal in the same hidden Codex goal context until the previous completed goal has been cleared. The plan below is safe to version and review before execution.

---

## Mission

Expand and harden the local Orthodox patristics and received-texts archive by making **source-spec campaigns, manifest-first provenance, QA gates, and standard checkpoint bundles** the default path for all new work.

Continue acquiring and cleaning high-value local/downloadable primary texts, especially:

- Philokalia-related and ascetical authors;
- Desert Fathers collections;
- John Climacus;
- Isaac the Syrian / Syriac ascetical sources where local/downloaded material exists;
- Maximus the Confessor;
- Evagrius;
- received Church texts: conciliar, canonical, liturgical, synodical, apostolic-fathers, and creed/definition material.

This run remains **archive preparation only**. It does not perform production ingestion.

---

## Current baseline to lock at story G001

Latest verified baseline from the completed G021 final gate:

| Metric | Value |
|---|---:|
| Manifested cleaned works | 147 |
| Patristics manifested works | 139 |
| Received-text manifested works | 8 |
| Primary Markdown files | 3899 |
| Total Markdown files in structural validator | 4079 |
| Cleaned body chars | 35421836 |
| Candidate rows | 128 |
| Download-log rows / bytes | 123 / 561335769 |
| `patristics/source_manifest.jsonl` rows | 258 |
| `received_texts/source_manifest.jsonl` rows | 17 |
| Source-depth anchors | 13 |
| Raw inventory references | 597 |
| Content QA | 0 errors / 3 warnings |
| Exact duplicate body groups | 0 |
| Near-duplicate body groups | 0 |
| Structural validator | 0 errors / 0 warnings |
| Clean-room export dry-run | 4293 files, raw excluded |
| Final review | code-review APPROVE, architect CLEAR |

Retained content warnings:

- `huge_file`: 1 — Gregory of Nyssa, *Answer to Eunomius' Second Book*, chapter 2. Split only if source-visible internal divisions are proven.
- `note_boundary:short_bracket_footnote`: 2 — already inspected; do not hide or blanket-suppress.

Candidate backlog at plan creation:

- `patristics/candidate_sources.jsonl`: 69 accepted_manifested, 33 queued_source_spec, 11 pending_review, 3 rejected, 2 duplicate, 1 failed_source_resolution.
- `received_texts/candidate_sources.jsonl`: 8 accepted_manifested, 1 duplicate.

---

## Hard prohibitions and boundaries

Never do these in this run:

- embeddings;
- graph integration;
- DuckDB import;
- R1 extraction;
- production retrieval registration;
- downstream ingestion;
- semantic/retrieval chunking;
- canon promotion;
- split-repo creation;
- bypassing paywalls, logins, DRM, access controls, or rate limits.

Allowed:

- source discovery and candidate ledgers;
- normal public/direct downloads and local already-downloaded files;
- `.local/patristics_raw/` and `.local/patristics_pending/` raw organization;
- cleaned Markdown under `patristics/` and `received_texts/`;
- `manifest.yaml`, `source_manifest.jsonl`, `candidate_sources.jsonl`, `download_log.jsonl`;
- `notes.md` separation for translator/editor/source-apparatus material;
- source-depth provenance anchors;
- clean-room export inventory/bundles that exclude raw files;
- scratch validation of export bundles.

`src.texts/` is allowed only as an explicit source-inventory/provenance reference, not as a raw-ingestion loophole.

---

## Operating doctrine for this run

1. **Source-spec first.** New source acquisitions should normally start as `patristics/source_specs/*.yaml`, not hardcoded one-off Python lists.
2. **Manifest first.** Per-work `manifest.yaml` remains authoritative; JSONL ledgers are rebuildable indexes.
3. **Notes separation.** Primary saint/received text stays separate from translator/editor/source apparatus in `notes.md`.
4. **Fixture before repair.** Source-specific cleanup or segmentation needs tests/fixtures and preservation evidence before broad application.
5. **Checkpoint after every story.** Each story must end with evidence under `.omx/ultragoal/` and an Ultragoal checkpoint.
6. **No silent warning hiding.** Warning deltas must name new/cleared/changed check classes.
7. **Clean-room proof is recurring.** Export and scratch validation should be repeated after material campaign waves.
8. **Final gate is mandatory.** The final story must run verification, ai-slop-cleaner on changed files, verification again, and code-review. Aggregate completion requires APPROVE + CLEAR.

---

## Standard verification bundle per corpus-changing story

Use the smallest sufficient subset for non-corpus docs-only stories; use the full bundle after source, manifest, cleanup, segmentation, validator, or export changes.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m py_compile patristics/scripts/*.py patristics/scripts/archive_pipeline/*.py
PYTHONDONTWRITEBYTECODE=1 pytest -q tests/test_patristics_archive_pipeline.py tests/test_codex_mcp_sync.py
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_source_campaign.py . --validate-only
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/summarize_archive.py . --json-out .omx/ultragoal/<goal>-summary.json --report .omx/ultragoal/<goal>-summary.md
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/export_archive_bundle.py . --dry-run --json-out .local/patristics_exports/<goal>-export-inventory.json
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_archive_qa_gate.py . --gate-id <GOAL-ID> --baseline-json .omx/ultragoal/g021-final-gate.json --json-out .omx/ultragoal/<goal>-gate.json --report .omx/ultragoal/<goal>-gate.md
```

For campaign waves, also run:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/write_campaign_checkpoint.py . --bundle-id <bundle-id> --campaign-id <campaign-id> --out-dir .omx/ultragoal/checkpoints/<bundle-id>
```

---

## Long-running story decomposition

### G001 — Baseline lock and next-run invariant capture

Capture the post-G021 baseline before any new corpus edit.

Acceptance criteria:

- Save structural validation, content QA, summary, source-spec validation, export dry-run, and hard-prohibition audit under `.omx/ultragoal/g001-*` for this new run.
- Confirm no embeddings/graph/DuckDB/R1/retrieval/chunk outputs are introduced.
- Record current counts and retained warning classes.
- Checkpoint the story with the active aggregate Codex goal snapshot.

### G002 — Raw/source-reference policy documentation and validator polish

Close the remaining non-blocking recommendations from the G021 architect review.

Acceptance criteria:

- `patristics/CLEAN_ROOM_EXPORT.md`, `patristics/OPERATIONS_RUNBOOK.md`, and `patristics/scripts/README.md` explicitly document `src.texts/` as a source-inventory exception, not raw ingestion.
- `validate_patristics.py` rejects `EXPORT_INVENTORY.json` `raw_inventory[]` rows where `included_in_bundle` is not false.
- Regression tests cover this stricter clean-room inventory contract.
- Full verification passes.

### G003 — Source-spec schema and template hardening

Make source specs easier to extend without ad hoc scripts.

Acceptance criteria:

- Add/update source-spec templates for CCEL, direct pages, Wikisource, Gutenberg, Tertullian/Roger Pearse page sets, DCO/source-edition pages, and local cached raw sidecars.
- Validate required fields: `candidate_id`, `lane`, `target_dir`, `authorship_tier`, `rights_status`, `source_trust_tier`, `source_urls`, adapter selector keys, and `no_ingestion_performed`.
- Add fixture coverage for one local-only/cached campaign path so local downloaded material can be promoted without live network assumptions.
- No corpus content changes in this story unless required for fixtures under pytest temp roots.

### G004 — Backlog audit: queued and pending candidates

Review the 33 queued source-spec candidates and 11 pending-review candidates.

Acceptance criteria:

- Produce `patristics/BACKLOG_AUDIT_2026_05_26.md` and JSON evidence under `.omx/ultragoal/`.
- Classify each backlog row as: `ready_source_spec`, `needs_source_lookup`, `local_raw_available`, `duplicate_or_superseded`, `candidate_only_keep`, or `reject_with_reason`.
- Do not ingest source bodies in this story.
- Update candidate rows only when the status change is evidence-backed.

### G005 — Candidate replenishment to at least 175 total rows

Extend the candidate catalog while keeping status diversity and provenance quality.

Acceptance criteria:

- Reach at least 175 total candidate rows across `patristics/` and `received_texts/`, unless source quality blocks that target.
- Add candidates across patristic, ascetical, Philokalia-related, Desert Fathers, John Climacus, Isaac/Syriac, Maximus, Evagrius, hymnographic, conciliar, liturgical, and canonical received-text clusters.
- Every row includes source trust tier, authorship tier, rights/access state, source URL, confidence, and status.
- Rebuild ledgers and run validation/QA gate showing no content regression.

### G006 — Source-spec wave A: safest queued public-domain campaigns

Convert the highest-confidence backlog rows into repeatable source specs.

Acceptance criteria:

- Add at least 3 new source specs or expand existing specs with ready rows.
- Prefer stable public-domain source families already covered by adapters.
- `run_source_campaign.py --validate-only` passes for all specs.
- `--list` output is saved for each campaign and reviewed for auxiliary/editorial-page contamination before any run.

### G007 — Execute campaign wave A and checkpoint bundles

Run only the wave A campaigns whose list output is clean.

Acceptance criteria:

- Add cleaned manifests/texts only for source pages that pass source-family and notes-boundary review.
- Rebuild ledgers, run structural validator, content QA, summary, export dry-run, and QA gate.
- Write a standard checkpoint bundle for every campaign run.
- Update progress/handoff docs with counts, source families, and any rejected/rolled-back attempts.

### G008 — Local downloaded/raw inventory audit for user-approved priority corpora

Map locally available raw/downloaded material for Philokalia, Desert Fathers, John Climacus, Isaac, Maximus, and Evagrius.

Acceptance criteria:

- Inventory relevant `.local/patristics_raw/`, `.local/patristics_pending/`, and source-inventory references without committing raw files.
- Produce a local-raw audit report with file paths, checksums, likely work/author mapping, status, and required cleanup strategy.
- Classify each item as `ready_cleaning`, `needs_split`, `needs_ocr_cleanup`, `needs_source_confirmation`, `duplicate`, or `do_not_promote`.
- Do not promote full text until mapping and rights/source metadata are represented in manifests/source specs.

### G009 — Source-spec wave B: local-first ascetical/Philokalia campaign declarations

Turn ready local/downloaded priority material into source-spec or local-campaign declarations.

Acceptance criteria:

- Create repeatable specs/declarations for at least 5 priority works or work-clusters from Philokalia/Desert Fathers/Climacus/Isaac/Maximus/Evagrius if local evidence supports them.
- Specs must use safe `target_dir`, raw sidecar path validation, `notes_policy`, source/edition metadata, and `no_ingestion_performed`.
- Validate specs and add tests if a new local adapter/cached-source path is introduced.

### G010 — Execute priority local-first cleanup wave

Clean and manifest the safest priority local/downloaded works from G009.

Acceptance criteria:

- Promote only source-mapped, quality-sufficient texts into `patristics/` or `received_texts/`.
- Preserve wording; separate notes/apparatus; refresh manifest hashes.
- Add download/raw inventory rows with checksums but do not commit raw files.
- Run full verification and write checkpoint bundles.

### G011 — Desert Fathers collection normalization wave

Deepen Desert Fathers material with collection-aware cleanup.

Acceptance criteria:

- Audit Alphabetical/Systematic/Gerontikon-style material already local or source-spec-ready.
- Decide layout policy: one collection manifest with sections vs per-father/per-saying files, preserving source-visible boundaries without semantic chunking.
- Clean one safe collection slice if evidence supports it; otherwise document blockers and leave candidate-only rows.
- Add tests for collection heading/saying-boundary cleanup before broad application.

### G012 — John Climacus and Isaac/Syriac ascetical wave

Focus on Ladder/ascetical sources and Syriac-related material.

Acceptance criteria:

- Inventory and classify John Climacus and Isaac/Syriac candidate/source material.
- Add source specs or manifests only where source quality and mapping are adequate.
- Keep translator/editor notes out of primary body.
- Record attribution/source caveats clearly for Syriac and traditional-attribution material.

### G013 — Maximus and Evagrius deepening wave

Deepen the Maximus/Evagrius corpus with source-depth and cleanup discipline.

Acceptance criteria:

- Audit existing Maximus/Evagrius manifests, huge/segmented files, notes boundaries, and source-depth gaps.
- Add original-language/source-edition anchors where stable public metadata is available.
- Add or execute at least one source-spec/local campaign if quality passes.
- No semantic/retrieval chunking; segmentation remains source-visible layout only.

Status: complete in current run. Evidence: `patristics/MAXIMUS_EVAGRIUS_DEEPENING_G013.md`, `.omx/ultragoal/g013-maximus-evagrius-deepening.json`, and `patristics/source_depth_anchors.jsonl` now records seven G013 Maximus/Evagrius anchors.

### G014 — Received-texts parity wave II

Expand received texts beyond the current 8 works.

Acceptance criteria:

- Add source-spec candidates for additional conciliar, canonical, synodical, liturgical, apostolic-fathers, creed/definition, or prayer-rule received texts.
- Execute at least one high-confidence received-text campaign if list output is clean.
- Maintain the same manifest/notes/QA/checkpoint discipline as patristics.
- Update `received_texts/README.md`, `received_texts/PARITY.md`, and any source-family docs.

Status: complete in current run. Evidence: `patristics/source_specs/g014-received-apostolic-fathers-anf01-ccel.yaml`, `patristics/source_specs/g014-received-shepherd-hermas-anf02-ccel.yaml`, `patristics/source_specs/g014-received-apostolic-constitutions-anf07-ccel.yaml`, `.omx/ultragoal/g014-received-execution.json`, and the G014 checkpoint bundles. Result: five received-text works added, 107 primary chapters promoted, and one Apostolic Constitutions editorial notice moved to `notes.md`.

### G015 — Source-depth anchors wave II

Broaden original-language/source-edition provenance without ingesting source bodies.

Acceptance criteria:

- Add at least 10 new source-depth anchors for already-cleaned works or newly added works, if stable public/source-edition pages exist.
- Raw/metadata pages remain under `.local/`; committed manifests record checksums/URLs only.
- Update `patristics/source_depth_anchors.jsonl` and `patristics/SOURCE_DEPTH_ANCHORS.md`.
- Full validation passes.

### G016 — QA warning reduction and retained-warning review refresh

Reassess the 4 retained content warnings after new expansion.

Acceptance criteria:

- Re-run content QA and compare warning classes against G021 baseline.
- For Gregory of Nyssa huge file, split only if source-visible internal divisions are proven with preservation evidence.
- For note-boundary warnings, either keep with renewed evidence or repair with fixtures.
- Do not add allowlists that hide real defects.

### G017 — Ad hoc script consolidation and source-spec migration

Reduce maintenance risk from one-off scripts where the workflow has stabilized.

Acceptance criteria:

- Inventory `patristics/scripts/*.py` into categories: active campaign runner, validator/QA, repair/segmentation, historical one-off, deprecated/superseded.
- Document which historical scripts should not be reused directly.
- Where safe, migrate repeated patterns into source specs/adapters/tests instead of new one-off scripts.
- Do not delete historical scripts unless tests and docs prove they are obsolete and no references remain.

### G018 — Checkpoint bundle automation hardening

Make campaign evidence bundles more reliable for long runs.

Acceptance criteria:

- `write_campaign_checkpoint.py` verifies candidate rows, download rows, source manifest rows, manifest evidence, validator, summary, QA gate, and progress/handoff docs for each campaign.
- Add regression tests for missing bundle components and mismatched campaign IDs.
- Run bundle audit across all new campaign bundles in this run.

### G019 — Clean-room export proof v2

Repeat the clean-room proof after meaningful corpus expansion and path-policy hardening.

Acceptance criteria:

- Generate a safe tarball under `.local/patristics_exports/`.
- Unpack into `.omx/ultragoal/scratch/<id>`.
- Run validator, content QA, summary, and export-inventory audits inside scratch without relying on source repo `.local/`.
- Confirm `raw_files_included=false`, `included_in_bundle=false` for all raw inventory rows, no raw-like files in exported members, and no forbidden downstream artifacts.

### G020 — Split-readiness decision refresh without creating the split repo

Reassess whether the archive is ready to become a separate clean-room repository, but do not create it in this run.

Acceptance criteria:

- Update `patristics/CLEAN_ROOM_SPLIT_READINESS.md` and `patristics/READ_ONLY_IMPORT_CONTRACT.md` with current evidence.
- Decide whether split criteria are met, partially met, or still blocked.
- If split-ready, write a migration plan; do not execute it.
- If not split-ready, name the concrete blockers and next evidence needed.

### G021 — Documentation and operator handoff refresh

Update the human/agent operating layer after all campaign and QA work.

Acceptance criteria:

- Refresh `patristics/README.md`, `patristics/OPERATIONS_RUNBOOK.md`, `patristics/ARCHIVE_PLAN.md`, `patristics/final_handoff.md`, `patristics/progress.md`, and relevant source-family docs.
- Include final counts, source families, warning classes, campaign bundles, raw/source path policy, clean-room proof status, and next queue.
- No stale G021/G017-era counts remain in current pointers.

### G022 — Final verification, ai-slop-cleaner, code-review, and aggregate completion

Mandatory final quality gate.

Acceptance criteria:

- Run full verification for the final state.
- Run ai-slop-cleaner on changed files only and record a report.
- Re-run verification after cleanup.
- Run code-review with code-reviewer and architect lanes.
- If review is not APPROVE + CLEAR, record review blockers and append a blocker-resolution story. Do not call `update_goal`.
- If review is APPROVE + CLEAR, call `update_goal({status: "complete"})`, get a fresh complete Codex snapshot, and checkpoint with `--quality-gate-json`.

---

## Steering rules for this run

Use `omx ultragoal steer` only when real evidence changes the safe plan. Good reasons:

- a source family proves lower quality than expected;
- a high-value local raw corpus requires a new adapter/fixture before promotion;
- a campaign uncovers duplicate source bodies;
- QA finds a new warning/error class;
- final code-review finds blockers.

Do not steer merely to skip verification, weaken acceptance criteria, or shorten the run.

---

## Expected final handoff shape

The final handoff should report:

- total manifests and per-lane counts;
- new works and received texts added;
- source families exercised;
- candidate row status breakdown;
- raw/download log row and byte counts;
- source-depth anchor count;
- content QA errors/warnings and warning delta vs G021 baseline;
- duplicate/near-duplicate groups;
- checkpoint bundle list and audit status;
- clean-room export/scratch proof result;
- remaining split-readiness blockers;
- exact final verification commands and artifacts;
- code-review recommendation and architect status;
- next queue.
