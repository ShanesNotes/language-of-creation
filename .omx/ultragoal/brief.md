# Ultragoal brief — finish LOC council study, Chapters 53-84

Create a durable aggregate Ultragoal plan for finishing the remaining Pageau / Language of Creation Phase 1 council study from Chapter 53 through Chapter 84 inclusive, continuing the same method used through Chapter 52.

Current known gate:
- `python3 tools/run_council_loop.py status --end 84 --json` reports completed_through 52 and next_chapter 53.
- `wiki/sources/council-synthesis-ch052.md` exists and validates.
- `wiki/sources/council-synthesis-parts-i-iv.md` is the transition zoom-out before Part V.

Method to preserve:
- Chapter-by-chapter sequential council loop with independent first-pass journals from `codex`, `claude`, and `grok`.
- Scribe-owned shared synthesis pages under `wiki/sources/council-synthesis-chNNN.md` after all independent journals exist.
- Local Scripture exploration only when triggered by the live Pageau chapter, with exact local references and no pretrained-recall substitutes.
- After a major part closes, generate equal per-agent zoom-out prompts before beginning the next part, then synthesize the zoom-outs as a shared source page.
- Preserve clean-room Phase 1: no old symbolic maps, old categories, embeddings, graph annotations, verse indexes, or external Orthodox commentary.
- Keep claims provisional/status-tagged; do not force a symbolic vocabulary or collapse disagreements into consensus.
- Do not publish raw Pageau text, long quotations, page images, or source-private dumps.

Story list:
- Chapter 53 council study loop — Humanity and the Garden of Eden
- Chapter 54 council study loop — Adam As Microcosm: The Blood and the Bones
- Chapter 55 council study loop — The Tree(s) of the Garden As Mediator(s) of Knowledge
- Chapter 56 council study loop — Adam As Microcosm: The Left and the Right
- Chapter 57 council study loop — The Definition of Sin
- Chapter 58 council study loop — Eating Forbidden Fruit
- Chapter 59 council study loop — Adam As Microcosm: Naked or Dressed
- Chapter 60 council study loop — Adam As Microcosm: Sleeping or Working
- Chapter 61 council study loop — The Symbolism of Work and Rectification
- Chapter 62 council study loop — The Symbolism of Dreaming and Wandering
- Chapter 63 council study loop — Trees and Snakes As Mediators of Knowledge
- Chapter 64 council study loop — Example: The Miracles of Moses I
- Chapter 65 council study loop — Example: The Miracles of Moses II
- Chapter 66 council study loop — The Symbolism of Clothing and Costumes
- Chapter 67 council study loop — The Symbolism of the Eyes
- Chapter 68 council study loop — Example: Grace in the Eyes of God
- Chapter 69 council study loop — The Symbolism of Cooking and Blood
- Chapter 70 council study loop — Adam's Descendants in Relation to Space and Time
- Chapter 71 council study loop — Sexuality As Microcosm: Male and Female Dominance
- Chapter 72 council study loop — Sexuality As Microcosm: Reproduction and Recreation
- Chapter 73 council study loop — Cain's Descendants in Relation to Space and Time
- Chapter 74 council study loop — Example: Nebuchadnezzar's Dream V
- Chapter 75 council study loop — Sexuality As Microcosm: Taboos and Cyclical Time
- Chapter 76 council study loop — Example: Jubilee and the Walls of Jericho II
- Chapter 77 council study loop — Example: Giants and Fallen Angels
- Chapter 78 council study loop — Example: Abraham Mediator II
- Chapter 79 council study loop — The Rainbow and Other Covenants
- Chapter 80 council study loop — The Symbolism of Wine and Fermentation
- Chapter 81 council study loop — Noah's Descendants in Relation to Space and Time
- Chapter 82 council study loop — Example: Building the Temple III
- Part V zoom-out after Chapter 82, before Part VI.
- Chapter 83 council study loop — A Metacognitive Model of the Universe
- Chapter 84 council study loop — Interpreting the Bible with the Language of Creation
- Final Parts I-VI / whole-study zoom-out after Chapter 84.

Final acceptance:
- `python3 tools/run_council_loop.py status --end 84 --json` reports completed_through 84.
- All Chapter 53-84 first-pass journals exist for codex/claude/grok.
- All `wiki/sources/council-synthesis-ch053.md` through `ch084.md` validate.
- `wiki/sources/council-synthesis-parts-i-v.md` and `wiki/sources/council-synthesis-parts-i-vi.md` exist as transition/final zoom-out source pages.
- `python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py` passes.
- `python3 tools/validate_phase1.py` passes.
