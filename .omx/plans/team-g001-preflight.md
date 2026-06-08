# Team Task: G001 Preflight Evidence and Regression Harness

Ultragoal state:
- Plan: `.omx/ultragoal/goals.json`
- Ledger: `.omx/ultragoal/ledger.jsonl`
- Current story: `G001-preflight-evidence-and-regression-ha`
- RALPLAN: `.omx/plans/architecture-refactor-consensus-20260523.md`
- Consensus gate: `.omx/plans/ralplan-consensus-architecture-refactor-20260523.json`

Team objective: complete G001 only. Save pre-refactor fixtures for manifests, hashes, sample chapter packages, page image lists, chapter-boundary coverage, Poppler/page-name probes, git-ignore coverage, and add dependency-free `unittest` fixtures before code movement.

Hard constraints:
- Do not move extractor code in G001.
- No new dependencies. Keep `pyproject.toml` dependencies empty.
- Use stdlib only: `unittest`, `unittest.mock`, `tempfile`, `json`, `hashlib`, `subprocess`, etc.
- No PyYAML, no pytest.
- Preserve ADR-0001 clean-room boundary.
- Do not interpret Pageau or create symbolic capture content.
- Workers do not mutate `.omx/ultragoal`; leader checkpoints from team evidence.

Recommended lane split:
1. Preflight/evidence lane: create source-private-safe pre-refactor evidence under a repo-local committed-safe path if possible, or `.omx/` if evidence includes private path listings. Capture top manifests, representative chapter manifest metadata, existing SHA values, page image filename pattern, chapter boundary coverage summary, Poppler availability, and git-ignore coverage.
2. Test harness lane: add dependency-free `unittest` tests for current behavior/invariants without requiring full PDF rendering. Focus current validator invariants, manifest shape, forbidden old artifact names, git-ignore required paths, and future equivalence helper shape.
3. Verification lane: run `python3 -m unittest`, `python3 tools/validate_phase1.py`, relevant git-ignore/check probes, and summarize evidence/gaps. Check no dependencies were added.

Completion evidence required:
- Changed files list.
- Commands run with pass/fail outputs.
- Preflight evidence artifact path(s).
- Confirmation no extractor migration happened.
- Confirmation no new deps/PyYAML/pytest.
- Confirmation source-private custody remains enforced.
