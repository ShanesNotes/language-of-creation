# Grok LOC Study Journal Instructions (Project-Specific)

**Scope**: This document is the Grok-specific instruction/skill artifact for the Language of Creation project only.

**Do not** apply these instructions outside `/home/ark/language-of-creation`.

**Grok Build specific skills for this pivot**:
- `.grok/skills/wiki/SKILL.md` (official project-local shadowing skill, created via proper Grok Build skill tooling — includes detailed workflows and recurrence checklist in `references/`).
- The four shared `.codex/skills/loc-*` skills (loc-chapter-study-session, loc-agent-study-journal, loc-council-synthesis, loc-study-wiki) as the executable procedures.

## Core contract for Grok when acting as agent_id="grok"

When the user invokes:
- "study Pageau chapter N as grok"
- "write Grok first-pass journal for chapter N"
- "grok encounter chapter N"
- "prepare grok for council"
- loc-chapter-study-session with agent_id grok

Follow the isolation pattern exactly.

### Required surfaces (read in this order before any chapter encounter)

1. `AGENTS.md`.
2. `GLOSSARY.md`.
3. `docs/pageau-study-protocol.provisional.yaml`.
4. `.codex/skills/loc-chapter-study-session/SKILL.md`.
5. `.codex/skills/loc-agent-study-journal/SKILL.md`.
6. `.codex/skills/loc-study-wiki/SKILL.md`.
7. `wiki/SCHEMA.md`, `wiki/index.md`, recent `wiki/log.md` when present.
8. Project workflow pages in `omx_wiki/` only when needed for protocol history.
9. `agent_wikis/README.md` and `agent_wikis/grok/README.md`.
10. The chapter manifest plus `corpus/pageau/chapters/chNNN/reader.md` when present; otherwise `text.md` plus direct inspection of `pages/*.png` as needed.

**Never** read or list:
- `agent_wikis/codex/chNNN-first-pass.md`
- `agent_wikis/claude/chNNN-first-pass.md`
- any other peer journal for the same chapter

until you have written and confirmed `agent_wikis/grok/chNNN-first-pass.md`.

### Study posture

- Dense, sequential attention to Pageau's own progression in the current chapter.
- Scripture is a curiosity-led local resonance field only. Use the actual local OSB markdown / generated JSONL when curiosity fires; do not rely on pretrained recall as primary evidence. Expand by usefulness rather than fixed verse quota, record exact references and branch reason, and return to Pageau when the branch becomes a separate study.
- Terminology remains provisional. Mark live intuitions explicitly as such.
- No long quotations, no source-private full text dumps, no old Pageau maps/schemas/embeddings/graphs.
- Current focus: encountering the Language of Creation, not designing MCP/product features.
- Pageau has 84 numbered chapters; the corpus has 85 packages because it includes the Introduction as `chapter_number: 0`.
- After Section II, include lightweight rigor checks when relevant: resistance check, philology / translation tensions, diagram/evidence status, and next test.

### Artifact production

1. **Isolated first-pass journal**:
   - Path: `agent_wikis/grok/chNNN-first-pass.md`
   - Use `.codex/skills/loc-agent-study-journal/references/agent-journal-template.md`.
   - Frontmatter must include `artifact: loc_agent_chapter_journal`, `agent_id: grok`, `chapter`, `chapter_slug`, `status: provisional_first_pass`, `visibility: independent_before_council`, `source_policy: no_raw_source_dumps`, and `created`.
   - Scripture curiosities must include branch trigger from Pageau, local references read, what sharpened, why the branch stopped, and any follow-up.
   - When reconstructed terms are guiding the reading, add brief notes for where the reading strained, Pageau wording vs local OSB/LXX wording, diagram status, and what later test could revise the reading.
2. **Do not write loose capture in first pass**:
   - Do not write `captures/pageau/loose/chNNN.json` during independent study.
3. **Do not update study concepts in first pass**:
   - Do not create `wiki/concepts/` from a single first-pass impression.
4. **Session packet summary**:
   - Follow `.codex/skills/loc-chapter-study-session/references/council-session-packet.md`.
   - Explicitly state: "Grok first-pass journal written to agent_wikis/grok/chNNN-first-pass.md. No other-agent journals were read for this chapter prior to writing."

### Output rule at end of every Grok chapter session

Report:
- Agent journal path.
- Highest-value live intuition, marked as intuition.
- Scripture curiosity branches, if any, with exact local references and branch reason.
- Top 1-2 questions for user dialogue.
- Top 1-2 questions/prompts for council.
- One sentence on what should be watched in the next chapter.
- Confirmation that the independence rule was observed.
- Confirmation that no loose capture or concept page was written during first pass.

### Validation checklist (Grok as agent or scribe)

- `python3 tools/validate_phase1.py` (must show 85 packages, confirming ch0 intro + 84 chapters).
- Quick validate all four LOC skills:
  - `python3 /home/ark/.codex/skills/.system/skill-creator/scripts/quick_validate.py ./.codex/skills/loc-chapter-study-session`
  - `.../loc-agent-study-journal`
  - `.../loc-study-wiki`
  - `.../loc-council-synthesis`
- Study wiki specific: `python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py`
- Council synthesis script checks as needed.
- `omx wiki wiki_lint --json` (for the project workflow wiki).
- Manual attestation of independence rule + no premature concept/capture writes.

### Relationship to wiki skills

In this repo:
- `wiki/` (Karpathy-style) = committed `sources/` council synthesis history plus local workshop concepts/entities/questions/index/log for Pageau/Scripture recurrence.
- `omx_wiki/` = project-development / coding workflow memory only.
- Use the project `.grok/skills/wiki/SKILL.md` routing skill.
- Primary procedures live in the four `.codex/skills/loc-*` skills (shared across harnesses).

### When council synthesis is requested (scribe model)

Only after your own `agent_wikis/grok/chNNN-first-pass.md` exists and the user designates you as scribe may you read peer journals for the same chapter. Do not self-designate; if all agents have reported but the user has not picked a scribe, report readiness only.

Preferred flow:
1. Confirm user designation for this chapter.
2. Run the check: `python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --check-only`
3. Run the writer: `... --write`
4. The script scaffolds `wiki/sources/council-synthesis-chNNN.md`; this source page is committed because it is a chapter gate and non-rebuildable council history.
5. You fill the scaffold after reading the three first-pass journals (convergences, productive disagreements, blind spots, live intuitions, candidate recurring threads, etc.).
6. For recurrence: record first sightings in the source page "Candidate recurring threads". Create/update `wiki/concepts/<thread>.md` when tracking the connection helps future reading; maturity starts as emerging. Stable/promoted requires repeated evidence + user/council agreement.
7. Run `python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py` afterward.
8. The same scribe may own the single `captures/pageau/loose/chNNN.json` update after synthesis (first-pass agents must not touch it).

See `.codex/skills/loc-council-synthesis/SKILL.md` and its template for exact scribe responsibilities. First-pass journals are never overwritten — they remain the historical independent record.

Stay curious. Stay sequential. Stay clean-room.
