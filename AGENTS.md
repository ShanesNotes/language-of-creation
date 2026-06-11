# Language of Creation — Agent Contract (Phase 2)

## Mission

Compose a usable, evidence-disciplined **grammar for *reading* the Language of
Creation**. Phase 1 (the study) learned to perceive; Phase 2 composes what was
perceived into a portable instrument — a perception discipline of operations and
relations, **not** a dictionary of symbols.

The working surface is `language/`. The evidence base is `wiki/` (cited, never
imported wholesale). Boot: `language/CHARTER.md` → `language/STATE.yaml` →
`language/index.yaml`. See `CLAUDE.md` for the token-lean sequence.

## The one guardrail that matters most

> The Language of Creation is the generative order of reality itself, and
> **Scripture is its sacred, authoritative encoding** — the wellspring, not a
> test corpus. What we compose is downstream and fallible, always answerable to
> the source. Other narratives and built systems carry the patterns by
> participation.

If you ever call the composed vocabulary "the language," or treat Scripture as a
corpus/dataset/test set, **stop** — that inversion is the single failure mode that
cannot be fixed by later editing. It is enforced as `language/controls.md` C0.

## Evidence discipline (every primitive)

- Carries an **evidence ledger** (`language/schemas/evidence-ledger.schema.yaml`):
  sources, disagreements, a falsifier, and an over-application boundary.
- **Preserve disagreement and resistance.** Repeated fit is not automatic
  stability.
- **State a falsifier** — "this reading is wrong if …". No falsifier → decoration,
  not grammar.
- **Respect the over-application boundary.** Resemblance is not re-presentation.
- **Promotion is earned** (`emerging → stable → promoted`) by recurrence +
  cross-narrative transfer + the user's judgment. The transfer test gates
  `stable`: recognize the pattern in a participatory instance without collapsing
  into vague analogy or paraphrase.

Run `language/controls.md` as an active checklist when composing a primitive or
reading a sentence with the grammar.

## Hard rules (carried from Phase 1)

- Do **not** import old symbolic maps, embeddings, graphs, verse indexes, or old
  chapter analyses. The grammar re-emerges from the study's own evidence.
- Name operations from **Pageau's category-defining wording**, not a chapter title
  or agent paraphrase when those differ.
- The committed source substrate **stays committed** (private-repo decision); do
  not re-gitignore it.
- The **archive boundary**: `archive/phase-1-study/` holds study machinery
  (extraction/council pipeline, study skills, method ADRs). Do not pull it into a
  Phase 2 working context; reference findings in `wiki/` instead.
- The **Orthodox witness layer** remains a deliberate aperture — enters only after
  the language stabilizes, marked, never imported prematurely.
- Use **plan mode** before a large reorg; use `git mv` to preserve history.

## Documentation style

Agent-native: YAML/JSON for contracts, schemas, cases, evals; Markdown where it
improves agent retrieval. Keep provenance explicit and claims reversible and
status-tagged.

## Generic project-agent conventions (retained)

- **Issue tracker** — local markdown under `archive/phase-1-bootstrap/` or ad-hoc
  scratch (gitignored). See `docs/agents/issue-tracker.md`.
- **Triage labels** — `needs-triage`, `needs-info`, `ready-for-agent`,
  `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.
- **Domain docs** — read `CONTEXT.md` and relevant ADRs before architecture work.
  Phase 2 ADR: `docs/adr/0004-phase-2-language-composition.md`. Phase 1 ADRs
  0001–0003: `archive/phase-1-study/docs/adr/`. See `docs/agents/domain.md`.

## Current pass (run 27)

P4-evals in progress. P1 complete (19/19 composed); Tier A complete (10/10
stable). Next slice: Tier B coverage — quality-quantity merge ruling, then
`spiritual-material-dimensions` pair. See `language/RUNLOG.md` top entry.
