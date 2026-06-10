# P2-controls self-audit — Tier-C falsifiers run against the instrument

Run 12, 2026-06-09. Method: the two Tier-C method primitives' falsifiers
applied to all 19 worked ledgers, checked deterministically over
`derived/primitives.jsonl` (generated from HEAD 94aec00) plus arbiter
review of flags.

## Checks

1. **Four-anchor check** (`language-of-creation-reconstruction` falsifier
   condition 2): pageau_category_wording cited; checkable
   local_scripture_refs; diagram_status stated; council_disagreements
   recorded. **Result: 19/19 pass.**
2. **Three-status check** (`diagram-as-visual-grammar` falsifier conditions
   3-5): diagram_status distinguishes prose/visible/transcript-pending; no
   load-bearing claim rests on an untranscribed diagram alone; inference
   marked (p.25 unity/multiplicity, p.96 tree, p.284 master-frame all
   carry named caution). **Result: 19/19 pass.** One checker false-positive:
   symbol-as-fact's field says "inspected-but-untranscribed," which the
   substring test missed; verified correct by reading.
3. **Attacked-falsifier check** (P2 gate): adversarial_audit present with
   attack + outcome in all 19. **Result: 19/19** (3 exemplars attacked run
   1; 16 ports attacked at composition, runs 4-9).
4. **Maturity discipline:** all 19 remain `emerging`; no promotion rests on
   pending transcripts. **Pass.**

## P2 gate verdict

"No primitive without a working falsifier" — **met**. Every falsifier
carries necessary conditions plus calibration rejections, and each has one
recorded exercised attack. P2-controls closes.

## Carried forward to P3/P4

- The recurring draft-failure shape (4 independent runs): falsifiers admit
  same-order or function-free passes until asymmetry-of-kind / named
  product / named non-instance conditions are added. P3 should promote
  this triple into controls.md as the falsifier template.
- Transcript backlog (diagram primitive's worklist) remains the named
  precondition for any future `emerging → stable` argument that leans on
  diagram evidence.
- P2's attacks were composition-time self-attacks; P4's transfer evals are
  the first *independent* exercise of these falsifiers — treat any P4 case
  that defeats a falsifier as P2 feedback, not just eval failure.
