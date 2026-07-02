# Archive Pipeline Modules

These modules are the deepened ingestion seam for `patristics/` and `received_texts/`. They are intentionally archive-prep only.

## Module interfaces

- `specs.py` — loads and validates campaign YAML. The source spec is the campaign declaration interface.
- `adapters.py` — resolves source pages for a work. Concrete adapters satisfy one interface: `select_pages(root, campaign, work, raw_root) -> list[(title, url)]`.
- `campaigns.py` — runs selected pages through the existing proven HTML cleaner/writer, then updates candidate/download ledgers.
- `common.py` — shared hash, JSONL, YAML, and Markdown helpers.
- `run_source_campaign.py` — CLI entry point for validation, listing, and execution.

## Current adapters

| Adapter | Source family | Interface depth |
|---|---|---|
| `direct_pages` | exact public HTML pages | hides raw-cache path and writer integration behind source-spec page list |
| `public_html` | generic public HTML | alias for direct page lists when source family is not otherwise specialized |
| `indexed_public_html` | generic public index/TOC pages | selects links from `toc_url`/`index_url` with prefix/regex/title filters and optional numeric sorting |
| `wikisource_html` | Wikisource public pages | supports direct pages or index-page selection with `/wiki/...` href filters and numeric sorting |
| `gutenberg_html` | Gutenberg public HTML/reader pages | supports direct page lists or a single `html_url` source selector |
| `tertullian_html` | Tertullian/Roger Pearse page sets | supports direct pages or indexed page sets with numeric file sorting |
| `source_edition_html`, `dco_html`, `patrologia_html` | DCO/Patrologia/source-edition HTML | supports direct pages or filtered public index pages for source-edition provenance |
| `ccel_toc` | CCEL TOC pages | selects pages from TOC by prefixes/regex and sorts Roman-numeral page suffixes |

The adapter seam is real because direct-page, indexed-public-HTML, source-family, and CCEL-TOC adapters vary behavior behind the same campaign runner interface. The source-family adapters keep future specialization local without changing source specs or the campaign runner.

## Indexed public HTML source contract

Non-CCEL adapters accept the same source-selection keys:

- `pages` / `direct_pages`: exact ordered page list with `title` and `url`.
- `html_url`, `page_url`, or `url`: one public HTML source page; `title` is optional and falls back to `work_title`.
- `toc_url` / `index_url`: public page containing links to source pages.
- `include_prefixes` / `exclude_prefixes`: raw or absolute href prefixes.
- `href_regex`, `title_regex`, `exclude_href_regex`, `exclude_title_regex`: source-family filters.
- `sort_numeric_regex`: numeric ordering capture group for page-set filenames or subpage suffixes.
- `sort_roman`: Roman-numeral ordering when true.
- `max_pages`: optional safety cap for listing/running.

If `toc_url`/`index_url` is used, at least one positive selector (`include_prefixes`, `href_regex`, `title_regex`, or `select_all_links: true`) should be present so a campaign cannot accidentally crawl an entire source page.

`specs.py` enforces these contracts during `run_source_campaign.py --validate-only`: direct adapters need exact pages or a direct URL, CCEL TOCs need `toc_url` plus a positive selector, indexed adapters need direct pages/direct URL or `toc_url`/`index_url` plus a positive selector, regexes must compile, and `sort_numeric_regex` must expose capture group 1.

## Local raw sidecars

Source specs may declare `pdf_raw` or `pdf_raws` only for already-cached local sidecars under `.local/patristics_raw/` or `.local/patristics_pending/`. These sidecars are manifest provenance and export-inventory metadata; they are not committed corpus content. `src.texts/` is intentionally rejected for `pdf_raw`/`pdf_raws` because it is a source-inventory/provenance exception, not a local raw sidecar lane.

## Safety invariants

- Raw fetches stay under `.local/patristics_raw/<campaign_id>/`.
- Local raw sidecars stay under `.local/patristics_raw/` or `.local/patristics_pending/`.
- Manifests stay authoritative; source manifests remain derived.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or semantic/retrieval chunking.
