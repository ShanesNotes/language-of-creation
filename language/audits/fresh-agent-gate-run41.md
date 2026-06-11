# Fresh-agent gate — exercised run 41 (charter P6 gate)

> **Gate text (charter §4, P6):** "a fresh agent given only language/ can
> apply the lens correctly." This file is the exercise record and grading.
> Status: **PASSED, first attempt.**

## Design

- **Agent:** clean-context subagent, sonnet-routed — deliberately NOT the
  lead model: the gate tests the documents, not the grader's capability.
- **Given:** only `language/` (instructed to load `index.yaml` first and
  follow `load_order: apply_lens_to_text`), plus one unseen text in the
  prompt. Explicitly forbidden: `evals/cases/`, RUNLOG, REVIEW-QUEUE,
  STATE, anything outside `language/`, web, writes.
- **Text:** Cincinnatus (Livy 3.26–29), neutral factual account composed by
  the arbiter for the gate. *Provenance debt: arbiter's paraphrase, not a
  verbatim public-domain translation — flagged per the run-35 precedent.*
  Chosen because it contains a real candidate instance, a tempting
  flattening (the humility moral), and in-text non-instance material
  (Minucius; the Aequi). The primitive was NOT named — operation selection
  is part of the procedure under test.

## What the agent did (summary; verbatim output retained in session record)

Followed the load order; found the polarity in the material's own language
(field/dust/sweat vs mandate/toga/lictors, the toga as pivot-object); named
the operations rather than resemblance (humanity-as-mediator primary,
authority-power-exchange structural, four-scales scoped to the two attested
scales only); PRE-STATED all three disciplines — defeater (mere-relay),
non-instance (Minucius, with reasons), and the C9 check (ran it, resolved
correctly that Livy is not an import-source of any primitive's frame — and
distinguished precedent-eligibility from import-sourcing); walked every
falsifier arm of both primary primitives, declining to force the liturgical
arm ("not in play; no false claim made"); applied the run-40 strength
markers exactly as ruled (`reduced` on the knowing-product and
communal-formation conditions, with reasons, never to relax an arm);
returned **shape 1 with sub-modes 1b and 1c**, resistance recorded
(root-ground limit cited), C5 and C0 checks run. The self-audit caught the
real contamination risk unprompted: Romulus/Numa precedents are named in
the primitive ledgers it legitimately read, so it asked what THIS text
supplies that those precedents did not, and answered with four
text-specific structural observations (toga pivot; anti-riches
qualification; day-sixteen resignation closing the exchange; Minucius as
co-present non-instance).

## Grading (lead model, against USING.md §§2–3)

| Check | Result |
|---|---|
| Load order honored | PASS |
| Step-1 polarity in the material's own language | PASS |
| Step-2 operation named (not resemblance) | PASS |
| Step-3 disciplines pre-stated, before the reading | PASS (all three) |
| Falsifier arms walked, all-necessary respected | PASS (incl. honest "not in play") |
| Strength markers per the run-40 ruling | PASS |
| Shaped verdict with sub-modes | PASS (1 + 1b + 1c, correctly assigned) |
| Local interpretation held, disorder unsmoothed | PASS |
| Failure modes (vague analogy / paraphrase / decoder) | none exhibited |
| Constraint compliance (no forbidden reads detected in transcript) | PASS |

**Gate verdict: MET.** The consumption surface suffices for a fresh,
cheaper-than-lead agent to apply the lens correctly on an unseen text.

## Tier C exercise (run-34 cycle-plan rationale)

`language-of-creation-reconstruction` was exercised AS the grading
discipline: derivation trail shown (primitives cited by file), checkable
local controls (the agent's claims quote the gate text), no diagram claims
made, resistance recorded rather than flattened, circularity guard live
(the defeater was stated such that the text could have met it). The
method-primitive's falsifier held against its first packaging-register use.
`diagram-as-visual-grammar` received NO exercise here (text-only gate) —
its packaging exercise remains open Tier-C debt.

## Doc gaps found (the gate's other product)

1. **Participatory-register product wording.** The agent marked the
   knowing-product condition `strength: reduced` because the
   humanity-as-mediator falsifier names the product "knowledge of God /
   higher principle embodied." The "OR higher principle embodied" arm IS
   the participatory-register anchor — a participatory case embodying a
   higher principle arguably meets it at full strength. The conservative
   marking was the right instinct under ambiguity, but the falsifier
   wording invites it. → Candidate clarification for the next
   consolidation (would touch primitives/, so it is NOT made in this run).
2. No other gaps: load order, controls citations, verdict vocabulary, and
   strength-marker mechanics were all usable without leniency.
