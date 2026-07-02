# Received Texts Parity Notes

Recorded: 2026-05-24

## G010 result

The received_texts lane now follows the same source-spec, manifest, ledger, and QA discipline as the patristics lane.

- New repeatable source spec: `patristics/source_specs/g020-received-creeds-definitions-ccel.yaml`.
- New prepared work: `received_texts/councils/ecumenical-creeds-and-definitions/`.
- New candidate row: `CAND-0076`.
- New original-language sidecar from G009 remains tied to the existing Didache manifest: `received_texts/apostolic-fathers/didache/original/didache_greek.md`.
- Explicit `Notes.` sections in the new creeds/definitions chapters were moved to `notes.md` so primary chapter bodies remain received text rather than editorial apparatus.

## Ongoing parity standard

1. Declare repeatable sources in `patristics/source_specs/*.yaml` where possible.
2. Keep one authoritative `manifest.yaml` per prepared work.
3. Rebuild `source_manifest.jsonl` from manifests and candidate rows; do not hand-edit derived ledgers except candidate/download decision rows.
4. Run `run_archive_qa_gate.py` after every source wave and treat warning deltas as review prompts.
5. Keep received texts in archive-prep only until a later explicit project phase permits retrieval/graph/embedding work.

## G011 result

Recorded: 2026-05-25T01:57:35Z

The received_texts lane expanded beyond councils/canons into liturgical received texts while preserving the same source-spec, manifest, notes, QA, and checkpoint discipline.

- New repeatable source spec: `patristics/source_specs/g024-early-liturgies-ccel.yaml`.
- New prepared liturgical works under `received_texts/liturgical/`: St. James, St. Mark, and the Blessed Apostles liturgies.
- New candidate rows: `CAND-0080`, `CAND-0081`, `CAND-0082`.
- Standard checkpoint bundle: `.omx/ultragoal/checkpoints/g011-received-liturgies/`.
- QA gate `G011-RECEIVED-LITURGIES`: PASS, warning delta 0; structural validator PASS with 147 manifests / 439 JSONL rows / 4073 Markdown files.

## G014 result

Recorded: 2026-05-26T05:56:00Z

Received-texts parity wave II added three repeatable CCEL source specs and executed only clean listed selectors:

- `patristics/source_specs/g014-received-apostolic-fathers-anf01-ccel.yaml` — Martyrdom of Polycarp, Epistle to Diognetus, and Fragments of Papias from ANF I.
- `patristics/source_specs/g014-received-shepherd-hermas-anf02-ccel.yaml` — Shepherd of Hermas from ANF II, with ANF elucidations excluded from the primary body.
- `patristics/source_specs/g014-received-apostolic-constitutions-anf07-ccel.yaml` — Apostolic Constitutions from ANF VII, with introductory/elucidation apparatus excluded from the primary body.

Prepared works added:

- `received_texts/apostolic-fathers/shepherd-of-hermas/`
- `received_texts/apostolic-fathers/martyrdom-of-polycarp/`
- `received_texts/apostolic-fathers/epistle-to-diognetus/`
- `received_texts/apostolic-fathers/fragments-of-papias/`
- `received_texts/canons/apostolic-constitutions/`

Execution result: 5 received-text works, 107 promoted primary chapters, 747,749 net new primary body characters after moving one Apostolic Constitutions ANF general notice to `notes.md`, 5 candidate rows advanced to `accepted_manifested`, and 5 download-log raw-manifest rows added. The lane now has 13 manifested works and 42 `received_texts/source_manifest.jsonl` rows.

