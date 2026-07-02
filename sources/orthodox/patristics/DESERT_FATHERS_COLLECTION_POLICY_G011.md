# G011 Desert Fathers Collection Normalization Audit

Generated: 2026-05-26T05:16:50Z

Archive-prep only: no embeddings, graph integration, DuckDB import, R1 extraction, retrieval wiring, downstream ingestion, semantic/retrieval chunking, or source-body ingestion.

## Collection policy

- `collection_layout`: one collection directory with alphabet/prologue body chapter files
- `heading_policy`: chapter title as H1; abba/amma/name groups as H2 inside alphabet chapters
- `saying_policy`: numbered sayings remain paragraph-leading decimal markers in primary body
- `notes_policy`: publisher/editor/frontmatter/context stays in notes.md or editorial_headnotes.md
- `safe_cleanup_policy`: collapse only source-visible false page-break blanks that split a sentence; do not paraphrase or renumber sayings
- `hard_prohibitions_preserved`: True

## Structure summary

- Work dir: `patristics/desert-fathers/sayings-alphabetical-collection`
- Manifest: `patristics/desert-fathers/sayings-alphabetical-collection/manifest.yaml`
- Chapters: 25 (manifest source count: 25)
- Numbered sayings detected: 997
- Headings detected: 154
- Candidate false page-break blanks: 30

## Chapter inventory

| Chapter | Sayings | Headings | Candidate false blanks |
|---|---:|---:|---:|
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_001_prologue.md` | 0 | 1 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_002_alpha.md` | 153 | 17 | 4 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_003_beta.md` | 19 | 5 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_004_gamma.md` | 9 | 4 | 1 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_005_delta.md` | 13 | 4 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_006_epsilon.md` | 39 | 9 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_007_dzeta.md` | 13 | 3 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_008_eta.md` | 20 | 4 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_009_theta.md` | 52 | 8 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_010_iota.md` | 118 | 20 | 2 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_011_kappa.md` | 21 | 6 | 2 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_012_lambda.md` | 8 | 4 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_013_mu.md` | 93 | 11 | 9 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_014_nu.md` | 21 | 7 | 1 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_015_xi.md` | 5 | 2 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_016_omicron.md` | 4 | 3 | 1 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_017_pi.md` | 248 | 13 | 3 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_018_rho.md` | 5 | 4 | 2 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_019_sigma.md` | 117 | 12 | 4 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_020_tau.md` | 8 | 3 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_021_upsilon.md` | 8 | 2 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_022_phi.md` | 5 | 5 | 1 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_023_chi.md` | 2 | 3 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_024_psi.md` | 1 | 2 | 0 |
| `patristics/desert-fathers/sayings-alphabetical-collection/chapters/chapter_025_omega.md` | 15 | 2 | 0 |

## Safe slice normalization

- Target: `chapters/chapter_001_prologue.md`
- Dry run: `False`
- Changed: `True`
- False page-break blanks collapsed: 1
