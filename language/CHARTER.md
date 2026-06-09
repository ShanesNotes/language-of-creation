---
artifact: phase2_goal_charter
id: loc-phase2-charter
version: 0.1.0
status: proposed                # becomes `ratified` only by Shane's explicit review
precedence: canonical-directive
created: 2026-06-09
ratified_by_user: false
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
5. **Promotion authority: Shane only.** The loop never promotes anything.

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
  Disagreements between council agents are preserved, not resolved silently.
  What cannot be cited is flagged as a question, not asserted.
- **portability-is-derived** — See §5. Portability analogies are composed
  inference, typed as such, physically separated, never citable as evidence,
  and never the primary focus of a pass before P5.
- **emerging-only** — The loop outputs `maturity: emerging` and queue items.
  `stable`/`promoted` are set only by Shane, recorded in REVIEW-QUEUE.md.
- **queue-cap** — REVIEW-QUEUE.md holds ≤ 7 open items. At cap, the loop
  pauses composition and produces only review-support material.
- **carried prohibitions** — No old symbolic maps, embeddings, graphs, or verse
  indexes imported. No symbol→meaning lookup tables in core. The committed
  source substrate stays committed. Scripture is never flattened into data.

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
  - id: P2-controls
    sweep: every primitive gets an over-application boundary and falsifier;
      each falsifier exercised once (attack recorded)
    gate: no primitive without a working falsifier
  - id: P3-composition
    sweep: relations between primitives; tier assignments challenged;
      grammar.md hardened against the actual ledgers; controls.md tightened
    gate: grammar claims trace to primitive ledgers, not vibes
  - id: P4-evals
    sweep: evals/cases/ grown until every Tier A/B primitive is read against
      >=1 biblical and >=1 participatory case; transfer failures recorded
    gate: a case that only paraphrases its source attestation fails
  - id: P5-portability
    sweep: derived-analogy layer composed (see §5); each claim eval-gated
    gate: portability claims that survive no transfer eval stay quarantined
  - id: P6-packaging
    sweep: schema validation of all artifacts; consumption surface written
      (doc-use guide; MCP spec draft, proposal-only per §1)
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
