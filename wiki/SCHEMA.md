# LOC Study Wiki Schema

## Domain

Language of Creation study: Pageau chapter-by-chapter encounter, local Scripture resonance, symbolic worldview-language emergence, and recurrence tracking.

## Directory layout

```text
wiki/
├── SCHEMA.md          # local workshop guidance
├── index.md           # local workshop navigation
├── log.md             # local workshop chronology
├── sources/           # committed council source pages
├── concepts/          # local recurrence workshop
├── entities/          # local workshop
└── questions/         # local workshop
```

## Source policy

- Do not copy full Pageau text, Scripture dumps, or long quotations into this wiki.
- Source-private text remains in `sources/pageau/`, `corpus/pageau/**/text.md`, `sources/scripture/osb_markdown/`, and `corpus/scripture/verses.jsonl`.
- Wiki pages may point to local paths and short non-substitutive observations.
- Old symbolic maps, embeddings, graphs, verse indexes, and old chapter analyses are forbidden.

## Chapter count

Pageau has 84 numbered chapters. The extracted corpus has 85 packages because it includes Introduction as `chapter_number: 0` plus chapters `1..84`.

## Frontmatter

```yaml
---
type: source | concept | entity | question
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources: [source-page-slug]
tags: [loc, pageau]
maturity: emerging | stable | promoted  # concepts only
confidence: low | medium | high
---
```

## Persistence policy

- Commit `wiki/sources/` council synthesis pages. They are chapter gates and non-rebuildable scribe/user/council history.
- Keep concepts, entities, questions, index, log, and SCHEMA repo-local (they are committed; "local" means not generalized outside the wiki) until promoted into a reusable artifact such as lens/LENS.md.

## Page thresholds

- Source page: every council synthesis becomes `sources/council-synthesis-chNNN.md`.
- Concept page: create when tracking a connection would help future reading, even on first appearance if the thread is live and evidence-linked.
- Entity page: create only for recurring named figures/texts/places that matter to interpretation.
- Question page: create when an unresolved question recurs or guides a later reading.

## Concept maturity

- `emerging`: tracked recurrence, not final language.
- `stable`: repeated across chapters and useful in Scripture exploration, with disagreements noted.
- `promoted`: lifted into a committed reusable artifact, protocol, eval, or later schema candidate.

### Promotion doctrine (2026-07-11, post loc-lens run)

Promotion is apophatic: a tracker is promoted when its **boundary is drawn**, not when its confirmations accumulate. A concept that fits every text is a mirror, not a form (the parody operator applied to epistemology); a concept becomes a form when it forbids readings. Six gates, all required for `promoted`:

1. **Discrimination** — documented exclusions: readings the tracker rules OUT.
2. **Multi-genre recurrence** — ≥3 independent witness genres (the `stable` bar).
3. **Adversarial survival** — ≥1 hostile pass (council review / gate) with challenges fixed or fenced.
4. **Out-of-sample hit** — ≥1 forward prediction landed cold (Cave-of-Treasures class).
5. **Compression stability** — the claim survives restatement across registers without extension drift.
6. **Residue honesty** — a live resistance entry naming what the tracker cannot say.

A promoted tracker records **where it lives now** (its lens/artifact location) and its **promotion blocker history**. Stable trackers each carry a named promotion blocker — the single missing gate — so future sessions know exactly what test to run. Demotion is legal: an exclusion violated in a primary text sends `promoted` back to `stable` with the counterexample logged.

## Required page sections

### Source pages

- Key movement
- Agent perspectives
- Candidate recurring threads
- Resistance / tension audit when a reconstructed term guides interpretation
- Scripture curiosities
- Questions carried forward
- Links to agent journals / council synthesis source

### Concept pages

- Working description
- Evidence by chapter/source
- Evidence ledger notes when useful
- Contradictions / tensions
- Related concepts
- Questions before stabilization

### Question pages

- Question
- Raised by
- Why it matters
- What would reduce uncertainty

## Rigor checks

Use these checks lightly but consistently after Section II:

- Resistance check: name where a reading strained, or explicitly say no resistance was found.
- Philology / translation tension: record Pageau wording alongside local OSB/LXX wording and citation differences when they matter.
- Diagram status: distinguish Pageau's prose claims, visible diagram evidence, and pending neutral visual transcript work.
- Next test: state what later passage, chapter, or diagram could confirm, qualify, or overturn the reading.

## Evidence ledger fields

When a reconstructed term or tracker begins guiding future reading, capture the following in prose bullets or a small structured block:

- `pageau_category_wording`
- `chapter_sources`
- `local_scripture_refs`
- `evidence_type`: local coherence | cross-text recurrence | diagram/text convergence | explanatory fruitfulness | preserved tension | resistance | deferred question
- `translation_tensions`
- `diagram_status`
- `overreach_risk`
- `next_test`

## Hard rules

1. Orient first: read `SCHEMA.md`, `index.md`, and recent `log.md`.
2. Search before creating pages.
3. Preserve disagreements; do not flatten council tension.
4. Concept pages are recurrence trackers, not final ontology.
5. Name and define concept trackers from Pageau's category-defining wording where possible, not from a chapter title or agent paraphrase when those differ.
6. Preserve resistance and philology tensions; do not turn repeated fit into automatic stability.
7. Update `index.md` and append to `log.md` whenever the wiki changes.
