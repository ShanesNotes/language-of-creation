# G017 Script Consolidation and Source-spec Migration Audit

Generated: 2026-05-26T06:28:02Z

Archive-prep only: no script was deleted, no source body was ingested, and no downstream/chunking/embedding/graph/DuckDB/retrieval work was performed.

## Summary

- Scripts audited: 37.
- Durable core surfaces: 9.
- Historical one-offs retained: 8.
- Safe-to-delete now: 0.

| Category | Count |
|---|---:|
| `backlog_planning` | 4 |
| `cleanup_repair` | 8 |
| `core_pipeline` | 9 |
| `historical_one_off` | 8 |
| `source_depth_provenance` | 8 |

## Script inventory

| Script | Category | Durability | Next action |
|---|---|---|---|
| `patristics/scripts/audit_ascetical_sources_g012.py` | `source_depth_provenance` | `keep_if_reusable_else_story_specific` | prefer manifest/source_depth anchor scripts for provenance-only waves; no body-writing campaign execution |
| `patristics/scripts/audit_candidate_backlog_g004.py` | `backlog_planning` | `keep_as_historical_planning_or_regenerate_when_story_repeats` | prefer new candidate rows/source specs over rerunning old expansion scripts unless the story explicitly resumes them |
| `patristics/scripts/audit_local_priority_raw_g008.py` | `source_depth_provenance` | `keep_if_reusable_else_story_specific` | prefer manifest/source_depth anchor scripts for provenance-only waves; no body-writing campaign execution |
| `patristics/scripts/audit_maximus_evagrius_g013.py` | `source_depth_provenance` | `keep_if_reusable_else_story_specific` | prefer manifest/source_depth anchor scripts for provenance-only waves; no body-writing campaign execution |
| `patristics/scripts/audit_script_consolidation_g017.py` | `source_depth_provenance` | `keep_if_reusable_else_story_specific` | prefer manifest/source_depth anchor scripts for provenance-only waves; no body-writing campaign execution |
| `patristics/scripts/backfill_didache_greek.py` | `source_depth_provenance` | `keep_if_reusable_else_story_specific` | prefer manifest/source_depth anchor scripts for provenance-only waves; no body-writing campaign execution |
| `patristics/scripts/backfill_source_depth_anchors.py` | `source_depth_provenance` | `keep_if_reusable_else_story_specific` | prefer manifest/source_depth anchor scripts for provenance-only waves; no body-writing campaign execution |
| `patristics/scripts/backfill_source_depth_anchors_g015.py` | `source_depth_provenance` | `keep_if_reusable_else_story_specific` | prefer manifest/source_depth anchor scripts for provenance-only waves; no body-writing campaign execution |
| `patristics/scripts/clean_desert_fathers_alphabetical.py` | `cleanup_repair` | `keep_until_replaced_by_source_spec_or_validator_fixture` | only run targeted repairs with regression fixtures and manifest hash refresh evidence |
| `patristics/scripts/clean_warm_started.py` | `cleanup_repair` | `keep_until_replaced_by_source_spec_or_validator_fixture` | only run targeted repairs with regression fixtures and manifest hash refresh evidence |
| `patristics/scripts/download_public_sources.py` | `historical_one_off` | `document_do_not_delete_without_replay_proof` | Bulk downloader predates source-spec discipline; prefer source specs and raw sidecar manifests. |
| `patristics/scripts/execute_priority_local_first_g010.py` | `source_depth_provenance` | `keep_if_reusable_else_story_specific` | prefer manifest/source_depth anchor scripts for provenance-only waves; no body-writing campaign execution |
| `patristics/scripts/expand_candidate_backlog_g005.py` | `backlog_planning` | `keep_as_historical_planning_or_regenerate_when_story_repeats` | prefer new candidate rows/source specs over rerunning old expansion scripts unless the story explicitly resumes them |
| `patristics/scripts/expand_candidate_backlog_g012.py` | `backlog_planning` | `keep_as_historical_planning_or_regenerate_when_story_repeats` | prefer new candidate rows/source specs over rerunning old expansion scripts unless the story explicitly resumes them |
| `patristics/scripts/expand_long_horizon_sources.py` | `backlog_planning` | `keep_as_historical_planning_or_regenerate_when_story_repeats` | prefer new candidate rows/source specs over rerunning old expansion scripts unless the story explicitly resumes them |
| `patristics/scripts/export_archive_bundle.py` | `core_pipeline` | `keep_and_test` | preserve as public operator surface; only refactor with fixture coverage |
| `patristics/scripts/extract_local_downloaded_sources.py` | `historical_one_off` | `document_do_not_delete_without_replay_proof` | Local downloaded HTML extraction patterns should be modeled as source specs or source-depth review stories. |
| `patristics/scripts/extract_public_html_sources.py` | `core_pipeline` | `keep_and_test` | preserve as public operator surface; only refactor with fixture coverage |
| `patristics/scripts/normalize_desert_fathers_g011.py` | `cleanup_repair` | `keep_until_replaced_by_source_spec_or_validator_fixture` | only run targeted repairs with regression fixtures and manifest hash refresh evidence |
| `patristics/scripts/process_cyril_against_nestorius.py` | `historical_one_off` | `document_do_not_delete_without_replay_proof` | Cyril page-set processing should become direct/CCEL source specs before reuse. |
| `patristics/scripts/process_cyril_lfc47_expansion.py` | `historical_one_off` | `document_do_not_delete_without_replay_proof` | Large Cyril expansion should stay historical unless converted to reviewed source specs with fixture coverage. |
| `patristics/scripts/qa_patristics_content.py` | `core_pipeline` | `keep_and_test` | preserve as public operator surface; only refactor with fixture coverage |
| `patristics/scripts/rebuild_ledgers.py` | `core_pipeline` | `keep_and_test` | preserve as public operator surface; only refactor with fixture coverage |
| `patristics/scripts/recover_john_damascus_holy_images_gutenberg.py` | `historical_one_off` | `document_do_not_delete_without_replay_proof` | Gutenberg recovery behavior should become a source spec using `gutenberg_html` if repeated. |
| `patristics/scripts/recover_maximus_pg91.py` | `historical_one_off` | `document_do_not_delete_without_replay_proof` | Maximus PG91 handling is now better represented by source-depth sidecars plus G013 anchors; avoid body-writing reuse. |
| `patristics/scripts/recover_serapion_pg26.py` | `historical_one_off` | `document_do_not_delete_without_replay_proof` | Serapion recovery is historical; migrate only if a future PG26 source-spec adapter is needed. |
| `patristics/scripts/repair_content_qa_warnings.py` | `cleanup_repair` | `keep_until_replaced_by_source_spec_or_validator_fixture` | only run targeted repairs with regression fixtures and manifest hash refresh evidence |
| `patristics/scripts/repair_dco_patrologia_warnings.py` | `cleanup_repair` | `keep_until_replaced_by_source_spec_or_validator_fixture` | only run targeted repairs with regression fixtures and manifest hash refresh evidence |
| `patristics/scripts/repair_heading_only_chapters.py` | `cleanup_repair` | `keep_until_replaced_by_source_spec_or_validator_fixture` | only run targeted repairs with regression fixtures and manifest hash refresh evidence |
| `patristics/scripts/resolve_g010_blockers.py` | `historical_one_off` | `document_do_not_delete_without_replay_proof` | migrate repeated source-family behavior into source specs/adapters before any reuse; otherwise leave as provenance |
| `patristics/scripts/run_archive_qa_gate.py` | `core_pipeline` | `keep_and_test` | preserve as public operator surface; only refactor with fixture coverage |
| `patristics/scripts/run_source_campaign.py` | `core_pipeline` | `keep_and_test` | preserve as public operator surface; only refactor with fixture coverage |
| `patristics/scripts/segment_huge_files.py` | `cleanup_repair` | `keep_until_replaced_by_source_spec_or_validator_fixture` | only run targeted repairs with regression fixtures and manifest hash refresh evidence |
| `patristics/scripts/segment_philokalia.py` | `cleanup_repair` | `keep_until_replaced_by_source_spec_or_validator_fixture` | only run targeted repairs with regression fixtures and manifest hash refresh evidence |
| `patristics/scripts/summarize_archive.py` | `core_pipeline` | `keep_and_test` | preserve as public operator surface; only refactor with fixture coverage |
| `patristics/scripts/validate_patristics.py` | `core_pipeline` | `keep_and_test` | preserve as public operator surface; only refactor with fixture coverage |
| `patristics/scripts/write_campaign_checkpoint.py` | `core_pipeline` | `keep_and_test` | preserve as public operator surface; only refactor with fixture coverage |

## Migration candidates retained as provenance

- `patristics/scripts/download_public_sources.py` — Bulk downloader predates source-spec discipline; prefer source specs and raw sidecar manifests.
- `patristics/scripts/extract_local_downloaded_sources.py` — Local downloaded HTML extraction patterns should be modeled as source specs or source-depth review stories.
- `patristics/scripts/process_cyril_against_nestorius.py` — Cyril page-set processing should become direct/CCEL source specs before reuse.
- `patristics/scripts/process_cyril_lfc47_expansion.py` — Large Cyril expansion should stay historical unless converted to reviewed source specs with fixture coverage.
- `patristics/scripts/recover_john_damascus_holy_images_gutenberg.py` — Gutenberg recovery behavior should become a source spec using `gutenberg_html` if repeated.
- `patristics/scripts/recover_maximus_pg91.py` — Maximus PG91 handling is now better represented by source-depth sidecars plus G013 anchors; avoid body-writing reuse.
- `patristics/scripts/recover_serapion_pg26.py` — Serapion recovery is historical; migrate only if a future PG26 source-spec adapter is needed.
- `patristics/scripts/resolve_g010_blockers.py` — migrate repeated source-family behavior into source specs/adapters before any reuse; otherwise leave as provenance

## Already migrated/deepened patterns

- Source-spec campaigns under patristics/source_specs/*.yaml now cover repeatable CCEL, Wikisource, Tertullian/Roger Pearse, Gutenberg/direct-page, and local sidecar declaration surfaces.
- archive_pipeline/adapters.py centralizes page selection behind the source-spec adapter interface.
- backfill_source_depth_anchors_g015.py replaces one-off page-set provenance edits with a fixture-tested source-depth anchor backfill.
- qa_patristics_content.py now has fixture-backed classifier precision for source-visible section markers vs. note leakage.

## Operator rule

Do not delete a historical one-off merely because a source spec now exists. First prove replayability with a fixture or a source-spec list/run artifact, then remove only in a dedicated cleanup story.
