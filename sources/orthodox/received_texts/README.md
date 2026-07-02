# Received Texts Prep Lane

Purpose: archive corporate received Orthodox/Church texts separately from saint-authored patristic works: councils, canons, synodika, apostolic-fathers collection texts, creeds, definitions, and related received texts.

Use the same manifest discipline as `patristics/`:

- every prepared work has an authoritative `manifest.yaml`;
- `received_texts/source_manifest.jsonl` is derived by `patristics/scripts/rebuild_ledgers.py`;
- `received_texts/candidate_sources.jsonl` records candidate/source decisions;
- source/editor/translator notes stay in `notes.md`, not primary chapter bodies;
- raw public downloads stay under ignored `.local/patristics_raw/` and are referenced only by manifest/download-log checksums;
- use `authorship_tier: tier_d_conciliar_received` for conciliar/corporate texts and `tier_c_received_collection` for received collections such as Apostolic Fathers material.

Hard prohibitions remain active: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream ingestion, semantic/retrieval chunking, canon promotion, or split-repo creation.

## Current prepared received-text scope

- Apostolic Fathers: Didache English chapters plus Greek original-language sidecar; Shepherd of Hermas; Martyrdom of Polycarp; Epistle to Diognetus; Fragments of Papias.
- Canons: Apostolic Canons, Apostolic Constitutions, and the Canons of the Seven Ecumenical Councils.
- Councils: Council of Ephesus Cyril letters/anathemas and Ecumenical Creeds and Dogmatic Definitions.
- Liturgical texts: Divine Liturgies of St. James and St. Mark, plus the Liturgy of the Blessed Apostles.

## Checkpoint discipline

Before a received-text expansion checkpoint:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_archive_qa_gate.py . --gate-id <id>
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .
```

Last parity update: 2026-05-26T06:55:00Z — G014 added five received-text works through three G014 CCEL source-spec campaigns; G015 added source-depth page-set anchors for several received texts; G020/G021 refreshed clean-room/split/handoff docs without creating a split repo.
