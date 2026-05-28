---
title: "Chapter Progression Gate"
tags: ["chapter-progression", "council", "synthesis", "capture"]
created: 2026-05-24T14:26:37.919Z
updated: 2026-05-24T14:26:37.919Z
sources: []
links: []
category: decision
confidence: medium
schemaVersion: 1
---

# Chapter Progression Gate

Decision: chapter progression is user-initiated, with tooling providing completion signals.

Normal rhythm:

1. User initiates Chapter N study.
2. Agents write independent first-pass journals under `agent_wikis/{agent_id}/chNNN-first-pass.md`.
3. A user-designated scribe creates `wiki/sources/council-synthesis-chNNN.md`.
4. User may then initiate Chapter N+1.

Gate signal:

- Normal: prior chapter council synthesis source page exists in `wiki/sources/`.
- Backward-compatible: prior chapter loose capture exists and validates.

Why: loose captures are optional scribe-owned structured distillations, so they cannot be the required progression gate. Council synthesis is the natural completion signal for a chapter while preserving the user as chapter initiator.
