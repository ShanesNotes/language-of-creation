# DCO / Patrologia Warning Characterization — G003
Recorded: 2026-05-24
## Scope

This review characterizes the 19 retained `source_chrome:dco_chrome` warnings from the G001 baseline content QA report. It is intentionally read-only for primary corpus text: no body text, manifests, ledgers, or notes were modified in this pass.

Archive-prep prohibitions remain in force: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, retrieval wiring, semantic chunking, or downstream ingestion.

## Result

| Classification | Count |
|---|---:|
| `move_to_notes` | 19 |

| Risk | Count |
|---|---:|
| `high` | 3 |
| `low` | 3 |
| `medium` | 13 |

All 19 warnings are real positives. None are `false_positive` and none should remain in the primary body as `keep_in_body` without further source-specific justification. The safe disposition is `move_to_notes`, but G004 should not use a broad regex delete/move. It should use fixture-backed source-family rules and preserve moved apparatus verbatim in `notes.md`.

## Repair families for G004

1. **Title-adjacent source citations** — low-risk parenthetical source-location lines immediately after a heading. Move the citation line to `notes.md`; keep following primary text.
2. **NPNF footnote tails** — medium-risk editorial footnote paragraphs appended to Basil/Athanasius chapters. Move delimited note blocks to `notes.md`; preserve Greek/Latin quoted material as note content.
3. **Council commentary / Notes sections** — medium/high-risk NPNF council commentary. Move `Notes.`, commentator headings, source-critical notes, and comparison material to `notes.md`; keep conciliar/cyrillian primary text.
4. **Page-level editorial/source pages** — high-risk pages such as memoranda or source-introduction bleed. Prefer preserving the whole editorial page in notes or demoting it from primary lane only after a source fixture proves boundaries.

## Per-warning disposition

| # | Path | Line(s) | Work | Source family | Classification | Risk | Evidence | G004 fixture requirement |
|---:|---|---:|---|---|---|---|---|---|
| 1 | `patristics/athanasius-of-alexandria/festal-and-personal-letters/chapters/chapter_052.md` | 20, 22, 24, 26, 28 | Festal and Personal Letters | CCEL/NPNF Athanasius memorandum page | `move_to_notes` | `high` | The page is an editorial memorandum about excluded/spurious letters and source locations, not a clean saint-authored letter body. | page-level editorial-memorandum fixture that can preserve the full memorandum in notes.md and avoid silently dropping fragment provenance. |
| 2 | `patristics/basil-the-great/de-spiritu-sancto/chapters/chapter_02.md` | 101, 109 | De Spiritu Sancto | CCEL/NPNF Basil footnote tail | `move_to_notes` | `medium` | Migne references occur in bibliography/philological note lines after the translated body flow. | NPNF footnote-tail fixture with adjacent Greek/Latin terms and quoted source excerpts retained in notes.md. |
| 3 | `patristics/basil-the-great/de-spiritu-sancto/chapters/chapter_08.md` | 382 | De Spiritu Sancto | CCEL/NPNF Basil footnote tail | `move_to_notes` | `medium` | The warning appears inside explanatory lexical/editorial material about Greek terms, not Basil primary prose. | NPNF lexical-note fixture that does not remove real Greek quotations from notes. |
| 4 | `patristics/basil-the-great/de-spiritu-sancto/chapters/chapter_27.md` | 258 | De Spiritu Sancto | CCEL/NPNF Basil footnote tail | `move_to_notes` | `medium` | The Migne reference is embedded in editor/source support for terminology around dogmata/kerugmata. | NPNF explanatory-note fixture with source citations moved as a note block. |
| 5 | `patristics/basil-the-great/de-spiritu-sancto/chapters/chapter_29.md` | 289, 348 | De Spiritu Sancto | CCEL/NPNF Basil footnote tail | `move_to_notes` | `medium` | Two Migne references occur in dense editorial/source-note paragraphs following the chapter text. | multi-hit footnote-tail fixture preserving all cited source text in notes.md. |
| 6 | `patristics/basil-the-great/hexaemeron/chapters/homily_09.md` | 585 | Hexaemeron | CCEL/NPNF Basil source bleed | `move_to_notes` | `high` | The line introduces the edition/translation and adequacy of notes; it is explicit editor/source prose. | source-page transition fixture to detect appended introduction/edition prose without cutting valid homily text. |
| 7 | `patristics/basil-the-great/letters-selected/chapters/letter_008.md` | 559 | Letters (Selected) | CCEL/NPNF Basil letter footnote | `move_to_notes` | `medium` | The warning is in a comparative/editorial note citing indexes and other fathers, not the letter body. | selected-letters footnote fixture with note citation and cross-author comparison. |
| 8 | `patristics/basil-the-great/letters-selected/chapters/letter_226.md` | 193 | Letters (Selected) | CCEL/NPNF Basil letter footnote | `move_to_notes` | `medium` | The Migne reference appears in a chronology/geography editor note. | selected-letters chronology-note fixture. |
| 9 | `patristics/basil-the-great/letters-selected/chapters/letter_258.md` | 145 | Letters (Selected) | CCEL/NPNF Basil letter footnote | `move_to_notes` | `medium` | The Migne reference appears in an Antioch/Athanasius editorial note, not in the addressed letter text. | selected-letters historical-note fixture. |
| 10 | `received_texts/councils/canons-seven-ecumenical-councils/chapters/chapter_002.md` | 44 | Canons of the Seven Ecumenical Councils | CCEL/NPNF councils commentary note | `move_to_notes` | `medium` | The citation appears in Beveridge-style commentary after canon text. | council-canon commentary-note fixture that keeps canon text separate from commentator prose. |
| 11 | `received_texts/councils/canons-seven-ecumenical-councils/chapters/chapter_027.md` | 30 | Canons of the Seven Ecumenical Councils | CCEL/NPNF councils commentary note | `move_to_notes` | `medium` | The Migne references occur in explanatory commentary about usury and ordination practice. | multi-citation council commentary fixture. |
| 12 | `received_texts/councils/canons-seven-ecumenical-councils/chapters/chapter_038.md` | 38 | Canons of the Seven Ecumenical Councils | CCEL/NPNF councils historical note | `move_to_notes` | `medium` | The warning appears in narrative historical/editorial explanation around Maximus, not a conciliar act text. | historical-note fixture for council chapters. |
| 13 | `received_texts/councils/canons-seven-ecumenical-councils/chapters/chapter_058.md` | 18 | Canons of the Seven Ecumenical Councils | CCEL/NPNF councils source citation | `move_to_notes` | `low` | The whole matched line is a parenthetical source-location citation immediately after the chapter title. | title-adjacent source-citation fixture. |
| 14 | `received_texts/councils/canons-seven-ecumenical-councils/chapters/chapter_147.md` | 60 | Canons of the Seven Ecumenical Councils | CCEL/NPNF councils commentary note | `move_to_notes` | `medium` | The Migne reference is in later liturgical commentary, not the canon itself. | liturgical-commentary fixture for council chapters. |
| 15 | `received_texts/councils/council-ephesus-cyril-letters-anathemas/chapters/chapter_001.md` | 18 | Council of Ephesus: Cyril letters and anathemas | CCEL/NPNF Ephesus source citation | `move_to_notes` | `low` | The matched line is a parenthetical source citation between the heading and Cyril letter body. | Ephesus title-adjacent source-citation fixture. |
| 16 | `received_texts/councils/council-ephesus-cyril-letters-anathemas/chapters/chapter_002.md` | 18 | Council of Ephesus: Cyril letters and anathemas | CCEL/NPNF Ephesus source citation | `move_to_notes` | `low` | The matched line is a parenthetical source citation before the primary letter/anathemas text. | Ephesus title-adjacent source-citation fixture. |
| 17 | `received_texts/councils/council-ephesus-cyril-letters-anathemas/chapters/chapter_004.md` | 18, 28 | Council of Ephesus: Cyril letters and anathemas | CCEL/NPNF Ephesus source citation plus notes section | `move_to_notes` | `high` | One match is source-location apparatus before an anathematism; another begins a Notes/comparison section with Nestorius/Petavius material. | Ephesus mixed source-citation-and-notes-section fixture; preserve comparison material in notes.md unless explicitly promoted as received comparison text. |
| 18 | `received_texts/councils/council-ephesus-cyril-letters-anathemas/chapters/chapter_005.md` | 44 | Council of Ephesus: Cyril letters and anathemas | CCEL/NPNF Ephesus theological note | `move_to_notes` | `medium` | The Migne citation appears in an explanatory note on communicatio idiomatum and theotokos, not primary conciliar text. | Ephesus explanatory-note fixture. |
| 19 | `received_texts/councils/council-ephesus-cyril-letters-anathemas/chapters/chapter_016.md` | 30 | Council of Ephesus: Cyril letters and anathemas | CCEL/NPNF Ephesus critical note | `move_to_notes` | `medium` | The Migne reference occurs in a source-critical note about a bracketed/spurious addition before Cyril declaration text. | source-critical-note fixture that moves the note while preserving following Cyril declaration text. |

## Evidence artifacts

- `.omx/ultragoal/g003-dco-warning-context.json` — extracted local line contexts for all DCO/Patrologia matches.
- `.omx/ultragoal/g003-dco-warning-classification.json` — machine-readable disposition table.
- `.omx/ultragoal/g001-baseline-content-qa.json` — source warning baseline.

## G004 implementation guidance

- Build fixtures before modifying body text. At minimum cover: title-adjacent source citation, NPNF footnote tail, council `Notes.` section, and page-level editorial memorandum/source-bleed.
- Move apparatus verbatim to `notes.md`; never delete source evidence.
- Refresh `manifest.yaml` cleaned-file hashes after any moved text.
- Rebuild ledgers and run `run_archive_qa_gate.py` plus `validate_patristics.py`.
- Treat the three high-risk warnings as manual or fixture-gated; do not let a generic DCO regex move large surrounding text.
