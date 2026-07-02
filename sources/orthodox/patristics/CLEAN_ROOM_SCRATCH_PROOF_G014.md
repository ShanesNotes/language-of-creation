# G014 Clean-room Export Bundle Scratch Proof

Date: 2026-05-25

Scope: archive-prep export/import proof only. This work did not create a split repository and did not perform embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream ingestion, or semantic/retrieval chunking.

## Bundle proof

Command:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/export_archive_bundle.py . \
  --json-out .omx/ultragoal/g014-export-inventory.json \
  --bundle .local/patristics_exports/g014-patristics-archive-safe.tar.gz
```

Evidence:

| Metric | Value |
|---|---:|
| Export files | 4290 |
| Tar members, including `EXPORT_INVENTORY.json` | 4291 |
| Raw files included | false |
| Raw inventory rows | 597 |
| Raw-like tar members | 0 |
| Forbidden-name tar members | 0 |
| Current runtime plan included | true |

Bundle path: `.local/patristics_exports/g014-patristics-archive-safe.tar.gz` (local-only, not committed).
Scratch path: `.omx/ultragoal/scratch/g014-clean-room`.

## Scratch validation proof

Commands were run from inside the unpacked scratch directory, not from the source repo root:

```bash
cd .omx/ultragoal/scratch/g014-clean-room
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/qa_patristics_content.py . --json-out G014-scratch-content-qa.json --report G014-scratch-content-qa.md
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/summarize_archive.py . --json-out G014-scratch-summary.json --report G014-scratch-summary.md
```

Results:

| Check | Result |
|---|---|
| `validate_patristics.py` | PASS: 147 manifests / 531 JSONL rows / 4076 Markdown files / 0 errors / 0 warnings / 597 externalized raw files |
| `qa_patristics_content.py` | PASS: 147 manifests / 3899 primary Markdown files / 35421836 body chars / 0 errors / 3 warnings / 0 exact duplicate groups / 0 near-duplicate groups / 0 hash mismatches |
| `summarize_archive.py` | PASS: 147 manifests / 128 candidates / 123 download-log rows / 4076 Markdown files / 0 missing cleaned files |

## Validator hardening

`validate_patristics.py` now reads `EXPORT_INVENTORY.json` when present. If `raw_files_included` is false, missing local raw paths that are listed in `raw_inventory` are counted as `externalized_raw_files` instead of warnings. This lets clean-room scratch validation prove the committed corpus without depending on the source repo `.local/` tree.

Fixture coverage was added in `tests/test_patristics_archive_pipeline.py`; the deterministic harness now has 13 tests.

## Remaining split gate

The export/import mechanics are now proven at scratch-bundle level. Do not create a split repository yet: G015 must still write the read-only import contract for how `orthodoxphronema` consumes this archive as an upstream/submodule/sibling checkout without production ingestion.
