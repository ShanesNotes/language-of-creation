# Ultragoal Brief: Phase 1 Architecture Refactor

Execute approved plan `.omx/plans/architecture-refactor-consensus-20260523.md` with external council conditions REVIEW_ID ae27a961 folded in.

Non-negotiable constraints:
- ADR-0001 remains normative.
- No new dependencies; `pyproject.toml` keeps `dependencies = []`.
- Use stdlib `unittest`, `unittest.mock`, and `tempfile`; no pytest, no PyYAML.
- No symbolic interpretation, no old schema imports, no Orthodox witness layer.
- Capture mechanics are optional and gated after extraction/validation equivalence; no interpretive capture files.
- Preserve existing CLIs and generated corpus semantics.

Durable execution should proceed in six stories:
1. Preflight evidence and dependency-free regression harness.
2. Contracts/manifests/adapters seams with tests.
3. Extractor migration behind thin CLI wrappers with output equivalence.
4. Pipeline orchestration plus import-model/custody checks.
5. Optional gated capture mechanics and agent navigation pointers only after equivalence.
6. Final verification, ADR, cleanup/review, and durable checkpoint evidence.
