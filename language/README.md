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
`CHARTER.md` §2 and `controls.md` C0.

## Layout

```
language/
  README.md            # this file
  CHARTER.md           # canonical governance (rules + run protocol)
  STATE.yaml           # machine-readable state (pass, primitives, commit gate)
  RUNLOG.md            # one entry per run (newest first)
  REVIEW-QUEUE.md      # board oversight surface (≤7 open items)
  index.yaml           # agent entry point — primitives, evals, load_order
  grammar.md           # alphabet -> vocabulary -> grammar -> sentence spine
  controls.md          # active guardrails you RUN (C0 hierarchy guard first)
  schemas/
    primitive.schema.yaml
    evidence-ledger.schema.yaml
  primitives/          # 19 Tier A-C primitives; README.md = inventory
    attestations.md    # Tier D instances
  evals/
    README.md          # discrimination tests
    FINDINGS.md        # cross-case findings (composed inference, not evidence)
    cases/             # 25 biblical + participatory + system cases
  derived/             # agent-native JSON layer (regenerate.py; never hand-edit)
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

## State (run 27)

**P1 complete:** all 19 Tier A–C primitives composed with attacked falsifiers.
**Tier A complete:** 10/10 stable. **11 stable** total (includes
four-scales-of-humanity). **P4-evals** active: 17 cases exercised;
`evals/FINDINGS.md` composed (verdict shapes, participation gradient).
**7 emerging** Tier B/C primitives remain. Derived layer current through run 26
(`e01b17c`). Live matrix: `STATE.yaml`. Evidence base: `../wiki/` (cited, never
imported wholesale).
