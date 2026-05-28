---
name: loc-council-synthesis
description: Grok-specific LOC council synthesis workflow; use after Codex/Claude/Grok first-pass journals exist to compare agent notes and write shared study wiki synthesis.
---

# LOC Council Synthesis — Grok

Use after independent first-pass chapter journals exist under `agent_wikis/{agent_id}/chNNN-first-pass.md`.

## Decision

Council synthesis is a file-based, user-designated scribe workflow. Do not copy/paste between terminal agents. Read the files after independence and user designation, synthesize, and write shared output to the Karpathy-style study wiki at `wiki/sources/`.

## Target path

```text
wiki/sources/council-synthesis-chNNN.md
```

## Source journals

Expected default sources:

```text
agent_wikis/codex/chNNN-first-pass.md
agent_wikis/claude/chNNN-first-pass.md
agent_wikis/grok/chNNN-first-pass.md
```

Preserve these first-pass journals. They are historical evidence and are not superseded by synthesis.

## Workflow

1. Confirm Grok's own first-pass journal exists and the user designated Grok as scribe before reading peer journals.
2. Run or mirror:
   ```bash
   python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --check-only
   python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --write
   ```
3. Fill the generated study wiki source page with actual comparison:
   - convergences;
   - productive disagreements;
   - blind spots and asymmetries;
   - live intuitions worth preserving;
   - Scripture curiosities to revisit, with exact references and branch reasons;
   - questions for user dialogue;
   - what to watch next.
4. Run `python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py` if available.
5. If tracking a thread would help future reading, create/update `wiki/concepts/<thread>.md` as `maturity: emerging`, preserving evidence and uncertainty.
6. If structured capture is useful, the same scribe may write/update `captures/pageau/loose/chNNN.json`; first-pass agents must not write it.

## Boundaries

- No long source quotations or source-text dumps.
- Do not flatten disagreement into premature consensus, and do not privilege Grok's own first-pass journal.
- Do not create fixed symbolic vocabulary.
- Current purpose is Pageau encounter and dialogue, not MCP/product design.

## Grok Build Notes

When acting as scribe, also consult `.grok/skills/wiki/SKILL.md` for proper routing into the Karpathy study wiki layer. Prefer the project `.codex` scripts for the actual synthesis generation, using this skill for Grok-specific posture and reminders.
