# mcp — the grammar as an agent perception tool

> **Deferred to a later pass.** Direction only, recorded so the scaffold is
> complete (`PHASE-2-PLAN.md` 4). A **consumer** of `../`, not a separate
> language.

## Premise

The matured grammar becomes an agent perception tool — an MCP-like interface that
helps an agent *notice, test, compare, and apply* the operations, rather than a
Pageau fact database or verse-annotation store (carried from the Phase 1
`future_mcp` / `agent_perception_tool` direction).

## Shape (provisional)

- **read**: given a passage / narrative / system, return candidate operations
  with their evidence ledgers and the controls that fire.
- **test**: run a reading against the relevant `../evals/cases/` discrimination
  tests; report which foils it would accept (a failure) or reject.
- **compare**: surface where an operation recurs across instances and where it
  strains (preserving disagreement, `../controls.md` C5).

## What it must not become

- A symbol→meaning oracle (`../controls.md` C1).
- A tool that scores Scripture as a corpus (`../controls.md` C0).

## Build order (when undeferred)

After the dev-lens, or in parallel once the core primitives are `stable` — an
open sequencing decision (`PHASE-2-PLAN.md` 5).
