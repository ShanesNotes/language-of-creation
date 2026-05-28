---
title: "Agent Wiki Isolation"
tags: ["agent-wikis", "council", "study-mode", "wiki"]
created: 2026-05-24T13:55:53.032Z
updated: 2026-05-24T13:55:53.032Z
sources: []
links: []
category: convention
confidence: medium
schemaVersion: 1
---

# Agent Wiki Isolation

LOC separates independent encounter, compounding study synthesis, and project-development memory.

Directory roles:

- `agent_wikis/{agent_id}/` holds independent first-pass chapter journals for Codex, Claude, Grok, or another agent.
- `wiki/` is the Karpathy-style study wiki: committed council synthesis source pages under `sources/`, plus local recurring concept pages, entities, questions, index, and log.
- `captures/pageau/loose/` holds optional scribe-owned structured chapter distillation after council synthesis. First-pass agents do not write it.
- `omx_wiki/` holds project-development decisions and workflow records only.

Rule: each agent may read shared `wiki/` orientation and `omx_wiki/` workflow pages before study, but must not read another agent's same-chapter first-pass journal before writing its own.

Use the project-local LOC wiki/study skills for this routing.

See also:
- `agent_wikis/README.md`
- `docs/agent-prompts/grok-loc-journal-instructions.md`
- `.codex/skills/loc-agent-study-journal/`
- `.codex/skills/loc-study-wiki/`
