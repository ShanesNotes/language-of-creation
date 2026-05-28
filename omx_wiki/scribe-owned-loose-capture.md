---
title: "Scribe-Owned Loose Capture"
tags: ["capture", "council", "scribe", "agent-wikis", "study-wiki"]
created: 2026-05-24T14:21:09.464Z
updated: 2026-05-24T14:21:09.464Z
sources: []
links: []
category: decision
confidence: medium
schemaVersion: 1
---

# Scribe-Owned Loose Capture

Decision: `captures/pageau/loose/chNNN.json` is a single shared file owned by the council scribe after independent first-pass journals and council synthesis.

Why: three agents writing the same JSON file would create last-writer-wins loss, concurrent write risk, and redundant overlap with `agent_wikis/{agent_id}/chNNN-first-pass.md`.

Current ownership:

- First-pass agents write only `agent_wikis/{agent_id}/chNNN-first-pass.md`.
- The user-designated council scribe writes `wiki/sources/council-synthesis-chNNN.md`.
- If structured distillation is useful, the same scribe writes or updates `captures/pageau/loose/chNNN.json`.

First-pass journals are preserved. Loose capture is not independent evidence; it is scribe-owned structured distillation.
