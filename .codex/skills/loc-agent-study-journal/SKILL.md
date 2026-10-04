---
name: loc-agent-study-journal
description: Create or update isolated LOC agent-specific study journals for Pageau / Language of Creation chapter study; use for "agent wiki", "agent-specific wiki", "Claude journal", "Grok journal", "Codex journal", "first-pass notes", "council journal", "study journal", or "write my chapter journal".
---

# LOC Agent Study Journal

Use this skill when an agent needs its own first-pass study journal before council synthesis. This is a project-specific wrapper around local markdown journaling. It is separate from the Karpathy-style study `wiki/` and the project-development `omx_wiki/`.

## Directory roles

- `wiki/` — Karpathy-style study wiki for Pageau/Scripture sources, recurring concepts, entities, and questions. Council synthesis source pages live here after independent first passes.
- `omx_wiki/` — committed project-development wiki: coding decisions, workflow decisions, skill inventory, and runbooks.
- `agent_wikis/{agent_id}/` — independent first-pass chapter journals for Codex, Claude, Grok, or another agent.
- `captures/pageau/loose/` — scribe-owned structured chapter distillation after council synthesis, not an independent-agent scratchpad.

Use the project-local `loc-study-wiki` / Claude `wiki` override for study-wiki operations. Do not route LOC study synthesis into `omx_wiki/`.

## First-pass independence rule

Before writing `agent_wikis/{agent_id}/chNNN-first-pass.md`:

1. Read shared orientation:
   - `AGENTS.md`
   - `GLOSSARY.md`
   - `docs/pageau-study-protocol.provisional.yaml`
   - `.codex/skills/loc-chapter-study-session/SKILL.md`
   - `wiki/SCHEMA.md`, `wiki/index.md`, and recent `wiki/log.md` when they exist
   - relevant workflow pages in `omx_wiki/`
2. Do **not** read other agents' first-pass notes for the same chapter.
3. Read local Pageau and Scripture sources as needed. For Pageau, prefer `corpus/pageau/chapters/chNNN/reader.md` when present; otherwise fall back to `text.md` plus direct inspection of `pages/*.png` as needed. Scripture branches should be anchored in actual local text (`sources/scripture/osb_markdown/` or `corpus/scripture/verses.jsonl`), expanded by usefulness rather than quota, and recorded with exact references plus branch reason.
4. Write the agent journal.
5. Only after first-pass notes exist may a council synthesis compare agents.

## Journal path

Use:

```text
agent_wikis/{agent_id}/chNNN-first-pass.md
```

Examples:

```text
agent_wikis/codex/ch001-first-pass.md
agent_wikis/claude/ch001-first-pass.md
agent_wikis/grok/ch001-first-pass.md
```

## Journal format

Use `references/agent-journal-template.md`.

Minimum fields:

- `artifact: loc_agent_chapter_journal`
- `agent_id`
- `chapter`
- `chapter_slug`
- `status: provisional_first_pass`
- `visibility: independent_before_council`
- `source_policy: no_raw_source_dumps`

## Boundaries

- No long source quotations or source-text dumps.
- No fixed symbolic vocabulary from first impressions.
- No old symbolic schemas, maps, embeddings, graphs, or chapter analyses.
- Keep live intuitions marked as live intuitions.
- The goal is intelligent encounter, not product/MCP design.
- Do not write `captures/pageau/loose/chNNN.json` during independent first-pass study; the council scribe owns the single capture file after synthesis.

## Output

Report:

- journal path written;
- whether other-agent notes were avoided before writing;
- top live intuition;
- top question for user dialogue;
- whether a later council synthesis is now ready.

## Runtime notes for tool-using agents (Grok, Claude Code, etc.)

- Use your native file tools (write, search_replace, run_terminal_command with cat/echo) to emit the journal at the exact path using the template.
- After writing, you may run `python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py` when the study wiki exists.
- The independence rule is enforced by **you** reading only the listed shared surfaces before writing your own `agent_wikis/{your-agent_id}/chNNN-first-pass.md`.
- See `agent_wikis/README.md`, the per-agent guard files (`agent_wikis/{id}/README.md`), and `docs/agent-prompts/grok-loc-journal-instructions.md` (when acting as grok) for the expanded harness view.
