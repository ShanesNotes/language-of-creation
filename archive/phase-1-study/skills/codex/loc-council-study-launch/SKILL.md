---
name: loc-council-study-launch
description: Generate equal per-agent invocation prompts for independent LOC/Pageau chapter study across Codex, Claude, Grok, or another council; use for "launch chapter study for all agents", "invoke chapter N equally", "council study launch", "prepare Codex Claude Grok prompts", or "start all agents on Pageau chapter N".
---

# LOC Council Study Launch

Use this skill to create identical first-pass study instructions for multiple agents while preserving council independence.

## What this does

- Builds one prompt per agent from the same template.
- Varies only `agent_id`, peer-journal exclusions, and journal path.
- Checks Pageau reader readiness before launch by default.
- Writes prompt packets under `.omx/artifacts/loc-council-study-launch/chNNN/`.

It does **not** study the chapter, read peer journals, write captures, create wiki concepts, or synthesize council output.

## Command

```bash
python3 .codex/skills/loc-council-study-launch/scripts/build_study_invocations.py --chapter N
```

Options:

```bash
--agents codex,claude,grok      # default
--allow-pending-reader          # generate prompts even if strict reader readiness fails
--output-root .omx/artifacts/loc-council-study-launch
```

## Workflow

1. Run the command for the chapter.
2. Give each generated `prompt-<agent>.md` to that agent's terminal/session.
3. Each agent writes only its own `agent_wikis/<agent>/chNNN-first-pass.md`.
4. After independent journals exist, use `loc-council-synthesis` with a user-designated scribe.

## Boundaries

- Do not merge agents at launch time; equality means same task, not shared context.
- Do not include source-private Pageau text in generated prompts.
- Do not bypass reader readiness unless the user explicitly accepts pending visual transcripts.
- Do not let any agent read peer same-chapter journals before its own first-pass journal is written.
