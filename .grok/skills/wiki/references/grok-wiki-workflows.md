# Grok Wiki Workflows for LOC (Karpathy Study Wiki)

This reference expands the main SKILL.md with concrete, repeatable workflows for Grok when working inside the language-of-creation project.

## Workflow A: Independent First-Pass + Light Wiki Use

1. Receive chapter N study request as `agent_id="grok"`.
2. Follow `.codex/skills/loc-chapter-study-session/SKILL.md`.
3. Write only `agent_wikis/grok/chNNN-first-pass.md` using the agent journal template.
4. If a strong recurring intuition forms, note it in the journal under "Live intuitions" and "Questions for council". Do not create a concept page.
5. In the final report, explicitly state that no wiki/concepts or shared capture changes were made.

## Workflow B: Acting as Scribe (Full Council Synthesis)

1. User explicitly says: "You are the scribe for chapter N" or equivalent.
2. Confirm all (or required) first-pass journals exist using the check command:
   ```bash
   python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --check-only
   ```
3. Generate the scaffold:
   ```bash
   python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --write
   ```
4. Read the generated `wiki/sources/council-synthesis-chNNN.md`.
5. Read the three (or available) first-pass journals in `agent_wikis/`.
6. Fill in:
   - Key movement
   - Agent perspectives (summarized, not copied)
   - Convergences
   - Productive disagreements
   - Blind spots
   - Live intuitions worth preserving
   - Candidate recurring threads (do not create concepts yet)
   - Scripture curiosities
   - Questions for user dialogue
7. Run the study wiki lint.
8. Report the synthesis path and any candidate threads surfaced.

## Workflow C: Advancing Recurrence

Only after at least two independent council synthesis pages mention a thread:

1. Create or update `wiki/concepts/<kebab-case>.md` with `maturity: emerging`.
2. Add evidence from the specific council source pages.
3. Update `wiki/index.md` and append to `wiki/log.md`.
4. In the log entry, note which chapters/sources contributed.

Do not advance maturity without user or council agreement.

## Workflow D: Answering "What does the study wiki say about X?"

1. Read `wiki/SCHEMA.md` + `wiki/index.md` + recent `log.md`.
2. Search concepts first, then relevant council source pages.
3. Answer with citations to specific `wiki/sources/council-synthesis-chNNN.md` files.
4. If the answer is novel enough, propose a new or updated concept page (but only create it after user confirmation if it is the first or second sighting).

## Workflow E: Maintenance & Health

- After any significant wiki change: run `python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py`
- Periodically review `wiki/log.md` for activity.
- Before starting a new chapter block (e.g., before ch10, ch30), run a full lint and review open questions.

## Grok-Specific Guardrails

- When acting as grok, always prefer explicit user designation for scribe role.
- Never let a generic "wiki" trigger pull you into `omx_wiki/` for study content.
- If you detect an attempt to write study material into the wrong surface, correct the course and reference this skill + the four loc skills.

These workflows make the `.grok/skills/wiki/` skill operational rather than purely declarative.