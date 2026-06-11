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
