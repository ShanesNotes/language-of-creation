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
- Do not use Orthodox witness/commentary as a Phase 1 governing interpretive layer. Isolated source-prep is allowed under ADR-0005 after Pageau council synthesis completion.

Allowed Phase 1 sources:

- `sources/scripture/osb_markdown/` local-only Scripture mirror.
- `sources/pageau/language-of-creation.pdf` local-only PDF.
- `sources/pageau/chapter_boundaries.json` neutral source-location metadata only.

Allowed post-Phase-1 source prep:

- `sources/orthodox/` source-private Orthodox witness archive: patristics, received texts, liturgical/reference material, OSB study companions, and iconography provenance work.
- `corpus/orthodox/` generated manifest-first navigation indexes.

Still excluded from source prep:

- old Pageau symbolic maps, old chapter analyses, embeddings, graph/DuckDB artifacts, R1 extraction outputs, and production retrieval/chunking artifacts.

## Documentation style

Prefer agent-native artifacts over human prose:

- YAML/JSON/JSONL for contracts, manifests, schemas, cases, evals.
- Markdown only when it improves agent retrieval or local issue workflows.
- Keep source provenance explicit.
- Keep claims reversible and status-tagged.

## Extraction principles

- First preserve source material neutrally; interpret later.
- Pageau diagrams/pages are evidence, not pre-interpreted during extraction.
- Full verbatim source text and page images are source-private/private-remote
  only; tracked substrate is governed by ADR-0004 and must not be published
  publicly.
- Commit-worthy artifacts should be tools, schemas, checksums, manifests, decisions, and generated symbolic cases when they are non-verbatim or appropriately excerpted.

## Sequential reading rule

Symbolic extraction starts at Chapter 1 and proceeds in order. Do not jump ahead for representative examples. Track connections when they emerge naturally from the current sequential reading, with explicit provenance and provisional status; do not force a symbolic vocabulary or import old schema.

## Agent skills

### Issue tracker

Issues and PRDs are tracked as local markdown under `.scratch/<feature-slug>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the default five-label local vocabulary: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context repo: read `GLOSSARY.md` and relevant `docs/adr/` records before architecture, diagnosis, TDD, PRD, issue, or zoom-out work. See `docs/agents/domain.md`.

### Cold-start map

For a small verified change, use `docs/agents/cold-start.md` to find the
owning files, behavior specs, read-only checks, and commands that mutate
generated artifacts.

### Symbolic Lens

- `/loc-lens` applies `lens/LENS.md` (promoted reading protocol) to any named text: historical arc first, then symbolic readout, mandatory resistance log, per-claim confidence. Lens work is read-only toward `corpus/` and `sources/`. Maturity governance: `wiki/SCHEMA.md` promotion doctrine.

## Phase 1 study session reference

Primary study workflow: use project-local skill `loc-chapter-study-session` for "initiate Phase 1", "start chapter study", "study Pageau chapter N", "encounter chapter N", or council study with Codex/Claude/Grok.

Study posture:

- Start chapter-by-chapter with Pageau Chapter 1 unless prior first-pass journals already exist and the user is asking for synthesis.
- Pageau has 84 numbered chapters; the extracted corpus has 85 packages because it includes the Introduction as `chapter_number: 0`.
- Treat Pageau as dense sequential focus and Scripture as curiosity-led local exploration. Scripture branches should be anchored in actual local text, opened by a Pageau trigger, expanded only while they sharpen the live question, recorded with exact local references, and then returned to Pageau; do not use a fixed verse quota or rely on pretrained recall.
- Use `wiki/` as the Karpathy-style study wiki, `omx_wiki/` as project-development memory, `agent_wikis/{agent_id}/` as isolated first-pass agent journals, and `captures/pageau/loose/` as scribe-owned structured distillation after council synthesis. Within `wiki/`, council source pages under `wiki/sources/` are committed because they are chapter gates; concept/entity/question/index/log workshop files stay local.
- In council mode, each agent writes an agent-specific first-pass journal before reading other agents' notes or creating cross-agent synthesis.
- Current focus is maturing Pageau study artifacts and preparing the Orthodox witness source archive; MCP/product design is deferred.
- After independent first-pass journals exist, the user designates the scribe for that chapter; use `loc-council-synthesis` to write shared study synthesis to `wiki/sources/council-synthesis-chNNN.md`; preserve first-pass journals. Agents must not self-designate as the council voice.
- Independent agents must not write `captures/pageau/loose/chNNN.json`; the council scribe owns that single file after synthesis to prevent last-writer-wins.
- Chapter progression is user-initiated. The prior chapter council synthesis source page in `wiki/sources/` is the normal completion signal; a valid prior capture is accepted only for backward compatibility.

First-pass study readiness command:

```bash
python3 tools/validate_phase1.py
```

Council synthesis commands:

```bash
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --check-only
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --write
```

Optional scribe-owned capture commands:

```bash
python3 tools/capture.py check-gate
python3 tools/capture.py scaffold --chapter N --dry-run   # council scribe only
python3 tools/capture.py scaffold --chapter N             # council scribe only
python3 tools/capture.py validate --path captures/pageau/loose/chNNN.json
```

Hard boundaries:

- Do not import old symbolic schemas, maps, verse indexes, embeddings, graphs, or old chapter analyses.
- Do not force a symbolic vocabulary from early impressions.
- Do not turn `sources/orthodox/` into graph, embedding, R1 extraction, or automatic interpretation output without a later governed workflow.
- Do not publish raw source dumps, long quotations, or source-private full text.
- Do not publish this repository publicly; private-remote versioned substrate is governed by `docs/adr/0004-private-versioned-substrate.md`.
