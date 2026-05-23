# Language of Creation — Agent Contract

## Mission

Build a clean-room, agent-native Orthodox symbolic intelligence laboratory.
Phase 1 uses only:

- Orthodox Scripture mirror copied from the prior archive canonical substrate.
- Matthieu Pageau, *The Language of Creation*, as source-private PDF plus neutral extraction.

The aim is not a verse annotation database. The aim is to train agents in symbolic perception: how Scripture presents nested, recurring, transformation-rich symbolic fields.

## Clean-room boundary

Hard exclusions for Phase 1:

- Do not import old Pageau symbolic maps, verse indexes, embeddings, graph annotations, per-chapter analyses, or polarity/operation/scale schemas.
- Do not use prior symbolic categories as governing schema unless they re-emerge from fresh sequential reading.
- Do not add Orthodox witness/commentary yet. That layer begins after the initial Pageau+Scripture method stabilizes.

Allowed Phase 1 sources:

- `sources/scripture/osb_markdown/` local-only Scripture mirror.
- `sources/pageau/language-of-creation.pdf` local-only PDF.
- `sources/pageau/chapter_boundaries.json` neutral source-location metadata only.

## Documentation style

Prefer agent-native artifacts over human prose:

- YAML/JSON/JSONL for contracts, manifests, schemas, cases, evals.
- Markdown only when it improves agent retrieval or local issue workflows.
- Keep source provenance explicit.
- Keep claims reversible and status-tagged.

## Extraction principles

- First preserve source material neutrally; interpret later.
- Pageau diagrams/pages are evidence, not pre-interpreted during extraction.
- Full verbatim source text and page images are source-private/local-only and ignored by git.
- Commit-worthy artifacts should be tools, schemas, checksums, manifests, decisions, and generated symbolic cases when they are non-verbatim or appropriately excerpted.

## Sequential reading rule

Symbolic extraction starts at Chapter 1 and proceeds in order. Do not jump ahead for representative examples until the Chapter 1-4 checkpoint has crystallized what, if anything, should become schema.

## Agent skills

### Issue tracker

Issues and PRDs are tracked as local markdown under `.scratch/<feature-slug>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the default five-label local vocabulary: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context repo: read `CONTEXT.md` and relevant `docs/adr/` records before architecture, diagnosis, TDD, PRD, issue, or zoom-out work. See `docs/agents/domain.md`.
