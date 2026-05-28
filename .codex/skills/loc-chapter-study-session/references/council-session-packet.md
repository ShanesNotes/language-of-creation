# Council Session Packet

Use this shape for each agent's first-pass chapter journal and final user-facing packet.

```yaml
artifact: loc_chapter_study_packet
status: provisional
agent_id: codex|claude|grok|other
chapter: N
chapter_slug: chNNN
source_refs:
  pageau_manifest: corpus/manifests/pageau_manifest.json
  chapter_manifest: corpus/pageau/chapters/chNNN/manifest.json
  chapter_reader_primary: corpus/pageau/chapters/chNNN/reader.md
  chapter_text_fallback: corpus/pageau/chapters/chNNN/text.md
  chapter_page_images_fallback: corpus/pageau/chapters/chNNN/pages/*.png
  scripture_local: sources/scripture/osb_markdown/ or corpus/scripture/verses.jsonl
study_posture:
  - dense_pageau_progression
  - curiosity_led_scripture_ingestion
  - no_forced_terminology
  - live_intuitions_not_conclusions
first_encounter:
  orienting_movement: []
  attention_shift: []
  live_intuitions: []
  scripture_curiosities:
    - branch_trigger_from_pageau: ""
      local_references_read: []
      what_sharpened: ""
      why_stopped: ""
  questions_for_user: []
  questions_for_council: []
artifact_updates:
  agent_journal: agent_wikis/<agent_id>/chNNN-first-pass.md
  validation_status: unknown|passed|failed
next_revisit:
  - what to watch in the next chapter
```

Council rhythm:

1. Each agent studies independently first.
2. Each agent writes its own `agent_wikis/{agent_id}/` first-pass journal. Agents do not write the shared loose capture.
3. The user compares agent notes in dialogue.
4. Only after first-pass independence and user scribe designation, run `loc-council-synthesis` or its script to create `wiki/sources/council-synthesis-chNNN.md`.
5. Preserve first-pass journals; synthesis links back to them and remains provisional.
6. If recurring threads appear across 2+ source/chapter pages, the scribe may create/update `wiki/concepts/<thread>.md` as `maturity: emerging`.
7. If structured capture is useful, the council scribe owns `captures/pageau/loose/chNNN.json` after synthesis.

Supporting references for harnesses:
- agent_wikis/README.md (full isolation contract)
- docs/agent-prompts/grok-loc-journal-instructions.md (Grok-specific rules when agent_id=grok)
- docs/agent-prompts/build-loc-journal-skills.md (prompts used to create the harness skills)
