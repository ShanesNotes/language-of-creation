# Controls — active guardrails for using the instrument

> These are not background principles. They are **checks you run** when composing
> a primitive or reading a sentence with the grammar. If a check fires, stop and
> resolve it before continuing.

## C0 — The hierarchy guard (the one that matters most)

**The Language of Creation is the generative order of reality itself, and
Scripture is its sacred, authoritative encoding.** What we compose in
`language/` is downstream and fallible: a grammar for *reading* that order, an
instrument, never the order itself, and always answerable to the source.

Run this check on every output:

- [ ] Have I called the composed vocabulary "the language"? → **Fail.** It is an
      instrument for reading the language.
- [ ] Have I treated Scripture as "one corpus among many," a "dataset," or a
      "test corpus" the vocabulary is *scored against*? → **Fail.** Scripture is
      the wellspring and the standard that lets us recognize the patterns at all.
- [ ] Have I let a non-biblical narrative or a system stand as *equal evidence*
      to Scripture rather than as **participation** in an order Scripture
      primarily reveals? → **Fail.**

If any box fails, the output is inverted at the root. Re-read `PHASE-2-PLAN.md`
2.1 and rewrite. This is the single failure mode that cannot be recovered by
later editing — everything else is recoverable.

## C1 — No fixed decoder

The instrument is a discipline of **perception**, not a symbol→meaning lookup.

- [ ] Am I producing a mechanical "X always means Y" mapping applied without
      judgment? → **Fail.** Read operations and relations, not a dictionary.
- [ ] Did I reach a reading without finding a real polarity to operate across?
      → Suspect. You may be imposing the pattern (see C2).

## C2 — Respect every over-application boundary

Each primitive names where its reading stops being warranted. That boundary is
live, not ornamental.

- [ ] Does this reading stay inside the primitive's
      `controls.over_application_boundary`? → If not, **stop.**
- [ ] Am I treating *any resemblance* as a valid instance? → Resemblance is not
      re-presentation. Microcosm requires a recognizable cosmic pattern actually
      re-presented, not a loose analogy.

## C3 — Run the falsifier

Every primitive states "this reading is wrong if …".

- [ ] Did I actually run the falsifier against this reading? → If you can't state
      what would make the reading wrong, you have decoration, not grammar.
- [ ] Is the reading constructed so that every apparent disproof is auto-counted
      as confirmation? → **Fail** (the unfalsifiability trap flagged repeatedly in
      `../wiki/concepts/meta-cognitive-reading.md`).

## C4 — The transfer test (gates `stable`)

Breadth confirms the patterns are real; it does **not** make Scripture a corpus.
Transfer-testing guards one specific failure: that the instrument has merely
*re-described its scriptural source* instead of perceiving a real pattern.

A primitive earns `stable` only when it recognizes the pattern in a participatory
instance (non-biblical narrative or a built system) **without** collapsing into:

- [ ] (a) vague analogy — "these both have a high thing and a low thing"; or
- [ ] (b) mere paraphrase of its scriptural attestation.

An instrument that "works" only by paraphrasing the passages it was drawn from
has perceived nothing. The discipline cuts both ways.

## C5 — Preserve disagreement and resistance

From the study's own rules (`../wiki/SCHEMA.md` 3 and 6):

- [ ] Did I record where the reading strained, or explicitly note "no resistance
      found"?
- [ ] Did I flatten council disagreement into false consensus? → **Fail.**
- [ ] Am I turning repeated fit into automatic stability? → **Fail** (that's C4's
      job to gate, with judgment).

## C6 — Provenance rules (re-scoped by charter v0.2.0; aligned here P3 run 13)

- [ ] Nothing imported from **pre-study** artifacts (old symbolic maps,
      embeddings, graphs, verse indexes, old chapter analyses). The grammar
      re-emerges from the study's own evidence. NEW derived structures
      (indexes, graphs, concordances — e.g. `derived/`) are allowed and
      encouraged when generated FROM the ledgered primitives WITH provenance
      (`generated_from` + regeneration rule) — charter §3 provenance rule.
- [ ] Core *semantics* are never a fixed symbol→meaning lookup; derived
      structures navigate and propose, judgment reads (the decoder guard).
- [ ] Name operations from Pageau's category-defining wording, not a chapter
      title or agent paraphrase when those differ.
- [ ] Promotion `emerging → stable → promoted` is earned by recurrence +
      cross-narrative transfer + the user's judgment. Never automatic.

## C7 — The instrument is subordinate, and so is its confidence

The evidence-ledger discipline is not only about robustness; it is an act of
subordination, keeping the instrument accountable to what it reads.

- [ ] Is the reading offered with more certainty than its ledger supports?
- [ ] Would promoting this primitive make the language "feel settled"? → A late,
      strong attestation (e.g. Pageau's own closing chapters) does not remove
      local text resistance or earn promotion by itself.

## C8 — The falsifier template (promoted P3 run 13 from a 5-run finding)

Every falsifier drafted for this instrument, across five independent runs
(1, 4, 5, 6, 7-9), first failed the same way: it admitted **same-order or
function-free passes** (thermostat, detective reveal, org chart, middleman,
logo, horoscope, axis-mundi, scarcity pricing) until three conditions were
added. Treat them as the default template for any new or revised falsifier:

- [ ] **Asymmetry of kind** — the higher term must be of a different order
      than what it gathers/illumines/governs; a missing fact, a bigger force,
      or a higher rank of the same stuff is not the meaning-side.
- [ ] **Named product** — the relation must yield its product (knowledge,
      union, legitimacy, intelligibility gain), named concretely; throughput,
      storage, control, or mere transmission fails.
- [ ] **Named non-instance** — the reader states a nearby case the primitive
      does NOT govern, with reasons; a reading that can reject nothing is
      imposing, not perceiving.

A falsifier missing any of the three is presumed draft-grade until attacked.

## C9 — The import-source quarantine (promoted run 34 from three worked uses)

`generated_from:` evals/cases/participatory-timaeus-spiritual-material.md
(run 28), system-euclid-elements-wisdom-triad.md (run 29),
participatory-republic-metals-quality-quantity.md (run 32).

When a transfer case is set in a text that is the **source-domain of the
primitive's own simile or frame** — or the suspected import source of its
category (a translation-tension flag like ch011's elements caution) —
content overlap between that text and the primitive is **non-evidence by
construction**. Citing it would launder the import into attestation:
Timaeus "confirming" the four elements, Euclid "confirming" the axiom
simile, Plato's metals "confirming" Daniel's. Only STRUCTURE may transfer.

Run this check before composing any transfer case:

- [ ] Is this text (or its tradition) where the primitive's wording,
      imagery, or suspected import comes from? → If yes, state the
      quarantine IN THE CASE before the reading, and name the
      content-overlap foil explicitly so it is rejected on the record.
- [ ] Does any step of the candidate reading cite shared CONTENT
      (same elements, same metals, same words) as support? → **Fail.**
      Re-derive the step from role/structure conditions or drop it.
- [ ] Does the case claim to settle a derivation-vs-import disagreement?
      → **Fail.** By construction it cannot (run 28's finding: structure-
      presence in the frame is compatible with both); the disagreement
      stays open and may only be SHARPENED.

Commentary — graded condition-strength (run 34, from sub-mode 1b in
`evals/FINDINGS.md` §1): a transfer may meet a falsifier condition at
lower resolution than its biblical anchor (the Aeneid's mobile center;
the Iliad's thin qualification dimension). Meeting-at-lower-resolution is
a PASS only if the thinness is recorded in the verdict; smoothing it is a
C5 failure. Whether verdict records should carry per-condition strength
markers is a P6 design question (FINDINGS §5).
