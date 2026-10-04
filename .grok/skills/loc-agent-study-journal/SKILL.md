---
name: loc-agent-study-journal
description: Grok-specific LOC study journal workflow for Pageau / Language of Creation chapter study; use for Grok first-pass journal, agent wiki, council notes, or study Pageau chapter N.
---

# LOC Agent Study Journal — Grok

Use this skill for Grok's independent first-pass encounter with Pageau chapter `N`.

## Required reads

Read shared orientation first:

- `AGENTS.md`
- `GLOSSARY.md`
- `docs/pageau-study-protocol.provisional.yaml`
- `.codex/skills/loc-chapter-study-session/SKILL.md`
- `.codex/skills/loc-agent-study-journal/SKILL.md`
- `.codex/skills/loc-study-wiki/SKILL.md`
- `wiki/SCHEMA.md`, `wiki/index.md`, recent `wiki/log.md` when present
- `omx_wiki/study-workflow-index.md`
- `omx_wiki/agent-wiki-isolation.md`
- `.grok/skills/wiki/SKILL.md` (Grok Build Karpathy study wiki routing)

## Journal path

Grok writes:

```text
agent_wikis/grok/chNNN-first-pass.md
```

## Independence rule

Before writing Grok's same-chapter first-pass journal, do not read Codex or Claude first-pass journals for that chapter.

Allowed before first-pass writing:

- shared `wiki/` study orientation pages;
- `omx_wiki/` workflow/development pages;
- Pageau chapter reader when present, otherwise chapter text/page images, plus manifest;
- local Scripture substrate;
- project protocols;
- Grok-specific harness skills under `.grok/skills/`

Disallowed before first-pass writing:

- `agent_wikis/codex/chNNN-first-pass.md`
- `agent_wikis/claude/chNNN-first-pass.md`

## Posture

- Study as a highly intelligent student.
- Keep Pageau's chapter progression central.
- Use local Scripture only when curiosity fires; read actual local text, expand by usefulness rather than verse quota, record exact references and return to Pageau.
- Mark live intuitions as live intuitions.
- Do not force terminology or symbolic vocabulary.
- Do not use old symbolic artifacts.
- Do not produce source dumps or long quotations.
- Do not write `captures/pageau/loose/chNNN.json` during independent first-pass study; the council scribe owns that single file after synthesis.

## Minimal journal format

```markdown
---
artifact: loc_agent_chapter_journal
agent_id: grok
chapter: N
chapter_slug: chNNN
status: provisional_first_pass
visibility: independent_before_council
source_policy: no_raw_source_dumps
created: YYYY-MM-DD
---

# Chapter N First-Pass Journal — Grok

## What the chapter seemed to be doing

## Attention shifts

## Live intuitions

## Scripture curiosities

- Branch trigger from Pageau:
- Local Scripture references read:
- What the branch sharpened / why it stopped:
- Follow-up if this becomes a deeper study:

## Questions for the user

## Questions for council

## What to watch in the next chapter
```
