# Patristics Content QA Report

Generated: 2026-07-02T15:52:37Z

Archive-prep only: this report does not perform embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.

## Summary

| Metric | Count |
|---|---:|
| `manifests` | 167 |
| `primary_markdown_files` | 4966 |
| `notes_files` | 167 |
| `body_chars` | 41170183 |
| `manifest_hashes_checked` | 5135 |
| `manifest_sha256_mismatches` | 0 |
| `duplicate_body_groups` | 0 |
| `near_duplicate_body_groups` | 0 |
| `errors` | 0 |
| `warnings` | 1 |

Result: **PASS**

## Checks Covered

- empty or heading-only primary text bodies
- suspiciously tiny or huge primary files
- exact normalized duplicate body groups
- conservative near-duplicate body groups with matching source-visible anchors
- source-site chrome and page-marker residue
- footnote/editor/translator note-boundary leakage
- translation/original-language script-ratio anomalies
- raw `.local/` path and absolute local path leakage in Markdown
- manifest cleaned-file existence and SHA-256 consistency

## Breakdowns

### language_text

| Value | Count |
|---|---:|
| `en` | 150 |
| `grc` | 17 |

### rights_status

| Value | Count |
|---|---:|
| `cleared_public_domain` | 90 |
| `user_rights_approved` | 77 |

### file_layout

| Value | Count |
|---|---:|
| `chapters` | 98 |
| `single` | 69 |

## Size Extremes

### Largest primary files

| Body chars | Path |
|---:|---|
| 330128 | `patristics/gregory-of-nyssa/answer-to-eunomius-second-book/chapters/chapter_002.md` |
| 226493 | `patristics/maximus-the-confessor/opuscula-theologica-et-polemica/text.md` |
| 179003 | `patristics/gregory-palamas/philokalia-topics-of-natural-and-theological-science-and-moral-ascetic-life-150-texts/text.md` |
| 175672 | `patristics/gregory-of-nyssa/on-the-soul-and-resurrection/chapters/chapter_001.md` |
| 167638 | `patristics/peter-of-damaskos/philokalia-book-ii-twenty-four-discourses/text.md` |
| 153965 | `patristics/evagrius-ponticus/tractatus-ad-eulogium/text.md` |
| 148907 | `patristics/cyril-of-alexandria/that-christ-is-one/chapters/chapter_001-that-christ-is-one.md` |
| 144087 | `patristics/maximus-the-confessor/philokalia-four-hundred-texts-on-love/text.md` |
| 139625 | `patristics/gregory-nazianzen/select-orations-beyond-the-theological-orations/chapters/chapter_019.md` |
| 126937 | `patristics/neilos-the-ascetic/philokalia-ascetic-discourse/text.md` |
| 124548 | `patristics/evagrius-ponticus/de-malignis-cogitationibus/text.md` |
| 123512 | `patristics/maximus-the-confessor/philokalia-two-hundred-texts-on-theology-and-the-incarnate-dispensation/text.md` |
| 116295 | `patristics/gregory-nazianzen/select-orations-beyond-the-theological-orations/chapters/chapter_003.md` |
| 110164 | `patristics/diadochos-of-photiki/philokalia-on-spiritual-knowledge-and-discrimination-100-texts/text.md` |
| 105723 | `patristics/john-chrysostom/homilies-on-statues/chapters/chapter_009.md` |
| 104249 | `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_017_pi.md` |
| 104155 | `patristics/gregory-of-sinai/philokalia-on-commandments-doctrines-warnings-promises-thoughts-passions-virtues-stillness-prayer-137-texts/text.md` |
| 101851 | `patristics/clement-of-alexandria/stromata/chapters/chapter_018.md` |
| 99934 | `patristics/ephrem-the-syrian/select-works-hymns/chapters/chapter_094.md` |
| 96577 | `patristics/symeon-the-new-theologian/philokalia-153-practical-and-theological-texts/text.md` |

### Tiny primary files (<80 chars)

None.

## Findings

| Severity | Check | Path | Message |
|---|---|---|---|
| `warning` | `huge_file` | `patristics/gregory-of-nyssa/answer-to-eunomius-second-book/chapters/chapter_002.md` | primary file is unusually large (330128 body chars) |

## Next QA Actions

1. Treat this as the baseline content-level QA gate for future source-expansion waves.
2. Before each broad expansion checkpoint, run this scanner plus `validate_patristics.py` and compare finding deltas.
3. Convert persistent false-positive warning classes into allowlisted or more precise checks only after source spot checks justify it.

