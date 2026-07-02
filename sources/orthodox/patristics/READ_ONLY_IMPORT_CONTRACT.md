# Read-only Import Contract for a Future Patristics Archive Split

Date: 2026-05-26
Status: G020 decision refresh; export/import split-ready, but **do not create the split repository yet**.

This contract describes how `orthodoxphronema` should consume a future clean-room patristics archive as a read-only upstream, submodule, sibling checkout, or unpacked local bundle. It is an archive-prep contract only. It does not authorize embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream ingestion, semantic/retrieval chunking, canon modification, or automated study/reference linkage.

## Decision

When the archive is split, `orthodoxphronema` remains the Scripture/canon authority and the patristics archive becomes an upstream data dependency. The consumer may read and validate the archive, but must not mutate it in place or treat generated downstream artifacts as authoritative source text.

Recommended future shape:

```text
orthodoxphronema/                         # this repo; canon/study/reference authority
../orthodox-patristics-archive/           # sibling read-only checkout, or
vendor/orthodox-patristics-archive/       # git submodule, or
.local/patristics_imports/<bundle-id>/     # unpacked local clean-room tarball
```

A consumer should resolve the archive through a single explicit root, for example:

```bash
export PATRISTICS_ARCHIVE_ROOT=../orthodox-patristics-archive
# or
export PATRISTICS_ARCHIVE_ROOT=.local/patristics_imports/g019-clean-room
```

No production import should infer the path from `.local/` raw material or from this repository's current in-tree `patristics/` directory after a split.

## Authoritative upstream surfaces

The following travel with the clean-room archive and are authoritative for archive-prep state:

| Surface | Authority |
|---|---|
| `patristics/**/manifest.yaml` | Per-work authoritative metadata: authorship, rights/access, source URLs, layout, cleaned files, hashes, raw provenance references, and `no_ingestion_performed`. |
| `patristics/**/text.md` and `patristics/**/chapters/*.md` | Cleaned primary text bodies, preserving source wording. |
| `patristics/**/notes.md` | Translator/editor/source-apparatus material separated from primary bodies. |
| `received_texts/**/manifest.yaml`, `text.md`, `chapters/*.md`, `notes.md` | Same contract for corporate received texts: conciliar, liturgical, canonical, creedal, and apostolic-fathers received material. |
| `patristics/source_manifest.jsonl`, `received_texts/source_manifest.jsonl` | Rebuilt indexes derived from manifests; useful for discovery, not more authoritative than manifests. |
| `patristics/candidate_sources.jsonl`, `received_texts/candidate_sources.jsonl` | Source-candidate ledger and status/risk/access backlog. |
| `patristics/download_log.jsonl`, `received_texts/download_log.jsonl` | Download/provenance ledger for public/direct-access or user-reviewed local-use source acquisition. |
| `patristics/rejected_sources.jsonl` | Rejected/duplicate/failed-source audit trail. |
| `patristics/source_specs/*.yaml` | Repeatable source-campaign declarations. |
| `patristics/scripts/` | Archive-prep validation, campaign, QA, export, checkpoint, and repair tooling. |
| `patristics/*.md`, `received_texts/*.md` | Runbooks, checkpoint docs, handoff notes, policy, and readiness records. |
| `.codex/skills/patristics-archive-builder/` | Agent-facing archive-builder workflow surface. |
| `EXPORT_INVENTORY.json` | Clean-room bundle inventory, raw-file externalization metadata, and bundle file checksums. |

## Non-authoritative / local-only surfaces

These are not committed archive authority and must not be required by the consumer:

- `.local/patristics_raw/` and `.local/patristics_pending/` raw downloads.
- `.local/patristics_exports/*.tar.gz` bundle files after unpacking.
- Scratch validation outputs under `.omx/ultragoal/scratch/`.
- Any downstream graph, DuckDB, embedding, retrieval, R1, or chunk artifacts.
- Any consumer-side cache derived from the archive.

Raw file paths inside manifests are provenance references. They must stay under `.local/patristics_raw/`, `.local/patristics_pending/`, or the explicit committed `src.texts/` source-inventory/provenance exception. `src.texts/` is not a raw-ingestion lane; it is a historical/source-file reference when a source text already belongs to this repository. In a clean-room bundle, all raw/source-reference paths are intentionally externalized through `EXPORT_INVENTORY.json`; validation should count them as `externalized_raw_files`, not as missing required files, only when `raw_files_included` is `false` and every `raw_inventory[].included_in_bundle` value is also `false`.

## Consumer invariants

A future consumer must enforce these invariants before using the archive:

1. Resolve exactly one archive root via explicit configuration (`PATRISTICS_ARCHIVE_ROOT`, submodule path, or bundle path).
2. Treat archive files as read-only. Local edits belong upstream in the archive repository, not in the consumer checkout.
3. Run archive-local validation from the archive root before consumption:

   ```bash
   cd "$PATRISTICS_ARCHIVE_ROOT"
   PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .
   PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/qa_patristics_content.py . --json-out patristics/content_qa_report.json --report patristics/content_qa_report.md
   PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/summarize_archive.py . --json-out patristics/archive_summary.json --report patristics/archive_summary.md
   ```

4. Record a local import receipt before any read-only use:

   ```yaml
   archive_root: ../orthodox-patristics-archive
   source_kind: sibling_checkout|git_submodule|clean_room_bundle
   source_ref: <git sha or bundle sha256>
   validated_at: <UTC timestamp>
   validate_patristics_ok: true
   content_qa_errors: 0
   content_qa_warnings: 2
   manifests: 167
   candidate_rows: 175
   primary_markdown_files: 4966
   no_ingestion_performed: true
   ```

5. If validation fails, the consumer must stop and open an upstream archive issue/checkpoint rather than partially ingesting or repairing locally.

## Allowed read-only consumer uses

Before a later governed ingestion phase, `orthodoxphronema` may only:

- browse, grep, diff, and validate the archive;
- display source text in local tooling with clear upstream provenance;
- generate non-authoritative reports from manifests/ledgers;
- compare canon anchors or study topics manually in research notes without writing graph/R1/retrieval artifacts;
- use archive docs/runbooks to plan future governed integration.

## Explicitly prohibited downstream actions

Until a separate memo authorizes a new phase, the consumer must not:

- copy patristics/received text into `canon/`, `study/`, `reference/`, `metadata/`, or production app/data layers;
- run R1 extraction over patristics or received_texts;
- create or update DuckDB graph tables from patristics or received_texts;
- create embeddings or vector stores from patristics or received_texts;
- register the archive in production retrieval or agent session queues;
- semantically/retrieval chunk the archive;
- backfill canon/study links automatically from patristics text;
- treat raw `.local/` files as required runtime dependencies;
- let consumer-side generated artifacts become source-of-truth.

## Current G019 proof input

The current proof bundle remains local-only but demonstrates the contract:

| Item | Value |
|---|---|
| Bundle | `.local/patristics_exports/g019-clean-room.tar.gz` |
| Scratch root | `.local/patristics_export_scratch/g019-clean-room` |
| Tar member audit | PASS: 5434 members / 0 raw-like / 0 forbidden / 0 unsafe / 0 links |
| Raw files included | false |
| Raw inventory rows | 624 |
| Scratch validator | PASS: 167 manifests / 706 JSONL rows / 5179 Markdown files / 624 externalized raw files / 0 warnings |
| Scratch source-spec validation | PASS: 15 specs |
| Scratch content QA | PASS: 0 errors / 2 retained warnings |
| Scratch summary | PASS: 175 candidate rows / 184 download-log rows / 0 missing cleaned files |
| Scratch export audit | PASS: 5433 export files / raw files excluded / 624 raw inventory rows externalized |

The earlier G014 proof remains historical evidence: `.omx/ultragoal/scratch/g014-clean-room` passed with 147 manifests, 531 JSONL rows, 4076 Markdown files, and 597 externalized raw paths.

## Remaining split gates

Repository splitting remains deferred until all are true:

1. G022 final verification, ai-slop-cleaner, and code-review approve the archive-prep run.
2. A human explicitly chooses a split mechanism: sibling repo, submodule, or recurring tarball import.
3. The chosen mechanism has a consumer-side import receipt and rollback plan.
4. A later governed memo explicitly authorizes any production ingestion, graph, embedding, R1, retrieval, or chunking work.

## Future implementation note

If/when split is approved, add a small consumer helper in `orthodoxphronema` that only resolves `PATRISTICS_ARCHIVE_ROOT`, runs the three validation commands, writes an import receipt, and exposes read-only file paths. That helper must not import text into metadata, graph, embeddings, or retrieval layers.
