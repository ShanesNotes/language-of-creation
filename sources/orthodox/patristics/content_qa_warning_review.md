# Content QA Warning Review — G006

Recorded: 2026-05-24

## Scope

Reviewed the retained content-QA findings from `patristics/content_qa_report.json` as part of the archive-prep phase. This pass is limited to cleaned local corpus files, manifests, and QA reports. It preserves the hard archive-prep prohibitions: no embeddings, no graph integration, no DuckDB import, no R1 extraction, no production retrieval registration, and no chunking.

## Result

- Starting retained findings: 65 warnings, 0 errors.
- Fixed/pruned findings: 38 warnings.
- Final retained findings: 27 warnings, 0 errors.
- Structural validation: PASS (`138` manifests, `400` JSONL rows, `3498` Markdown files, `0` errors, `0` warnings).

## Repairs completed

### Athanasius, *On the Incarnation*

Moved source apparatus out of primary chapter bodies and into `notes.md`:

- bracketed source footnotes and scripture-reference index blocks in chapters 1-9;
- CCEL/source footer material in the final chapter;
- manifest hashes and cleanup metadata refreshed.

Durable evidence: `patristics/athanasius-of-alexandria/on-the-incarnation/notes.md` now contains `G006 content QA note-boundary repair`.

### Tiny structural primary pages

Pruned 28 tiny primary files that were not substantive primary body text. Their exact source text was retained in work-level notes under `G006 tiny structural primary pages pruned`.

Affected works:

- `patristics/basil-the-great/letters-supplement/`
- `patristics/ephrem-the-syrian/select-works-hymns/`
- `patristics/gregory-nazianzen/select-letters/`
- `patristics/john-cassian/institutes-and-conferences/`

Disposition: these files were title shells, omission notices, or very short source-completeness markers. They belong in notes, not the primary chapter lane.

## Retained warnings and disposition

### `huge_file` — 6 warnings

Retained. These are valid large works or long sections and should not be split inside this G006 warning-review pass because segmentation is a separate editorial/architecture decision.

Representative retained paths:

- `patristics/gregory-of-nyssa/answer-to-eunomius-second-book/chapters/chapter_002.md`
- `patristics/maximus-the-confessor/ambiguorum-liber-de-variis-difficilibus-locis/text.md`
- `patristics/maximus-the-confessor/epistolae/text.md`
- `patristics/maximus-the-confessor/loci-communes-seu-sermones-perelecta/text.md`
- `patristics/maximus-the-confessor/philokalia-various-texts-on-theology-divine-economy-and-virtue-and-vice/text.md`
- `patristics/peter-of-damaskos/philokalia-book-i-a-treasury-of-divine-knowledge/text.md`

Next action: handle through a future segmentation pass with manifest-stable chaptering, not ad hoc deletion.

### `source_chrome:dco_chrome` — 19 warnings

Retained for now. The detector is catching Migne/Patrologia/source-edition citations and other edition apparatus markers. Some may eventually move to notes, but a safe pass needs source-specific rules so that source citations are not stripped from translated body text incorrectly.

Next action: create a DCO/Patrologia-specific notes-boundary rule with fixtures before modifying these bodies.

### `note_boundary:short_bracket_footnote` — 2 warnings

Retained as false positives after inspection. The remaining Chrysostom warnings are numbered body sections/paragraphs, not standalone source footnotes.

Retained paths:

- `patristics/john-chrysostom/homilies-on-romans-and-corinthians/chapters/chapter_042.md`
- `patristics/john-chrysostom/homilies-on-romans-and-corinthians/chapters/chapter_071.md`

## Verification

Commands run from repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/repair_content_qa_warnings.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/qa_patristics_content.py . --json-out patristics/content_qa_report.json --report patristics/content_qa_report.md
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py . > .omx/ultragoal/g006-validate-patristics.json
```

Final content QA counts:

- `primary_markdown_files`: 3343
- `body_chars`: 34310555
- `manifest_hashes_checked`: 3482
- `manifest_sha256_mismatches`: 0
- `warnings`: 27
- `errors`: 0

## G004 DCO/Patrologia repair addendum

Recorded: 2026-05-25T00:36:21Z

The follow-up G004 pass added fixture-backed DCO/Patrologia cleanup support and moved reviewed source-edition apparatus out of primary bodies into `notes.md`.

Artifacts:

- `patristics/DCO_PATROLOGIA_WARNING_REVIEW.md`
- `patristics/scripts/repair_dco_patrologia_warnings.py`
- `tests/test_patristics_archive_pipeline.py`
- `.omx/ultragoal/g004-dco-repair.json`

Result:

- Moved 26 reviewed DCO/Migne/Patrologia apparatus paragraphs from 19 primary files into work-level notes.
- Content QA warnings reduced from 27 to 8.
- Remaining warnings: 6 `huge_file`, 2 `note_boundary:short_bracket_footnote`.
- Structural validation remains PASS with 142 manifests, 419 JSONL rows, 3627 Markdown files, 0 errors/warnings.

The DCO/Patrologia warnings are no longer retained in the current content QA report.

## G006 huge-file segmentation addendum

Recorded: 2026-05-25T00:51:54Z

The next long-running Ultragoal run followed the `patristics/SEGMENTATION_POLICY.md` policy and applied manifest-stable, source-anchor segmentation to five reviewed huge-file warnings. This was archive file-layout hygiene only: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, retrieval wiring, semantic chunking, or downstream ingestion was performed.

Artifacts:

- `patristics/scripts/segment_huge_files.py`
- `.omx/ultragoal/g006-segmentation.json`
- `.omx/ultragoal/g006-segmentation-summary.md`
- `.omx/ultragoal/g006-qa-gate.md`

Result:

- Segmented 5 huge files into 435 `chapters/section_###.md` files.
- Verified normalized primary-body preservation for all segmented works.
- Refreshed manifests/hashes and rebuilt source manifests.
- Content QA warnings reduced from 8 to 3.
- Remaining warnings: 1 `huge_file`, 2 `note_boundary:short_bracket_footnote`.
- Structural validation remains PASS with 142 manifests, 419 JSONL rows, 4058 Markdown files, 0 errors/warnings.

The only retained huge-file warning is Gregory of Nyssa, *Answer to Eunomius' Second Book*, chapter 2. It remains deferred until a source-visible internal division is proven.
