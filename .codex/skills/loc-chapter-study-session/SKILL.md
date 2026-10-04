---
name: loc-chapter-study-session
description: Start a Language of Creation / Pageau chapter-N study session for LOC Phase 1; use for "initiate Phase 1", "start chapter study", "study Pageau chapter N", "encounter chapter N", "LOC chapter N", "Language of Creation chapter N", "council study", "Codex Claude Grok council", "agent-specific wiki", "loose capture", or dialogic chapter walkthrough.
---

# LOC Chapter Study Session

Use this skill to begin or continue a **chapter-by-chapter, dialogic encounter** with Pageau's *The Language of Creation*. It replaces broad "initiate Phase 1" framing with a simple chapter-N session that can be run independently by Codex, Claude, Grok, or another agent before council discussion.

## Core posture

- Study like a highly intelligent student: attentive, curious, synthetic, self-correcting.
- Keep Pageau chapter progression dense and sequential.
- Let the symbolic worldview-language evolve through reading; do not force terminology.
- Use local Scripture ingestion as a curiosity-led resonance field, not pretrained recall.
- Keep Scripture exploration broad and judgment-led: no fixed verse quota, no automatic cross-reference chains.
- Treat Chapters 1-3 as possibly orienting; do not force symbolic extraction.
- Current focus is Pageau encounter and dialogue, not MCP design.

## Start workflow

1. **Identify the chapter and agent.**
   - Chapter must be a Pageau chapter number `N`; start at `1` unless the user explicitly initiates a later chapter.
   - Pageau has 84 numbered chapters; the corpus has 85 packages because `chapter_number: 0` is the Introduction.
   - Normal progression signal is the prior chapter council synthesis source page in `wiki/sources/`; a valid prior capture remains a backward-compatible signal.
   - Set `agent_id` from the current agent/runtime when obvious, or use `codex`, `claude`, `grok`, or another user-provided label.

2. **Load orientation, not old symbolic schema.**
   - Read `GLOSSARY.md`.
   - Read `docs/pageau-study-protocol.provisional.yaml`.
   - Query/read `wiki/` study pages for current study synthesis and unresolved questions when they exist; use `omx_wiki/` only for project workflow/development records.
   - Do not import old symbolic maps, verse indexes, embeddings, graphs, or old chapter analyses.

3. **Check local readiness.**
   - Run `python3 tools/validate_phase1.py`.
   - Do not require `tools/capture.py check-gate` for independent first-pass study; capture gate is only needed by a later scribe who writes structured capture.
   - Do not create or update `captures/pageau/loose/chNNN.json` during independent first-pass study. That single file is council-scribe owned after synthesis.

4. **Encounter the chapter.**
   - Read `corpus/pageau/chapters/chNNN/manifest.json`.
   - If `corpus/pageau/chapters/chNNN/reader.md` exists, read it as the primary source-private chapter encounter surface.
   - If `reader.md` is missing, fall back to `text.md` plus direct inspection of `pages/*.png` as needed to preserve Pageau's text-image context.
   - Preserve dense attention to Pageau's progression before branching.
   - Branch into local Scripture only when curiosity fires; return to the chapter.
   - Scripture branch mechanics:
     - start with Pageau's explicit reference when present;
     - otherwise use targeted local search in `corpus/scripture/verses.jsonl` or contiguous reading in `sources/scripture/osb_markdown/`;
     - read enough local context to sharpen the live Pageau question, not a fixed number of verses;
     - stop when the branch becomes a separate study or starts displacing the chapter thread;
     - record exact references, why the branch opened, and what to revisit later.

5. **Produce agent-specific study artifacts.**
   - Add an isolated agent-specific journal under `agent_wikis/{agent_id}/chNNN-first-pass.md`.
   - Use project-local skill `loc-agent-study-journal` for journal format and independence rules when available.
   - Use the session packet shape in `references/council-session-packet.md`.
   - Do not create `wiki/concepts/` pages during first-pass study; recurrence is tracked after council synthesis.
   - For Grok runtime: also consult `docs/agent-prompts/grok-loc-journal-instructions.md` and `agent_wikis/README.md`.

6. **Prepare for dialogue/council.**
   - Surface live intuitions as live intuitions, not conclusions.
   - Include questions for the user and council.
   - If multiple agents are studying, do not read other agents' notes before producing the first-pass agent-specific journal unless the user explicitly requests synthesis.

## Output rule

End each session with:

- agent journal path created or updated;
- highest-value live intuition;
- questions for dialogue;
- what should be revisited after the next chapter.

Keep outputs non-substitutive: no long quotations, no source-text dumps, no final symbolic vocabulary from first impressions.
