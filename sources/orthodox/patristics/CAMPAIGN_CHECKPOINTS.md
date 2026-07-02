# Campaign Checkpoint Bundles

Use `patristics/scripts/write_campaign_checkpoint.py` to standardize source-campaign checkpoint evidence. For the full campaign and checkpoint sequence, see `patristics/OPERATIONS_RUNBOOK.md`.

## Bundle command

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/write_campaign_checkpoint.py . \
  --bundle-id <checkpoint-id> \
  --campaign-id <campaign-id> \
  --out-dir .omx/ultragoal/checkpoints/<checkpoint-id>
```

Multiple `--campaign-id` values may be supplied when one checkpoint covers a wave.

## Bundle contents

Each bundle contains:

- `candidate_rows.jsonl` — matched candidate-source rows across `patristics/` and `received_texts`.
- `download_log_rows.jsonl` — matched download/provenance rows from the shared download log.
- `source_manifest_rows.jsonl` — matched source-manifest rows for the campaign candidates/manifests.
- `manifest_evidence.json` — referenced manifest paths, SHA-256s, raw-file counts, and cleaned-file counts.
- `qa_gate.json` / `qa_gate.md` — structural validator plus content-QA gate and warning deltas.
- `archive_summary.json` / `archive_summary.md` — manifest/ledger summary from authoritative manifests.
- `validate_patristics.json` — standalone structural validator output.
- `bundle.json` / `bundle.md` — combined handoff summary.
- `bundle_audit.json` — G018+ self-audit proving required components, declared paths, component counts/data agreement, compact QA/summary derivations, manifest coverage, ok derivation, and hard-prohibition flag.

## Current audit status

G018 audited all campaign checkpoint bundles under `.omx/ultragoal/checkpoints/`.

| Metric | Result |
|---|---:|
| Bundles audited | 13 |
| Passed | 13 |
| Failed | 0 |
| Errors | 0 |

Evidence:

- `patristics/CAMPAIGN_CHECKPOINT_BUNDLE_AUDIT_G018.md`
- `.omx/ultragoal/g018-campaign-bundle-audit.json`
- `.omx/ultragoal/checkpoints/g018-self-audit-smoke/bundle_audit.json`

## Current bundle inventory

| Bundle | Campaign / purpose | Status |
|---|---|---|
| `g007-wave-a-anf02-clement-theophilus` | ANF II Clement/Theophilus wave A | PASS |
| `g007-wave-a-anf05-hippolytus-cyprian` | ANF V Hippolytus/Cyprian wave A | PASS |
| `g007-wave-a-anf06-methodius-alexandrians` | ANF VI Methodius/Alexandrian minor writers wave A | PASS |
| `g008-gregory-thaumaturgus-tertullian` | Tertullian/Roger Pearse-style Gregory Thaumaturgus pages | PASS |
| `g009-irenaeus-wikisource` | Wikisource/ANF Irenaeus fragments | PASS |
| `g010-priority-local-first` | local-first source-depth attestation wave | PASS |
| `g011-received-liturgies` | received early liturgies | PASS |
| `g011-standard-campaign-bundle` | prior standard bundle covering G019/G020/G021 source specs | PASS |
| `g012-post-clean-checkpoint` | post-clean checkpoint evidence | PASS |
| `g014-received-apostolic-constitutions-anf07` | Apostolic Constitutions | PASS |
| `g014-received-apostolic-fathers-anf01` | Martyrdom of Polycarp / Diognetus / Papias | PASS |
| `g014-received-shepherd-hermas-anf02` | Shepherd of Hermas | PASS |
| `g018-self-audit-smoke` | G018 self-audit smoke bundle | PASS |

Archive-prep hard prohibitions remain in force for every bundle: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream ingestion, semantic/retrieval chunking, canon promotion, or split-repo creation.
