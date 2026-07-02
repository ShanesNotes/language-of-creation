# G013 QA Precision Hardening

Date: 2026-05-25

Scope: archive-prep content QA only. This work did not perform embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream ingestion, or semantic/retrieval chunking.

## What changed

### Content QA scanner

`patristics/scripts/qa_patristics_content.py` now adds precision without suppressing existing findings:

- `near_duplicate_body` warning class for conservative near-duplicate body groups.
  - Exact duplicate detection remains separate as `duplicate_body`.
  - Near-duplicate buckets require long normalized bodies, matching prefix/suffix anchors, and a tight length band.
  - Current corpus result after G013: `0` exact duplicate groups and `0` near-duplicate groups.
- More precise language-boundary subclasses:
  - `language_boundary:grc_low_greek_ratio`
  - `language_boundary:en_high_greek_ratio`
  - `language_boundary:grc_high_latin_ratio`
- Report counts now include `near_duplicate_body_groups`.

### QA gate delta reporting

`patristics/scripts/run_archive_qa_gate.py` now preserves the old total `warning_delta`/`error_delta` fields and also reports:

- `warning_delta_by_check`
- `error_delta_by_check`
- `new_warning_checks`
- `cleared_warning_checks`
- `new_error_checks`
- `cleared_error_checks`
- `changed_warning_checks`
- `changed_error_checks`

This keeps checkpoint deltas meaningful: a stable total warning count can no longer hide a changed warning/error class.

### Fixture coverage

`tests/test_patristics_archive_pipeline.py` now covers:

- source-spec and adapter selection invariants;
- direct campaign note separation and manifest hashes;
- DCO/source-chrome and note-boundary classifiers;
- conservative near-duplicate detection without collapsing exact duplicate signal;
- language-boundary warning subclasses;
- empty and tiny structural primary bodies;
- manifest cleaned-file coverage and SHA-256 mismatch reporting;
- G004 DCO repair, G006 segmentation, and G013 gate delta reporting.

## Verification evidence

- `PYTHONDONTWRITEBYTECODE=1 python3 -m py_compile patristics/scripts/qa_patristics_content.py patristics/scripts/run_archive_qa_gate.py` → PASS.
- `PYTHONDONTWRITEBYTECODE=1 pytest -q tests/test_patristics_archive_pipeline.py` → PASS, 12 tests.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .` → PASS, 147 manifests / 531 JSONL rows / 4075 Markdown files / 0 errors/warnings.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/qa_patristics_content.py . --json-out .omx/ultragoal/g013-content-qa.json --report .omx/ultragoal/g013-content-qa.md` → PASS, 0 errors / 3 warnings / 0 exact duplicate groups / 0 near-duplicate groups / 0 hash mismatches.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_archive_qa_gate.py . --gate-id G013-QA-PRECISION-HARDENING --baseline-json .omx/ultragoal/g012-content-qa.json --json-out .omx/ultragoal/g013-qa-precision-gate.json --report .omx/ultragoal/g013-qa-precision-gate.md` → PASS, warning delta 0, no new or cleared warning/error classes.

## Current retained findings

The retained corpus warnings are unchanged from G012:

| Check | Count | Disposition |
|---|---:|---|
| `huge_file` | 1 | Gregory of Nyssa, *Answer to Eunomius' Second Book*, chapter 2; split only after source-visible internal divisions are proven. |
| `note_boundary:short_bracket_footnote` | 2 | Inspected retained note-boundary warnings. |

