# `language/` — a grammar for *reading* the Language of Creation

This directory is the working surface of Phase 2. It composes a usable,
evidence-disciplined **instrument for reading** the Language of Creation across
Scripture (primary), and other narratives and built systems (by participation).

## Read this first

> **The Language of Creation is the generative order of reality itself, and
> Scripture is its sacred, authoritative encoding.** What lives in this directory
> is downstream and fallible: a grammar for *reading* that order — an instrument,
> never the order itself, and always answerable to the source. Other narratives
> and built systems carry the same patterns by participation; finding them there
> confirms the patterns are real, with Scripture as the standard that lets us
> recognize them at all.

If any file here drifts toward calling this vocabulary "the language," or treats
Scripture as a corpus/dataset, it is wrong at the root. See `controls.md` C0 and
`PHASE-2-PLAN.md` 2.1.

## Layout

```
language/
  README.md            # this file
  grammar.md           # the alphabet -> vocabulary -> grammar -> sentence spine; how primitives compose
  controls.md          # active guardrails you RUN (C0 hierarchy guard first)
  schemas/
    primitive.schema.yaml        # structure of a primitive
    evidence-ledger.schema.yaml  # the ledger every primitive carries
  primitives/          # one file per primitive (Tiers A-C); README.md = inventory
    attestations.md    # Tier D instances, linked up to operations
  evals/
    README.md          # discrimination tests: does it perceive or re-describe?
    cases/             # biblical (faithfulness) + non-biblical & system (transfer)
  applications/
    dev-lens.md        # consumer: read/build software (deferred)
    mcp.md             # consumer: agent perception tool (deferred)
```

## How to consume it

- **Agents start at `index.yaml`** — the canonical machine-readable entry
  point: every primitive's id/layer/tier/maturity/status, falsifier cores,
  relations, and a context-engineering `load_order` per job. Load it first,
  then only what the job needs (charter §3 agent-native form factor).
- **To read something** (a passage, a story, a system): follow the reading order
  in `grammar.md`, run the checks in `controls.md`, and cite the relevant
  primitive's ledger and falsifier.
- **To extend it**: port a stub in `primitives/` from its `source_concepts`
  (`../wiki/concepts/`), following a worked exemplar. Leave it `emerging`.
- **To stabilize a primitive**: it must pass a transfer eval in `evals/cases/`
  without collapsing into analogy or paraphrase — then the user's judgment
  promotes it. Never automatic.

## State (first pass)

Worked exemplars: `meta-cognitive-reading`, `lowering-meaning-raising-matter`,
`microcosm-re-presentation`. Everything else in `primitives/` is a stub to port.
Eval set seeds one biblical, one non-biblical, and one system case. The evidence
base lives in `../wiki/` and is cited, never imported wholesale.
