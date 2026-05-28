---
title: "Harness Study Wiki Routing"
tags: ["wiki", "skills", "harness", "routing"]
created: 2026-05-24T15:45:00.000Z
updated: 2026-05-24T15:45:00.000Z
sources: []
links: ["karpathy-study-wiki-decision.md", "agent-wiki-isolation.md", "study-artifact-split.md"]
category: decision
confidence: high
schemaVersion: 1
---

# Harness Study Wiki Routing

Decision: all agent harnesses use the same LOC-specific wiki routing.

- Pageau/Scripture study synthesis uses `wiki/`.
- Durable council source pages and chapter gates use `wiki/sources/council-synthesis-chNNN.md`.
- Recurrence workshop files stay local under `wiki/concepts/`, `wiki/entities/`, `wiki/questions/`, `wiki/index.md`, `wiki/log.md`, and `wiki/SCHEMA.md` until promoted.
- First-pass journals use `agent_wikis/{agent_id}/chNNN-first-pass.md`.
- Project/coding/runtime decisions use `omx_wiki/`.

Codex, Claude, and Grok project-local wiki skills should only state this routing and the recurrence discipline. They should not carry legacy-project skill history.
