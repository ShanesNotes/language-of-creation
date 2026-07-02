# Patristics Source Specs

Source specs move repeatable campaign declarations out of hardcoded Python tables while preserving `manifest.yaml` as the authoritative per-work record. For the full operator sequence around specs, ledgers, QA, and checkpoint bundles, see `patristics/OPERATIONS_RUNBOOK.md`.

A spec describes a campaign, its source adapter, its candidate/work metadata, and source-selection rules. Run specs with:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_source_campaign.py . --validate-only
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_source_campaign.py . --campaign-id <id> --list
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_source_campaign.py . --campaign-id <id>
```

Archive-prep prohibitions still apply: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or semantic/retrieval chunking.

## Adapters

- `direct_pages` / `public_html` — exact public HTML page list.
- `ccel_toc` — CCEL-style TOC page with `include_prefixes`, `exclude_prefixes`, optional `href_regex`, `title_regex`, and Roman-numeral sorting.
- `indexed_public_html` — generic public index/TOC selector using `toc_url`/`index_url`, prefix/regex/title filters, and optional numeric/Roman sorting.
- `wikisource_html` — Wikisource public pages, either exact `pages` or filtered `/wiki/...` index links.
- `gutenberg_html` — Project Gutenberg public HTML/reader pages, either exact `pages` or a single `html_url`.
- `tertullian_html` — Tertullian/Roger Pearse page sets, exact `pages` or filtered index links with numeric file sorting.
- `source_edition_html`, `dco_html`, `patrologia_html` — public source-edition/DCO/Patrologia HTML declarations, exact pages or filtered index links.

## Non-CCEL source selectors

Use the smallest selector that proves the page set without crawling broadly:

```yaml
source:
  toc_url: https://example.test/public-work/index.html
  href_regex: 'public-work/chapter_(\d+)\.html$'
  sort_numeric_regex: 'chapter_(\d+)'
  skip_aux: true
```

Allowed selector keys are `pages`, `direct_pages`, `html_url`, `page_url`, `url`, `toc_url`, and `index_url`. For indexed selectors, validation now requires either direct pages, a single direct URL, or a positive index selector (`include_prefixes`, `href_regex`, `title_regex`, or `select_all_links: true`). `select_all_links: true` should be reserved for tiny source pages that have been manually inspected.

Regex values (`href_regex`, `title_regex`, exclusion regexes, and `sort_numeric_regex`) are compiled during `--validate-only`; `sort_numeric_regex` must include a capture group because the adapter sorts on group 1.

## Local raw sidecars

Specs may declare local raw sidecars with `pdf_raw` or `pdf_raws` when a public/source-reviewed PDF or similar raw source is already cached locally:

```yaml
pdf_raws:
  - .local/patristics_raw/example/example-volume.pdf
  - .local/patristics_pending/example/example-appendix.pdf
```

Validation permits only `.local/patristics_raw/` and `.local/patristics_pending/` for these sidecars. Do not use `src.texts/` as a sidecar path; `src.texts/` remains only a committed source-inventory/provenance exception in manifests and clean-room export metadata.

## Required work fields

Each work inherits `defaults` and must define: `candidate_id`, `lane`, `adapter`, saint/work identity fields, authorship/genre/language fields, source URLs, rights/trust status, `target_dir`, and `source` selection data.

Raw source caches are written under `.local/patristics_raw/<campaign_id>/` and stay gitignored. Candidate ledgers and download logs record `source_spec`, `campaign_id`, and adapter evidence.

## Spec lifecycle

1. Add or update a `gNNN-*.yaml` file with stable candidate ids, lane-safe `target_dir` values, source metadata, and adapter-specific `source` selection data.
2. Run `run_source_campaign.py --validate-only` before any list or fetch.
3. Run `run_source_campaign.py --campaign-id <id> --list` to prove page selection without writing corpus outputs.
4. Only then run the campaign, rebuild ledgers, run `run_archive_qa_gate.py`, and checkpoint.
5. If a source requires custom parsing or a different final layout, keep the YAML as the declared source contract and implement the specialized writer as a separate script that records the same candidate/spec evidence.

## Current repeatable specs

All 15 current specs validate. Specs are the durable campaign contracts; Python should provide adapters and writers, not hide candidate/source tables that cannot be inspected or rerun.

### Executed campaign/spec families

- `g006-wave-a-anf02-clement-theophilus-ccel.yaml` — executed in G007 for Clement of Alexandria and Theophilus of Antioch; Stromata selector excludes editorial appendices moved to notes.
- `g006-wave-a-anf05-hippolytus-cyprian-ccel.yaml` — executed in G007 for Hippolytus of Rome and Cyprian of Carthage.
- `g006-wave-a-anf06-methodius-alexandrians-ccel.yaml` — executed in G007 for Methodius and Alexandrian minor writers.
- `g019-leo-gregory-ccel.yaml` — prior patristics CCEL expansion for Leo the Great and Gregory Dialogus.
- `g020-received-creeds-definitions-ccel.yaml` — prior received-text campaign for ecumenical creeds and definitions from NPNF2-14.
- `g021-didache-greek-wikisource.yaml` — prior original-language Didache source-depth declaration.
- `g022-gregory-thaumaturgus-tertullian.yaml` — completed Tertullian/Roger Pearse-style non-CCEL wave for Gregory Thaumaturgus acknowledged writings.
- `g023-irenaeus-wikisource.yaml` — completed Wikisource/ANF non-CCEL wave for Irenaeus of Lyons fragments.
- `g024-early-liturgies-ccel.yaml` — completed received_texts liturgical expansion for three ANF VII early liturgies from CCEL.
- `g014-received-apostolic-fathers-anf01-ccel.yaml` — completed received_texts Apostolic Fathers expansion for Martyrdom of Polycarp, Epistle to Diognetus, and Fragments of Papias from CCEL ANF I.
- `g014-received-shepherd-hermas-anf02-ccel.yaml` — completed received_texts Shepherd of Hermas expansion from CCEL ANF II with ANF elucidations excluded from the primary body.
- `g014-received-apostolic-constitutions-anf07-ccel.yaml` — completed received_texts Apostolic Constitutions expansion from CCEL ANF VII with introductory/elucidation apparatus excluded from the primary body.

### List-only/source-depth declarations

- `g009-wave-b-maximus-local-source-depth.yaml` — local Maximus source-depth declaration.
- `g009-wave-b-evagrius-local-source-depth.yaml` — local Evagrius source-depth declaration.
- `g009-wave-b-ascetical-collection-local-source-depth.yaml` — local/source-depth declarations for John Climacus, Isaac, Desert Fathers, and Philokalia.

G009 Wave B declarations are list-proof/source-depth artifacts for G010–G013; do not run them as body-writing cleanup campaigns without later story-specific review.

## Templates

- `templates/schema.example.yaml` — canonical minimal source-spec shape.
- `templates/non_ccel_adapters.example.yaml` — Wikisource, Gutenberg, Tertullian/Roger Pearse, and DCO/source-edition selector examples.
- `templates/local_raw_sidecar.example.yaml` — local cached raw-sidecar declaration pattern with `.local/`-only path rules.

