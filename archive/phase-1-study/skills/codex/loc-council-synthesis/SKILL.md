---
name: loc-council-synthesis
description: Collect independent LOC Pageau chapter journals and create or review a council synthesis; use for "council synthesis", "synthesize chapter N", "compare agent journals", "after Codex Claude Grok", "create council page", "reduce copy paste", or "chapter N council".
---

# LOC Council Synthesis

Use this skill after independent first-pass agent journals exist for a Pageau chapter. It turns file-based agent journals into a shared Karpathy-style study wiki source page without manual copy/paste between terminal agents.

## Core decision

Council synthesis is a **scribe workflow**:

- Agents write independent first-pass journals under `agent_wikis/{agent_id}/chNNN-first-pass.md`.
- First-pass journals are preserved; never overwrite or delete them after synthesis.
- One user-designated scribe agent reads all available first-pass journals and writes the shared synthesis page.
- The synthesis source page lives in `wiki/sources/council-synthesis-chNNN.md`.
- The synthesis page links back to each source journal.
- The same scribe owns the single `captures/pageau/loose/chNNN.json` file after synthesis if structured capture is useful.

## When to run

Run only after the user designates the current agent as scribe for that chapter and the current agent has permission to read peer journals. Normal trigger: Codex, Claude, and Grok have each written their first-pass `chNNN-first-pass.md` files, or the user explicitly accepts a partial synthesis.

## Commands

Check readiness without writing:

```bash
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --check-only
```

Create or update the shared synthesis draft:

```bash
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --write
```

Allow partial synthesis when one agent has not finished:

```bash
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --agents codex,claude,grok --allow-missing --write
```

## Scribe workflow

1. Confirm user designation for this chapter. If not designated, run check-only/readiness but do not finalize the shared synthesis page.
2. Run the check command.
3. If all required journals exist, run `--write`.
4. Open `wiki/sources/council-synthesis-chNNN.md`.
5. Replace scaffold bullets with actual synthesis after reading the journals:
   - convergences;
   - productive disagreements;
   - blind spots;
   - live intuitions worth preserving;
   - questions for user dialogue;
   - what to watch in the next chapter.
6. Update recurring threads:
   - record first sightings in **Candidate recurring threads**;
   - create or update `wiki/concepts/<thread>.md` when tracking the connection would help future reading, even on first appearance if the thread is live and evidence-linked;
   - concept pages start as `maturity: emerging` and stay provisional;
   - stable/promoted require repeated evidence and user/council agreement.
7. Run `python3 .codex/skills/loc-study-wiki/scripts/lint_study_wiki.py`.

## Boundaries

- Do not read peer same-chapter journals before the current agent first-pass journal exists and the user has designated/authorized synthesis.
- Do not include long source quotations or source-text dumps.
- Do not collapse disagreement into premature consensus.
- Do not promote one agent's reading into fixed symbolic language; explicitly check that the scribe is not privileging its own first-pass journal.
- Do not store council synthesis in `captures/` or `agent_wikis/`; shared study synthesis belongs in `wiki/sources/`.
- Do not let independent agents write the single loose capture file; avoid last-writer-wins by keeping it scribe-owned.

## Output

Report:

- journals found/missing;
- synthesis path;
- whether synthesis is full or partial;
- wiki lint status;
- one next dialogue prompt for the user.

Read `references/council-synthesis-template.md` for the intended page shape.
