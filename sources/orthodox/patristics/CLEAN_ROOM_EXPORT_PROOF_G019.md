# G019 Clean-Room Export Proof

Archive-prep only: this proof does not perform embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream ingestion, semantic/retrieval chunking, canon promotion, or split-repo creation.

## Result

- Overall: **PASS**
- Tarball: `.local/patristics_exports/g019-clean-room.tar.gz`
- Scratch root: `.local/patristics_export_scratch/g019-clean-room`
- Tar members: `5434` including `EXPORT_INVENTORY.json`
- Scratch export files: `5433`
- Raw inventory rows externalized: `624`
- Raw files included: `False`
- Raw-like tar members: `0`
- Raw dirs found in scratch: `0`

## Scratch validation

- Structural validator: **PASS** — `{'externalized_raw_files': 624, 'forbidden_paths': 0, 'jsonl_rows': 706, 'manifests': 167, 'markdown_files': 5179}`
- Source-spec validation: **PASS** — 15 specs
- Content QA: **PASS** — 0 errors, 2 retained warnings
- Summary: **PASS** — `{'body_chars': 40747577, 'candidate_rows': 175, 'cleaned_file_entries': 5135, 'download_log_bytes': 774398549, 'download_log_rows': 184, 'manifested_cleaned_works': 167, 'manifests': 167, 'markdown_files': 5179, 'missing_cleaned_files': 0, 'notes_files': 167, 'patristics/source_manifest.jsonl': 300, 'primary_markdown_files': 4966, 'received_texts/source_manifest.jsonl': 42}`
- Export dry-run: **PASS** — raw excluded and inventory externalized
- Hard audit: **PASS** — 0 raw-like members, 0 forbidden members, 0 bad raw inventory rows

## Evidence files

- `.omx/ultragoal/g019-export-bundle.stdout.json`
- `.omx/ultragoal/g019-tar-member-audit.json`
- `.omx/ultragoal/g019-scratch-validate-patristics.json`
- `.omx/ultragoal/g019-scratch-content-qa.stdout.txt`
- `.omx/ultragoal/g019-scratch-summary.stdout.json`
- `.omx/ultragoal/g019-scratch-export-dry-run.stdout.json`
- `.omx/ultragoal/g019-scratch-hard-audit.json`

## Decision

The export path is clean-room ready for local handoff: raw/source sidecars are not in the tarball, and manifests remain usable because `EXPORT_INVENTORY.json` externalizes raw references with `included_in_bundle: false`.
