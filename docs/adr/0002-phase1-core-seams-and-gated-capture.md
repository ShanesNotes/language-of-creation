---
artifact: adr
id: ADR-0002
status: accepted
date: 2026-05-23
---

# ADR-0002: Phase 1 core seams, guarded pipeline, and gated loose capture

## Decision

Introduce a small `loc_core` package as the Phase 1 implementation home for:

- path confinement and manifest helpers;
- clean-room contract enforcement mirrors;
- external command adapters;
- neutral Scripture and Pageau extraction;
- ordered pipeline regeneration and validation;
- separately invoked, sentinel-gated loose capture scaffolding.

Keep `tools/*.py` as stable command wrappers. Keep ADR-0001 and
`docs/agent_contract.yaml` normative; `loc_core.contracts` only mirrors those
rules for fail-closed enforcement.

## Rationale

The seed project had real seams hidden inside flat scripts: manifests,
source-private custody, extractor order, Poppler commands, validation counts,
and future loose capture mechanics. Moving those seams into small tested
modules improves Locality and Leverage without adding dependencies or symbolic
schema. The guarded pipeline gives agents one reproducible Phase 1 regeneration
path while preserving individual tools for debugging.

Loose capture is useful for sequential reading, but only after extraction and
validation equivalence is proven. It therefore requires an explicit
`.omx/gates/phase1_equivalence_passed.json` sentinel created from a passed
pipeline JSON, writes only under ignored `captures/`, and scaffolds empty
provisional fields from `schemas/loose_capture.seed.yaml`. Scaffolding follows
the strict reading order: Pageau Chapter 1 first, then only the next chapter
after the prior capture exists and validates.

## Consequences

- `python3 tools/run_phase1.py` is the canonical ordered regeneration check.
- Individual commands remain valid:
  - `python3 tools/extract_scripture.py`
  - `python3 tools/extract_pageau.py --render-pages --dpi 120`
  - `python3 tools/validate_phase1.py`
- Pipeline output equivalence compares generated artifact hashes beyond
  top-level counts.
- Capture commands are not imported by the pipeline or extractors.
- No new dependency, PyYAML parser, pytest requirement, prior symbolic schema,
  graph, embedding, polarity, operation, or scale model is introduced.
- Schema crystallization is no longer deferred by a fixed Chapter 1-4
  checkpoint; see ADR-0003 for the emergent-connection policy.
