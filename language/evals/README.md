# Evals — does the instrument *perceive*, or only *re-describe*?

These cases are not accuracy benchmarks. They are **discrimination tests**: each
asks whether the reading grammar can tell a genuine symbolic re-presentation from
an arbitrary one. They exist because the central risk of Phase 2 is crystallizing
badly — into a brittle decoder or an analogy machine. The evals are the assay
that catches that.

## What each case checks

A correct application must do two things and avoid two failure modes.

Must:
1. **Find the structure** — name *which relations* are re-presented / operated /
   audited, not just that "something resembles something."
2. **Run the controls** — stay inside the primitive's over-application boundary
   and survive its falsifier (`../controls.md`).

Must not collapse into:
- **(a) vague analogy** — "both have a high thing and a low thing."
- **(b) mere paraphrase** of the scriptural attestation the primitive was drawn
  from. An instrument that "works" only by restating its source passage has
  perceived nothing (`PHASE-2-PLAN.md` 2.4).

## Breadth, kept in its place

The set spans three instance types, and the spread is the point:

- **biblical** — checks *faithfulness*: does the reading honor the sacred,
  primary attestation and name real structure rather than paraphrase it?
- **non-biblical narrative** and **system** — check *transfer*: the pattern shows
  up where it was **not** derived from. This confirms the pattern is real
  (participation), with Scripture as the standard that let us recognize it at all.
  It does **not** make Scripture one corpus among many (`../controls.md` C0).

A primitive earns `stable` only after it passes a transfer case (non-biblical or
system) without falling into (a) or (b).

## Method-primitive (Tier C) eval-type — ARBITER RULING, run 43

The two Tier C primitives are *methods*: they do not read texts, they audit
readings and claims. "Read an unseen text against the reconstruction method"
is therefore a category error, and the §7.2 bar needed a type ruling before
Tier C cases could be designed (v1-readiness-run42.md). Ruled:

1. **What a Tier C case is.** The method is exercised ON candidate material
   in its operating register: a set of claims/readings it must
   *discriminate* — at least one legitimate exercise that should PASS its
   falsifier, plus the schema's foil minimums staged as violations the
   falsifier must CATCH. The discrimination is the transfer.
2. **What biblical/participatory mean here.** The arms map to the register
   of the material *audited*, not of the method: **biblical** = the audited
   claims concern a biblical passage; **participatory** = they concern a
   participatory text or artifact (for `diagram-as-visual-grammar`, a
   visual artifact). The charter §3 stable bar is otherwise unchanged.
3. **Anti-paraphrase, method form.** The audited material must lie beyond
   the method's derivation orbit (fresh passage, fresh claims), and the
   falsifier's own calibration rejects ("vessel-logic," the ch023 p.74
   phantom) may NOT be re-staged as foils — catching a memorized reject
   demonstrates recall, not discrimination. New violations only.
4. **The case must be able to fail.** The legitimate exercise pre-states
   what would have counted against it (the method's own circularity guard,
   turned on the case); a case whose PASS candidate could not have failed
   an arm is not a case.
5. **Precedent boundary.** The run-41 fresh-agent gate is the worked
   *template of register* (a method exercised ON a reading, falsifier
   held) but is NOT a transfer eval: it audited the instrument's own gate
   procedure — packaging register, in-house material. It counts toward
   nothing in the §7.2 tally.

*Rationale:* this operationalizes the v1-readiness candidate without
weakening the bar — the same two-register discipline, the same foil
minimums, the same able-to-fail requirement, applied at the type the Tier C
primitives actually have. Recorded here because this file owns the case
taxonomy; schema note at `schemas/eval-case.schema.yaml` v0.3.

## Case format

Each `cases/*.md` carries:

```yaml
id:                 # case slug
primitive:          # primitive(s) under test
instance_type:      # biblical | non-biblical-narrative | system
source:             # the attested sentence/instance being read
candidate_reading:  # the symbolic reading to evaluate
foils:              # readings the instrument must REJECT
  - arbitrary:      # surface-feature / decoy reading
  - near_miss:      # vague analogy or paraphrase (the subtle failure)
pass_criteria:      # what a correct application produces AND must not do
controls_exercised: # which controls.md checks this case stresses
```

A case **passes** when the instrument accepts the candidate reading *for the right
structural reasons* and rejects every foil *by citing the control that fires*.

## Findings layer

Cross-case findings (verdict-shape taxonomy, participation gradient, the C8
pattern, the P5 candidate queue) live in `FINDINGS.md` — composed inference
over this case record, never citable as evidence (charter §5 discipline).
Passing verdicts are richer than booleans; see the seven shapes there before
writing a new case, and flag any case whose outcome fits none of them.
