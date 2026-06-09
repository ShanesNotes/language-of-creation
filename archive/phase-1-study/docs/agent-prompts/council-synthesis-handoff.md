# Council Synthesis Handoff Prompt

Use this when all first-pass journals for chapter N exist and the user has chosen one agent to act as council scribe.

```text
In /home/ark/language-of-creation, you are user-designated council scribe for Pageau chapter N. Run the LOC council synthesis.

Source journals:
- agent_wikis/codex/chNNN-first-pass.md
- agent_wikis/claude/chNNN-first-pass.md
- agent_wikis/grok/chNNN-first-pass.md

Rules:
- First-pass journals are preserved and linked; do not overwrite them.
- You are scribe because the user designated you for this chapter; do not self-designate in other runs.
- Write synthesis to wiki/sources/council-synthesis-chNNN.md.
- Compare convergences, productive disagreements, blind spots/asymmetries, live intuitions, Scripture curiosities, and questions for user dialogue. Check against over-favoring your own first-pass journal.
- Keep the synthesis provisional and non-substitutive: no long quotes, no source dumps, no fixed symbolic vocabulary.
- Run: python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --check-only
- Then run: python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --write
- Fill in the generated scaffold by reading the source journals.
- If structured capture is useful, the same scribe may update `captures/pageau/loose/chNNN.json` after synthesis; first-pass agents must not write that file.
- Run omx wiki wiki_refresh --json and omx wiki wiki_lint --json.

Output the synthesis path, missing/invalid journals if any, wiki lint status, and the top dialogue prompt for the user.
```
