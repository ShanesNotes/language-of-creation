# G016 QA Warning Review

Goal: compare warning classes against the current baseline, reduce only proven false positives with fixture coverage, and retain warnings where source-visible repair is not justified.

## Result

- Baseline warnings before G016: 4 (huge_file, note_boundary:short_bracket_footnote, tiny_body).
- Warnings after G016 classifier precision: 2 (huge_file, tiny_body).
- QA precision gate warning delta: -2.
- Body text changed: no.
- Raw/source ingestion performed: no.

## Warning decisions

| Warning | Decision | Evidence |
|---|---|---|
| `note_boundary:short_bracket_footnote` on Chrysostom chapters 42 and 71 | Cleared by classifier precision, not body edits | The flagged lines are NPNF source-visible section markers such as `[2.] Ver. 3`, `[7] And besides`, and `[5.] “What then...`; fixture coverage now preserves actual `[1]` note warnings while suppressing section markers. |
| `huge_file` on Gregory of Nyssa, Answer to Eunomius Second Book chapter_002 | Retained | The current file has no Markdown/source-visible internal heading markers suitable for a safe split; splitting by paragraph count would be semantic chunking, so no split was performed. |
| `tiny_body` on Cyprian Treatises chapter_186 | Retained | The source-visible chapter is a short numbered proof text (`104. That we must not lie.` plus one Proverbs citation); padding or deleting would hide a valid source boundary. |

## Files and evidence

- Classifier precision: `patristics/scripts/qa_patristics_content.py`.
- Regression fixture: `tests/test_patristics_archive_pipeline.py::test_content_qa_classifies_source_chrome_and_note_boundary`.
- Before/current baseline: `patristics/content_qa_report.json` before the official refresh.
- After precision scan: `.omx/ultragoal/g016-content-qa-after-precision.json` / `.md`.
- Comparison gate: `.omx/ultragoal/g016-qa-precision-vs-g015.json` / `.md`.

## Remaining retained warnings

- `huge_file` — `patristics/gregory-of-nyssa/answer-to-eunomius-second-book/chapters/chapter_002.md` — primary file is unusually large (330085 body chars)
- `tiny_body` — `patristics/cyprian-of-carthage/treatises/chapters/chapter_186.md` — primary body is very small (71 chars)
