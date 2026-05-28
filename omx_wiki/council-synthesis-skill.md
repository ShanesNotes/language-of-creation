---
title: "Council Synthesis Skill"
tags: ["skill", "council", "synthesis", "study-wiki"]
created: 2026-05-24T14:12:46.700Z
updated: 2026-05-24T15:35:00.000Z
sources: []
links: []
category: convention
confidence: medium
schemaVersion: 1
---

# Council Synthesis Skill

Project-local skill: `.codex/skills/loc-council-synthesis/`.

Commands:

```bash
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --check-only
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --write
```

The script reads `agent_wikis/codex`, `agent_wikis/claude`, and `agent_wikis/grok`, validates frontmatter, and writes `wiki/sources/council-synthesis-chNNN.md` as a scaffold for the user-designated scribe to fill.

Chapter 1 trial finding: use a separate scribe context when possible. The synthesis context should read the journals after independence, then write a comparative page from scratch. The scaffold should preserve source links and section shape, but the final page should not paste long first-pass excerpts into the shared synthesis. Its job is to compare convergences, disagreements, asymmetries, Scripture branch choices, and candidate threads.

Chapter 1 policy update: do not hold connections behind a fixed Chapter 1-4 checkpoint. Let useful connections emerge naturally from the chapter and council dialogue, while keeping status provisional and evidence-linked.

Claude companion skill: `.claude/skills/loc-council-synthesis/SKILL.md`. Study wiki support skill: `.codex/skills/loc-study-wiki/`.
