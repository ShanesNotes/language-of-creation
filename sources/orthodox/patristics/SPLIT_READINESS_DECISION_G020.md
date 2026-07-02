# G020 Split-readiness Decision Refresh

Date: 2026-05-26

## Decision

**Do not create a split repository during this Ultragoal.**

The archive is now **export/import split-ready** at the archive-prep level, but migration is deferred until G022 completes cleanly and a human explicitly chooses the split mechanism.

## Evidence

- G018 checkpoint bundle audit: 13/13 bundles PASS, 0 errors.
- G019 clean-room tarball: 5434 tar members, 0 raw-like members, 0 forbidden members, 0 unsafe paths, 0 links.
- G019 scratch validator: 167 manifests, 706 JSONL rows, 5179 Markdown files, 624 externalized raw files, 0 errors/warnings.
- G019 scratch content QA: 0 errors, 2 retained warnings.
- Root final validation after G019 doc: 167 manifests, 706 JSONL rows, 5180 Markdown files, 0 errors/warnings.
- Root final export dry-run: 5434 files, raw files excluded, 624 raw inventory rows.

## Recommended migration plan if approved later

1. Finish G022 final quality gate and checkpoint the aggregate goal.
2. Create a new sibling repository only after human confirmation, preferably `../orthodox-patristics-archive`.
3. Populate it from a freshly generated clean-room bundle, not from the source repo `.local/` tree.
4. Preserve `patristics/`, `received_texts/`, `.codex/skills/patristics-archive-builder/`, and relevant `.omx/plans/*.md` surfaces.
5. Keep `EXPORT_INVENTORY.json` with `raw_files_included: false` and all `raw_inventory[].included_in_bundle: false` rows as the raw provenance contract.
6. In `orthodoxphronema`, consume the split archive through one explicit read-only root (`PATRISTICS_ARCHIVE_ROOT`, submodule path, sibling checkout, or unpacked bundle).
7. Write a consumer import receipt with source ref, bundle checksum, validation counts, QA counts, and rollback path.
8. Leave downstream ingestion disabled until a later governed memo authorizes graph/R1/embedding/retrieval/chunk work.

## Current blockers

- G022 has not run yet.
- No human split mechanism decision has been made.
- No consumer-side import receipt/rollback implementation exists yet.
- Production downstream integration remains explicitly out of scope.
