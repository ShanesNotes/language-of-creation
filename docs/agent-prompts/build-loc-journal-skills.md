# Build LOC Journal + Study Wiki Skills — Agent Prompts

Use these prompts to ask each harness to create or verify project-specific LOC study skills. The goal is independent first-pass journals plus a Karpathy-style compounding study wiki, with project-dev memory kept separate in `omx_wiki/`.

## Shared architecture

- `wiki/` — Karpathy-style study wiki for Pageau/Scripture learning: committed `sources/` council pages plus local gitignored `concepts/`, `entities/`, `questions/`, `index.md`, `log.md`, and `SCHEMA.md`.
- `agent_wikis/{agent_id}/` — committed independent first-pass chapter journals.
- `captures/pageau/loose/` — optional scribe-owned structured distillation after council synthesis.
- `omx_wiki/` — committed project-development memory: coding decisions, workflow records, skill inventory, runbooks.
- Pageau has 84 numbered chapters. The corpus has 85 packages because it includes the Introduction as `chapter_number: 0`.

## Prompt for Codex

```text
In /home/ark/language-of-creation, build/verify the project-local LOC chapter study workflow.

Required behavior:
- Use `wiki/` as the Karpathy-style study wiki for Pageau/Scripture synthesis and recurrence tracking.
- Keep `omx_wiki/` for project-development memory only.
- Use `agent_wikis/codex/` for Codex first-pass chapter journals.
- Use `.codex/skills/loc-agent-study-journal/` for agent journal behavior.
- Use `.codex/skills/loc-study-wiki/` for study wiki query/lint/recurrence/promotion behavior.
- Keep `.codex/skills/loc-chapter-study-session/` wired to both skills.
- Council synthesis writes `wiki/sources/council-synthesis-chNNN.md`.
- Concept pages are created when tracking a connection helps future reading; maturity starts as emerging and must preserve evidence, tensions, and uncertainty.
- Validate with quick_validate.py for project-local skills, `python3 tools/validate_phase1.py`, `python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py`, and unit tests.

Output:
- changed files;
- validation evidence;
- any remaining harness gaps for Claude/Grok parity.
```

## Prompt for Claude

```text
In /home/ark/language-of-creation, create/verify Claude-specific LOC study skills for this project only.

Required LOC behavior:
- Read shared orientation from `AGENTS.md`, `GLOSSARY.md`, `docs/pageau-study-protocol.provisional.yaml`, `.codex/skills/loc-chapter-study-session/SKILL.md`, `.codex/skills/loc-agent-study-journal/SKILL.md`, `.codex/skills/loc-study-wiki/SKILL.md`, and `wiki/SCHEMA.md` when present.
- Treat `wiki/` as the Karpathy-style study wiki for synthesis and recurrence.
- Treat `omx_wiki/` as project-development memory only.
- Write Claude first-pass chapter journals under `agent_wikis/claude/chNNN-first-pass.md`.
- Before writing Claude's first-pass journal, do not read `agent_wikis/codex/chNNN-first-pass.md` or `agent_wikis/grok/chNNN-first-pass.md` for the same chapter.
- Keep notes non-substitutive: no long quotations, no source dumps, no fixed symbolic vocabulary from first impressions.
- Preserve live intuitions as live intuitions.
- Council synthesis after independence writes `wiki/sources/council-synthesis-chNNN.md`.

Create/verify Claude harness skills that support:
- "study Pageau chapter N"
- "write Claude first-pass journal"
- "prepare for council"
- "query/lint/update the LOC study wiki"

Output:
- skill/prompt files created or changed;
- exact first-pass journal path pattern;
- exact council synthesis path pattern;
- how Claude avoids peer journals before its own first pass;
- validation or manual checks performed.
```

## Prompt for Grok

```text
In /home/ark/language-of-creation, create/verify a Grok-specific LOC study journal instruction/skill for this project only.

LOC uses:
- `wiki/` for Karpathy-style Pageau/Scripture study synthesis and recurrence tracking;
- `omx_wiki/` for project-development memory only;
- `agent_wikis/grok/` for Grok independent first-pass journals;
- `captures/pageau/loose/` for optional scribe-owned structured distillation after council synthesis.

Required behavior:
- Read shared orientation from `AGENTS.md`, `GLOSSARY.md`, `docs/pageau-study-protocol.provisional.yaml`, `wiki/SCHEMA.md` when present, and project-local skill docs if accessible.
- Write first-pass Grok journals to `agent_wikis/grok/chNNN-first-pass.md`.
- Do not read `agent_wikis/codex/chNNN-first-pass.md` or `agent_wikis/claude/chNNN-first-pass.md` for the same chapter before writing Grok's first-pass journal.
- Do not write `captures/pageau/loose/chNNN.json` during first-pass study; the council scribe owns that single file after synthesis.
- Study Pageau chapter N as a high-IQ student encountering the symbolic worldview-language, not as a database annotator.
- Use local Scripture exploration when curiosity fires, but keep Pageau chapter progression central: actual local text, exact references, branch reason, no fixed verse quota, return when the branch becomes a separate study.
- No long quotes, source dumps, fixed terminology, or old symbolic artifacts.
- Council synthesis after independence writes `wiki/sources/council-synthesis-chNNN.md` and may update `wiki/concepts/` when tracking a connection helps future reading.

Output:
- Grok skill/instruction artifact;
- first-pass journal template;
- independence rule;
- any validation/manual checklist.
```
