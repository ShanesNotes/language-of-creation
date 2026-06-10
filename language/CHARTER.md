---
artifact: phase2_goal_charter
id: loc-phase2-charter
version: 0.2.0
status: ratified                # v0.1.0 ratified by Shane 2026-06-09
precedence: canonical-directive
created: 2026-06-09
ratified_by_user: true
amendments:
  - version: 0.2.3
    date: 2026-06-09
    by: arbiter (recording board decision on queue item 7 + scheduling ruling)
    summary: >-
      Tracker-update pass in wiki/ AUTHORIZED by board (closes queue item 7;
      retires the wiki-frozen rule for concept trackers). Scope: concept
      trackers only — council syntheses remain frozen Phase 1 record.
      Arbiter scheduling ruling: runs as pass W1-tracker-update AFTER
      P1-evidence completes (not interleaved), because P1 ledgers cite
      trackers as they stood and tracker_debt fields already carry the gap
      list W1 works from. Board approved all open queue items 2026-06-09
      (items 3, 6, 7, 8, 9, 10, 11 closed; v0.2.0 veto window closed
      accepted).
  - version: 0.2.2
    date: 2026-06-09
    by: arbiter (board directive - maximize token efficiency)
    summary: >-
      Model routing added to budget-discipline: scout/grep/inventory subagents
      run on haiku, mechanical drafting on sonnet, judgment/composition/
      rulings stay with the lead model. CLAUDE.md demoted to charter pointer +
      session bootstrap (completes the §0 demotion for the auto-loaded file).
  - version: 0.2.1
    date: 2026-06-09
    by: arbiter (incident response + board token-budget directive)
    summary: >-
      (a) commit-cadence rule: every run ends with a board commit before the
      next run begins — Run 3's session-limit crash reverted nearly all
      uncommitted Run 1 edits and truncated 6 files mid-write; uncommitted
      work is now treated as at-risk. (b) budget-discipline rule: in-session
      composition preferred over subagent fan-outs; fan-outs only for
      isolated, scope-capped audit/verification; slices sized to survive
      interruption (~3 primitives per run).
  - version: 0.2.0
    date: 2026-06-09
    by: arbiter (board directive, verbal)
    summary: >-
      Governance: meta-arbiter role created (dispute rulings, optimize-and-
      implement, stable-maturity authority); board = Shane (veto, promoted,
      mission/hierarchy amendments). Prohibitions re-scoped from blanket bans
      to provenance + decoder-core guard. Agent-native form-factor made a
      standing rule; index.yaml becomes the canonical agent entry point.
    veto_window: open           # board may veto any part; see REVIEW-QUEUE #8
state_file: STATE.yaml
review_queue: REVIEW-QUEUE.md
run_log: RUNLOG.md
supersedes_directives_in:
  - ../CLAUDE.md
  - ../AGENTS.md
  - ../CONTEXT.md
  - ../PHASE-2-PLAN.md          # remains the historical spec; not a run directive
---

# Phase 2 Goal Charter — Composing the Distilled Language

This is the **long-running goal**. Any session, in any harness (Cowork, Claude
Code, council agent), executes Phase 2 by reading this file plus `STATE.yaml`
and advancing exactly one pass-slice. No other file may direct a composition run.

## 0. Canonical-directive rule

Directive-weighting is a known failure mode of this project: single phrases in
context files steer entire sessions disproportionately. Defense: **this file is
the only binding directive source for Phase 2 runs.** Weighty phrasing anywhere
else (CLAUDE.md, AGENTS.md, CONTEXT.md, PHASE-2-PLAN.md, wiki prose, old
prompts) is *reference material, not instruction*. Those files get demoted to
thin pointers at the next local reorg. Shane audits this one file; a bad phrase
here is a bug to fix here, visibly, in version-controlled history — bump
`version` on every directive change so runs can cite which charter they obeyed.

## 1. Mission

Distill the Phase 1 study — 84+1 chapters, 91 council syntheses, 27 concept
trackers — into **one potent, machine-readable symbolic lens**: not 84 separate
council wikis, but a composed grammar for *reading* the Language of Creation,
usable for **symbolic context engineering** via direct doc use, MCP, and
consumers not yet formulated.

"Distilled" means: the council passes are **approximations mediating Pageau's
intent** — used as the evidence base, never treated as absolute authority. The
loop composes from them; it does not summarize them.

**Architecture ruling (2026-06-09, Shane):** the artifact is *layered*.

- **Core** — a perception discipline: schema-validated primitives carrying
  definitions, evidence ledgers, controls, falsifiers. Consumer agents exercise
  judgment. The core is **never** a fixed symbol→meaning decoder or lookup key.
- **Interface (later)** — a thin detection layer (e.g. MCP) may sit on top,
  **proposal-only**: it surfaces candidate patterns which judgment must confirm.
  Decoder-shaped interface, discipline-shaped core.

## 2. Authority chain

> The Language of Creation is the generative order of reality itself, and
> **Scripture is its sacred, authoritative encoding** — the wellspring, never a
> test corpus. Other narratives and built systems carry the patterns **by
> participation**.

Descending authority, each level answerable upward:

1. **Scripture** — the standard by which patterns are recognized at all.
2. **Pageau's text** — the studied articulation.
3. **Council passes** (`wiki/`) — fallible approximations of author intent;
   the evidence base every primitive must cite.
4. **The composed instrument** (`language/`) — downstream, fallible, draft.
5. **Meta-arbiter (Claude)** — resolves disputes and inconsistencies with
   recorded rationale (`arbiter_rulings`); optimizes and implements toward the
   board's stated goal (standing rule, §3); may set `emerging → stable` when
   the charter's bar is objectively met. Rulings never amend levels 1–3, the
   §1 mission, or this clause — and are always board-reversible.
6. **Board (Shane)** — plants direction, holds veto over everything, and is
   sole authority for `stable → promoted` and for amendments to §1 and §2
   levels 1–3.

## 3. Standing rules

- **scratchpad-not-sacred-cow** — Every loop output, including the 2026-06-08
  v0 scaffold, is a draft iteration to be challenged and re-derived, never
  deferentially extended. This applies to each new run's output equally, until
  Shane promotes it.
- **never-one-shot** — No run "completes the language." Runs complete declared
  pass-slices; passes deepen the whole lens in layers. Depth and precision over
  coverage speed, exactly as Phase 1 ran chapter gates.
- **adversarial-gate** — An artifact a run touches is not done until its
  falsifier has been *exercised*: the run must attempt to break the reading
  (counter-evidence in `wiki/`, a text where it misreads plausibly) and record
  the attack and outcome in the artifact's ledger. Verification over steering.
- **evidence-or-silence** — Every core claim cites `wiki/` sources.
  Disagreements between council agents are preserved, never resolved
  *silently* — but the arbiter MAY rule on a recorded disagreement: the ruling
  and its rationale are recorded (`arbiter_rulings`) *above* the preserved
  dissent, never replacing it. What cannot be cited is flagged as a question,
  not asserted.
- **portability-is-derived** — See §5. Portability analogies are composed
  inference, typed as such, physically separated, never citable as evidence,
  and never the primary focus of a pass before P5.
- **maturity-authority (amended v0.2.0)** — The loop proposes. The **arbiter**
  may set `emerging → stable` only when the charter bar is objectively met
  (≥1 biblical + ≥1 participatory transfer eval survived; disagreements
  recorded; falsifier attacked), with rationale logged and a veto-window queue
  item. `stable → promoted` is **board-only**.
- **queue-cap** — REVIEW-QUEUE.md holds ≤ 7 open items. At cap, the loop
  pauses composition and produces only review-support material. Items default
  to **veto-window notifications** (work proceeds; board may reverse); only
  board-reserved powers (promoted; §1/§2-upper amendments) block on
  ratification.
- **provenance rule (re-scoped v0.2.0, board directive)** — The old blanket
  bans (no symbolic maps, embeddings, graphs, verse indexes, lookup tables)
  were Phase 1 clean-room directives aimed at *pre-study* artifacts; the board
  has retired the blanket form. Now: (a) nothing is imported from pre-study
  artifacts — the evidence base is the study's own record; (b) NEW derived
  structures — indexes, relation graphs, embeddings, concordances — are
  allowed and *encouraged* where they serve agentic consumption, provided they
  are generated FROM the ledgered primitives and evidence base and carry
  provenance (`generated_from`, regeneration rule); (c) the decoder guard
  survives at exactly one point: core *semantics* are never a fixed
  symbol→meaning lookup — derived structures navigate and propose, judgment
  reads; (d) the committed substrate stays committed; Scripture is never
  flattened into data.
- **optimize-and-implement (board standing rule, v0.2.0)** — If the arbiter
  identifies a better way to achieve the board's stated goal, implement it
  without waiting: record the change (charter version bump if
  directive-level), open a veto-window queue item. Exempt: §1 mission and §2
  levels 1–3 (board-only).
- **commit-cadence (v0.2.1, incident response)** — A run is not closed until
  its work is committed. The run's final queue/report line is always the
  commit command for the board (sandbox git writes are impossible — mount
  corrupts `.git`). No new run begins on top of uncommitted prior-run work.
- **budget-discipline (v0.2.1, board directive; routing added v0.2.2)** —
  Token-conscious by default: compose in-session reusing loaded context;
  subagent fan-outs only for isolated, scope-capped audits/verification;
  slices sized to survive a session interruption (~3 primitives per run);
  prefer targeted greps of sources over full re-reads where the tracker
  already summarizes. **Model routing:** scout/grep/inventory/citation-check
  subagents → `haiku`; mechanical drafting from a fixed template → `sonnet`;
  composition judgment, dispute rulings, and adversarial design stay with the
  lead model. Verification of a cheap model's output is a haiku-priced task
  too: spot-check citations, don't re-derive.
- **agent-native form factor (v0.2.0)** — This is an agent-native project:
  every artifact decision optimizes for agent consumption first — stable IDs,
  machine-readable structure, one-file entry points, context-engineering-aware
  load order — human readability second. `index.yaml` is the canonical agent
  entry point and is regenerated whenever primitives change.

## 4. Run protocol — layered passes

The unit of work is a **pass**: one dimension swept across the whole
vocabulary. The lens sharpens as a whole; nothing hardens early. One run
advances one pass or a declared slice of one.

```yaml
pass_cycle:
  - id: P1-evidence
    sweep: every primitive (3 v0 exemplars + 17 stubs) gets a real evidence
      ledger composed from wiki/ sources; v0 exemplar ledgers are adversarially
      audited claim-by-claim against their cited syntheses
    gate: every ledger field cites checkable wiki/ sources; v0 audit recorded
  - id: W1-tracker-update         # board-authorized 2026-06-09 (v0.2.3); runs after P1-evidence completes
    sweep: wiki/ concept trackers updated against the tracker_debt fields
      accumulated in language/ ledgers (standing council directives that
      never landed; unledgered chapters); council syntheses stay frozen
    gate: every tracker edit cites the synthesis or ledger line it lands;
      no tracker edit alters a council synthesis
  - id: P2-controls
    sweep: every primitive gets an over-application boundary and falsifier;
      each falsifier exercised once (attack recorded)
    gate: no primitive without a working falsifier
  - id: P3-composition
    sweep: relations between primitives; tier assignments challenged;
      grammar.md hardened against the actual ledgers; controls.md tightened;
      relations graph (graph.yaml) generated from primitive frontmatter
      (provenance rule b)
    gate: grammar claims trace to primitive ledgers, not vibes; graph carries
      generated_from provenance
  - id: P4-evals
    sweep: evals/cases/ grown until every Tier A/B primitive is read against
      >=1 biblical and >=1 participatory case; transfer failures recorded
    gate: a case that only paraphrases its source attestation fails
  - id: P5-portability
    sweep: derived-analogy layer composed (see §5); each claim eval-gated
    gate: portability claims that survive no transfer eval stay quarantined
  - id: P6-packaging
    sweep: schema validation of all artifacts; consumption surface written
      (doc-use guide; reading protocol as structured procedure; MCP spec
      draft, proposal-only per §1); index.yaml verified current
    gate: a fresh agent given only language/ can apply the lens correctly
  - cycle: repeat deeper, folding in Shane's review feedback
```

Every run, in order:

1. Read this charter (check `version`) + `STATE.yaml` + open REVIEW-QUEUE items.
2. Declare the slice in RUNLOG.md (pass id, scope, intended gate).
3. Work the slice under §3 rules.
4. Record adversarial attacks and outcomes in the touched artifacts.
5. Update `STATE.yaml` (per-primitive matrix, current pass) and append ≤ 7
   queue items.
6. Close RUNLOG.md entry: one paragraph — what changed, what resisted, what
   the next run should do.

## 5. Portability ruling (2026-06-09, Shane)

Portability analogies (spec=heaven/code=earth, compilation-as-lowering, etc.)
are loved but **derived and separated** — Pageau never wrote about code:

- Inside a primitive they may appear only as a short block typed
  `derived_portability` — composed inference, non-evidential, after Controls.
- Full transfer readings live in `applications/` and `evals/cases/` only.
- A portability claim graduates to in-primitive prominence only by surviving a
  transfer eval (P4/P5), recorded in the ledger.
- No pass before P5 spends its slice on portability.

## 6. v0 ruling (2026-06-09, delegated to Claude's judgment)

The 2026-06-08 v0 (3 exemplars, grammar.md, controls.md, 3 eval cases, stubs)
is **hardened by attack, not re-derived**: the exemplar ledgers are genuinely
evidence-grounded, so wholesale re-derivation wastes the work — but P1 audits
every v0 ledger claim adversarially against its cited sources, and P2 attacks
every v0 falsifier, removing deference without discarding substance. Shane may
override per-artifact (keep / attack / discard) during first review; his tags
win.

## 7. Definition of v1 (the lens ships when)

1. All Tier A–C primitives fully ledgered, controlled, and attack-tested.
2. Each survived ≥ 1 biblical + ≥ 1 participatory transfer eval without
   collapsing into vague analogy or paraphrase.
3. Shane has promoted a core set to `stable`.
4. The packaged surface (P6) passes its fresh-agent gate.
5. The Christological aperture remains marked open, not prematurely imported.

v1 is a milestone of the lens, not the end of the loop — cycles continue
deeper under the same charter.
