# Received Liturgical Texts

Updated: 2026-05-25T01:57:35Z

Archive-prep only: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, semantic/retrieval chunking, or downstream consumption.

## G011 liturgical expansion

Campaign: `G024-RECEIVED-EARLY-LITURGIES-CCEL`
Source spec: `patristics/source_specs/g024-early-liturgies-ccel.yaml`
Checkpoint bundle: `.omx/ultragoal/checkpoints/g011-received-liturgies/`

| Candidate | Work | Target | Chapters | Body chars |
|---|---|---|---:|---:|
| `CAND-0080` | The Divine Liturgy of James the Holy Apostle and Brother of the Lord | `received_texts/liturgical/divine-liturgy-of-st-james/` | 1 | 51112 |
| `CAND-0081` | The Divine Liturgy of the Holy Apostle and Evangelist Mark | `received_texts/liturgical/divine-liturgy-of-st-mark/` | 1 | 34797 |
| `CAND-0082` | The Liturgy of the Blessed Apostles | `received_texts/liturgical/liturgy-of-the-blessed-apostles/` | 1 | 27732 |

Notes/editorial apparatus detected in CCEL/ANF pages is separated into each work's `notes.md`; the chapter files preserve the liturgical received text body.

## Verification

- Source-spec validate: PASS.
- Source-spec list proof: PASS, 3 direct public pages.
- Campaign run: PASS, 3 manifested works, 3 chapters, 113641 body chars.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .` → PASS; `received_texts/source_manifest.jsonl` now has 16 rows / 8 candidates.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .` → PASS: 147 manifests, 439 JSONL rows, 4073 Markdown files, 0 errors/warnings.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_archive_qa_gate.py . --gate-id G011-RECEIVED-LITURGIES` → PASS, content warning delta 0 vs G010 baseline.
