# Grammar — how the reading instrument is put together

> This file describes how the primitives compose. It is the grammar of an
> **instrument for reading** the Language of Creation. It is not the Language
> of Creation, which is the generative order of reality itself, encoded sacredly
> and authoritatively in Scripture. Read `controls.md` before applying any of
> this.

## The spine (Pageau's own written-language model)

The study found that Pageau models creation as a *written language*: marks →
vocabulary → grammar → sentence (see `../wiki/concepts/creation-as-language.md`,
which records his open question — *"what are the cosmic laws that correspond to
alphabet, vocabulary, and grammar?"*). The grammar answers that question for
**reading**, across the same four layers.

| Layer | What it holds | Where it lives here |
|---|---|---|
| **Alphabet** | irreducible polarities/elements (heaven/earth, meaning/matter, light/darkness) | `primitives/` tier A polarity entries |
| **Vocabulary** | recurring operations & relations — the "words" (mediation, microcosm, lowering-meaning/raising-matter, generalization/specialization, symbol-as-fact) | `primitives/` tier A operations |
| **Grammar** | composition & constraint rules — the "syntax" (vertical/horizontal space, scale, quality↔quantity, the restraint controls) | `primitives/` tier B + `controls.md` |
| **Sentences** | where the language is spoken | **not composed here** — see below |

### Sentences are not ours to write

The fourth layer is deliberately absent from `primitives/`. Sentences are where
the language is *spoken*:

- **Scripture** speaks it as primary, sacred revelation — the wellspring.
- **Other narratives and built systems** speak it *by participation*, because
  reality is so ordered.

We compose the alphabet/vocabulary/grammar of a **reading**. We do not author
the sentences, and we never treat the sentences as data that prove our grammar.
`evals/cases/` holds *attested* sentences we read **with** the instrument to
check the instrument — biblical (primary), and non-biblical + system
(participatory).

## How a primitive is built

Each primitive (one file in `primitives/`) is validated by
`schemas/primitive.schema.yaml` and carries:

1. **Definition** — the operation stated portably (not as a biblical fact).
2. **Evidence ledger** — `schemas/evidence-ledger.schema.yaml`; the findings in
   `../wiki/` it is composed from, with council disagreements preserved, an
   adversarial-audit record, a falsifier, and limits.
3. **Controls** — an over-application boundary and an *operational* falsifier
   (necessary conditions + a calibration case it rejects).
4. **derived_portability** — *after* Controls, typed "composed inference —
   non-evidential" (charter §5). System readings stay quarantined in
   `applications/` until a transfer eval survives.
5. **Maturity** — `emerging | stable | promoted`.

## How primitives compose (reading order)

A reading is not a lookup. It runs roughly:

1. **Find the polarity (alphabet).** What two poles are in play — meaning/matter,
   heaven/earth, light/darkness? If none, this may not be symbolic material;
   stop before forcing one.
2. **Name the operation (vocabulary).** What is being done across the poles —
   mediation, a microcosm re-presenting a whole, meaning lowered / matter raised,
   generalization/specialization, a fact bearing higher truth?
3. **Apply the constraints (grammar).** Does vertical/horizontal space, scale, or
   the quality↔quantity trade-off govern how the operation composes here? Does a
   restraint control in `controls.md` fire?
4. **Read the sentence — then audit yourself (meta-cognitive-reading).** Hold the
   fact and its higher meaning at once; then check that you *perceived* the
   pattern rather than *imposed* it. Run the falsifier.

The reflexive fourth step is itself a primitive (`meta-cognitive-reading`) — the
grammar models the knower reading it, which is why self-audit is built in rather
than bolted on.

## Tiers (what is and isn't vocabulary)

- **Tier A** — core portable operations (the "verbs").
- **Tier B** — structural / dimensional grammar.
- **Tier C** — method / modality controls.
- **Tier D** — **attestations, not vocabulary.** Instances like
  `law-as-materialized-identity` are where the source *attests* an operation;
  they live in `primitives/attestations.md` and link up to the operation(s)
  they attest (for law-as-materialized-identity:
  `lowering-meaning-raising-matter` and `linguistic-rules-of-symbolism`, per
  the attestations table). Instances attest operations; the operations are
  the portable vocabulary. Boundary precedent: `authority-power-exchange`
  was listed both here and as a Tier-B stub; ruled Tier-B (run 9) because it
  recurs across six registers — the attestation test is *specific register*.

## Maturity ladder

`emerging → stable → promoted`. Promotion is earned by recurrence +
cross-narrative transfer + the user's judgment — never automatic, never by
eagerness. The bar for `stable` specifically requires transfer to a
participatory instance *without* collapsing into vague analogy or paraphrase of
the scriptural source. See `schemas/primitive.schema.yaml` and `controls.md`.

## Consumers

`applications/dev-lens.md` and `applications/mcp.md` are **consumers** of this
grammar, not separate languages. They read software (spec=heaven, code=earth —
derived analogies, composed inference per charter §5, non-evidential) and
expose the grammar as an agent perception tool. Both are deferred to later
passes; the grammar stabilizes first. Structured consumption for agents goes
through `derived/` (primitives.jsonl, graph.json, scripture-index.json),
generated with provenance — see controls.md C6.
