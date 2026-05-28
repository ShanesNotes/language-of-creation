---
title: "Harness Skill Build Prompts"
tags: ["skills", "harness", "claude", "grok", "codex"]
created: 2026-05-24T13:56:38.974Z
updated: 2026-05-24T13:56:38.974Z
sources: []
links: []
category: reference
confidence: medium
schemaVersion: 1
---

# Harness Skill Build Prompts

Copy-paste prompts for Codex, Claude, and Grok are stored in `docs/agent-prompts/build-loc-journal-skills.md`.

The concrete Grok harness instruction artifact is `docs/agent-prompts/grok-loc-journal-instructions.md`.

Purpose: each harness should use LOC-specific chapter/journal/wiki behavior:

- `agent_wikis/{agent_id}/` for independent first-pass journals;
- `wiki/` for Karpathy-style study synthesis and recurrence tracking;
- `omx_wiki/` for project-development memory;
- `captures/pageau/loose/` only for optional scribe-owned structured distillation.
