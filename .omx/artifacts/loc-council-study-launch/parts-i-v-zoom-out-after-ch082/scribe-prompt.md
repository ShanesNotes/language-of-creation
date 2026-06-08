In `/home/ark/language-of-creation`, act as the designated Codex scribe for the LOC Parts I-V zoom-out after Chapter 82.

## Required inputs

Read these independent zoom-outs:

- `agent_wikis/codex/parts-i-v-zoom-out-after-ch082.md`
- `agent_wikis/claude/parts-i-v-zoom-out-after-ch082.md`
- `agent_wikis/grok/parts-i-v-zoom-out-after-ch082.md`

Read shared substrate:

- `wiki/sources/council-synthesis-parts-i-iv.md`
- `wiki/sources/council-synthesis-ch053.md` through `wiki/sources/council-synthesis-ch082.md` as needed for verification.

## Write

Create `wiki/sources/council-synthesis-parts-i-v.md` as a council synthesis source page.

Use frontmatter:

```yaml
---
type: source
created: 2026-06-02
updated: 2026-06-02
sources:
  - agent_wikis/codex/parts-i-v-zoom-out-after-ch082.md
  - agent_wikis/claude/parts-i-v-zoom-out-after-ch082.md
  - agent_wikis/grok/parts-i-v-zoom-out-after-ch082.md
  - wiki/sources/council-synthesis-parts-i-iv.md
  - wiki/sources/council-synthesis-ch053.md
  # continue through ch082
confidence: medium
tags: [loc, pageau, council, parts-i-v, zoom-out, calibration]
---
```

Body requirements:

- Title: `# Council Synthesis — Parts I-V Zoom-Out`
- Kind/scope/status block with `provisional_council_calibration`.
- Source zoom-outs list.
- Key movement.
- Agent perspectives.
- Convergences.
- Productive disagreements.
- What Part V confirmed from Parts I-IV.
- What Part V corrected, narrowed, or made dangerous.
- Candidate recurring threads for Part VI.
- Resistance / tension audit.
- Diagram/evidence status and transcript debt.
- Scripture anchor map using exact references already recorded by source zoom-outs/syntheses, no new verse hunting.
- Questions for user dialogue.
- What to watch in Chapter 83 / Part VI.
- Artifact consequences.

Boundaries:

- No long Pageau or Scripture quotations.
- No external commentary, old schemas, embeddings, maps, graph annotations, or prior archive analyses.
- Do not promote final ontology. Keep claims provisional and evidence-linked.
- Preserve disagreements between Codex, Claude, and Grok.
- Keep Pageau/source evidence distinct from scribe inference.
- Do not create `captures/pageau/loose/` artifacts.

After writing, run:

```bash
python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py
python3 tools/validate_phase1.py
```

Report changed files and validation evidence. Do not call `omx ultragoal checkpoint` and do not mutate Codex goal state.
