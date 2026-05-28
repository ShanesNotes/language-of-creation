---
title: "Council Synthesis Workflow"
tags: ["council", "synthesis", "agent-wikis", "workflow", "study-wiki"]
created: 2026-05-24T14:12:46.249Z
updated: 2026-05-24T15:35:00.000Z
sources: []
links: []
category: convention
confidence: medium
schemaVersion: 1
---

# Council Synthesis Workflow

Council synthesis is a file-based scribe workflow.

- First-pass journals remain in `agent_wikis/{agent_id}/chNNN-first-pass.md`.
- One user-designated scribe reads the journals after independence and writes `wiki/sources/council-synthesis-chNNN.md`. Agents do not self-designate.
- Prefer a separate scribe context for synthesis. It should not inherit one study agent's live reasoning as the dominant frame.
- The same scribe owns `captures/pageau/loose/chNNN.json` after synthesis if structured capture is useful.
- First-pass journals are preserved and linked; synthesis does not supersede them.
- The synthesis source page records candidate recurring threads.
- The synthesis page compares encounters; it does not paste long first-pass excerpts or flatten differences into consensus.
- Do not impose a fixed Chapter 1-4 moratorium on connections. Track useful emergent connections with provisional status instead of forcing or suppressing them.
- Create/update `wiki/concepts/<thread>.md` when tracking a connection helps future reading; maturity starts as `emerging`.
- Use `.codex/skills/loc-council-synthesis/` and its `build_council_synthesis.py` script to check readiness and scaffold the synthesis page.

Purpose: reduce manual copy/paste between terminal agents while preserving genuine independent encounters, making recurrence visible, and keeping the most interpretive step under explicit user designation.
