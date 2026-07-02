# G017 Standard Checkpoint Bundle Coverage Audit

Generated: 2026-05-25T02:49:44Z

Archive-prep only: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream ingestion, or semantic/retrieval chunking.

## Result

Overall: **PASS**

## Required bundle files

- `candidate_rows.jsonl`
- `download_log_rows.jsonl`
- `source_manifest_rows.jsonl`
- `manifest_evidence.json`
- `qa_gate.json`
- `qa_gate.md`
- `archive_summary.json`
- `archive_summary.md`
- `validate_patristics.json`
- `bundle.json`
- `bundle.md`

## Bundle coverage

| Bundle | Campaign IDs | Candidates | Downloads | Source manifest rows | Manifests | QA | Validate | Summary | Missing | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| `g011-standard-campaign-bundle` | `G019-SPEC-LEO-GREGORY-CCEL`<br>`G020-RECEIVED-CREEDS-DEFINITIONS-CCEL`<br>`G021-DIDACHE-GREEK-WIKISOURCE` | 5 | 5 | 11 | 5 | PASS | PASS | PASS | none | **PASS** |
| `g008-gregory-thaumaturgus-tertullian` | `G022-GREGORY-THAUMATURGUS-TERTULLIAN` | 1 | 1 | 2 | 1 | PASS | PASS | PASS | none | **PASS** |
| `g009-irenaeus-wikisource` | `G023-IRENAEUS-WIKISOURCE` | 1 | 1 | 2 | 1 | PASS | PASS | PASS | none | **PASS** |
| `g011-received-liturgies` | `G024-RECEIVED-EARLY-LITURGIES-CCEL` | 3 | 3 | 6 | 3 | PASS | PASS | PASS | none | **PASS** |
| `g012-post-clean-checkpoint` | `G019-SPEC-LEO-GREGORY-CCEL`<br>`G020-RECEIVED-CREEDS-DEFINITIONS-CCEL`<br>`G021-DIDACHE-GREEK-WIKISOURCE` | 5 | 5 | 11 | 5 | PASS | PASS | PASS | none | **PASS** |

## Campaign IDs covered

- `G019-SPEC-LEO-GREGORY-CCEL`
- `G020-RECEIVED-CREEDS-DEFINITIONS-CCEL`
- `G021-DIDACHE-GREEK-WIKISOURCE`
- `G022-GREGORY-THAUMATURGUS-TERTULLIAN`
- `G023-IRENAEUS-WIKISOURCE`
- `G024-RECEIVED-EARLY-LITURGIES-CCEL`

## Next action

Proceed to G018 final quality gate only after this audit is PASS.
