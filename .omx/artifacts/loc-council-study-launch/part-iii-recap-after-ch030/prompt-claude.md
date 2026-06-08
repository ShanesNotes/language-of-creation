In `/home/ark/language-of-creation`, run an independent LOC council recap overview session as `agent_id=claude`.

Use the same recap contract as the other council agents. The only agent-specific values in this invocation are:

```yaml
recap_scope: pageau_part_iii_after_ch030
working_chapter_span: 14-30
agent_id: claude
recap_output: agent_wikis/claude/part-iii-recap-after-ch030.md
```

## Important framing

The user is treating Chapter 30 as the end of Part III / the close of the long human-scale example arc. Honor that as the working study frame.

Do not spend the recap arguing the archive boundary. It is acceptable to note briefly that local neutral metadata and the physical title-page placement create a boundary wrinkle, but the recap should answer the user's actual frame: **what did Chapters 14-30 teach the council before moving into Chapter 31 / Time and Space?**

## Required orientation

Read shared orientation before writing:

1. `AGENTS.md`
2. `CONTEXT.md`
3. `docs/pageau-study-protocol.provisional.yaml`
4. `.codex/skills/loc-agent-study-journal/SKILL.md`
5. `.codex/skills/loc-study-wiki/SKILL.md`
6. `wiki/SCHEMA.md`, `wiki/index.md`, and recent `wiki/log.md`
7. Your own agent directory README if present: `agent_wikis/claude/README.md`

### claude-specific harness skills

These override or supplement the shared `.codex/` skills for your runtime:

- `.claude/skills/loc-agent-study-journal/SKILL.md`
- `.claude/skills/loc-council-synthesis/SKILL.md`
- `.claude/skills/wiki/SKILL.md`

Read these after the shared skills above; where they conflict, follow the harness-specific version.

## Shared recap sources

Read the council source pages for Chapters 14-30 as the common recap substrate:

- `wiki/sources/council-synthesis-ch014.md`
- `wiki/sources/council-synthesis-ch015.md`
- `wiki/sources/council-synthesis-ch016.md`
- `wiki/sources/council-synthesis-ch017.md`
- `wiki/sources/council-synthesis-ch018.md`
- `wiki/sources/council-synthesis-ch019.md`
- `wiki/sources/council-synthesis-ch020.md`
- `wiki/sources/council-synthesis-ch021.md`
- `wiki/sources/council-synthesis-ch022.md`
- `wiki/sources/council-synthesis-ch023.md`
- `wiki/sources/council-synthesis-ch024.md`
- `wiki/sources/council-synthesis-ch025.md`
- `wiki/sources/council-synthesis-ch026.md`
- `wiki/sources/council-synthesis-ch027.md`
- `wiki/sources/council-synthesis-ch028.md`
- `wiki/sources/council-synthesis-ch029.md`
- `wiki/sources/council-synthesis-ch030.md`

You may also consult your own first-pass journals for this span to recover your agent-specific through-line:

- `agent_wikis/claude/ch014-first-pass.md`
- `agent_wikis/claude/ch015-first-pass.md`
- `agent_wikis/claude/ch016-first-pass.md`
- `agent_wikis/claude/ch017-first-pass.md`
- `agent_wikis/claude/ch018-first-pass.md`
- `agent_wikis/claude/ch019-first-pass.md`
- `agent_wikis/claude/ch020-first-pass.md`
- `agent_wikis/claude/ch021-first-pass.md`
- `agent_wikis/claude/ch022-first-pass.md`
- `agent_wikis/claude/ch023-first-pass.md`
- `agent_wikis/claude/ch024-first-pass.md`
- `agent_wikis/claude/ch025-first-pass.md`
- `agent_wikis/claude/ch026-first-pass.md`
- `agent_wikis/claude/ch027-first-pass.md`
- `agent_wikis/claude/ch028-first-pass.md`
- `agent_wikis/claude/ch029-first-pass.md`
- `agent_wikis/claude/ch030-first-pass.md`

You may consult `wiki/concepts/` and `wiki/questions/` pages when a recurring thread matters, especially trackers already linked by the Chapter 30 synthesis. Do not bulk-copy them; use them to orient.

## Independence rule

Before writing `agent_wikis/claude/part-iii-recap-after-ch030.md`, do **not** read or list these peer recap outputs if they exist:

- `agent_wikis/codex/part-iii-recap-after-ch030.md`
- `agent_wikis/grok/part-iii-recap-after-ch030.md`

Do not write `wiki/sources/council-synthesis-part-iii.md`. Do not write `captures/pageau/loose/*.json`. Do not create or update `wiki/concepts/`, `wiki/questions/`, `wiki/index.md`, or `wiki/log.md`. The later user-designated scribe owns shared recap synthesis and wiki updates.

## Recap posture

This is not a chapter first-pass and not a final ontology. Produce a high-level, evidence-linked overview of the movement from Chapter 14 through Chapter 30.

Prefer a council-ready shape:

1. **One-paragraph thesis** — what Part III / the human-scale arc trained us to perceive.
2. **Movement by clusters** — e.g. humanity/image, body/breath, food/naming/hospitality/sex, scales, Exodus/law/authority, genealogy, temple/cherubim, geography/ladder.
3. **What stabilized enough to carry forward** — use provisional language; name specific chapter anchors.
4. **What remains unresolved or dangerous to over-crystallize** — moral tensions, translation tensions, diagram overread risks, local Scripture controls.
5. **Diagram arc** — what the visual grammar did across this span, without turning diagrams into a fixed schema.
6. **Scripture anchor map** — list exact local references already opened in the council sources; if you open new local Scripture, record exact refs and branch reason.
7. **Agent-specific through-line** — what your own agent kept seeing that may help the later council synthesis.
8. **Questions for the user** — 3-5 high-leverage questions for the recap conversation.
9. **Prompts for the council scribe** — what should be preserved when the shared Part III recap synthesis is written.
10. **What to watch in Chapter 31 / Part IV** — how this recap should discipline the next section.

## Boundaries

- Phase 1 sources only: local Pageau package and local OSB Scripture mirror through existing council source pages or direct local checks.
- No old symbolic maps, schemas, embeddings, prior analyses, or Orthodox commentary.
- No source-private text dumps and no long Pageau or Scripture quotations.
- Do not flatten disagreement into consensus.
- Keep claims reversible and status-tagged: `provisional`, `strong evidence`, `live intuition`, `control`, `overreach risk`.
- The goal is symbolic perception training, not a verse annotation database.

## Output

Write `agent_wikis/claude/part-iii-recap-after-ch030.md`.

End with:

- recap path written;
- confirmation peer recap outputs were not read before writing;
- highest-value Part III intuition, marked as intuition;
- top 3 unresolved controls;
- questions for user dialogue;
- what to watch in Chapter 31 / Part IV.
