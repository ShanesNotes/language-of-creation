# G013 Maximus/Evagrius Deepening Wave

Generated: 2026-05-26T05:36:40Z

Archive-prep only: no source-body ingestion, embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, semantic/retrieval chunking, canon promotion, or split-repo creation.

## Summary

- Source specs reviewed: 2 (`g009-wave-b-maximus-local-source-depth.yaml`, `g009-wave-b-evagrius-local-source-depth.yaml`).
- Works reviewed: 7.
- Source-edition anchors recorded: 7.
- Local raw sidecars verified: 18 / 18.
- Quality pass: yes.

## Work audit

| Candidate | Work | Manifest | Layout | Primary files | Raw files | G010 mapping | Segmentation review | Anchor | Quality |
|---|---|---|---|---:|---:|---|---|---|---|
| `CAND-0129` | Ambigua / Difficult Passages source-depth alignment | `patristics/maximus-the-confessor/ambiguorum-liber-de-variis-difficilibus-locis/manifest.yaml` | chapters | 68 | 3 | yes | segmented_source_visible_anchor_groups_attested | `G013-SD-MAXIMUS-AMBIGUA-PG91-GM` | pass |
| `CAND-0130` | Mystagogia source-depth alignment | `patristics/maximus-the-confessor/mystagogia/manifest.yaml` | single | 1 | 3 | yes | single_file_original_language_text_boundary_review_ready | `G013-SD-MAXIMUS-MYSTAGOGIA-PG91-GM` | pass |
| `CAND-0131` | Disputation with Pyrrhus source-depth alignment | `patristics/maximus-the-confessor/disputatio-cum-pyrrho/manifest.yaml` | single | 1 | 3 | yes | single_file_original_language_text_boundary_review_ready | `G013-SD-MAXIMUS-PYRRHO-PG91-GM` | pass |
| `CAND-0132` | Epistles source-depth alignment | `patristics/maximus-the-confessor/epistolae/manifest.yaml` | chapters | 47 | 3 | yes | segmented_source_visible_anchor_groups_attested | `G013-SD-MAXIMUS-EPISTOLAE-PG91-GM` | pass |
| `CAND-0133` | De oratione original-language alignment | `patristics/evagrius-ponticus/de-oratione/manifest.yaml` | single | 1 | 2 | yes | short_single_file_dco_text_no_segmentation_required_now | `G013-SD-EVAGRIUS-DE-ORATIONE-DCO-MGR` | pass |
| `CAND-0134` | De octo spiritibus malitiae source-depth alignment | `patristics/evagrius-ponticus/de-octo-spiritibus-malitiae/manifest.yaml` | single | 1 | 2 | yes | short_single_file_dco_text_no_segmentation_required_now | `G013-SD-EVAGRIUS-OCTO-SPIRITIBUS-DCO-MGR` | pass |
| `CAND-0135` | Rerum monachalium rationes source-depth alignment | `patristics/evagrius-ponticus/rerum-monachalium-rationes/manifest.yaml` | single | 1 | 2 | yes | short_single_file_dco_text_no_segmentation_required_now | `G013-SD-EVAGRIUS-RERUM-MONACHALIUM-DCO-MGR` | pass |

## Caveats and next actions

### CAND-0129 — Ambigua / Difficult Passages source-depth alignment

- Body chars: 490818; source-visible anchors: 680; source-note-like body lines: 1.
- Caveat: Tier A Maximus source-depth provenance: PG91/DCO/CatholicLibrary sidecars verified; later spotproof required before any body-level source alignment change.
- Next action: spotproof PG91 anchor ranges only if later body-level cleanup is requested

### CAND-0130 — Mystagogia source-depth alignment

- Body chars: 73753; source-visible anchors: 129; source-note-like body lines: 1.
- Caveat: Tier A Maximus source-depth provenance: PG91/DCO/CatholicLibrary sidecars verified; later spotproof required before any body-level source alignment change.
- Next action: later source-visible section split may improve navigation; do not semantic-chunk in archive-prep

### CAND-0131 — Disputation with Pyrrhus source-depth alignment

- Body chars: 86631; source-visible anchors: 287; source-note-like body lines: 1.
- Caveat: Tier A Maximus source-depth provenance: PG91/DCO/CatholicLibrary sidecars verified; later spotproof required before any body-level source alignment change.
- Next action: later source-visible section split may improve navigation; do not semantic-chunk in archive-prep

### CAND-0132 — Epistles source-depth alignment

- Body chars: 353073; source-visible anchors: 469; source-note-like body lines: 1.
- Caveat: Tier A Maximus source-depth provenance: PG91/DCO/CatholicLibrary sidecars verified; later spotproof required before any body-level source alignment change.
- Next action: spotproof PG91 anchor ranges only if later body-level cleanup is requested

### CAND-0133 — De oratione original-language alignment

- Body chars: 92062; source-visible anchors: 573; source-note-like body lines: 0.
- Caveat: Tier B/traditional Orthodox-reception caveat retained; DCO Greek sidecars are source-depth provenance only and not a downstream-ready body alignment.
- Next action: retain Orthodox-reception caveat; spotproof DCO PDF/TXT line boundaries before any downstream use

### CAND-0134 — De octo spiritibus malitiae source-depth alignment

- Body chars: 65329; source-visible anchors: 302; source-note-like body lines: 0.
- Caveat: Tier B/traditional Orthodox-reception caveat retained; DCO Greek sidecars are source-depth provenance only and not a downstream-ready body alignment.
- Next action: retain Orthodox-reception caveat; spotproof DCO PDF/TXT line boundaries before any downstream use

### CAND-0135 — Rerum monachalium rationes source-depth alignment

- Body chars: 45590; source-visible anchors: 190; source-note-like body lines: 0.
- Caveat: Tier B/traditional Orthodox-reception caveat retained; DCO Greek sidecars are source-depth provenance only and not a downstream-ready body alignment.
- Next action: retain Orthodox-reception caveat; spotproof DCO PDF/TXT line boundaries before any downstream use

