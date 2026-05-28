# Recurrence Tracking Checklist (LOC Karpathy Wiki)

Use this checklist whenever considering creating or advancing a concept page in `wiki/concepts/`.

## Pre-Conditions (Must Be True)

- [ ] At least two independent council synthesis source pages (`wiki/sources/council-synthesis-chNNN.md`) mention the thread.
- [ ] The thread appeared through actual study (not imported from prior knowledge).
- [ ] It is not one of the forbidden old symbolic categories.
- [ ] You have read the relevant council synthesis pages in full.

## For First Creation (maturity: emerging)

- [ ] Created `wiki/concepts/<kebab-case>.md` with proper frontmatter (`type: concept`, `maturity: emerging`).
- [ ] Added "Evidence by chapter/source" section with links to the specific council pages.
- [ ] Noted any initial contradictions or tensions.
- [ ] Updated `wiki/index.md`.
- [ ] Appended a clear entry to `wiki/log.md`.

## For Advancing to Stable

- [ ] Appears in 3+ independent chapters with meaningful depth.
- [ ] User or council has explicitly discussed and agreed it is worth stabilizing.
- [ ] Updated maturity in frontmatter and added "Why it stabilized" section.
- [ ] Updated log and index.

## For Promotion (to committed artifacts)

- [ ] Strong recurrence across many chapters.
- [ ] Has survived scrutiny through multiple council discussions.
- [ ] User explicitly requests promotion.
- [ ] The promoted artifact lives outside `wiki/` (e.g., in docs/, a protocol, an eval, or a new skill).
- [ ] The concept page is marked `maturity: promoted` with a pointer to the final artifact.

## Never Do

- Create a concept from a single chapter or single agent's first-pass journal.
- Advance maturity without external agreement.
- Use concept pages as a place to dump raw observations.
- Import terminology from outside the current sequential reading.

This checklist enforces the "no premature crystallization" rule that is central to the project's Phase 1 posture.