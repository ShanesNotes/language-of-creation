# Warrior Saints Source Guide

Status: source-prep navigation. This guide supports future ingestion of
Orthodox writings around King David, St Christopher, St George, and warrior
saints.

It is optimized for agents and LLM workflows by separating:

- source targets from prepared source bodies;
- official recognition evidence from text-ingestion rights;
- local prepared witnesses from candidate sources still needing review;
- Orthodox direct witnesses from parallel Western hagiography.

Files:

- `source_plan.yaml` - chunked acquisition plan and validation gates.
- `david_scripture_navigation.jsonl` - local-use Scripture routes for David
  narratives and Davidic Psalter superscriptions.
- `local_witness_index.jsonl` - already-local witnesses relevant to David,
  martyrdom, and soldier language.
- `prepared_witness_routes.jsonl` - curated reading routes into prepared local
  source bodies for David, martyr warfare, and military-authority material.
- `patristic_excerpt_routes.jsonl` - private-substrate pending commit route
  file for indirect patristic excerpt witnesses, especially Basil material
  preserved by John of Damascus and Peter of Damaskos.
- `sozomen_forty_martyrs_relic_routes.jsonl` - prepared local church-history
  route for Sozomen's account of the discovery and translation of Forty
  Martyrs relics; private-substrate pending commit in this worktree.
- `david_patristic_extension_routes.jsonl` - private-substrate pending commit
  route file for Davidic repentance, psalmody, unity, mercy, and
  kingship/order boundaries.
- `christopher_cynocephalus_source_routes.jsonl` - private-substrate pending
  commit route file for St Christopher's dog-headed / Cynocephalus
  tradition and related public-domain body candidates.
- `body_witness_review.jsonl` - rights-aware review ledger for body-text
  candidates not yet safe to ingest, plus local excerpt witnesses.
- `liturgical_source_campaign.jsonl` - Synaxis, Menaion, and service-text
  source campaign rows with strict body-ingestion blockers.
- `anglo_saxon_source_candidates.jsonl` - public-domain candidate routes for
  Old English / Anglo-Saxon St George and Forty Soldiers material.
- `ruler_warrior_recognition_review.jsonl` - recognition and category-boundary
  routes for later right-believing warrior-rulers.
- `official_recognition_roster.jsonl` - rights-aware official recognition
  roster for the first ancient military martyr set.
- `golden_legend_routes.jsonl` - public-domain Western medieval parallel routes
  for St George, St Christopher, and selected warrior saints in the copied
  Classics witness.
- `golden_legend_warrior_section_index.jsonl` - private-substrate pending
  commit exact line-span index for warrior-related Golden Legend
  sections already present in the local Classics witness.
- `../../../../sources/orthodox/reference/source_targets/warrior_saints.jsonl`
  - source-target ledger for David, Christopher, George, and warrior-saint
  acquisition.

Boundaries:

- Do not treat this guide as a symbolic schema.
- Do not create embeddings, graph records, R1 outputs, or retrieval chunks from
  this guide.
- Do not ingest all-rights-reserved saint-life body text. Use those rows as
  recognition evidence only.
- Do not republish local OSB verse text from the David Scripture navigation
  rows; they are pointers into the private Scripture mirror.
- Do not scrape or ingest modern liturgical service PDFs unless rights and
  local-only handling are explicit.
- Treat Golden Legend material as parallel Western hagiography, not Orthodox
  governing witness.
- Cite prepared local source paths, manifests, or `source_prep.yaml` records
  when using body text.
