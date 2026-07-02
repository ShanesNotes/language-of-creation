# G009 Source-Spec Wave B Local-First Declarations

Generated: 2026-05-26T04:49:00Z

Archive-prep only: declarations/list proofs only; no campaign execution, downloads, cleaned-text writes, manifest promotion, embeddings, graph integration, DuckDB import, R1 extraction, retrieval wiring, semantic/retrieval chunking, canon promotion, or split-repo creation.

## Summary

- Source specs added: 3
- Priority works/clusters declared: 11
- List-proof selected pages/landing entries: 15
- Local raw sidecar references declared: 41
- All declarations are `source_depth_or_local_sidecar_review` and explicitly list-only until later reviewed execution.

## Declarations

| Spec | Campaign | Works | Listed pages | Raw sidecars | Scope |
|---|---|---:|---:|---:|---|
| `patristics/source_specs/g009-wave-b-ascetical-collection-local-source-depth.yaml` | `G009-WAVE-B-ASCETICAL-COLLECTION-LOCAL-SOURCE-DEPTH` | 4 | 8 | 23 | Desert Fathers, Isaac the Syrian, John Climacus, Philokalia authors |
| `patristics/source_specs/g009-wave-b-evagrius-local-source-depth.yaml` | `G009-WAVE-B-EVAGRIUS-LOCAL-SOURCE-DEPTH` | 3 | 3 | 6 | Evagrius Ponticus |
| `patristics/source_specs/g009-wave-b-maximus-local-source-depth.yaml` | `G009-WAVE-B-MAXIMUS-LOCAL-SOURCE-DEPTH` | 4 | 4 | 12 | Maximus the Confessor |

## G009 Wave B ascetical and collection local source-depth declarations

- Campaign id: `G009-WAVE-B-ASCETICAL-COLLECTION-LOCAL-SOURCE-DEPTH`
- Declaration mode: `source_depth_or_local_sidecar_review`
- Execution policy: list_only_for_G009; do_not_run_as_cleanup_campaign_without a later story-specific review because most targets already have manifests

| Candidate | Work | Target dir | Raw sidecars | Listed pages |
|---|---|---|---:|---:|
| `CAND-0137` | Ladder of Divine Ascent source-depth and step-boundary review | `patristics/john-climacus/ladder-of-divine-ascent` | 2 | 1 |
| `CAND-0136` | Mystic Treatises source-depth and caveat review | `patristics/isaac-the-syrian/mystic-treatises` | 3 | 1 |
| `CAND-0138` | Alphabetical Sayings Ldysinger source alignment | `patristics/desert-fathers/sayings-alphabetical-collection` | 11 | 5 |
| `CAND-0139` | Philokalia anthology volume-level source map | `patristics/philokalia-authors/philokalia-anthology-source-map` | 7 | 1 |

## G009 Wave B Evagrius local source-depth declarations

- Campaign id: `G009-WAVE-B-EVAGRIUS-LOCAL-SOURCE-DEPTH`
- Declaration mode: `source_depth_or_local_sidecar_review`
- Execution policy: list_only_for_G009; do_not_run_as_cleanup_campaign_without a later story-specific review because most targets already have manifests

| Candidate | Work | Target dir | Raw sidecars | Listed pages |
|---|---|---|---:|---:|
| `CAND-0133` | De oratione original-language alignment | `patristics/evagrius-ponticus/de-oratione` | 2 | 1 |
| `CAND-0134` | De octo spiritibus malitiae source-depth alignment | `patristics/evagrius-ponticus/de-octo-spiritibus-malitiae` | 2 | 1 |
| `CAND-0135` | Rerum monachalium rationes source-depth alignment | `patristics/evagrius-ponticus/rerum-monachalium-rationes` | 2 | 1 |

## G009 Wave B Maximus local source-depth declarations

- Campaign id: `G009-WAVE-B-MAXIMUS-LOCAL-SOURCE-DEPTH`
- Declaration mode: `source_depth_or_local_sidecar_review`
- Execution policy: list_only_for_G009; do_not_run_as_cleanup_campaign_without a later story-specific review because most targets already have manifests

| Candidate | Work | Target dir | Raw sidecars | Listed pages |
|---|---|---|---:|---:|
| `CAND-0129` | Ambigua / Difficult Passages source-depth alignment | `patristics/maximus-the-confessor/ambiguorum-liber-de-variis-difficilibus-locis` | 3 | 1 |
| `CAND-0130` | Mystagogia source-depth alignment | `patristics/maximus-the-confessor/mystagogia` | 3 | 1 |
| `CAND-0131` | Disputation with Pyrrhus source-depth alignment | `patristics/maximus-the-confessor/disputatio-cum-pyrrho` | 3 | 1 |
| `CAND-0132` | Epistles source-depth alignment | `patristics/maximus-the-confessor/epistolae` | 3 | 1 |

## Verification

- `run_source_campaign.py --validate-only`: PASS for each G009 spec.
- `run_source_campaign.py --list`: PASS; list outputs saved under `.omx/ultragoal/g009-list-g009-wave-b-*.json`.
- `tests/test_patristics_archive_pipeline.py`: PASS with fixture coverage for G009 declarations.
- Full source-spec/template validation: PASS for 15 YAML files.
