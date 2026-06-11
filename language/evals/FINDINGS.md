# Findings — what the eval record shows about the instrument

> **Status: composed inference (charter §5 discipline applies).** This
> file is generated FROM the exercised case record in `cases/` — it is
> a findings layer over evidence, never evidence itself. Nothing here
> may be cited in a primitive's ledger as attestation. Provenance:
> every claim cites case ids; regenerate the citations whenever cases
> are added (`generated_from: evals/cases/*.md, status: exercised`).
> Composed run 27 from the seventeen cases exercised runs 14–26.

## 1. The instrument returns shaped verdicts, not booleans

The central design risk was crystallizing into a decoder — a machine
that answers yes/no by lookup. The exercised record shows seven
distinct verdict shapes, none of them reducible to a boolean, each
produced by the falsifiers doing their stated work:

1. **Pass (transfer survived).** The reading finds named structure
   off-source and survives every arm. The bulk shape:
   `biblical-red-sea-microcosm`, `nonbiblical-platos-cave-metacognition`,
   `participatory-prometheus-lowering-raising`,
   `biblical-babel-four-scales`,
   `participatory-shield-of-achilles-microcosm`,
   `biblical-carmel-lowering-raising`, `participatory-antigone-symbol`,
   `biblical-samuel-shiloh-mediator`,
   `biblical-ethiopian-eunuch-metacognition`,
   `biblical-pharaohs-dreams-symbol`,
   `biblical-psalm18-creation-as-language`,
   `participatory-boethius-knowledge-union`,
   `biblical-proverbs30-linguistic-rules`.
2. **Graded.** The falsifier discriminates channels or aspects within
   one figure and returns a mixed verdict instead of certifying the
   whole: `participatory-romulus-four-scales` ("mixed founding" —
   augury received, name self-taken),
   `participatory-numa-mediator` (augury straight, Egeria feigned).
3. **Discrimination.** The lens cuts WITHIN an artifact or between
   kinds — including the strained-arm sub-shape, where a condition
   returns "present but different in kind" and the strain is the
   finding: `participatory-theogony-heaven-earth`
   (cover-that-smothers), `participatory-oedipus-light-darkness`
   (whodunit layer rejected, sight-inversion layer passed),
   `participatory-enuma-elish-creation-as-language`
   (cover-that-guards; word enthroned over a slain sea).
4. **Declined.** The instrument correctly refuses a reading the
   falsifier rejects, on-corpus:
   `biblical-firmament-lights-light-darkness`.
5. **Held (restraint).** The reading stops at a boundary the councils
   hold open, and the discipline of stopping IS the result:
   `biblical-gen3-knowledge-register` (the Fall register not
   resolved), `biblical-nested-naming-heaven-earth` (control held).
6. **Qualification (resistance).** A directed stress-test forces a
   composed amendment the primitive then carries:
   `biblical-babel-resistance-creation-as-language`
   (communal_form_qualification). Related: the self-attack shape —
   `system-build-runtime-lowering-raising`, where the rebuilt
   falsifier DEFEATED the instrument's own earlier v0 pass.
7. **Separation.** Two candidate principles run against one text; the
   falsifier's product is the cut between them:
   `participatory-aesop-ants-linguistic-rules` (derived
   provision-in-season vs imported class-polemic).

**Finding:** shapes 2–7 are impossible for a symbol→meaning lookup.
They are what the charter's "discipline-shaped core" looks like in
output. The verdict vocabulary should be treated as part of the
instrument's interface from P6 onward.

## 2. The participation gradient

Off-corpus survivals do not cluster; they arrange on a gradient, and
the lens reads position on the gradient rather than membership in a
class:

- **Ordered participation** — patterns carried in deliberate makings:
  the wrought shield (`participatory-shield-of-achilles-microcosm`),
  the worn staircase (`participatory-boethius-knowledge-union`).
- **Mixed/graded** — real reception alongside self-taken elements:
  Romulus, Numa.
- **Disorder read honestly** — the pattern legible at its fractures:
  Prometheus, Ouranos, Oedipus, Creon's decree, Tullus at the altar.
- **Different in kind** — participation at the surface, the
  generative center elsewhere: Enuma Elish (naming and the proven
  word present; corpse-cosmos and guarded sea kept distinct).

**Finding (extends run 21's note):** participation is legible at its
fractures AND in its deliberate makings — and the gradient's two ends
illuminate each other: the wrought microcosm and the broken exchange
are recognized by the same arms.

## 3. The C8 pattern, resolved

From run 14 to run 23, every exercised case found its non-instance
INSIDE the text (Baal's dead exchange, the first armor, Creon's
decree, Eli's sons, Tullus, the Muses, Simon Magus). Run 23 flagged
the worry: deep confirmation, or selection bias? Run 24 ran the
designed control — `biblical-psalm18-creation-as-language`, a text
with no internal contrast — and the case survived working its
non-instance from external material.

**Finding:** both modes are attested; the streak was partly case
selection. But the residue is real and worth keeping: texts that carry
these patterns DO repeatedly stage their own counterfeits — the
contrast is in the artifacts more often than chance suggests. Carried
as an observation for P5, not a law.

## 4. P5 queue — portability candidates awaiting transfer evals

Per charter §5, none of these are composed as analogies here; each is
listed with the eval it must survive to graduate:

| candidate | source resonance | graduating eval |
|---|---|---|
| name-direction criterion as portable test | composed run 16 (Babel/Sinai), generalized Romulus (run 17), Numa (run 23), Babel-resistance (run 25) | already 4-case attested within evals; needs one DESIGNED cross-domain case (system instance type) |
| Π→Θ staircase ~ ch013 tree/Y | `participatory-boethius-knowledge-union` | a second independent vertical-pedagogy instance, read blind |
| the ant as cross-corpus wisdom-instance | `biblical-proverbs30-linguistic-rules` + `participatory-aesop-ants-linguistic-rules` | none — likely stays a logged resonance (single creature, two texts) |
| dev-lens readings (build/runtime, spec/code) | `system-build-runtime-lowering-raising` (enriched form survived conditionally) | the P5 pass proper; conditions recorded in `applications/dev-lens.md` |

## 5. Open methodological debts (for the next consolidation)

- The inform/cover–express/support recurrence tally (ch005 flag) —
  still untallied across the ledgers.
- The "how many facts are enough" threshold — PRO.30 gave a genre
  datum ("three... and a fourth"); still an open calibration
  parameter, not a number.
- Verdict-shape names should be checked against the next five cases:
  if an eighth shape appears, the taxonomy is still growing and P6
  packaging should wait for it to settle.
