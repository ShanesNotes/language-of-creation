# Grok Wiki Override / Pivot Guidance

When Grok Build detects wiki-related triggers inside `/home/ark/language-of-creation`, it must use the project-specific Karpathy-style study wiki architecture.

## The current correct architecture (post-pivot)

- `wiki/` = Karpathy-style compounding study synthesis layer for Pageau + Scripture: committed `sources/` council pages, plus local concepts/entities/questions/SCHEMA/index/log workshop files.
- `omx_wiki/` = committed project-development memory only (coding decisions, skill definitions, workflow, architecture notes, runbooks). Never put study content or recurrence tracking here.
- `agent_wikis/{agent_id}/` = committed independent first-pass chapter journals (historical record; never overwritten by synthesis).
- `captures/pageau/loose/` = optional, scribe-owned structured distillation written only after council synthesis.

The four project-local skills are the procedures:
- loc-study-wiki
- loc-council-synthesis (scribe workflow)
- loc-agent-study-journal
- loc-chapter-study-session

## Grok Build specific skill

`.grok/skills/wiki/SKILL.md` (plus `references/`) is the official project-local Grok Build skill, created using proper Grok skill creation tooling. It is the authoritative shadowing/routing layer.

It tells Grok Build:
- Route all "wiki ...", recurrence, concept, council synthesis, and study synthesis operations through `wiki/` + the four .codex/loc-* skills.
- Keep omx_wiki/ strictly for project workflow.
- Use the included workflows and recurrence checklist for operational discipline.

This is the direct Grok Build analogue to the `.claude/skills/wiki/SKILL.md` override created for Claude.

## Routing rule

For wiki-related work inside this repo, consult:
- `.grok/skills/wiki/SKILL.md`
- `docs/agent-prompts/grok-loc-journal-instructions.md`
- `.codex/skills/loc-study-wiki/SKILL.md`

Use the project `wiki/` for study, `omx_wiki/` for development memory, and the recurrence mechanism tied to council synthesis source pages.

## Recurrence rule reminder for Grok

Concepts are created when tracking a connection helps future reading. Maturity starts as emerging and progresses only with evidence + agreement. First-pass journals stay pristine.

This file + the .grok/skills/wiki/ override + the four .codex skills + the main Grok journal instructions together constitute the complete, committed Grok Build harness for the current LOC study wiki pivot.
