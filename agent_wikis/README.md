# agent_wikis/ — Isolated First-Pass Agent Journals

This directory implements the council study isolation rule for LOC Phase 1.

## Directory roles (authoritative)

- `wiki/` — **Karpathy-style LOC study knowledge**: committed council source pages under `sources/`; local workshop concepts, entities, questions, index, and log for recurrence tracking.
- `omx_wiki/` — **Project-development LOC knowledge**: project posture, coding/runtime decisions, skill workflows, and implementation notes.
- `agent_wikis/{agent_id}/` — **Isolated first-pass journals only**. One subdirectory per agent (codex, claude, grok, ...). Each agent writes *only* to its own subdirectory for the current chapter before any council synthesis or reading of peer journals for the same chapter.
- `agent_wikis/claude-opus-4-8/` — **Legacy partial journal** (ch001–ch038 only). Historical record from an alternate harness run; not part of the complete council set.
- `captures/pageau/loose/` — Scribe-owned structured chapter distillation after council synthesis (gitignored; see .gitignore). It is not an independent-agent scratchpad.

## The independence rule (non-negotiable for council integrity)

When an agent (Codex, Claude, Grok, or other) is invoked for "study Pageau chapter N" or "write my first-pass journal":

1. Read shared orientation **only**:
   - AGENTS.md
   - CONTEXT.md
   - archive/phase-1-study/docs/pageau-study-protocol.provisional.yaml
   - archive/phase-1-study/skills/codex/loc-chapter-study-session/SKILL.md
   - archive/phase-1-study/skills/codex/loc-agent-study-journal/SKILL.md
   - Relevant project workflow pages in `omx_wiki/`
   - `wiki/SCHEMA.md`, `wiki/index.md`, and recent `wiki/log.md` when using accumulated study synthesis
   - This directory's own `README.md` and the local `agent_wikis/{your_id}/README.md` guard file
2. **Never** list, read, or ingest content from `agent_wikis/<other-agent>/chNNN-first-pass.md` (or any peer journal for the same chapter) until the current agent's own first-pass journal for that chapter has been written and reported.
3. Encounter the Pageau chapter (dense sequential reading via corpus/pageau/chapters/chNNN/text.md + local Scripture curiosity branches only). Scripture branches read actual local text, expand by usefulness rather than fixed quota, record exact references/branch reason, and return to Pageau when the branch becomes a separate study. First-pass study does not require the capture gate.
4. Produce:
   - The agent's own `agent_wikis/{agent_id}/chNNN-first-pass.md` using the template in `archive/phase-1-study/skills/codex/loc-agent-study-journal/references/agent-journal-template.md`.
   - After Section II, include three short rigor notes when relevant: resistance check, philology / translation tensions, and diagram/evidence status.
5. Only after the first-pass artifact exists for this agent: report readiness for user-guided council dialogue / synthesis.

This rule is what makes multi-agent council valuable: genuine independent encounters rather than echo or premature consensus.

## Journal file convention

```
agent_wikis/{agent_id}/chNNN-first-pass.md
```

Examples:
- agent_wikis/grok/ch001-first-pass.md
- agent_wikis/claude/ch042-first-pass.md

Each agent subdirectory also contains a local `README.md` that repeats the independence rule as a dir-level guard for the runtime.

Every file must start with the exact frontmatter from the template (artifact, agent_id, chapter, chapter_slug, status: provisional_first_pass, visibility: independent_before_council, source_policy: no_raw_source_dumps, created).

## Section II rigor additions

Starting with the post-Section-II workflow, first-pass journals should include these lightweight checks without turning the study into a form-fill exercise:

- **Resistance check**: name one claim, passage, diagram, or pattern that strained the reading; if nothing strained, say so.
- **Philology / translation tensions**: record Pageau wording alongside local OSB/LXX wording and citation differences when a reconstructed term depends on them.
- **Diagram / evidence status**: distinguish Pageau's prose claim, visible diagram evidence, pending neutral transcript work, and the next test that could confirm or qualify the reading.

These checks support the `wiki/questions/evidence-threshold-for-reconstructed-language.md` guardrail and do not change the independence rule.

## Tooling for agents

- **Project-local skills**: Always prefer `archive/phase-1-study/skills/codex/loc-agent-study-journal` (for format + rule enforcement) and `archive/phase-1-study/skills/codex/loc-chapter-study-session` (for the full chapter encounter).
  - **File creation**: Tool-using agents (Grok, etc.) use available write / search_replace / terminal tools to emit compliant markdown. Agent journals are written directly for isolation.
  - **Validation**: After writing, confirm the new journal file exists at the expected path with correct frontmatter.
  - **Study wiki**: Use `wiki/` and `loc-study-wiki` for recurrence tracking after council synthesis.

## Cleanup / maturation

First-pass journals remain in place as the historical record of independent encounters. They may later feed council synthesis source pages in `wiki/sources/` (only after all participating agents have written their N chapter journals). They are **not** promoted into reusable artifacts until recurrence across multiple chapters has been observed and the language has stabilized.

## Git tracking

Unlike `captures/` (intentionally private), `agent_wikis/` is committed. The first-pass journals are core evidence of the method and part of the project's agent-native learning record. They contain no source-private verbatim text by policy.

## For the user running council

Typical flow:
1. Invoke loc-chapter-study-session (or equivalent) once per agent with explicit `agent_id`.
2. Each agent run produces its isolated journal.
3. Only when all desired agents have reported their journals for the chapter: the user designates a scribe for that chapter, shares the outputs (or lets that scribe read peer journals), and facilitates synthesis.
4. The user-designated scribe creates a synthesis source page in `wiki/sources/` with the council synthesis workflow:
   - `python3 archive/phase-1-study/skills/codex/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --check-only`
   - `python3 archive/phase-1-study/skills/codex/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --write`
   - Fill the generated `wiki/sources/council-synthesis-chNNN.md` as the user-designated scribe. Agents do not self-designate.
5. If the structured loose capture is useful, let the same scribe write/update `captures/pageau/loose/chNNN.json`. First-pass agents do not write this file.

This structure directly supports the clean-room, sequential, emergent-language goals of Phase 1.
