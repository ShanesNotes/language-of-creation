# CLAUDE.md — Language of Creation (project memory)

Read this first, then **`PHASE-2-PLAN.md`** (the Phase 2 charter).

## What this repo is

Clean-room, agent-native symbolic intelligence lab. **Phase 1 (the study) is
complete** — 84 Pageau chapters + the Introduction read by a three-agent council
(Codex/Claude/Grok), producing council syntheses (`wiki/sources/`), ~28 emerging
concept trackers (`wiki/concepts/`), and first-pass journals (`agent_wikis/`).

**Phase 2 (now) composes a usable grammar for _reading_ the Language of
Creation** — broad enough to recognize the same patterns in Scripture, other
narratives, and built systems. Charter and reorg spec: `PHASE-2-PLAN.md`.

## The non-negotiable hierarchy (do not get this backwards)

> The Language of Creation is the generative order of reality itself, and
> **Scripture is its sacred, authoritative encoding** — the wellspring, not a test
> corpus. What we compose is a downstream, fallible **grammar for reading** that
> order: an instrument, never the order itself, always answerable to the source.
> Other narratives and built systems carry the same patterns **by participation**;
> finding them there confirms the patterns are real, with Scripture as the
> standard that lets us recognize them at all.

Never treat the composed vocabulary as "the language," or Scripture as "one corpus
among many." If any output drifts toward a fixed symbol→meaning decoder or flattens
Scripture into data, stop and re-read `PHASE-2-PLAN.md` §2.1.

## Current state

- **Nothing reorganized yet** — the repo is still in its Phase 1 layout.
- `PHASE-2-PLAN.md` §3 = the reorg spec (archive study machinery, keep findings as
  the evidence base, rewrite direction docs). §4 = the recommended first pass.
- Branch `claude/awesome-wozniak-UYfP2` → PR #1. Keep work on this branch.

## Working surfaces

- `PHASE-2-PLAN.md` — charter + reorg spec + first execution pass.
- `wiki/concepts/`, `wiki/sources/` — the evidence base every primitive cites.
- `wiki/SCHEMA.md` — the evidence-ledger field set + maturity ladder
  (`emerging | stable | promoted`).
- `CONTEXT.md`, `AGENTS.md` — Phase 1 direction docs, to be rewritten in the reorg.

## Hard rules (carried from Phase 1)

- Do not import old symbolic maps, embeddings, graphs, verse indexes, or old
  chapter analyses. The language re-emerges from the study's own evidence.
- Every primitive carries an **evidence ledger**: sources, disagreements, a
  falsifier, and an over-application boundary.
- Promotion `emerging → stable → promoted` is earned by recurrence + cross-narrative
  transfer + the user's judgment — never automatic, never by eagerness.
- The committed source substrate stays committed (private-repo decision); do not
  re-gitignore it.
- Reorg moves should use `git mv` to preserve history. Use **plan mode** before a
  large reorg — it touches 30+ files.

## First task

Execute `PHASE-2-PLAN.md` §4: do the moves (§3.1–3.3), scaffold `language/`, write
2–3 exemplar primitives (`meta-cognitive-reading`, `lowering-meaning /
raising-matter`, `microcosm-re-presentation`) with real evidence ledgers pulled
from `wiki/`, and seed `evals/cases/` with one biblical, one non-biblical, and one
system case. This file can be folded into the proper `CONTEXT.md` / `AGENTS.md`
rewrite during that reorg.
