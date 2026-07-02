# Orthodox Witness Source Archive

This is the source-private Orthodox witness archive for `language-of-creation`.
It sits below OSB Scripture in the source hierarchy and is kept separate from
Pageau study artifacts. It is source/corpus infrastructure only: no symbolic
schema, graph import, embeddings, R1 extraction, or retrieval chunking has been
performed here.

Imported source: `/home/ark/orthodoxphronema` at
`e64fe2b666ab3c7572abcaf7b6703d111d1c69b9`, plus selected public
parallel witnesses from `/home/ark/classics`.

## Start Here

| File | Purpose |
| --- | --- |
| `INDEX.md` | Generated lane summary and pointers. |
| `import_receipt.yaml` | Import provenance, validation, and exclusions. |
| `BACKLOG.md` | Acquisition and organization backlog for future source-prep loops. |
| `../scripture/osb_markdown/` | Primary source hierarchy: OSB Scripture mirror. |
| `../../corpus/orthodox/manifest_index.jsonl` | One manifest-first record per prepared work. |
| `../../corpus/orthodox/by_saint.md` | Work list grouped by saint or received source. |
| `../../corpus/orthodox/by_lane.md` | Work list grouped by archive lane. |
| `../../corpus/orthodox/classics_crosswalk.md` | Review queue for Orthodox/patristic-looking records already prepared in `classics`. |

## Lanes

| Path | Role |
| --- | --- |
| `patristics/` | Saint-authored, saint-attributed, and traditional patristic works. |
| `received_texts/` | Councils, canons, apostolic-fathers collections, creeds, and liturgical received texts. |
| `classics_witnesses/` | Public Classics Work Records copied as Orthodox/patristic parallel witnesses. |
| `legacy_fathers/` | Legacy OPA `Fathers/` extractions preserved as source witnesses, not manifest-authoritative records. |
| `reference/` | Liturgical reference, prayers, lectionary data, glossary, and OSB reference companions. |
| `osb_study/` | OSB study footnotes, study articles, and lectionary notes. |
| `iconography/` | Local Orthodox image witnesses; provenance manifests still need to be added. |

## Navigation Rules

- Read manifests before texts. Every prepared patristic or received-text work
  has `manifest.yaml` with authorship tier, recognition evidence, source URLs,
  rights status, language, and cleaned files.
- Treat raw downloads as externalized. `EXPORT_INVENTORY.json` records 624 raw
  provenance files that were intentionally not copied into this archive.
- Use local paths for citation: manifest path plus `text.md` or chapter file.
- Do not import old OPA `research/`, `metadata/`, graph, embedding, Pageau
  symbolic maps, or generated downstream artifacts.
- Keep Orthodox witness material from governing the Pageau-derived symbolic
  language unless a later study workflow explicitly brings a witness into view.

## Commands

```bash
python3 tools/build_orthodox_source_index.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/validate_orthodox_sources.py
PYTHONDONTWRITEBYTECODE=1 python3 sources/orthodox/patristics/scripts/validate_patristics.py sources/orthodox
PYTHONDONTWRITEBYTECODE=1 python3 sources/orthodox/patristics/scripts/summarize_archive.py sources/orthodox
```
