# Context Snapshot: architecture-synthesis

## Task statement
Synthesize multiple improve-codebase-architecture council outputs into a consensus $ralplan for architecture changes in the clean `language-of-creation` project.

## Desired outcome
A final consensus plan, not implementation, that merges overlapping proposals without deferring to the council uncritically. The plan should preserve unique perspectives that add durable context for this project.

## Known facts/evidence
- Project is Phase 1 clean-room Orthodox symbolic intelligence lab.
- Allowed Phase 1 sources: local Scripture mirror and Pageau PDF plus neutral source-location metadata.
- Hard exclusions: prior symbolic maps, embeddings, graph annotations, prior analyses, Orthodox witness layer.
- Current code is mostly three scripts: `tools/extract_scripture.py`, `tools/extract_pageau.py`, `tools/validate_phase1.py`.
- Current generated corpus evidence: Scripture manifest reports 76 books / 35,996 verses; Pageau manifest reports 85 packages and 278 page images.
- `python3 tools/validate_phase1.py` passed before this planning run.
- Council proposals converge on: manifest seam, pipeline orchestration, capture tooling, module/package organization, invariant single source of truth, external dependency seams, governance consolidation, chapter package readiness for sequential reading.

## Constraints
- Planning only. Do not implement source changes in this turn.
- Preserve ADR-0001 hard clean-room boundary.
- Do not introduce old symbolic schema or interpret Pageau chapters.
- Prefer agent-native YAML/JSON/JSONL contracts/manifests/schemas.
- Markdown only when useful for retrieval or local workflows.
- First symbolic reading remains strict sequential from Chapter 1, with schema crystallization only after Chapters 1-4.
- Use architecture vocabulary: Module, Interface, Implementation, Depth, Seam, Adapter, Leverage, Locality.

## Unknowns/open questions
- Exact future package layout can be decided during implementation, but plan should constrain behavior and tests.
- Whether Makefile or Python orchestrator is preferred; plan should pick one based on repo context.
- Whether governance deduplication should happen now or after code seams; plan should prioritize.

## Likely codebase touchpoints
- `tools/extract_scripture.py`
- `tools/extract_pageau.py`
- `tools/validate_phase1.py`
- `schemas/loose_capture.seed.yaml`
- `docs/agent_contract.yaml`
- `CONTEXT.md`
- `docs/adr/0001-clean-room-boundary.md`
- `.gitignore`
- `.scratch/clean-room-seed/PRD.md`
- `.omx/plans/`
