# dev-lens — reading and building software with the grammar

> **Deferred to a later pass.** This file records the direction so the scaffold
> is complete; the build comes after the core primitives stabilize
> (`PHASE-2-PLAN.md` 4). It is a **consumer** of `../`, not a separate language.

## Premise

Software is a built system that carries the same patterns *by participation*.
The dev-lens reads it with the grammar:

- **spec / intent = heaven (meaning)**, **code / runtime = earth (matter)**.
- `lowering-meaning-raising-matter` → spec is materialized into code; runtime is
  refined back into understanding that re-informs the spec (see the system eval
  `../evals/cases/system-build-runtime-lowering-raising.md`).
- `microcosm-re-presentation` → modules/services that re-present the whole
  architecture at smaller scale (the most dev-portable operation).
- `meta-cognitive-reading` → the system's reflexive layer (types, tests,
  observability) where it audits its own state.

## What it must not become

- A decoder that slaps "heaven/earth" onto every "high-level/low-level" pair
  (`../controls.md` C2).
- A claim that software is *equal* attestation to Scripture. It participates;
  Scripture reveals (`../controls.md` C0).

## Build order (when undeferred)

1. A reading procedure (input: a repo/architecture; output: a grammar reading
   with ledgers and fired controls).
2. The system eval expanded into a small suite.
3. Only then, generative use (build guidance from the grammar).
