# Huge-file Segmentation Policy — G005

Recorded: 2026-05-25

## Scope

This policy covers the six retained `huge_file` warnings in the current patristics content QA report. It defines when segmentation is safe, how G006 should perform it, and how to prove content preservation. This is archive-prep structure only; it is not semantic chunking and must not trigger embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, retrieval wiring, or downstream ingestion.

## Baseline

Current content QA after G004:

- 0 errors.
- 8 retained warnings.
- Remaining warning classes: 6 `huge_file`, 2 `note_boundary:short_bracket_footnote`.
- Huge-file baseline artifact: `.omx/ultragoal/g005-huge-file-baseline.json`.

## G006 outcome

Recorded: 2026-05-25T00:51:54Z

G006 applied this policy to the five safe source-anchor candidates and deferred Gregory of Nyssa because no source-visible internal split boundary has been proven for the oversized chapter.

Outcome artifacts:

- `.omx/ultragoal/g006-segmentation-dry-run.json`
- `.omx/ultragoal/g006-segmentation.json`
- `.omx/ultragoal/g006-segmentation-summary.md`
- `.omx/ultragoal/g006-qa-gate.md`

Result:

- Segmented five reviewed huge files into 435 `chapters/section_###.md` files.
- Preserved normalized primary wording for every segmented work.
- Refreshed `file_layout`, `cleaned_files`, manifest hashes, and `content_qa.g006_huge_file_segmentation` metadata.
- Rebuilt source manifests from authoritative `manifest.yaml` files.
- Reduced retained `huge_file` warnings from 6 to 1; the remaining huge warning is `patristics/gregory-of-nyssa/answer-to-eunomius-second-book/chapters/chapter_002.md`.
- Current content QA: 0 errors, 3 retained warnings (1 `huge_file`, 2 `note_boundary:short_bracket_footnote`).
- Current structural validation: PASS with 142 manifests, 419 JSONL rows, 4058 Markdown files, 0 errors/warnings.

Segmented works:

| Work | Segments | Source-visible anchors | Body chars before / after | Content preserved |
|---|---:|---:|---:|---|
| Maximus, *Ambiguorum Liber* | 68 | 680 | 490885 / 490885 | yes |
| Maximus, *Epistolae* | 47 | 469 | 353119 / 353119 | yes |
| Maximus, *Loci Communes* | 222 | 2214 | 307922 / 307922 | yes |
| Maximus, Philokalia *Various Texts on Theology, the Divine Economy, and Virtue and Vice* | 64 | 637 | 298301 / 298301 | yes |
| Peter of Damaskos, Philokalia *Book I: A Treasury of Divine Knowledge* | 34 | 338 | 325564 / 325564 | yes |

Note: the implemented splitter uses deterministic source-visible `[000NN]` anchor ranges. This is archive file-layout hygiene only and must not be treated as semantic/retrieval chunking.

## Segmentation principles

1. **Source-visible boundaries only.** Split only at headings, numbered source anchors, PG/volume/page markers, work/subwork titles, century headings, letter headings, or other boundaries already visible in the cleaned text/source. Do not invent thematic sections.
2. **Manifest-stable layout.** For works currently in `text.md`, migrate to `file_layout: chapters` and write `chapters/section_###.md` or `chapters/chapter_###.md`; update every `cleaned_files` entry and hash.
3. **No content loss.** Before and after segmentation, compare normalized primary-body content with frontmatter/headings/link targets stripped. A G006 artifact must record equality or a reviewed explanation for source-visible heading normalization.
4. **Notes stay notes.** Do not mix translator/editor/source notes into primary segments. If segmentation exposes apparatus, move it to `notes.md` only under a separate reviewed rule.
5. **Raw remains local.** Large scans/source files remain under `.local/`; manifests keep checksums and provenance only.
6. **No ingestion semantics.** Segmentation is for file hygiene, reviewability, and manifest stability. It is not retrieval chunking and must not create embedding/chunk/graph artifacts.
7. **Stable numbering.** Segment file names must be deterministic and preserve source order. Prefer zero-padded sequence numbers and include source-visible titles in frontmatter.

## Required G006 verification

For every segmented work, G006 must record:

- original primary file path and SHA-256;
- original normalized body character count;
- new segment file list and SHA-256 values;
- concatenated normalized body character count;
- content-preservation result;
- manifest diff summary;
- QA result showing the huge warning is gone or intentionally retained;
- `validate_patristics.py` PASS;
- `run_archive_qa_gate.py` PASS.

## Six-work decision matrix

| Work | Current path | Body chars / anchors | Decision | Boundary rule for G006 | Risk | Notes |
|---|---|---:|---|---|---|---|
| Gregory of Nyssa, *Answer to Eunomius' Second Book* | `patristics/gregory-of-nyssa/answer-to-eunomius-second-book/chapters/chapter_002.md` | 330085 / 0 `[000NN]` anchors | **Defer automatic split** | Do not split in G006 unless a source-visible internal division is found in the CCEL/source page. Paragraph-count slicing would be artificial. | High | The file has one source chapter heading and long paragraphs. Keep as retained huge warning or manually source-check first. |
| Maximus, *Ambiguorum Liber* | `patristics/maximus-the-confessor/ambiguorum-liber-de-variis-difficilibus-locis/text.md` | 490885 / 99 anchors | **Safe to split** | Split at source-visible `[000NN]` anchors, preserving PG column markers inside each segment. Use deterministic `chapters/section_###.md`. | Medium | Greek source text recovered from PG91 HTML. Anchor order provides stable source boundaries. |
| Maximus, *Epistolae* | `patristics/maximus-the-confessor/epistolae/text.md` | 353119 / 99 anchors | **Safe with letter-aware grouping** | Split at source-visible letter/opening anchors. Prefer letter-level groupings when a `[000NN]` line opens a new epistle/title; otherwise group consecutive anchors without inventing themes. | Medium | Avoid 99 tiny fragments if letter boundaries are visible; preserve PG markers. |
| Maximus, *Loci Communes* | `patristics/maximus-the-confessor/loci-communes-seu-sermones-perelecta/text.md` | 307922 / 99 anchors | **Safe with anthology-heading grouping** | Split at source-visible anthology headings and numbered anchors. Use anchor ranges when headings are sparse; never split inside a quoted fragment. | Medium | Anthology structure is source-visible but dense; G006 should emit an audit of start anchors. |
| Maximus, Philokalia *Various Texts on Theology, the Divine Economy, and Virtue and Vice* | `patristics/maximus-the-confessor/philokalia-various-texts-on-theology-divine-economy-and-virtue-and-vice/text.md` | 298301 / 99 anchors | **Safe to split by century** | Split by source-visible century sections (`First Century`, `Second Century`, etc.), ignoring repeated page-header echoes when they occur mid-century. | Low | This is already a Philokalia segment; century-level files should be stable and reviewable. |
| Peter of Damaskos, Philokalia *Book I: A Treasury of Divine Knowledge* | `patristics/peter-of-damaskos/philokalia-book-i-a-treasury-of-divine-knowledge/text.md` | 325564 / 99 anchors | **Safe with treatise-heading grouping** | Split at source-visible treatise/subsection headings such as `Introduction`, `The Seven Forms of Bodily Discipline`, and later major headings. Group anchor ranges under those headings. | Medium | Prefer major headings over 99 anchor files to keep the work readable. |

## G006 execution order

1. Build a reusable segmentation utility with dry-run, content-preservation audit, and manifest refresh support.
2. Add fixtures for anchor splitting, heading grouping, repeated page-header suppression, manifest hash refresh, and content-preservation comparison.
3. Segment the two low/medium-risk Philokalia works first: Maximus century-level and Peter major-heading grouping.
4. Segment PG91 Maximus works next using source-visible anchors or letter/anthology groupings.
5. Defer Gregory of Nyssa unless a source-visible split boundary is proven.
6. Rebuild ledgers, run content QA, run the archive QA gate, and update this policy with actual outcomes.
