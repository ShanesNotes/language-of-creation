# Team Task: G002 Contracts/Manifests/Adapters Seams

Ultragoal state:
- Plan: `.omx/ultragoal/goals.json`
- Ledger: `.omx/ultragoal/ledger.jsonl`
- Current story: `G002-contracts-manifests-adapters-seams`
- Prior story complete: G001 preflight evidence and regression harness.

Objective: implement only justified core seams for paths/contracts/manifests/adapters with stdlib-only code, ROOT-confined list commands, source-mapped docstrings, drift tests, malformed-input tests, and no placeholder Modules.

Leader naming decision: use package name `loc_core/`, not `loc/`. Reason: `loc` can mean lines-of-code; `loc_core` is short, clear, and agent-navigable while still meaning Language of Creation core. This is the plan-approved pre-implementation rename.

Hard constraints:
- Do not move extractor implementation in G002. `tools/extract_scripture.py` and `tools/extract_pageau.py` stay as-is except import-safe support if absolutely needed.
- No new dependencies. No pytest. No PyYAML. Use stdlib only.
- Preserve ADR-0001 clean-room boundary. No symbolic interpretation. No capture mechanics in G002.
- Workers do not mutate `.omx/ultragoal`.
- Source-private files may be absent from worker worktrees; tests must use committed fixtures/temp dirs and avoid private reads.

Target Modules and required use:
- `loc_core/paths.py`: repo root/relative helpers. Must be used by at least one tool/test; no placeholder.
- `loc_core/contracts.py`: code enforcement mirror of Phase 1 invariants; ADR-0001 remains normative. Export constants and helpers for required ignored paths, forbidden old artifact names, expected counts. Docstrings/source comments map helpers to ADR-0001 / docs/agent_contract.yaml / .gitignore / manifest evidence.
- `loc_core/manifests.py`: JSON load/write, sha256, simple manifest shape checks/typed aliases. Use from `tools/g001_preflight.py` and/or `tools/validate_phase1.py` so it is real.
- `loc_core/adapters.py`: `CommandRunner`, `GitAdapter`, and PDF command adapter/builders with list-only commands, ROOT confinement, stderr capture, and one-line actionable errors. Use `GitAdapter` in validation/preflight now; PDF adapter can be unit-tested and used in G003.

Suggested lane split:
1. Core implementation lane: create `loc_core` package and wire `tools/validate_phase1.py`/`tools/g001_preflight.py` to real shared Interfaces.
2. Test lane: stdlib `unittest` for contracts drift, manifest malformed input, adapter list-command behavior, ROOT confinement, stderr/error hint behavior, and no-new-deps.
3. Review/verification lane: run `python3 -m unittest discover -s tests -v`, `python3 tools/g001_preflight.py`, `python3 tools/validate_phase1.py` in leader if needed; inspect no extractor migration; check no deps.

Completion evidence required:
- Changed files list and commit hash.
- Commands run with PASS/FAIL.
- Confirmation no extractor migration and no capture mechanics.
- Confirmation no source-private content committed.
- Confirmation no new deps/PyYAML/pytest.
- Any leader-only source-private validation commands needed.
