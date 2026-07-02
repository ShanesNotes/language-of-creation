# Patristics Archive Progress

## Current Run

- Ultragoal plan: `.omx/ultragoal/goals.json`
- Detailed plan: `.omx/plans/patristics-archive-long-running-goal.md`
- Inner workflow skill: `.codex/skills/patristics-archive-builder/SKILL.md`
- Started bootstrap: 2026-05-24T01:12:22Z

## Hard Prohibitions

No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking/chunk JSONL in this run.

## Checkpoint Table

| Time (UTC) | Story | Candidates | Downloads | Cleaned works | Validation | Notes |
|---|---:|---:|---:|---:|---|---|
| 2026-05-24T01:12:22Z | G001 | 0 | 0 | 0 | passed | Bootstrap surfaces created/verified; skill and patristics validators passed. |
| 2026-05-24T03:09:31Z | G008 | 46 | 21 | 7 | passed | Continued archive expansion: added John Damascene, Dionysius, and Macarius cleaned public-HTML works. |


## Next Ultragoal Plan Prepared — 2026-05-26

Prepared the next source-spec-first long-running plan after the completed G001–G021 hardening run. Durable plan artifacts:

- `patristics/NEXT_LONG_RUNNING_ULTRAGOAL_PLAN.md`
- `.omx/plans/patristics-next-long-running-ultragoal-2026-05-26.md`

The next run should start only after clearing the completed Codex aggregate goal or in a fresh Codex goal context. It focuses on raw/source policy polish, source-spec schema hardening, backlog triage, candidate replenishment, priority local corpora mapping, multiple campaign waves, QA/checkpoint/export hardening, split-readiness refresh, and final code-review gate.

## Active Next Ultragoal Progress — 2026-05-26

Completed G001–G013 of the active source-spec-first plan.

Latest G010 result:

- `patristics/scripts/execute_priority_local_first_g010.py` added with regression coverage.
- G009 local-first declarations were not run as body-writing cleanup campaigns.
- 10 existing clean priority manifests received `source_depth.g010_local_first_cleanup_wave` mappings while primary text bodies remained unchanged.
- 41 local raw sidecars were checksummed and attested in `patristics/download_log.jsonl` under `G010-PRIORITY-LOCAL-FIRST`.
- 10 candidate rows advanced to `accepted_source_depth_anchor`; `CAND-0139` Philokalia anthology volume-level source map was deferred because no existing manifest exists and G010 should not create a monolithic source-map pseudo-work.
- Standard checkpoint bundle: `.omx/ultragoal/checkpoints/g010-priority-local-first/`.
- Current counts: 162 manifests, 175 candidate rows, 179 download-log rows, 300 patristics source-manifest rows, 37 received-text source-manifest rows, 0 content QA errors / 4 retained warnings.

G011 result:

- `patristics/DESERT_FATHERS_COLLECTION_POLICY_G011.md` defines the Desert Fathers collection layout policy: one collection directory, prologue/alphabet body chapter files, H1 chapter titles, H2 abba/amma/name groups, numbered sayings preserved as paragraph-leading decimal markers, and publisher/editor context retained only in `notes.md` / `editorial_headnotes.md`.
- `patristics/scripts/normalize_desert_fathers_g011.py` added with fixture coverage for conservative false page-break cleanup.
- One safe source-visible prologue slice was normalized: the PDF page-break artifact splitting “greatest / pains” was collapsed without wording changes; manifest hash and cleanup metadata were refreshed.
- Current audit after the safe slice: 25 chapters, 997 numbered sayings, 154 headings, 30 remaining candidate false page-break blanks for later reviewed slices.

G012 result:

- `patristics/scripts/audit_ascetical_sources_g012.py` added with fixture coverage for source-note/footnote detection that does not misclassify numbered body paragraphs.
- `patristics/ASCETICAL_SOURCES_G012.md` inventories John Climacus, *The Ladder of Divine Ascent* (30/30 steps) and Isaac/Nineveh, *Mystic Treatises* (79/79 treatise files) as manifested and source-depth-attested.
- Manifest and candidate rows now record caveats: Ladder requires later step-boundary spotproof and footnote movement to `notes.md`; Isaac requires OCR/proofreading plus Syriac/Bedjan/register and notes-boundary review.
- Syriac-related backlog rows classified: `CAND-0040` failed Isaac mirror non-blocking, `CAND-0151` Ephrem/Nisibene public-domain source-spec backlog, `CAND-0152` Aphrahat pending Orthodox reception and section-scope review.
- No source bodies were downloaded, ingested, or rewritten.


G013 result:

- `patristics/scripts/audit_maximus_evagrius_g013.py` added with fixture coverage for source-edition anchor recording without body rewrites.
- Reviewed the two G009 Maximus/Evagrius local source-depth specs as a story-specific local campaign: 7 manifested works, 18 local raw sidecars, 7/7 G010 source-depth mappings present, and 0 missing raw files or manifest hash mismatches.
- Recorded 7 source-edition anchors in `patristics/source_depth_anchors.jsonl`, bringing the compact anchor ledger to 13 rows.
- Manifest/candidate caveats now classify Maximus segmented/source-visible-anchor works, Maximus single-file boundary review candidates, and short Evagrius DCO texts that do not need archive-prep segmentation now.
- No source bodies were downloaded, ingested, rewritten, translated, chunked, or wired downstream.

Next queued story: G014 received-texts parity wave II.

## Source Hub Notes

Pending G003 scouting.

## Rights Review Queue

See `patristics/rights_review_queue.md`.

## Relationship to Legacy `Fathers/`

Existing `Fathers/` content is a warm-start/reference corpus. This run will audit and manifest clear works without destructive migration, deletion, renaming, or overwriting.

## Checkpoint G001 bootstrap — 2026-05-24T01:12:55Z

Created/verified:

- `.local/patristics_raw/` and `.local/patristics_pending/` runtime directories; `.local/` ignored by `.gitignore`.
- `patristics/` and `received_texts/` archive lanes.
- Empty JSONL ledgers: `patristics/source_manifest.jsonl`, `patristics/download_log.jsonl`, `patristics/rejected_sources.jsonl`, `received_texts/source_manifest.jsonl`.
- Progress/README/rights-review skeletons.
- Corpus-local script location: `patristics/scripts/` with validator and ledger rebuild helper.
- Project-local skill present: `.codex/skills/patristics-archive-builder/`.

Validation evidence:

- `python3 "$CODEX_HOME/skills/.system/skill-creator/scripts/quick_validate.py" .codex/skills/patristics-archive-builder` → passed.
- `python3 .codex/skills/patristics-archive-builder/scripts/rebuild_ledgers.py .` → wrote 0-row ledgers.
- `python3 .codex/skills/patristics-archive-builder/scripts/validate_patristics.py .` → ok, 0 errors.
- `python3 patristics/scripts/validate_patristics.py .` → ok, 0 errors.
- `git check-ignore -v .local/patristics_raw/test .local/patristics_pending/test` → both ignored by `.gitignore`.

Commit note: checkpoint commit skipped for G001 because this worktree already contains unrelated pre-existing modified/untracked files outside the archive lane. Safe artifacts remain on disk for the Ultragoal ledger.

## Checkpoint G002 warm-start — 2026-05-24T01:17:06Z

Warm-started existing `Fathers/` non-destructively into `patristics/`:

| Saint | Work | Target | Files | Scripture ref rows | Status |
|---|---|---|---:|---:|---|
| Athanasius of Alexandria | On the Incarnation | `patristics/athanasius-of-alexandria/on-the-incarnation/` | 9 chapter files + notes + manifest | 65 | prepared_not_ingested |
| Basil the Great | De Spiritu Sancto | `patristics/basil-the-great/de-spiritu-sancto/` | 30 chapter files + notes + manifest | 503 | prepared_not_ingested |
| Basil the Great | Hexaemeron | `patristics/basil-the-great/hexaemeron/` | 9 homily files + notes + manifest | 139 | prepared_not_ingested |
| Basil the Great | Letters (Selected) | `patristics/basil-the-great/letters-selected/` | 41 letter files + notes + manifest | 430 | prepared_not_ingested |

Audit notes:

- Legacy `Fathers/` files were not moved, deleted, renamed, or overwritten.
- Existing `STATUS.md` files identify CCEL / NPNF2-08 provenance and local source text paths.
- Translator/editor preface/introduction material was separated into `notes.md` for Basil works where detected.
- Existing `footnotes.json` scripture anchors were converted to optional `scripture_refs.jsonl` cleanup byproducts; no graph/R1 extraction was performed.
- Basil selected letters remain marked as a selective local extraction and `tier_b_traditional` pending later per-letter attribution/completeness review.

Validation evidence:

- `python3 patristics/scripts/rebuild_ledgers.py .` → `patristics/source_manifest.jsonl` rebuilt with 4 rows.
- `python3 patristics/scripts/validate_patristics.py .` → ok, 4 manifests, 4 JSONL rows, 98 Markdown files, 0 errors, 0 warnings.

Source/recognition evidence used:

- OCA Lives of the Saints pages for Saint Athanasius and Saint Basil.
- CCEL public-domain/open-library source pages/PDFs for Athanasius and NPNF2-08 Basil.

## Checkpoint G003 breadth-first source manifest — 2026-05-24T01:22:56Z

Built breadth-first candidate source ledger with `$patristics-archive-builder` scout/vet rules:

- `patristics/candidate_sources.jsonl`: 40 candidate rows.
- `patristics/source_manifest.jsonl`: rebuilt with 44 rows total (4 manifest-derived rows + 40 candidate rows).
- `patristics/rejected_sources.jsonl`: 5 duplicate/rejected/failed rows.

Status breakdown:

| Status | Rows |
|---|---:|
| `accepted_manifested` | 4 |
| `candidate_public_download` | 26 |
| `duplicate` | 2 |
| `failed_source_resolution` | 1 |
| `pending_review` | 5 |
| `rejected` | 2 |

Rights/access breakdown:

| Rights/access state | Rows |
|---|---:|
| `cleared_public_domain` | 30 |
| `duplicate` | 2 |
| `failed_download` | 1 |
| `public_download_pending_review` | 3 |
| `rejected_biography_or_commentary` | 2 |
| `unclear_pending_review` | 2 |

Source hubs covered:

- CCEL/ANF/NPNF public-domain volumes: Apostolic Fathers, Athanasius, Cappadocians, Cyril of Jerusalem, John Damascene, John Chrysostom, Ephrem, received councils/canons.
- CCEL standalone public-domain sources: Dionysius Areopagite works; John Damascene on Holy Images.
- Archive.org / Patrologia Graeca / personal-library mirrors kept as pending-review where rights/provenance need stricter review.
- OCA Lives pages recorded only as recognition evidence or rejected biography/commentary candidates, not corpus texts.

Live access checks:

- All candidate source/download URLs that should be reachable passed HEAD checks except one mirror: `https://www.atour.com/library/religion/20120113a.html` failed DNS during scouting and was recorded as `failed_source_resolution` while the Archive.org Isaac candidate remains pending-review.

Validation evidence:

- `python3 patristics/scripts/rebuild_ledgers.py .` → source manifest rebuilt with 44 rows.
- `python3 patristics/scripts/validate_patristics.py .` → ok, 4 manifests, 89 JSONL rows, 98 Markdown files, 0 errors, 0 warnings.

Commit note: checkpoint commit still skipped because unrelated pre-existing worktree changes remain outside the archive lane.

## Checkpoint G004 first source download batch — 2026-05-24T01:25:06Z

Downloaded first public/direct-access raw source batch via `$patristics-archive-builder` rules:

- `patristics/scripts/download_public_sources.py` added as resumable helper.
- `patristics/download_log.jsonl`: 15 raw source files logged.
- Total raw bytes: 143488588.
- Raw files stored under `.local/patristics_raw/` and verified ignored by `.gitignore`.
- Candidate rows updated with `download_batch_id`, `local_raw_path`, `raw_sha256`, `raw_bytes`, and `downloaded_at`.

Downloaded files:

| Local raw path | Bytes | Covered works |
|---|---:|---|
| `.local/patristics_raw/ccel-org/on-the-incarnation.pdf` | 298915 | On the Incarnation |
| `.local/patristics_raw/ccel/npnf208.pdf` | 7323935 | De Spiritu Sancto, Hexaemeron, Letters (Selected) |
| `.local/patristics_raw/ccel/anf01.pdf` | 10852114 | Didache, Epistle of Barnabas, Epistle to the Philippians … |
| `.local/patristics_raw/ccel/npnf204.pdf` | 11963985 | Against the Heathen, Four Discourses Against the Arians, Letters to Serapion on the Holy Spirit … |
| `.local/patristics_raw/ccel/npnf205.pdf` | 8933704 | On Virginity, On the Soul and the Resurrection, The Great Catechism |
| `.local/patristics_raw/ccel/npnf207.pdf` | 9007036 | Catechetical Lectures, Select Letters, Theological Orations |
| `.local/patristics_raw/ccel/npnf209.pdf` | 6715028 | Exposition of the Orthodox Faith |
| `.local/patristics_raw/ccel/john-damascene-on-holy-images.pdf` | 36543885 | On Holy Images |
| `.local/patristics_raw/ccel/npnf110.pdf` | 8496387 | Homilies on the Gospel of Matthew |
| `.local/patristics_raw/ccel/npnf114.pdf` | 10136961 | Homilies on the Gospel of John |
| `.local/patristics_raw/ccel/npnf111.pdf` | 11750825 | Homilies on Acts |
| `.local/patristics_raw/ccel/npnf112.pdf` | 7331518 | Homilies on Romans and Corinthians |
| `.local/patristics_raw/ccel/dionysius-works.pdf` | 1916884 | Works of Dionysius the Areopagite |
| `.local/patristics_raw/ccel/npnf213.pdf` | 5192356 | Select Works / Hymns |
| `.local/patristics_raw/ccel/npnf214.pdf` | 7025055 | Apostolic Canons, Canons of the Seven Ecumenical Councils, Council of Ephesus: Cyril letters and anathemas |

Validation evidence:

- `python3 patristics/scripts/rebuild_ledgers.py .` → `patristics/source_manifest.jsonl` rebuilt with 44 rows.
- `python3 patristics/scripts/validate_patristics.py .` → ok, 4 manifests, 104 JSONL rows, 98 Markdown files, 0 errors, 0 warnings.
- `git check-ignore -v .local/patristics_raw/...` → raw PDFs ignored by `.gitignore`.

Commit note: checkpoint commit still skipped because unrelated pre-existing worktree changes remain outside the archive lane.

## Checkpoint G005 first cleaned Markdown batch — 2026-05-24T01:29:15Z

Cleaned first Markdown batch using `$patristics-archive-builder` cleanup rules and existing `text-cleaner` dry-run evidence:

- Cleaned 4 warm-started works, exceeding the 3-work minimum.
- Preserved translated wording; changes were limited to metadata status, CP1252/UTF-8 mojibake repairs, bare `à` mojibake repairs, trailing-whitespace normalization, and refreshed cleaned-file checksums.
- Translator/editor/source notes remain separated in `notes.md`.
- Existing `scripture_refs.jsonl` files remain cleanup byproducts only; no graph/R1/chunking/ingestion occurred.

Cleanup summary:

| Work dir | Files changed | Mojibake repairs | Frontmatter changes |
|---|---:|---:|---:|
| `patristics/athanasius-of-alexandria/on-the-incarnation` | 9 | 0 | 18 |
| `patristics/basil-the-great/de-spiritu-sancto` | 32 | 143 | 60 |
| `patristics/basil-the-great/hexaemeron` | 15 | 342 | 18 |
| `patristics/basil-the-great/letters-selected` | 42 | 236 | 82 |

Cleanup reports:

- `patristics/cleanup_reports/warm_start_clean_20260524T012759Z.json`
- `patristics/cleanup_reports/warm_start_clean_20260524T012838Z.json`

Validation evidence:

- `python3 patristics/scripts/rebuild_ledgers.py .` → source manifest rebuilt with 44 rows.
- `python3 patristics/scripts/validate_patristics.py .` → ok, 4 manifests, 104 JSONL rows, 98 Markdown files, 0 errors, 0 warnings.
- `grep -RIn "Ã\|Â" patristics/athanasius-of-alexandria patristics/basil-the-great` → no remaining bare mojibake markers.
- `grep -RIn "status: raw\|cleanup_status: warm_start" patristics/athanasius-of-alexandria patristics/basil-the-great` → no remaining raw/warm-start status markers in cleaned works.

Commit note: checkpoint commit still skipped because unrelated pre-existing worktree changes remain outside the archive lane.

## Checkpoint G006 validation + expansion cycle — 2026-05-24T01:32:36Z

Ran validation/checkpoint expansion and continued the archive beyond the minimum batch:

- Split received/canonical candidates into `received_texts/candidate_sources.jsonl` so `received_texts/source_manifest.jsonl` now has its own received-text queue.
- Added G006 expansion candidates for John Chrysostom completion volumes, John Cassian, Cyril of Alexandria, Macarius, and John Climacus.
- Downloaded 3 additional cleared public-domain CCEL PDFs: `npnf109.pdf`, `npnf113.pdf`, `npnf211.pdf`.
- Total raw downloads now logged: 18 files, 170094072 bytes, all under `.local/patristics_raw/`.

Candidate ledgers now:

| Lane | Candidate rows |
|---|---:|
| `patristics/candidate_sources.jsonl` | 43 |
| `received_texts/candidate_sources.jsonl` | 3 |

Overall candidate status breakdown:

| Status | Rows |
|---|---:|
| `accepted_manifested` | 4 |
| `candidate_public_download` | 31 |
| `duplicate` | 2 |
| `failed_source_resolution` | 1 |
| `pending_review` | 6 |
| `rejected` | 2 |

Overall rights/access breakdown:

| Rights/access state | Rows |
|---|---:|
| `cleared_public_domain` | 35 |
| `duplicate` | 2 |
| `failed_download` | 1 |
| `public_download_pending_review` | 4 |
| `rejected_biography_or_commentary` | 2 |
| `unclear_pending_review` | 2 |

Validation evidence:

- `python3 patristics/scripts/rebuild_ledgers.py .` → `patristics/source_manifest.jsonl` 47 rows; `received_texts/source_manifest.jsonl` 3 rows.
- `python3 patristics/scripts/validate_patristics.py .` → ok, 4 manifests, 119 JSONL rows, 98 Markdown files, 0 errors, 0 warnings.
- Raw downloads remain ignored under `.local/`.

Commit note: checkpoint commit still skipped because unrelated pre-existing worktree changes remain outside the archive lane.


## Checkpoint G008 continued archive expansion — 2026-05-24T03:09:31Z

Continued the `$patristics-archive-builder` loop after the initial ultragoal completion.

Newly cleaned/manifested works:

| Saint | Work | Target | Chapter files | Notes | Status |
|---|---|---|---:|---|---|
| John of Damascus | An Exact Exposition of the Orthodox Faith | `patristics/john-of-damascus/exposition-of-the-orthodox-faith/` | 100 | `notes.md` with separated CCEL notes | prepared_not_ingested |
| Dionysius the Areopagite | Works of Dionysius the Areopagite | `patristics/dionysius-the-areopagite/works/` | 52 | `notes.md` with separated CCEL notes | prepared_not_ingested |
| Macarius the Egyptian | Fifty Spiritual Homilies | `patristics/macarius-the-egyptian/fifty-spiritual-homilies/` | 50 | `notes.md` with source/attribution note | prepared_not_ingested |

G008 source/download facts:

- Added `patristics/scripts/extract_public_html_sources.py` as an idempotent public-HTML extraction helper; post-review hardening made reruns byte-stable, namespaced raw HTML caches by saint/work, added committed source-page metadata to manifests, and made chapter replacement atomic.
- Fetched/used normal public HTML from CCEL and Wikisource; raw page sets are stored under `.local/patristics_raw/html/` and remain uncommitted.
- Updated `patristics/candidate_sources.jsonl` candidate rows `CAND-0020`, `CAND-0026`, and `CAND-0045` to `accepted_manifested`.
- `patristics/download_log.jsonl` now records 21 raw download entries (178677856 bytes total), including the 3 aggregated G008 raw HTML page sets.
- Public-domain western English translations were used; Greek/Syriac original-language metadata and attribution caveats were preserved in manifests.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking/chunk JSONL occurred.

Current archive counts:

| Metric | Count |
|---|---:|
| Patristics candidate rows | 43 |
| Received-text candidate rows | 3 |
| Manifested cleaned works | 7 |
| Patristics source-manifest rows | 50 |
| Received-text source-manifest rows | 3 |
| Raw download-log rows | 21 |
| Raw downloaded/logged bytes | 178677856 |
| Markdown files in archive lanes | 305 |

Validation evidence:

- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .` → `patristics/source_manifest.jsonl` 50 rows; `received_texts/source_manifest.jsonl` 3 rows.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .` → ok, 7 manifests, 125 JSONL rows, 305 Markdown files, 0 errors, 0 warnings.
- CCEL page-anchor and note-marker artifacts were removed from chapter text; source/editor notes were separated to `notes.md`.
- Raw `.local/patristics_raw/html/` downloads remain ignored by git.

Commit note: checkpoint commit remains skipped because unrelated pre-existing worktree changes remain outside the archive lane.

## Checkpoint G009 local downloaded cleaning — 2026-05-24T14:10:16Z

Continued the `$patristics-archive-builder` loop for locally downloaded / user-approved sources.

- Cleaned/promoted works: 25.
- Cleaned chapter files generated: 2223.
- Durable blockers / next actions recorded: 8 in `patristics/local_archive_blockers.md`.
- Hard prohibitions preserved: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.

Cleaned works:

| Candidate | Work path | Chapters | Raw manifest |
|---|---|---:|---|
| `CAND-0005` | `patristics/clement-of-rome/first-epistle-to-the-corinthians` | 60 | `.local/patristics_raw/html_g009/clement-of-rome/first-epistle-to-the-corinthians/raw_manifest.json` |
| `CAND-0006` | `patristics/ignatius-of-antioch/epistles` | 99 | `.local/patristics_raw/html_g009/ignatius-of-antioch/epistles/raw_manifest.json` |
| `CAND-0007` | `patristics/polycarp-of-smyrna/epistle-to-the-philippians` | 15 | `.local/patristics_raw/html_g009/polycarp-of-smyrna/epistle-to-the-philippians/raw_manifest.json` |
| `CAND-0008` | `patristics/barnabas-the-apostle/epistle-of-barnabas` | 22 | `.local/patristics_raw/html_g009/barnabas-the-apostle/epistle-of-barnabas/raw_manifest.json` |
| `CAND-0010` | `patristics/athanasius-of-alexandria/life-of-antony` | 45 | `.local/patristics_raw/html_g009/athanasius-of-alexandria/life-of-antony/raw_manifest.json` |
| `CAND-0011` | `patristics/athanasius-of-alexandria/against-the-heathen` | 51 | `.local/patristics_raw/html_g009/athanasius-of-alexandria/against-the-heathen/raw_manifest.json` |
| `CAND-0012` | `patristics/athanasius-of-alexandria/discourses-against-the-arians` | 46 | `.local/patristics_raw/html_g009/athanasius-of-alexandria/discourses-against-the-arians/raw_manifest.json` |
| `CAND-0014` | `patristics/gregory-of-nyssa/great-catechism` | 43 | `.local/patristics_raw/html_g009/gregory-of-nyssa/great-catechism/raw_manifest.json` |
| `CAND-0015` | `patristics/gregory-of-nyssa/on-the-soul-and-resurrection` | 1 | `.local/patristics_raw/html_g009/gregory-of-nyssa/on-the-soul-and-resurrection/raw_manifest.json` |
| `CAND-0016` | `patristics/gregory-of-nyssa/on-virginity` | 28 | `.local/patristics_raw/html_g009/gregory-of-nyssa/on-virginity/raw_manifest.json` |
| `CAND-0017` | `patristics/gregory-nazianzen/theological-orations` | 5 | `.local/patristics_raw/html_g009/gregory-nazianzen/theological-orations/raw_manifest.json` |
| `CAND-0018` | `patristics/gregory-nazianzen/select-letters` | 111 | `.local/patristics_raw/html_g009/gregory-nazianzen/select-letters/raw_manifest.json` |
| `CAND-0019` | `patristics/cyril-of-jerusalem/catechetical-lectures` | 25 | `.local/patristics_raw/html_g009/cyril-of-jerusalem/catechetical-lectures/raw_manifest.json` |
| `CAND-0021` | `patristics/john-of-damascus/on-holy-images` | 3 | `.local/patristics_raw/html_g009/john-of-damascus/on-holy-images/raw_manifest.json` |
| `CAND-0022` | `patristics/john-chrysostom/homilies-on-matthew` | 86 | `.local/patristics_raw/html_g009/john-chrysostom/homilies-on-matthew/raw_manifest.json` |
| `CAND-0023` | `patristics/john-chrysostom/homilies-on-john` | 88 | `.local/patristics_raw/html_g009/john-chrysostom/homilies-on-john/raw_manifest.json` |
| `CAND-0024` | `patristics/john-chrysostom/homilies-on-acts` | 56 | `.local/patristics_raw/html_g009/john-chrysostom/homilies-on-acts/raw_manifest.json` |
| `CAND-0025` | `patristics/john-chrysostom/homilies-on-romans-and-corinthians` | 111 | `.local/patristics_raw/html_g009/john-chrysostom/homilies-on-romans-and-corinthians/raw_manifest.json` |
| `CAND-0027` | `patristics/ephrem-the-syrian/select-works-hymns` | 96 | `.local/patristics_raw/html_g009/ephrem-the-syrian/select-works-hymns/raw_manifest.json` |
| `CAND-0041` | `patristics/john-chrysostom/homilies-on-statues` | 72 | `.local/patristics_raw/html_g009/john-chrysostom/homilies-on-statues/raw_manifest.json` |
| `CAND-0042` | `patristics/john-chrysostom/pauline-epistle-homilies` | 121 | `.local/patristics_raw/html_g009/john-chrysostom/pauline-epistle-homilies/raw_manifest.json` |
| `CAND-0043` | `patristics/john-cassian/institutes-and-conferences` | 800 | `.local/patristics_raw/html_g009/john-cassian/institutes-and-conferences/raw_manifest.json` |
| `CAND-0028` | `received_texts/councils/canons-seven-ecumenical-councils` | 220 | `.local/patristics_raw/html_g009/received-church-text/canons-seven-ecumenical-councils/raw_manifest.json` |
| `CAND-0029` | `received_texts/canons/apostolic-canons` | 2 | `.local/patristics_raw/html_g009/received-church-text/apostolic-canons/raw_manifest.json` |
| `CAND-0030` | `received_texts/councils/council-ephesus-cyril-letters-anathemas` | 17 | `.local/patristics_raw/html_g009/received-church-text/council-ephesus-cyril-letters-anathemas/raw_manifest.json` |

Validation evidence:

- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .` → `patristics/source_manifest.jsonl` 72 rows / 43 candidates; `received_texts/source_manifest.jsonl` 6 rows / 3 candidates.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .` → ok, 32 manifests, 175 JSONL rows, 2554 Markdown files, 0 errors, 0 warnings.
- Body artifact scan for HTML tags, CCEL navigation strings, and table-of-contents bleed → 0 findings after excluding the Life of Antony TOC page.
- Raw source HTML/PDF files remain under ignored `.local/`; no embeddings, graph, DuckDB, R1 extraction, production retrieval registration, or chunking was run.
## G010 remaining approved blocker resolution

- Generated at: 2026-05-24T14:41:08Z
- Promoted quality-passing blockers: Didache, John Climacus Ladder, Isaac Mystic Treatises, Evagrius DCO Greek works.
- Didache chapters: 16; Ladder steps: 30; Isaac treatises: 79.
- Evagrius promoted works: 8; Maximus mapped/downloaded but not promoted: 7.
- Remaining blockers: Athanasius Letters to Serapion rights/source mismatch; Maximus DCO PDFs need OCR/text-layer source; Philokalia full anthology segmentation-quality gate; Desert Fathers normal-access HTTP 401.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking performed.


## Checkpoint G011 Maximus PG91 text recovery — 2026-05-24T15:13:55Z

- Recovered Maximus text from CatholicLibrary PG91 public HTML because the locally downloaded DCO/PG91 PDFs are image-only and exposed no usable text layer to `pdftotext`.
- Retained G010 DCO PDFs under `.local/` as locality/provenance anchors; cached G011 recovered HTML fragments under `.local/`.
- Promoted 8 quality-passing Maximus Greek works with 4346 retained Greek text blocks and 1254045 Greek-script characters.
- Latin parallel translation, Migne notices, and variant apparatus were not promoted into body text; notes files record this separation policy.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

| Work | Blocks | Greek chars | Manifest |
|---|---:|---:|---|
| Opuscula Theologica et Polemica | 369 | 175760 | `patristics/maximus-the-confessor/opuscula-theologica-et-polemica/manifest.yaml` |
| Quaestiones et Solutiones Theodori Byzantini Monothelitae | 183 | 63032 | `patristics/maximus-the-confessor/quaestiones-theodori-byzantini-monothelitae/manifest.yaml` |
| Disputatio cum Pyrrho | 287 | 65418 | `patristics/maximus-the-confessor/disputatio-cum-pyrrho/manifest.yaml` |
| Epistolae | 469 | 278612 | `patristics/maximus-the-confessor/epistolae/manifest.yaml` |
| Mystagogia | 129 | 57553 | `patristics/maximus-the-confessor/mystagogia/manifest.yaml` |
| Loci Communes, seu Sermones Perelecta | 2214 | 224571 | `patristics/maximus-the-confessor/loci-communes-seu-sermones-perelecta/manifest.yaml` |
| Ambiguorum Liber (De variis difficilibus locis) | 680 | 383997 | `patristics/maximus-the-confessor/ambiguorum-liber-de-variis-difficilibus-locis/manifest.yaml` |
| Hymni Varii | 15 | 5102 | `patristics/maximus-the-confessor/hymni-varii/manifest.yaml` |

## Checkpoint G012 — Philokalia segmentation

- Timestamp: 2026-05-24T15:55:37Z
- Candidate: `CAND-0033` Philokalia anthology.
- Source: local Archive.org PDF/DjVu/EPUB derivatives; primary segmentation source `.local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout-deduped.txt`.
- Promoted works: 58 per-author/per-work Philokalia segments under `patristics/*/philokalia-*`.
- Blocked segments: 0.
- Notes policy: anthology introductions, contents, source notices, translator/editorial material, and page headers are separated from `text.md`.
- Hard prohibitions preserved: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.


## Checkpoint G013 Athanasius Serapion source mapping — 2026-05-24T16:53:50Z

- Confirmed the local CCEL/NPNF2-04 PDF is not the source for the four `Ad Serapionem Orationes IV`; the PDF maps that work to Migne PG26 outside the NPNF volume scope.
- Downloaded CatholicLibrary synchronized public HTML by normal access and extracted only the original Greek `content2` layer.
- Promoted Athanasius, `Letters to Serapion on the Holy Spirit`, as a 4-epistle Greek chapters layout. The synchronized modern English layer was not promoted.
- Retained 57 source chunks and 93931 Greek-script characters in cleaned Markdown.
- Manifest: `patristics/athanasius-of-alexandria/letters-to-serapion-on-the-holy-spirit/manifest.yaml`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

| Epistle | Source chunks | Greek chars |
|---|---:|---:|
| Epistle I: To Serapion Concerning the Holy Spirit | 34 | 61266 |
| Epistle II: Against Those Saying the Son Is a Creature | 9 | 12454 |
| Epistle III: Concerning the Holy Spirit | 7 | 10286 |
| Epistle IV: Likewise Concerning the Holy Spirit | 7 | 9925 |

## Checkpoint G014 Desert Fathers normal-access source — 2026-05-24T17:01:53Z

- Rechecked the original Archive.org Alphabetical Collection item; metadata is public, but normal unauthenticated full-text/PDF/EPUB/OCR downloads remain access-blocked, so it was not used as source text.
- Found and downloaded a separate normal-access public PDF mirror for the Ward `Sayings of the Desert Fathers: The Alphabetical Collection` under the user's Desert Fathers rights approval.
- Promoted 25 chapters (prologue plus alphabetic sections) with 468384 cleaned body characters; separated 42 edition headnotes/preambles into `editorial_headnotes.md` outside the body chapters.
- Manifest: `patristics/desert-fathers/sayings-alphabetical-collection/manifest.yaml`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

| Chapter | Paragraphs | Body chars | Separated headnotes |
|---|---:|---:|---:|
| Prologue | 2 | 2459 | 0 |
| Alpha | 205 | 76725 | 7 |
| Beta | 28 | 9065 | 2 |
| Gamma | 18 | 10883 | 1 |
| Delta | 20 | 9507 | 2 |
| Epsilon | 56 | 15723 | 3 |
| Dzeta | 17 | 6520 | 2 |
| Eta | 26 | 7337 | 0 |
| Theta | 68 | 22602 | 4 |
| Iota | 164 | 52790 | 4 |
| Kappa | 35 | 12529 | 3 |
| Lambda | 13 | 5942 | 3 |
| Mu | 138 | 60738 | 3 |
| Nu | 32 | 7964 | 0 |
| Xi | 8 | 2259 | 0 |
| Omicron | 9 | 3771 | 0 |
| Pi | 304 | 91837 | 3 |
| Rho | 12 | 6959 | 1 |
| Sigma | 162 | 47657 | 2 |
| Tau | 11 | 2537 | 0 |
| Upsilon | 9 | 1205 | 0 |
| Phi | 12 | 5911 | 0 |
| Chi | 4 | 502 | 1 |
| Psi | 2 | 1026 | 0 |
| Omega | 18 | 3936 | 1 |

## Checkpoint G015 Cyril Against Nestorius — 2026-05-24T17:16:52Z

- Resolved `CAND-0044`, the last actionable `candidate_public_download` row in `patristics/candidate_sources.jsonl`.
- Downloaded the complete normal-access Tertullian.org page set for Cyril of Alexandria's *Five Tomes Against Nestorius* under `.local/patristics_raw/g015/cyril-of-alexandria/five-tomes-against-nestorius/`.
- Promoted 5 book chapters to `patristics/cyril-of-alexandria/five-tomes-against-nestorius/` with 336246 cleaned body characters.
- Separated the Pusey introduction, per-book editorial synopses, and 99 source footnote/marginalia entries into `notes.md` instead of the patristic body.
- `CAND-0044` is now `accepted_manifested`; the remaining non-accepted candidate rows are duplicates, rejected biographies/commentary, or the old failed Isaac mirror already superseded by the promoted Isaac source.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

## Checkpoint G016 Cyril LFC47 expansion — 2026-05-24T17:37:46Z

- Added 3 adjacent Cyril of Alexandria public-domain LFC47/Pusey works from normal-access Tertullian.org pages.
- Promoted 39 chapter/section files with 268935 cleaned body characters.
- Source headers, tables of contents, editorial synopses, page headings, and footnotes/marginalia were separated into each work's `notes.md`.
- Added `CAND-0047`–`CAND-0049` as `accepted_manifested`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

| Candidate | Work | Sections | Body chars | Manifest |
|---|---|---:|---:|---|
| `CAND-0047` | Scholia on the Incarnation of the Only-Begotten | 37 | 95098 | `patristics/cyril-of-alexandria/scholia-on-the-incarnation-of-the-only-begotten/manifest.yaml` |
| `CAND-0048` | That Christ Is One | 1 | 149206 | `patristics/cyril-of-alexandria/that-christ-is-one/manifest.yaml` |
| `CAND-0049` | Against the Synousiasts (Fragments) | 1 | 24631 | `patristics/cyril-of-alexandria/against-the-synousiasts-fragments/manifest.yaml` |

## Checkpoint G017 long-horizon CCEL/NPNF expansion — 2026-05-24T17:55:20Z

- Added one deliberately large expansion wave rather than a micro-goal.
- Promoted 23 works, 722 chapter/source-page files, and 5510236 cleaned body characters.
- Sources were fetched through normal public CCEL HTML access and cached under ignored `.local/patristics_raw/g017/`.
- Existing local PDF caches were linked in manifests when present; raw source files remain uncommitted under `.local/`.
- Source/editor/translator notes detected by the shared cleaner are separated into `notes.md`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

| Candidate | Saint | Work | Chapters | Body chars | Manifest |
|---|---|---|---:|---:|---|
| `CAND-0050` | Athanasius of Alexandria | Statement of Faith | 1 | 7588 | `patristics/athanasius-of-alexandria/statement-of-faith/manifest.yaml` |
| `CAND-0051` | Athanasius of Alexandria | On Luke 10:22 | 7 | 16906 | `patristics/athanasius-of-alexandria/on-luke-10-22/manifest.yaml` |
| `CAND-0052` | Athanasius of Alexandria | Encyclical Letter | 8 | 23178 | `patristics/athanasius-of-alexandria/encyclical-letter/manifest.yaml` |
| `CAND-0053` | Athanasius of Alexandria | Defence Against the Arians | 8 | 170511 | `patristics/athanasius-of-alexandria/defence-against-the-arians/manifest.yaml` |
| `CAND-0054` | Athanasius of Alexandria | Defence of the Nicene Definition | 7 | 81432 | `patristics/athanasius-of-alexandria/defence-of-the-nicene-definition/manifest.yaml` |
| `CAND-0055` | Athanasius of Alexandria | Defence of Dionysius | 1 | 54274 | `patristics/athanasius-of-alexandria/defence-of-dionysius/manifest.yaml` |
| `CAND-0056` | Athanasius of Alexandria | Circular to Bishops of Egypt and Libya | 3 | 60073 | `patristics/athanasius-of-alexandria/circular-to-bishops-of-egypt-and-libya/manifest.yaml` |
| `CAND-0057` | Athanasius of Alexandria | Apology to the Emperor Constantius | 36 | 71553 | `patristics/athanasius-of-alexandria/apology-to-the-emperor-constantius/manifest.yaml` |
| `CAND-0058` | Athanasius of Alexandria | Defence of His Flight | 28 | 48635 | `patristics/athanasius-of-alexandria/defence-of-his-flight/manifest.yaml` |
| `CAND-0059` | Athanasius of Alexandria | Arian History | 9 | 148817 | `patristics/athanasius-of-alexandria/arian-history/manifest.yaml` |
| `CAND-0060` | Athanasius of Alexandria | On the Councils of Ariminum and Seleucia | 4 | 139744 | `patristics/athanasius-of-alexandria/on-the-councils-of-ariminum-and-seleucia/manifest.yaml` |
| `CAND-0061` | Athanasius of Alexandria | Synodal Letter to the People of Antioch | 1 | 16213 | `patristics/athanasius-of-alexandria/synodal-letter-to-the-people-of-antioch/manifest.yaml` |
| `CAND-0062` | Athanasius of Alexandria | Synodal Letter to the Bishops of Africa | 1 | 24838 | `patristics/athanasius-of-alexandria/synodal-letter-to-the-bishops-of-africa/manifest.yaml` |
| `CAND-0063` | Athanasius of Alexandria | Festal and Personal Letters | 52 | 351347 | `patristics/athanasius-of-alexandria/festal-and-personal-letters/manifest.yaml` |
| `CAND-0064` | Gregory of Nyssa | Against Eunomius | 124 | 1077322 | `patristics/gregory-of-nyssa/against-eunomius/manifest.yaml` |
| `CAND-0065` | Gregory of Nyssa | Answer to Eunomius' Second Book | 2 | 330274 | `patristics/gregory-of-nyssa/answer-to-eunomius-second-book/manifest.yaml` |
| `CAND-0066` | Gregory of Nyssa | Short Dogmatic Treatises | 4 | 112156 | `patristics/gregory-of-nyssa/short-dogmatic-treatises/manifest.yaml` |
| `CAND-0067` | Gregory of Nyssa | On the Making of Man | 33 | 205671 | `patristics/gregory-of-nyssa/on-the-making-of-man/manifest.yaml` |
| `CAND-0068` | Gregory of Nyssa | Minor Ascetical and Moral Treatises | 2 | 56007 | `patristics/gregory-of-nyssa/minor-ascetical-and-moral-treatises/manifest.yaml` |
| `CAND-0069` | Gregory of Nyssa | Orations and Letters | 21 | 149049 | `patristics/gregory-of-nyssa/orations-and-letters/manifest.yaml` |
| `CAND-0070` | Gregory Nazianzen | Select Orations Beyond the Theological Orations | 20 | 854920 | `patristics/gregory-nazianzen/select-orations-beyond-the-theological-orations/manifest.yaml` |
| `CAND-0071` | John Chrysostom | Homilies on Hebrews | 35 | 749735 | `patristics/john-chrysostom/homilies-on-hebrews/manifest.yaml` |
| `CAND-0072` | Basil the Great | Letters Supplement | 315 | 759993 | `patristics/basil-the-great/letters-supplement/manifest.yaml` |

## Checkpoint G018 content-level QA baseline hardening — 2026-05-24T18:59:26Z

- Added a reusable content-level QA gate: `patristics/scripts/qa_patristics_content.py`.
- Added a repair helper for heading-only promoted shells: `patristics/scripts/repair_heading_only_chapters.py`.
- Added a targeted recovery helper for John of Damascus, *On Holy Images*: `patristics/scripts/recover_john_damascus_holy_images_gutenberg.py`.
- First QA run found 140 heading-only primary chapter files across 35 works. These were pruned from the primary text lane, recorded in each work's `notes.md`, and removed from manifest `cleaned_files`.
- `CAND-0021` (*On Holy Images*) had no surviving body text after pruning because the prior CCEL HTML/PDF extraction exposed image-page shells. It was recovered from Project Gutenberg #49917 into 3 chapters with 145537 body characters.
- Candidate ledgers were refreshed with actual cleaned chapter/body counts, ledgers were rebuilt from manifests, and the current QA report was written to `patristics/content_qa_report.md` plus `patristics/content_qa_report.json`.
- Content QA result: PASS with 138 manifests, 3371 primary Markdown files, 34343906 body chars, 3510 cleaned-file hashes checked, 0 hash mismatches, 0 duplicate body groups, 0 errors, and 65 warnings.
- Warning classes retained for later source spot-check review: `huge_file`=6, `note_boundary:short_bracket_footnote`=11, `source_chrome:ccel_chrome`=1, `source_chrome:dco_chrome`=19, `tiny_body`=28.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

## 2026-05-24 — G006 content-QA retained warning review

- Reviewed retained content-QA warnings and completed safe repairs.
- Moved Athanasius *On the Incarnation* source footnotes/index/footer material from primary chapters into notes.
- Pruned 28 tiny structural/omission primary pages from Basil, Ephrem, Gregory Nazianzen, and John Cassian primary lanes while retaining their text in notes.
- Final QA: 27 retained warnings, 0 errors; retained warnings are documented in `patristics/content_qa_warning_review.md`.
- Validator: PASS (`138` manifests, `400` JSONL rows, `3498` Markdown files, no errors/warnings).

## 2026-05-24 — G007 source-spec expansion wave

- Ran `G019-SPEC-LEO-GREGORY-CCEL` through the new source-spec campaign runner.
- Added 3 accepted/manifested patristics works from public CCEL/NPNF2-12 HTML: Leo the Great, *Tome to Flavian*; Leo the Great, *Selected Sermons*; Gregory Dialogus, *Book of Pastoral Rule*.
- Promoted 113 chapter files with 794787 cleaned body characters; raw source HTML remains under ignored `.local/patristics_raw/G019-SPEC-LEO-GREGORY-CCEL/`.
- Rebuilt source manifests and refreshed candidate/download ledgers.
- QA gate `G007-POST-CAMPAIGN`: PASS with 141 manifests, 3456 primary Markdown files, 35105342 body chars, 0 content errors, 27 retained warnings, warning delta 0.
- Validator: PASS (`141` manifests, `412` JSONL rows, `3615` Markdown files, no errors/warnings).
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

## 2026-05-24 — G008 repeatable source-spec backlog

- Added durable source-spec YAML declarations for the next repeatable campaigns:
  - `patristics/source_specs/g020-received-creeds-definitions-ccel.yaml`
  - `patristics/source_specs/g021-didache-greek-wikisource.yaml`
- Updated `patristics/source_specs/README.md` with the validate → list → run → rebuild-ledgers → QA-gate lifecycle and an explicit rule that specs are durable campaign contracts while Python only supplies adapters/writers.
- Tightened campaign output so source-spec paths are repo-relative in runner/ledger artifacts.
- Validation/list evidence: 3 specs validated; G020 lists 1 received_texts work / 5 pages; G021 lists 1 received_texts work / 1 page.
- Validator: PASS (`141` manifests, `412` JSONL rows, `3615` Markdown files, no errors/warnings).

## 2026-05-24 — G009 original-language source-depth backfill

- Added a Greek Wikisource source-depth sidecar for the already prepared English Didache.
- New file: `received_texts/apostolic-fathers/didache/original/didache_greek.md`.
- Updated the existing Didache manifest with Greek source URL, raw cache entry, cleaned sidecar hash, and `source_depth.original_language` metadata.
- Added `CAND-0077` in `received_texts/candidate_sources.jsonl` and a `G009-DIDACHE-GREEK` download-log row.
- Rebuilt ledgers: `received_texts/source_manifest.jsonl` now has 8 rows / 4 candidates.
- QA gate `G009-DIDACHE-GREEK`: PASS, warning delta 0; content QA still has 27 retained warnings, 0 errors, and now checks 3599 manifest hashes.
- Validator: PASS (`141` manifests, `415` JSONL rows, `3616` Markdown files, no errors/warnings).
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

## 2026-05-24 — G010 received_texts parity and expansion

- Ran `G020-RECEIVED-CREEDS-DEFINITIONS-CCEL` through the source-spec runner.
- Added `received_texts/councils/ecumenical-creeds-and-definitions/` with 5 chapter files and 32506 final cleaned body characters after moving explicit source `Notes.` sections to `notes.md`.
- Added `CAND-0076` and refreshed received-text candidate/source ledgers; `received_texts/source_manifest.jsonl` now has 10 rows / 5 candidates.
- Updated `received_texts/README.md` and added `received_texts/PARITY.md` with parity discipline for manifests, source specs, QA gates, and hard prohibitions.
- QA gate `G010-RECEIVED-TEXTS-PARITY`: PASS, warning delta 0; content QA now scans 142 manifests, 3461 primary Markdown files, 35137848 body chars, 0 errors, 27 retained warnings.
- Validator: PASS (`142` manifests, `419` JSONL rows, `3623` Markdown files, no errors/warnings).
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

## 2026-05-24 — G011 standardized campaign checkpoint bundle

- Added `patristics/scripts/write_campaign_checkpoint.py` to produce a standard checkpoint bundle for one or more campaign ids.
- Added `patristics/CAMPAIGN_CHECKPOINTS.md` documenting bundle contents and command usage.
- Generated `.omx/ultragoal/checkpoints/g011-standard-campaign-bundle/` covering G019, G020, and G021.
- Bundle evidence: 5 candidate rows, 5 download-log rows, 5 referenced manifests, rebuilt source manifests, archive summary, QA gate, validator output, and bundle handoff report.
- QA gate: PASS with 27 warnings, 0 errors, warning delta 0.
- Validator: PASS (`142` manifests, `419` JSONL rows, `3623` Markdown files, no errors/warnings).
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

## 2026-05-24 — G012 clean-room split documentation and final quality gate

- Refreshed `patristics/ARCHIVE_PLAN.md`, `patristics/README.md`, `patristics/final_handoff.md`, `patristics/CLEAN_ROOM_EXPORT.md`, and `patristics/INGESTION_PIPELINE_DEEPENING_PLAN.md`.
- Added `patristics/CLEAN_ROOM_SPLIT_READINESS.md` documenting that export readiness is now executable, but actual repository splitting remains deferred until a sibling import proof exists.
- Ran the final verification set after the ai-slop cleanup pass.
- Final QA gate `G012-FINAL`: PASS, 27 retained warnings, 0 errors, warning delta 0.
- Final summary: 142 manifests, 3461 primary Markdown files, 35137848 body chars, 77 candidate rows, 118 download-log rows, 0 missing cleaned files.
- Final export dry-run: PASS, 3824 export files, 586 raw inventory rows, raw files excluded.
- Final validator: PASS (`142` manifests, `419` JSONL rows, `3625` Markdown files, no errors/warnings).
- Ai-slop cleaner and code-review reports are stored in `.omx/ultragoal/g012-ai-slop-cleaner.md` and `.omx/ultragoal/g012-code-review.md`; code review recommendation is APPROVE with architect status CLEAR.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.


## 2026-05-25 — G008 non-CCEL campaign wave A

- Ran `G022-GREGORY-THAUMATURGUS-TERTULLIAN` through the hardened `tertullian_html` source-spec adapter.
- Added Gregory Thaumaturgus, *Acknowledged Writings*, from the Tertullian.org ANF VI public page set.
- New corpus path: `patristics/gregory-thaumaturgus/acknowledged-writings/` with 4 chapter files and `notes.md`.
- Campaign output: 1 candidate row (`CAND-0078`), 1 download-log row, 1 manifest, 4 primary chapters, 146066 cleaned body characters.
- Rebuilt ledgers: `patristics/source_manifest.jsonl` now has 211 rows / 73 candidates; `received_texts/source_manifest.jsonl` remains 10 rows / 5 candidates.
- QA gate `G008-GREGORY-THAUMATURGUS-TERTULLIAN`: PASS, 0 content errors, 3 retained warnings, warning delta 0 vs G006 baseline.
- Validator: PASS (`143` manifests, `423` JSONL rows, `4063` Markdown files, no errors/warnings).
- Standard checkpoint bundle: `.omx/ultragoal/checkpoints/g008-gregory-thaumaturgus-tertullian/`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or semantic/retrieval chunking was performed.

## 2026-05-25 — G009 non-CCEL campaign wave B Wikisource

- Rejected and rolled back the first G009 Wikisource attempt (`G023-JOHN-CHRYSOSTOM-WIKISOURCE`) after content QA found it was an exact normalized duplicate of `patristics/john-chrysostom/homilies-on-statues/chapters/chapter_015.md`.
- Replaced it with `G023-IRENAEUS-WIKISOURCE`, a Wikisource/ANF primary-text campaign for Irenaeus of Lyons, *Fragments from the Lost Writings of Irenaeus*.
- New corpus path: `patristics/irenaeus-of-lyons/fragments-from-lost-writings/` with 1 primary chapter and `notes.md`.
- Campaign output: 1 candidate row (`CAND-0079`), 1 download-log row, 1 manifest, 1 primary chapter, 43565 cleaned body characters, and 153159 raw logged bytes.
- Rebuilt ledgers: `patristics/source_manifest.jsonl` now has 213 rows / 74 candidates; `received_texts/source_manifest.jsonl` remains 10 rows / 5 candidates.
- QA gate `G009-WIKISOURCE-WAVE-B`: PASS, 0 content errors, 3 retained warnings, warning delta 0 vs G008 baseline, 0 duplicate body groups.
- Validator: PASS (`144` manifests, `427` JSONL rows, `4065` Markdown files, no errors/warnings).
- Standard checkpoint bundle: `.omx/ultragoal/checkpoints/g009-irenaeus-wikisource/`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or semantic/retrieval chunking was performed.

## 2026-05-25 — G010 original-language/source-edition depth anchors

- Added `patristics/scripts/backfill_source_depth_anchors.py` as an idempotent source-depth/provenance backfill helper.
- Added `patristics/source_depth_anchors.jsonl` and `patristics/SOURCE_DEPTH_ANCHORS.md` documenting six original-language/source-edition anchors.
- Updated six existing manifests with `source_depth.source_edition_anchors` and raw-file checksum references; cleaned English body text was not modified.
- Anchors added: Athanasius *On the Incarnation* (`grc`), Basil *De Spiritu Sancto* (`grc`), John Damascene *Exposition of the Orthodox Faith* (`grc/lat`), Clement *First Epistle to the Corinthians* (`grc`), Ignatius *Epistles* (`grc/lat`), and Polycarp *Epistle to the Philippians* (`grc/lat`).
- Raw DCO landing/metadata HTML is cached under ignored `.local/patristics_raw/g010/source-depth/`; no source text ingestion, chunking, downstream wiring, embeddings, graph integration, DuckDB import, R1 extraction, or production retrieval registration was performed.
- Verification: py_compile PASS; dry-run PASS with 6 anchors; ledgers rebuilt; validator PASS (`144` manifests, `427` JSONL rows, `4066` Markdown files); QA gate `G010-FINAL-STORY-GATE` PASS with warning delta 0 vs G009 baseline and 0 duplicate body groups.

## 2026-05-25 — G011 received-texts liturgical expansion

- Added repeatable source spec `patristics/source_specs/g024-early-liturgies-ccel.yaml` for ANF VII early liturgies from CCEL.
- Ran `G024-RECEIVED-EARLY-LITURGIES-CCEL`, adding three received liturgical works under `received_texts/liturgical/`.
- New candidates: `CAND-0080` Divine Liturgy of St. James, `CAND-0081` Divine Liturgy of St. Mark, `CAND-0082` Liturgy of the Blessed Apostles.
- Campaign output: 3 manifests, 3 primary chapters, 113641 cleaned body chars, 3 download-log rows, and `received_texts/source_manifest.jsonl` increased to 16 rows / 8 candidates.
- Added `received_texts/LITURGICAL_TEXTS.md` and updated received-text parity docs.
- Standard checkpoint bundle: `.omx/ultragoal/checkpoints/g011-received-liturgies/`.
- Verification: source-spec validate/list PASS plus all-spec validate PASS (6 specs); campaign PASS; pytest PASS 8 tests; validator PASS (`147` manifests, `439` JSONL rows, `4073` Markdown files); content QA PASS (`147` manifests, `3899` primary Markdown files, `35421836` body chars, `0` errors, `3` retained warnings); QA gates `G011-RECEIVED-LITURGIES` and `G011-FINAL-STORY-GATE` PASS with warning delta 0.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, or semantic/retrieval chunking was performed.

## 2026-05-25 — G012 candidate backlog expansion

- Added `patristics/scripts/expand_candidate_backlog_g012.py` as an idempotent candidate-ledger expansion helper.
- Added 46 G012 candidate rows (`CAND-0083`–`CAND-0128`), bringing total candidates to 128.
- Status coverage after merge: accepted/manifested 77, queued source-spec 33, pending review 11, duplicate 3, rejected 3, failed source resolution 1.
- Rights/access coverage after merge: cleared public domain 104, public download pending review 11, duplicate 3, rejected biography/commentary 3, failed download 1, user-rights-approved 6.
- URL evidence: 40 unique source/download URLs checked with 0 failures; no raw files were downloaded and no corpus text was promoted.
- Rebuilt ledgers: `patristics/source_manifest.jsonl` 258 rows / 119 candidates; `received_texts/source_manifest.jsonl` 17 rows / 9 candidates.
- Added `patristics/CANDIDATE_BACKLOG_G012.md` as the durable backlog summary.
- Verification: dry-run PASS; apply PASS; candidate schema audit PASS; pytest PASS 8 tests; validator PASS (`147` manifests, `531` JSONL rows, `4074` Markdown files); content QA PASS (`147` manifests, `3899` primary Markdown files, `35421836` body chars, `0` errors, `3` retained warnings); QA gate `G012-CANDIDATE-BACKLOG` PASS with warning delta 0.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, or semantic/retrieval chunking was performed.

## 2026-05-25 — G013 QA precision hardening

- Hardened `patristics/scripts/qa_patristics_content.py` with conservative `near_duplicate_body` detection and precise language-boundary subclasses.
- Hardened `patristics/scripts/run_archive_qa_gate.py` with warning/error deltas by check plus new/cleared/changed warning and error class lists.
- Added `patristics/QA_PRECISION_HARDENING_G013.md` documenting the rule changes, retained warning classes, and verification evidence.
- Expanded deterministic archive-pipeline fixture coverage to 12 tests, covering near duplicates, source chrome, note boundaries, source-language boundaries, empty/tiny bodies, manifest hash coverage, and gate delta reporting.
- Verification: py_compile PASS; pytest PASS 12 tests; validator PASS (`147` manifests, `531` JSONL rows, `4075` Markdown files); content QA PASS (`0` errors, `3` warnings, `0` exact duplicate groups, `0` near-duplicate groups); G013 QA gate PASS with warning delta 0 and no new/cleared warning or error classes.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, or semantic/retrieval chunking was performed.

## 2026-05-25 — G014 clean-room export scratch proof

- Hardened `patristics/scripts/validate_patristics.py` to treat raw paths listed in scratch `EXPORT_INVENTORY.json` as intentionally externalized when `raw_files_included` is false.
- Updated `patristics/scripts/export_archive_bundle.py` so the current long-running runtime plan travels in the clean-room bundle.
- Added `patristics/CLEAN_ROOM_SCRATCH_PROOF_G014.md` with bundle, scratch, validator, content-QA, and summary evidence.
- Generated `.local/patristics_exports/g014-patristics-archive-safe.tar.gz` and unpacked it to `.omx/ultragoal/scratch/g014-clean-room` without creating a split repo.
- Bundle proof: 4290 export files, 4291 tar members including `EXPORT_INVENTORY.json`, 597 raw inventory rows, raw files excluded, no `.local` tar members, no forbidden-name tar members, current runtime plan included.
- Scratch proof: validator PASS (`147` manifests, `531` JSONL rows, `4076` Markdown files, `597` externalized raw files, `0` warnings); content QA PASS (`0` errors, `3` warnings, `0` exact duplicate groups, `0` near-duplicate groups); summary PASS (`128` candidates, `123` download-log rows, `0` missing cleaned files).
- Verification: py_compile PASS; pytest PASS 13 tests; root validator PASS; root QA gate `G014-FINAL-STORY-GATE` PASS with warning delta 0.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, or semantic/retrieval chunking was performed.

## 2026-05-25 — G015 read-only import contract memo

- Added `patristics/READ_ONLY_IMPORT_CONTRACT.md` as the future split/import contract for `orthodoxphronema` to consume a clean-room patristics archive as a read-only sibling checkout, submodule, or unpacked local bundle.
- Contract defines authoritative upstream surfaces, non-authoritative/local-only raw and scratch surfaces, consumer validation/receipt requirements, allowed read-only uses, explicitly prohibited downstream actions, and remaining split gates.
- Updated clean-room readiness docs to mark the import memo complete while keeping repository splitting deferred until documentation consolidation, checkpoint-bundle audit, final quality gate, and an explicit human split mechanism decision.
- No split repository was created; no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, or semantic/retrieval chunking was performed.
- Verification: validator PASS (`147` manifests, `531` JSONL rows, `4077` Markdown files); summary PASS (`147` manifests, `128` candidates, `123` download-log rows, `0` missing cleaned files); QA gate `G015-FINAL-STORY-GATE` PASS with warning delta 0.

## 2026-05-25 — G016 documentation and runbook consolidation

- Added `patristics/OPERATIONS_RUNBOOK.md` as the first-stop operator guide for source-spec campaigns, checkpoint bundles, QA/warning deltas, warning repairs, huge-file segmentation, source-depth anchors, candidate backlog, clean-room export/import, and Ultragoal checkpoints.
- Linked the runbook from `patristics/README.md`, `patristics/scripts/README.md`, `patristics/source_specs/README.md`, `patristics/CAMPAIGN_CHECKPOINTS.md`, and clean-room docs.
- Updated `patristics/ARCHIVE_PLAN.md`, `patristics/NEXT_LONG_RUNNING_ULTRAGOAL_PLAN.md`, `.omx/plans/patristics-next-long-running-ultragoal-2026-05-24.md`, and `patristics/final_handoff.md` to mark G016 complete and queue G017.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, split-repo creation, or semantic/retrieval chunking was performed.
- Verification: validator PASS (`147` manifests, `531` JSONL rows, `4078` Markdown files); summary PASS (`147` manifests, `128` candidates, `123` download-log rows, `0` missing cleaned files); QA gate `G016-FINAL-STORY-GATE` PASS with warning delta 0.

## 2026-05-25 — G017 standard checkpoint-bundle coverage audit

- Updated `patristics/scripts/write_campaign_checkpoint.py` so standard bundles now include matched `source_manifest_rows.jsonl` in addition to candidate rows, download rows, manifest evidence, QA gate, archive summary, validation output, and bundle manifest/report.
- Regenerated and audited 5 standard bundles: `g011-standard-campaign-bundle`, `g008-gregory-thaumaturgus-tertullian`, `g009-irenaeus-wikisource`, `g011-received-liturgies`, and `g012-post-clean-checkpoint`.
- Coverage: 6 campaign ids (`G019` through `G024`), 15 candidate rows across audited bundles, 15 download-log rows, 32 matched source-manifest rows, 15 manifest evidence rows, QA PASS for every bundle, validator PASS for every bundle, archive summary PASS for every bundle, and progress note present for every bundle.
- Added `patristics/CHECKPOINT_BUNDLE_COVERAGE_G017.md` and `.omx/ultragoal/g017-checkpoint-bundle-audit.{json,md}`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, split-repo creation, or semantic/retrieval chunking was performed.
- Verification: py_compile PASS for checkpoint/validator/QA/summary scripts; pytest PASS (`13` tests); validator PASS (`147` manifests, `531` JSONL rows, `4079` Markdown files); summary PASS (`147` manifests, `128` candidates, `123` download-log rows, `0` missing cleaned files); QA gate `G017-FINAL-STORY-GATE` PASS with warning delta 0.

## 2026-05-26 — next Ultragoal G001 baseline lock

- Started the next long-running source-spec-first Ultragoal from `.omx/plans/patristics-next-long-running-ultragoal-2026-05-26.md` and `.omx/ultragoal/goals.json`.
- Locked baseline invariants before new corpus edits in `.omx/ultragoal/g001-next-baseline-invariants.{json,md}`.
- Baseline counts: `147` manifested cleaned works, `3899` primary Markdown files, `35421836` cleaned body chars, `128` candidate rows, `123` download-log rows, `597` raw inventory references.
- Export proof baseline: `4293` export files, raw files excluded, `0` raw-like export members, `0` forbidden downstream artifacts, `0` raw inventory rows marked included.
- Verification: syntax/compile PASS; pytest PASS (`24` tests); source-spec validation PASS (`6` specs); validator PASS (`147` manifests, `531` JSONL rows, `4079` Markdown files, `0` errors/warnings); content QA PASS (`0` errors, `3` retained warnings); QA gate `G001-NEXT-BASELINE` PASS with warning delta `0`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, split-repo creation, or semantic/retrieval chunking was performed.

## 2026-05-26 — G002 raw/source-reference policy hardening

- Hardened `patristics/scripts/validate_patristics.py` so clean-room `EXPORT_INVENTORY.json` now rejects any `raw_inventory[]` row whose `included_in_bundle` value is not exactly `false`.
- Added regression coverage in `tests/test_patristics_archive_pipeline.py` for accepted `src.texts/` source-inventory references, generated `included_in_bundle=false` inventory rows, and rejected missing/true `included_in_bundle` rows.
- Replaced the skill-local `validate_patristics.py` copy with a thin wrapper to the canonical project validator so agent-facing validation cannot drift from the tested archive validator.
- Documented `src.texts/` as a source-inventory/provenance exception (not a raw-ingestion lane) in the README, runbook, clean-room export contract, read-only import contract, scripts README, and patristics archive-builder skill references.
- Verification: syntax compile PASS; pytest PASS (`24` tests); skill validator wrapper PASS; source-spec validation PASS (`6` specs); validator PASS (`147` manifests, `531` JSONL rows, `4079` Markdown files, `0` errors/warnings); content QA PASS (`0` errors, `3` warnings); summary PASS; export dry-run PASS (`4293` files / `597` raw inventory rows / raw excluded); hard-prohibition audit PASS (`0` raw-like members, `0` forbidden members, `0` included raw inventory rows, `4` `src.texts/` raw-inventory references); QA gate `G002-RAW-SOURCE-POLICY` PASS with warning delta `0`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, split-repo creation, or semantic/retrieval chunking was performed.

## 2026-05-26 — G003 source-spec schema and template hardening

- Hardened `patristics/scripts/archive_pipeline/specs.py` with adapter-specific source contracts for `direct_pages`, `public_html`, `ccel_toc`, `indexed_public_html`, `wikisource_html`, `gutenberg_html`, `tertullian_html`, `source_edition_html`, `dco_html`, and `patrologia_html`.
- New validation catches malformed direct page entries, broad CCEL/indexed selectors without positive filters, invalid regexes, `sort_numeric_regex` values without capture group 1, malformed booleans/integers, unsafe `pdf_raw`/`pdf_raws`, and `src.texts/` misuse as a raw sidecar lane.
- Added fixture coverage for broad/malformed selectors, inspected tiny-index `select_all_links`, local raw sidecar validation, and source-spec template validation.
- Added `patristics/source_specs/templates/local_raw_sidecar.example.yaml` and updated source-spec/archive-pipeline docs and templates for CCEL, direct, Wikisource, Gutenberg, Tertullian/Roger Pearse, DCO/source-edition, indexed public HTML, and local cached raw-sidecar declarations.
- Verification: syntax compile PASS; pytest PASS (`26` tests); all source specs validate PASS (`6` specs); all templates validate PASS (`3` templates); validator PASS (`147` manifests, `531` JSONL rows, `4079` Markdown files, `0` errors/warnings); content QA PASS (`0` errors, `3` warnings); summary PASS; export dry-run PASS (`4294` files / `597` raw inventory rows / raw excluded); hard-prohibition audit PASS (`0` raw-like members, `0` forbidden members, `0` included raw inventory rows, local raw sidecar template included); QA gate `G003-SOURCE-SPEC-HARDENING` PASS with warning delta `0`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, split-repo creation, or semantic/retrieval chunking was performed.

## 2026-05-26 — G004 queued/pending candidate backlog audit

- Added `patristics/scripts/audit_candidate_backlog_g004.py` as an idempotent backlog classifier for `queued_source_spec` and `pending_review` candidate rows.
- Applied G004 classification fields to 44 candidate rows while preserving existing status values: `ready_source_spec` 20, `local_raw_available` 8, `duplicate_or_superseded` 5, `candidate_only_keep` 9, `needs_source_lookup` 2, `reject_with_reason` 0.
- Added durable report `patristics/CANDIDATE_BACKLOG_AUDIT_G004.md` with row-level evidence, local raw paths where available, duplicate/superseded manifest matches, and next actions.
- Duplicate/superseded rows are all John Chrysostom backlog entries already covered by prior manifests. Local raw available rows include Justin/Irenaeus via `anf01.pdf`, John Chrysostom *On the Priesthood* via `npnf109.pdf`, Hilary via `npnf209.pdf`, and Vincent via `npnf211.pdf`.
- Verification: syntax compile PASS; pytest PASS (`27` tests); audit rerun PASS with `0` field writes; source-spec validation PASS (`6` specs); validator PASS (`147` manifests, `531` JSONL rows, `4080` Markdown files, `0` errors/warnings); content QA PASS (`0` errors, `3` warnings); summary PASS (`147` manifests / `128` candidates / `123` download rows); export dry-run PASS (`4296` files / `597` raw inventory rows / raw excluded); hard-prohibition audit PASS (`0` raw-like members, `0` forbidden members, `0` included raw inventory rows); QA gate `G004-BACKLOG-AUDIT` PASS with warning delta `0`.
- No downloads, embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, split-repo creation, or semantic/retrieval chunking was performed.

## 2026-05-26 — G005 candidate backlog replenishment

- Added `patristics/scripts/expand_candidate_backlog_g005.py` as an idempotent candidate-only replenishment helper for the next source-spec waves.
- Added 47 candidate rows (`CAND-0129`–`CAND-0175`) without downloading or ingesting source bodies, bringing total candidates to 175.
- Replenishment clusters: 12 local source-depth candidates for Maximus, Evagrius, Isaac, Climacus, Desert Fathers, Philokalia, and Didache alignment; 13 public-domain source-spec candidates; 12 received-text backlog candidates; and 10 liturgical/hymnographic/source-lookup candidates.
- Live access checks covered 29 unique URLs with 0 retained failures after replacing stale Macarius, Desert Fathers, Synodikon, and Great Canon lookup URLs.
- Rebuilt ledgers: `patristics/source_manifest.jsonl` 285 rows / 146 candidates; `received_texts/source_manifest.jsonl` 37 rows / 29 candidates.
- Verification: syntax compile PASS; pytest PASS (`28` tests); source-spec validation PASS (`6` specs); validator PASS (`147` manifests, `625` JSONL rows, `4081` Markdown files, `0` errors/warnings); content QA PASS (`0` errors, `3` warnings); summary PASS (`147` manifests / `175` candidates / `123` download rows); export dry-run PASS (`4298` files / `597` raw inventory rows / raw excluded); hard-prohibition audit PASS (`0` raw-like members, `0` forbidden members, `0` included raw inventory rows); QA gate `G005-CANDIDATE-REPLENISHMENT` PASS with warning delta `0`.
- No downloads, embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, split-repo creation, or semantic/retrieval chunking was performed.

## 2026-05-26 — G006 source-spec wave A declarations

- Added three repeatable source specs for 15 G004 `ready_source_spec` candidates: ANF II Clement/Theophilus, ANF V Hippolytus/Cyprian, and ANF VI Methodius/Alexandrian minor writers.
- Saved declaration summary in `patristics/SOURCE_SPEC_WAVE_A_G006.md` and list outputs under `.omx/ultragoal/g006-list-*.json`.
- List-only proof selected 1024 pages across 15 works: 291 pages from ANF II, 545 from ANF V, and 188 from ANF VI.
- These are declarations only for G007/later execution review; no campaign execution, source-body download, cleaned-text write, manifest promotion, or candidate acceptance was performed.
- Verification: syntax compile PASS; pytest PASS (`29` tests); source-spec validation PASS (`9` specs including 3 G006 declarations); list-only proof PASS (`3` campaigns / `15` works / `1024` selected pages); validator PASS (`147` manifests, `625` JSONL rows, `4082` Markdown files, `0` errors/warnings); content QA PASS (`0` errors, `3` warnings); summary PASS (`175` candidates / `123` download rows); export dry-run PASS (`4302` files / `597` raw inventory rows / raw excluded); hard-prohibition audit PASS (`0` raw-like members, `0` forbidden members, `0` included raw inventory rows); QA gate `G006-SOURCE-SPEC-WAVE-A` PASS with warning delta `0`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, split-repo creation, or semantic/retrieval chunking was performed.

## 2026-05-26 — G007 source-spec wave A execution and checkpoint bundles

- Executed the three clean G006 Wave A source-spec campaigns: ANF II Clement/Theophilus, ANF V Hippolytus/Cyprian, and ANF VI Methodius/Alexandrian minor writers.
- Added 15 new manifested patristic works, 969 primary chapter files after the Stromata editorial-note repair, 15 download-log rows, and updated 15 candidate rows to `accepted_manifested`.
- Moved 9 broad-selector `The Stromata` editorial/source appendix chapters into `notes.md`, refreshed hashes, and refined the CAND-0089 source selector so future reruns exclude those appendix pages.
- Wrote checkpoint bundles for all three campaigns under `.omx/ultragoal/checkpoints/g007-wave-a-*`, each with candidate rows, download rows, source-manifest rows, manifest evidence, QA gate, validator output, summary, and bundle report.
- Added durable execution report `patristics/SOURCE_SPEC_WAVE_A_G007_EXECUTION.md`.
- Retained one new `tiny_body` QA warning for `patristics/cyprian-of-carthage/treatises/chapters/chapter_186.md`, a source-visible short proof-text section that should not be padded or hidden.
- Verification: syntax compile PASS; pytest PASS (`29` tests); source-spec validation PASS (`9` specs); validator PASS (`162` manifests, `655` JSONL rows, `5057` Markdown files, `0` errors/warnings); content QA PASS (`0` errors, `4` warnings); summary PASS (`162` manifests / `175` candidates / `138` download rows); export dry-run PASS (`5292` files / `612` raw inventory rows / raw excluded); hard-prohibition audit PASS (`0` raw-like members, `0` forbidden members, `0` included raw inventory rows); QA gate `G007-WAVE-A-EXECUTION` PASS with warning delta `+1` from the retained tiny-body section.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, split-repo creation, canon promotion, or semantic/retrieval chunking was performed.

## 2026-05-26 — G008 local priority raw inventory audit

- Added `patristics/scripts/audit_local_priority_raw_g008.py` as an inventory-only mapper for Philokalia, Desert Fathers, John Climacus, Isaac the Syrian, Maximus the Confessor, and Evagrius Ponticus.
- Wrote `patristics/LOCAL_PRIORITY_RAW_INVENTORY_G008.md` and `.omx/ultragoal/g008-local-priority-raw-inventory.json` with checksums, manifest/candidate/source-depth mappings, cleanup classifications, and next-action queues.
- Inventory evidence: 787 unique existing local files mapped; 0 missing raw references; 0 manifest checksum/byte mismatches; all six priority groups classified `ready_for_local_first_source_specs_or_source_depth_review`.
- Group highlights: Philokalia 58 manifested work mappings / 7 local source files; Desert Fathers 1 manifested work / 12 local files; John Climacus 1 manifested work / 2 local files; Isaac 1 manifested work / 3 local files; Maximus 12 manifested work mappings / 738 local files; Evagrius 14 manifested work mappings / 39 local files.
- Added regression coverage proving the G008 mapper joins candidate rows, manifests, source-depth anchors, local files, checksums, and markdown reporting without absolute path leaks.
- No downloads, embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, split-repo creation, canon promotion, or semantic/retrieval chunking was performed.

## 2026-05-26 — G009 source-spec wave B local-first declarations

- Added three list-only local-first/source-depth source specs: `g009-wave-b-maximus-local-source-depth.yaml`, `g009-wave-b-evagrius-local-source-depth.yaml`, and `g009-wave-b-ascetical-collection-local-source-depth.yaml`.
- Coverage: 11 priority candidates (`CAND-0129`–`CAND-0139`) across Maximus, Evagrius, John Climacus, Isaac the Syrian, Desert Fathers, and Philokalia; 15 selected source landing/page entries; 41 `.local/` raw sidecar references.
- Added `patristics/SOURCE_SPEC_WAVE_B_G009.md` and source-spec README/runbook pointers; declarations are explicitly list-only until later reviewed G010–G013 execution.
- Verification so far: each G009 spec validates and lists successfully; source-spec/template validation PASS for 15 YAML files; patristics archive-pipeline tests PASS (`27 passed`).
- No campaign execution, downloads, cleaned-text writes, manifest promotion, embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion, split-repo creation, canon promotion, or semantic/retrieval chunking was performed.

G014 result:

- Added three G014 received-text source specs for CCEL ANF I, ANF II, and ANF VII.
- Executed clean listed selectors for five received-text works: Shepherd of Hermas, Martyrdom of Polycarp, Epistle to Diognetus, Fragments of Papias, and Apostolic Constitutions.
- Promoted 107 primary chapters under `received_texts/`, advanced five candidates (`CAND-0154`–`CAND-0158`) to `accepted_manifested`, and added five raw-manifest download-log rows under `.local/patristics_raw/`.
- Moved one Apostolic Constitutions ANF general notice from `chapter_029.md` to `notes.md`; manifest hashes and cleanup operations were refreshed.
- Current counts after ledger rebuild: 167 manifests, 175 candidate rows, 184 download-log rows, 300 patristics source-manifest rows, 42 received-text source-manifest rows, 0 content QA errors / 4 retained warnings.

Next queued story: G015 source-depth anchors wave II.

## 2026-05-26 — G015–G021 source-depth, QA, checkpoint, export, split, and handoff consolidation

- G015 added 14 source-page-set anchors without source-body ingestion, raising `patristics/source_depth_anchors.jsonl` to 27 rows; updated 14 manifests, candidate rows, and `patristics/SOURCE_DEPTH_ANCHORS.md`.
- G016 reduced retained content-QA warnings from 4 to 2 with fixture-backed section-marker precision; retained Gregory `huge_file` and Cyprian `tiny_body` as evidence-backed warnings.
- G017 audited 37 helper scripts in `patristics/scripts/`, categorized durable core/backlog/source-depth/cleanup/historical-one-off surfaces, and marked zero scripts safe to delete without replay proof.
- G018 hardened `write_campaign_checkpoint.py` with bundle self-audit, added `audit_campaign_checkpoints_g018.py`, generated a self-audit smoke bundle, and audited 13/13 checkpoint bundles PASS with 0 errors.
- G019 created `.local/patristics_exports/g019-clean-room.tar.gz`, audited 5434 tar members with 0 raw-like/forbidden/unsafe/link members, unpacked to `.local/patristics_export_scratch/g019-clean-room`, and passed scratch validation/content QA/summary/export audits with 624 raw references externalized through `EXPORT_INVENTORY.json`.
- G020 refreshed split-readiness docs: status is `export/import split-ready, migration deferred`; no split repo was created. Remaining blockers are G022 final gate, human split-mechanism decision, consumer import receipt/rollback, and future governed downstream-ingestion authorization.
- G021 refreshed README, archive plan, runbook, final handoff, progress, source-spec docs, campaign checkpoint docs, clean-room docs, and split-readiness handoff for the final G022 gate.
- Current verification baseline: source-spec validation PASS for 15 specs; structural validator PASS (`167` manifests, `706` JSONL rows, `5181` Markdown files, `0` errors/warnings); QA gate PASS (`0` errors, `2` warnings, `warning_delta=0`); summary PASS (`175` candidates, `184` download rows, `0` missing cleaned files); export hard audit PASS (`5435` files, raw excluded, `0` raw-like/forbidden members).
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream wiring, source-text ingestion beyond approved archive-prep campaigns, split-repo creation, canon promotion, or semantic/retrieval chunking was performed.

Next queued story: G022 final verification, ai-slop-cleaner, verification again, code-review, and aggregate completion only if review is clean.
