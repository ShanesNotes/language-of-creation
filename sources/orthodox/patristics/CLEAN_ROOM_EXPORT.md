# Clean-room Export / Import Readiness

The patristics archive should not be split into a clean-room repository until the export/import contract is executable, stable, and proven against a read-only consumer.

## Current decision

Do **not** create a separate repo in this Ultragoal. As of the G020 refresh, the archive is **export/import split-ready** at the archive-prep level, but migration remains deferred until G022 completes cleanly and a human explicitly chooses a split mechanism.

Use `patristics/scripts/export_archive_bundle.py` to prove what would move. Use `patristics/scripts/write_campaign_checkpoint.py` and `patristics/scripts/audit_campaign_checkpoints_g018.py` to prove that source-campaign evidence travels with the corpus. Use `patristics/OPERATIONS_RUNBOOK.md` for the exact export/scratch validation sequence.

## Export contract

Default export includes safe, reviewable archive-prep surfaces only:

- `patristics/`
- `received_texts/`
- `.codex/skills/patristics-archive-builder/`
- relevant `.omx/plans/*.md`

Default export excludes raw downloads and bulky derivatives under `.local/`. Raw files are represented only as checksum/path inventory rows from manifests.
Manifest `raw_files[].path` entries must stay under `.local/patristics_raw/`, `.local/patristics_pending/`, or the explicit committed `src.texts/` source-inventory/provenance exception. The exception records source provenance only; it does not make `src.texts/` a raw-ingestion lane. In generated `EXPORT_INVENTORY.json`, the top-level `raw_files_included` value and every `raw_inventory[].included_in_bundle` value must be `false`.

Run an inventory-only dry run:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/export_archive_bundle.py . --dry-run --json-out .local/patristics_exports/export_inventory.json
```

Optionally create a local tarball, still excluding raw files:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/export_archive_bundle.py . --bundle .local/patristics_exports/patristics-archive-safe.tar.gz
```

## Current readiness evidence

- Current corpus: 167 manifested works, 175 candidate rows, 184 download-log rows, 4966 primary Markdown files, 40,747,577 body chars.
- Source specs validate: 15 current source specs.
- Source adapters exist for direct public pages, CCEL TOCs, indexed public HTML, Wikisource, Gutenberg, Tertullian/Roger Pearse-style public HTML, DCO, Patrologia, and source-edition HTML.
- QA gates exist: structural validation, content QA, warning deltas, manifest-hash checks.
- Manifest/ledger summaries exist through `summarize_archive.py`.
- Standard checkpoint bundles exist through `write_campaign_checkpoint.py`; G018 audited 13/13 bundles with 0 errors.
- Export inventory excludes `.local/` raw files by default and records raw evidence only as checksum/path inventory.
- G019 proof created `.local/patristics_exports/g019-clean-room.tar.gz`, unpacked it to `.local/patristics_export_scratch/g019-clean-room`, and validated from scratch.

## G019 scratch proof

G019 generated `.local/patristics_exports/g019-clean-room.tar.gz`, unpacked it into `.local/patristics_export_scratch/g019-clean-room`, and ran validators inside that scratch directory. Raw files were excluded (`raw_files_included=false`), 624 raw paths were represented in `EXPORT_INVENTORY.json`, and scratch validation/content QA/summary/export all passed without relying on the source repo `.local/` tree. See `patristics/CLEAN_ROOM_EXPORT_PROOF_G019.md`.

Key G019 proof results:

| Check | Result |
|---|---|
| Tar member audit | PASS: 5434 members / 0 raw-like / 0 forbidden / 0 unsafe / 0 links |
| Scratch validator | PASS: 167 manifests / 706 JSONL rows / 5179 Markdown files / 624 externalized raw files / 0 errors/warnings |
| Scratch source-spec validation | PASS: 15 specs |
| Scratch content QA | PASS: 0 errors / 2 retained warnings |
| Scratch export dry-run | PASS: 5433 files / raw files excluded / 624 raw inventory rows |

The earlier G014 scratch proof remains historical evidence for the same mechanism before the later corpus expansion.

## Future import contract for orthodoxphronema

G020 refreshed the read-only import contract in `patristics/READ_ONLY_IMPORT_CONTRACT.md`. If/when split criteria are met, `orthodoxphronema` should consume the clean-room archive as read-only upstream data: submodule, sibling checkout, or generated import bundle. Production ingestion remains explicitly out of scope until a later governed phase.

Minimum future proof before splitting is now met technically, but must be rerun after G022 if files change materially:

1. Generate an export bundle from this repo.
2. Unpack it into a sibling or scratch checkout.
3. Run archive validators inside that checkout without relying on this repo's `.local/` raw files.
4. Document how this repo would consume the sibling checkout read-only.
5. Keep graph/embedding/retrieval import disabled until a later governed phase.

## Split remains blocked until

1. G022 final verification, ai-slop-cleaner, and code-review complete cleanly.
2. A human explicitly chooses one split mechanism: sibling repo, submodule, or recurring tarball import.
3. The chosen mechanism has a consumer-side import receipt and rollback plan.
4. A later governed memo authorizes any production ingestion, R1 extraction, graph integration, embeddings, retrieval registration, or chunking work.
