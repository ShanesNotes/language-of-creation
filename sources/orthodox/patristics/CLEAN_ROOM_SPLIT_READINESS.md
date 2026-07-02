# Clean-room Split Readiness Checklist

Recorded: 2026-05-26  
Decision owner: archive-prep G020 refresh

## Recommendation

Keep `patristics/` and `received_texts/` in this repository for the remainder of this Ultragoal. Do **not** create the sibling clean-room repository in G020.

Status: **export/import split-ready, migration deferred**.

The archive now satisfies the technical proof needed for a future split: manifests, source specs, QA gates, checkpoint bundles, clean-room export, scratch validation, and read-only import contract all exist and have current evidence. The only remaining blockers are governance/operation choices, not export mechanics.

## Why not split in this run?

Splitting is now a project-management decision rather than a tooling rescue. Creating a sibling repo before the final G022 quality gate would add coordination overhead while this long-running run still has documentation and review work pending. A split also needs an explicit human choice of mechanism: sibling checkout, git submodule, or recurring tarball import.

## Ready surfaces

- Manifest-first corpus layout for `patristics/` and `received_texts/`.
- Source-spec campaign declarations for 15 current specs.
- Source adapter seam for CCEL, direct pages, indexed public HTML, Wikisource, Gutenberg, Tertullian/Roger Pearse-style pages, DCO, Patrologia, and source-edition HTML.
- Structural validator, content QA, warning-delta QA gate, and summary tooling.
- Manifest/ledger source of truth with rebuilt `source_manifest.jsonl` ledgers.
- Clean-room export inventory/tarball tooling with raw files excluded by default.
- Standard campaign checkpoint bundle writer plus G018 self-audit coverage.
- Read-only import contract for a future consumer.
- G019 clean-room proof in `.local/patristics_export_scratch/g019-clean-room`.

## Current evidence

| Evidence | Result |
|---|---|
| Root structural validation | PASS: 167 manifests / 706 JSONL rows / 5180 Markdown files / 0 errors / 0 warnings |
| Root QA gate | PASS: 0 content errors / 2 retained warnings / warning_delta 0 |
| Root summary | PASS: 167 manifested works / 175 candidate rows / 184 download-log rows / 0 missing cleaned files |
| G018 checkpoint bundle audit | PASS: 13/13 bundles, 0 errors |
| G019 tar member audit | PASS: 5434 members, 0 raw-like, 0 forbidden, 0 unsafe, 0 links |
| G019 scratch validator | PASS: 167 manifests / 706 JSONL rows / 5179 Markdown files / 624 externalized raw files / 0 errors / 0 warnings |
| G019 scratch content QA | PASS: 0 errors / 2 retained warnings |
| G019 scratch export audit | PASS: 5433 files / raw files excluded / 624 raw inventory rows externalized |

## Criteria status

1. Run non-CCEL/public source-family waves: **met** through public-family source specs/adapters and later campaigns/source-depth anchors.
2. Add source-specific cleanup fixtures for warning classes: **met enough for split readiness**; G016 fixture-backed QA precision keeps only 2 retained warnings.
3. Exercise `export_archive_bundle.py --bundle` into scratch: **met in G019** (`.local/patristics_export_scratch/g019-clean-room`).
4. Run validator/content QA/summary/export audits in scratch: **met in G019**.
5. Write read-only import memo: **met** (`patristics/READ_ONLY_IMPORT_CONTRACT.md`).
6. Audit checkpoint bundles: **met in G018**.
7. Finish final quality gate: **pending G022**.
8. Choose split mechanism and rollback plan: **pending explicit human decision**.

## Split decision

Do not create the repo now. After G022 is clean, the recommended default is:

1. Keep `orthodoxphronema` as the canonical Scripture/study/reference authority.
2. Create `../orthodox-patristics-archive` as a sibling archive-prep repository only if the human operator wants independent history/release cadence.
3. Migrate by clean-room export tarball or a scripted file copy from a verified clean-room bundle, not by copying `.local/` raw trees.
4. Add the sibling as either a read-only checkout or submodule later; do not wire production graph/embedding/retrieval ingestion without a future governed memo.

## Remaining blockers before actual split

- G022 final verification, ai-slop-cleaner, and code-review must finish cleanly.
- Human must choose split mechanism: sibling repo, submodule, or recurring tarball import.
- The consumer side needs an import receipt format and rollback procedure for the chosen mechanism.
- Any production ingestion, R1 extraction, graph integration, embeddings, retrieval registration, or chunking remains prohibited until a later governed phase.
