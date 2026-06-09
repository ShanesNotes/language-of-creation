---
name: wiki
description: LOC project Karpathy-style study wiki skill for Grok Build. In /home/ark/language-of-creation, route all wiki operations (query, ingest, lint, recurrence tracking, concept promotion, council synthesis) to the project wiki/ for Pageau and Scripture study. Use the four .codex/skills/loc-* skills as the executable procedures. Keep omx_wiki/ strictly for project-development and coding workflow memory. Never mix the two surfaces.
---

# LOC Karpathy Study Wiki (Grok Build)

This project-local Grok Build skill provides routing, workflows, and guidance for the Language of Creation project's Karpathy-style study wiki.

## The Pivot (Codified)

- `wiki/` is the **Karpathy-style compounding study layer** for Pageau + Scripture symbolic perception.
  - `wiki/sources/` (committed council synthesis pages — these are durable history and chapter progression gates)
  - `wiki/concepts/` (local recurrence trackers with maturity: emerging → stable → promoted)
  - Local workshop: `entities/`, `questions/`, `SCHEMA.md`, `index.md`, `log.md`
- `omx_wiki/` is **only** for committed project-development memory (skills, architecture decisions, runbooks, workflow notes). Do not accumulate study synthesis or symbolic threads here.
- `agent_wikis/{agent_id}/` holds committed independent first-pass journals.
- `captures/pageau/loose/` is optional scribe-owned structured distillation written only after council synthesis.

This follows the Karpathy LLM wiki pattern exactly as adopted by the project: raw sources remain separate; the LLM maintains a synthesis workshop; durable artifacts are promoted deliberately.

## Directory Roles

- `wiki/` — Karpathy-style study wiki (primary surface for all Pageau/Scripture learning and recurrence).
- `agent_wikis/{agent_id}/` — committed independent first-pass journals (historical record, never overwritten).
- `captures/pageau/loose/` — scribe-owned after synthesis only.
- `omx_wiki/` — project-dev and runtime workflow memory only.

## Chapter Count

Pageau has **84 numbered chapters**. The extracted corpus has **85 packages** because package 0 is the Introduction. Study sessions normally begin with Chapter 1 (the Introduction may be used for orientation).

## Start Every Wiki Operation

Before any wiki action in this repository:

1. Read `wiki/SCHEMA.md`.
2. Read `wiki/index.md`.
3. Read recent entries in `wiki/log.md`.
4. Search existing `wiki/concepts/`, `wiki/entities/`, and `wiki/questions/` before creating new pages.

If the workshop files are missing or incomplete, initialize with:

```bash
python3 .codex/skills/loc-study-wiki/scripts/init_study_wiki.py
```

## Persistence Policy

- **Commit** `wiki/sources/` (council synthesis pages). These contain non-rebuildable scribe judgment, cross-agent comparison, user dialogue carry-forward, and serve as the official chapter progression gates.
- **Do not commit** `wiki/concepts/`, `wiki/entities/`, `wiki/questions/`, `index.md`, and `log.md` unless a concept is explicitly promoted to a reusable artifact. These are the local synthesis workshop.

## Recurrence Detection (Strict Discipline)

Council synthesis source pages always live at:

```
wiki/sources/council-synthesis-chNNN.md
```

Concept pages live at:

```
wiki/concepts/<kebab-case-thread>.md
```

Rules:
- First appearance of a thread → recorded only under "Candidate recurring threads" in the council synthesis source page.
- Second independent chapter/source appearance → create or update `wiki/concepts/<thread>.md` with `maturity: emerging`.
- Third+ appearances + user/council agreement → consider moving to `stable`.
- Only after repeated evidence across chapters and explicit agreement → `promoted` (lifted into committed docs, protocols, or evals outside the wiki).

Concept pages are **recurrence trackers**, not a fixed symbolic ontology. Always preserve contradictions and productive disagreements.

## Source Policy

- Never copy full Pageau text, long Scripture quotations, or source-private dumps into `wiki/`.
- Point to local paths (`corpus/...` or `sources/...`) when reference is needed.
- Preserve contradictions and council disagreements as first-class.
- Never import old symbolic schemas, maps, embeddings, graphs, verse indexes, or prior chapter analyses.

## Grok Build Workflows

### 1. Independent First-Pass Study (as agent_id="grok")
- Use `.codex/skills/loc-chapter-study-session` and `.codex/skills/loc-agent-study-journal`.
- Write only to `agent_wikis/grok/chNNN-first-pass.md`.
- Record Scripture curiosities using the curiosity-branch protocol.
- Do **not** touch `wiki/concepts/` or the shared capture during first pass.
- After writing your journal, report readiness for council.

### 2. Acting as Scribe for Council Synthesis
- Only after the user explicitly designates you as scribe for the chapter.
- Use `.codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --check-only`
- Then `--write` to scaffold `wiki/sources/council-synthesis-chNNN.md`.
- Fill the scaffold after reading all available first-pass journals.
- Update candidate recurring threads and create concept pages when tracking a connection would help future reading.
- Run `python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py` afterward.
- The same scribe may own the single `captures/pageau/loose/chNNN.json` update.

### 3. Tracking Recurrence
- Advance concept maturity only with repeated evidence and council/user agreement.
- Update `wiki/log.md` and `wiki/index.md` on every meaningful change.
- Use maturity levels deliberately.

### 4. Querying the Study Wiki
- Always start with `wiki/SCHEMA.md`, `index.md`, and recent `log.md`.
- Prefer concept pages over raw source pages for synthesized understanding.
- When answering, cite specific council synthesis source pages.

### 5. Maintenance
- Lint: `python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py`
- Initialize (if needed): the init script above.

## Integration with Project LOC Skills

This skill is the **routing and guidance layer**. The executable procedures live in the four shared skills:

- `.codex/skills/loc-study-wiki/` — general wiki maintenance, schema, init, lint, recurrence rules.
- `.codex/skills/loc-council-synthesis/` — scribe workflow and synthesis generation.
- `.codex/skills/loc-agent-study-journal/` — first-pass journal format and independence rules.
- `.codex/skills/loc-chapter-study-session/` — overall chapter study orchestration.

Always prefer calling these skills (or their scripts) rather than improvising.

## Examples

**User:** "wiki query what recurring threads are emerging after chapter 3"

**Grok action:** Read SCHEMA + index + recent log, review the three council synthesis source pages in `wiki/sources/`, check any emerging concepts, report with citations.

**User:** "grok act as scribe for chapter 2"

**Grok action:** Confirm user designation, run the loc-council-synthesis check + write commands, fill the generated `wiki/sources/council-synthesis-ch002.md`.

## Boundaries (Non-Negotiable)

- Never mix study synthesis into `omx_wiki/`.
- Independent first-pass agents never write to `wiki/concepts/` or the shared capture.
- Scribe designation must come from the user — agents do not self-designate.
- No premature crystallization of symbolic vocabulary.
- Respect clean-room boundaries at all times.

## Discoverability Notes

When this repository is active, Grok Build should prefer this local skill for any wiki-related trigger. It works in concert with the four `.codex/skills/loc-*` skills and the documented harness instructions in `docs/agent-prompts/`.

See also (in this skill):
- `references/grok-wiki-workflows.md` — concrete repeatable workflows for first-pass, scribe, recurrence, and querying.
- `references/recurrence-checklist.md` — strict checklist for creating or advancing concepts.

External references:
- `docs/agent-prompts/grok-loc-journal-instructions.md`
- `docs/agent-prompts/grok-wiki-override.md`
- `agent_wikis/README.md`
- The four `.codex/skills/loc-*` skills

This skill ensures Grok operates as a first-class, well-behaved participant in the LOC multi-agent study council using the project's chosen Karpathy architecture.
