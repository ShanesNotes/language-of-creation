# RALPLAN: Architecture Refactor Consensus — Phase 1 Clean-Room Lab

Status: approved-consensus
Date: 2026-05-23
Scope: planning only; no implementation changes in this artifact
Context: `.omx/context/architecture-synthesis-20260523T222143Z.md`

## Outcome

Create a right-sized architecture refactor that improves **Locality**, **Leverage**, and clean-room safety without turning a three-script Phase 1 seed into a premature framework. The refactor should introduce explicit **Seams** for manifests, orchestration, invariants, and external tools while preserving shallow script usability and strict source custody.

## Evidence base

- Current code surface is small: `tools/extract_scripture.py`, `tools/extract_pageau.py`, `tools/validate_phase1.py`.
- Current governance surface: `CONTEXT.md`, `docs/agent_contract.yaml`, `docs/adr/0001-clean-room-boundary.md`, `.gitignore`, `.scratch/clean-room-seed/PRD.md`.
- Current schema surface: `schemas/loose_capture.seed.yaml` is explicitly provisional and not a fixed symbolic schema.
- Current corpus evidence: `corpus/manifests/scripture_manifest.json` reports 76 books / 35,996 verses; `corpus/manifests/pageau_manifest.json` reports 85 Pageau packages; validation previously passed with 278 page images.
- Current implementation duplicates repo-root/path, JSON manifest writing, SHA-256, subprocess calls, and clean-room invariant knowledge across scripts.

## RALPLAN-DR Summary

### Principles

1. **Clean-room invariants outrank architecture neatness.** Any Module or Adapter must preserve ADR-0001: no old symbolic maps, embeddings, graph artifacts, prior analyses, or Orthodox witness layer.
2. **Use Seams where they create Leverage.** Extract stable Interfaces for manifests, paths, source policy, and external commands; do not abstract one-off chapter semantics or symbolic capture prematurely.
3. **Keep Implementation Depth proportional.** The current scripts are tiny; prefer a staged small `loc/` package plus thin `tools/` entrypoints only where the Seam removes duplication or protects invariants.
4. **Optimize Locality for agents.** Each Phase 1 concern should have an obvious home: contracts, extractors, validators, and pipeline runner; capture mechanics are gated until extraction/validation equivalence is proven.
5. **Neutral extraction before interpretation.** Chapter package improvements may scaffold sequential reading, but must not embed symbolic claims or categories.

### Top decision drivers

1. **Boundary safety:** centralize and test Phase 1 exclusions so future work cannot drift into prohibited sources or old artifacts.
2. **Agent execution reliability:** provide a single pipeline path and typed manifest contracts so agents can regenerate and validate the corpus predictably.
3. **Refactor restraint:** improve seams without increasing cognitive load beyond what a three-script project needs.

### Viable options

#### Option A — Minimal shared utilities only

Add a small utility module for paths, JSON writing, SHA-256, and subprocess wrappers; keep all behavior in current scripts and defer package splitting until duplication demonstrably hurts Locality.

Pros:
- Lowest risk and shallowest Depth.
- Fast to implement and easy to review.
- Preserves current script mental model.
- Steelman concern: the current scripts are tiny; a package split can become architecture theater if it merely redistributes small files without improving contracts, invariants, or validation.

Cons:
- Does not create an explicit pipeline Interface.
- Leaves invariants scattered between docs, `.gitignore`, and validator.
- Capture/chapter scaffolding remains ad hoc for sequential consumers.
- If chosen, it still needs the same dependency-free verification discipline and clean-room checks.

#### Option B — Right-sized Phase 1 core package (favored)

Create a small package, `loc/`, with focused Modules. `loc` is acceptable because it is short for Language of Creation, already aligns with `[tool.loc]` in `pyproject.toml`, and keeps imports compact; if implementers find the abbreviation hurting agent Locality, rename to `language_of_creation_core` before writing package code, not mid-refactor.

- `loc/paths.py` — repo paths and relative-path helpers.
- `loc/contracts.py` — explicit stdlib constants plus validation checks against current contract text/manifest evidence; no PyYAML, no broad YAML parser, no new dependency.
- `loc/manifests.py` — manifest dataclasses/TypedDicts, JSON serialization, checksum helpers.
- `loc/adapters.py` — external command Adapters for PDF tools and git ignore checks.
- `loc/extractors/scripture.py` and `loc/extractors/pageau.py` — implementation Modules called by thin `tools/*` CLIs.
- `loc/pipeline.py` — ordered orchestration: extract Scripture -> extract Pageau -> validate.
- `loc/capture.py` — gated scaffold/list/validate mechanics only after extraction and validation equivalence; no interpretive chapter capture files.

Pros:
- Explicit Seams for manifests, external tools, pipeline, invariants, and capture.
- Strong Leverage for agents while preserving thin scripts.
- Improves Locality without a full framework.
- Enables targeted tests around stable Interfaces.

Cons:
- More files and a small package structure to maintain.
- Requires careful migration to avoid changing generated outputs accidentally.
- `contracts.py` must avoid over-deriving behavior from prose docs.

#### Option C — Full workflow framework with Makefile/task runner and plugin-style stages

Introduce a generalized stage registry, richer CLI, generated governance docs, and full source-policy derivation.

Pros:
- High extensibility for later phases.
- Clear formal workflow model.

Cons:
- Premature for three scripts.
- Risks obscuring clean-room constraints behind framework mechanics.
- Higher chance of inventing abstractions before Chapter 1-4 evidence exists.

### Favored option

Favor **Option B: Right-sized Phase 1 core package**.

Rationale: it merges the council’s strongest overlapping proposals—manifest seam, pipeline orchestration, invariant single source of truth, shallow script reorganization, and external Adapters—while rejecting the premature parts of a generalized framework. It treats the capture proposal as useful only after extraction/validation equivalence is proven, and then only as scaffold/list/validate mechanics around `loose_capture.seed.yaml`, not as symbolic content generation or schema hardening. It treats governance consolidation as a validation/locality problem, not an invitation to auto-generate every doc.

## Council synthesis decisions

| Council proposal | Consensus treatment | Rationale |
| --- | --- | --- |
| Manifest as declared seam | Accept | High Leverage; manifests are already shared contracts between extractors and validator. |
| Pipeline orchestration | Accept, small CLI | Agents need one reproducible Interface; avoid heavy workflow engine. |
| Capture module for scaffold/validate/list | Accept, gated and bounded | Useful for sequential reading only after extraction/validation equivalence; must remain provisional and non-symbolic, and must not create interpretive chapter capture files. |
| Reorganize flat `tools/` scripts | Accept partially | Keep `tools/` as CLI entrypoints; move reusable Implementation to package Modules. |
| Single source for Phase 1 invariants | Accept | Centralize source policy and forbidden artifact checks; validator remains enforcement gate. |
| Pageau package scaffolding | Accept neutrally | Add attachment convention and status metadata only; no interpretive categories. |
| Governance consolidation | Defer broad consolidation | Keep ADR/CONTEXT/agent_contract as distinct authoritative artifacts; validate against current contract evidence without broad YAML parsing or new dependencies. |
| External dependency seams/adapters | Accept | PDF tools and git checks are volatile external Interfaces; wrap them for testability. |

## Proposed architecture

### Module map

```text
loc/
  __init__.py
  paths.py                 # repo-root, relative path, mkdir helpers
  contracts.py             # code enforcement mirror of Phase 1 policy; ADR-0001 remains normative
  manifests.py             # TypedDict/dataclass contracts + JSON/checksum helpers
  adapters.py              # PdfToolsAdapter, GitAdapter, CommandRunner
  pipeline.py              # ordered extract/validate orchestration
  capture.py               # optional; gated loose capture scaffold/list/validate mechanics only
  extractors/
    __init__.py
    scripture.py           # current Scripture parser/generator implementation
    pageau.py              # current Pageau extractor/renderer implementation

tools/
  extract_scripture.py     # thin CLI wrapper
  extract_pageau.py        # thin CLI wrapper
  validate_phase1.py       # thin CLI wrapper or validator entrypoint
  run_phase1.py            # single pipeline CLI
  capture.py               # optional bounded capture CLI after equivalence gate
```

### Interfaces and seams

- **Manifest Interface:** typed structures for Scripture manifest, Pageau corpus manifest, and Pageau chapter package manifest; stable JSON field order/shape where practical.
- **Pipeline Interface:** `python3 tools/run_phase1.py [--render-pages] [--dpi N] [--skip-pageau-render]` or equivalent minimal flags; internally calls extractor Modules then validation.
- **Invariant Interface:** one code-readable source for expected book/package counts, source-private required paths, and forbidden legacy artifact names. Implement `loc/contracts.py` as the code enforcement mirror of Phase 1 invariants, with ADR-0001 remaining the normative decision source, using explicit standard-library constants and validation checks against `docs/agent_contract.yaml`, `.gitignore`, and manifest evidence. Do not add PyYAML, a broad YAML parser, or any dependency. A tiny checked loader for the current simple `docs/agent_contract.yaml` shape is allowed only if implementation later proves constants alone create drift risk; it must fail closed and recognize only the fields this plan names.
- **Adapter Interface:** PDF command calls (`pdftotext`, `pdftoppm`) and `git check-ignore` behind wrappers that can be tested or monkeypatched.
- **Capture Interface:** gated scaffold/list/validate mechanics tied to chapter manifests and `schemas/loose_capture.seed.yaml`; no generated interpretive chapter capture files and no new symbolic primitives beyond the seed scaffold.

## Testable acceptance criteria

1. Existing commands still work:
   - `python3 tools/extract_scripture.py`
   - `python3 tools/extract_pageau.py --render-pages`
   - `python3 tools/validate_phase1.py`
2. New pipeline command works and returns the same validation summary:
   - `python3 tools/run_phase1.py --render-pages --dpi 120`
3. Generated manifest semantics remain stable:
   - Scripture manifest still reports 76 books and 35,996 verses.
   - Pageau manifest still reports 85 packages.
   - Pageau page image count still equals total page count, currently 278.
4. Source-private custody remains enforced:
   - PDF, Scripture mirror, full generated Scripture JSONL, Pageau text, and Pageau page images remain gitignored.
   - Forbidden legacy artifact names remain untracked/blocked by validation.
5. Capture tooling is neutral and gated:
   - It is implemented only after extraction and validation equivalence checks pass.
   - It may scaffold/list/validate empty or status-only loose capture mechanics from `schemas/loose_capture.seed.yaml`.
   - It must not create interpretive chapter capture files or populate symbolic claims.
   - It rejects fixed symbolic schema hardening or old artifact imports.
6. Refactor is behavior-preserving:
   - Re-running extraction produces byte-identical or explicitly justified manifest/content differences.
   - Save pre-refactor hashes/manifests, compare them after each migration step, and document any intentional formatting-only changes.
   - Any output difference is documented as formatting-only or corrected before merge.
7. Dependency boundary remains unchanged:
   - No new dependency is introduced.
   - `pyproject.toml` keeps `dependencies = []` unless a separate explicit approval changes project policy.

## Implementation steps

1. **Lock current behavior with dependency-free tests and fixtures**
   - Add standard-library `unittest` tests around `tools/validate_phase1.py` behavior or new validator Module before moving code; do not add `pytest` or any test dependency.
   - Capture current manifest shapes from `corpus/manifests/scripture_manifest.json` and `corpus/manifests/pageau_manifest.json` as contract fixtures.
   - Save pre-refactor output evidence: manifest JSON, SHA-256 values, and representative generated package manifests; compare after each migration step.
   - File references: `tools/validate_phase1.py`, `corpus/manifests/*.json`.

2. **Introduce core package skeleton only where it buys Leverage**
   - Add `loc/__init__.py`, `loc/paths.py`, `loc/manifests.py`, `loc/adapters.py`, `loc/contracts.py` incrementally; if a Module has no real shared Interface yet, defer it rather than creating a placeholder.
   - Move only repeated boilerplate first: repo root, relative paths, JSON write/read, SHA-256, command execution.
   - Keep all current CLIs functional.
   - File references: `tools/extract_scripture.py`, `tools/extract_pageau.py`, `tools/validate_phase1.py`.

3. **Refactor extractors behind Modules**
   - Move Scripture parsing/generation into `loc/extractors/scripture.py` with a small public `extract_scripture()` Interface.
   - Move Pageau package generation into `loc/extractors/pageau.py` with `extract_pageau(render_pages: bool, dpi: int)`.
   - Keep `tools/extract_*.py` as thin CLI wrappers.
   - Verify output stability after each move.

4. **Create manifest contracts**
   - Define TypedDict/dataclass contracts for Scripture manifest, Pageau manifest, and chapter package manifest.
   - Centralize manifest serialization and checksum calculation.
   - Do not add schema fields that imply interpretation.
   - File references: `loc/manifests.py`, `corpus/pageau/chapters/*/manifest.json`.

5. **Centralize Phase 1 invariants without collapsing governance**
   - Add `loc/contracts.py` as the code enforcement mirror of Phase 1 invariants, with explicit standard-library constants for source policy names, required ignored paths, and forbidden old artifact names.
   - Validate those constants against the current `docs/agent_contract.yaml` text/shape and manifest evidence where useful.
   - Do not use PyYAML, do not introduce a broad YAML parser, and do not add dependencies. If implementation later proves a loader necessary, use only a tiny checked stdlib loader for the current simple contract shape and fail closed on unexpected structure.
   - Keep ADR/CONTEXT as human/agent context rather than generated outputs.
   - Update validator to consume this Module.
   - File references: `docs/agent_contract.yaml`, `docs/adr/0001-clean-room-boundary.md`, `CONTEXT.md`, `.gitignore`.

6. **Add external Adapters**
   - Wrap `pdftotext`, `pdftoppm`, and `git check-ignore` calls.
   - Validate missing external tools produce clear errors.
   - Avoid adding dependencies; use standard library unless explicitly approved later.
   - File references: `loc/adapters.py`, `tools/extract_pageau.py`, `tools/validate_phase1.py`.

7. **Add pipeline orchestration**
   - Add `loc/pipeline.py` and `tools/run_phase1.py` to run extraction then validation in order.
   - Pipeline should fail fast and report the same validation JSON shape or an obvious wrapper result.
   - Do not make pipeline the only path; individual tools remain available for Locality.

8. **Gate neutral Pageau/capture scaffolding after equivalence**
   - Run this step only after extractor moves, manifest checks, validation, and pipeline equivalence are passing.
   - The refactor may add `loc/capture.py` and optional `tools/capture.py` for scaffold/list/validate mechanics only.
   - Do not create interpretive chapter capture files, do not populate symbolic claims, and do not advance sequential reading content in this refactor.
   - If a capture path convention is added, keep it source-private/local where appropriate and prove `.gitignore`/custody policy before any file generation.
   - Ensure capture fields remain loose and status-tagged; no fixed symbolic graph, embedding, polarity, operation, scale, or prior category schema.

9. **Documentation and ADR update**
   - Add a new ADR for the package/seam decision after implementation is accepted.
   - Keep documentation concise and agent-native; prefer YAML/JSON contracts where possible.
   - Do not rewrite ADR-0001 except for cross-reference if necessary.

## Risks and mitigations

- **Risk: over-architecture.** Mitigation: current scripts are tiny; stage the package split, keep `tools/` CLIs, and create Modules only for repeated/cross-cutting concerns or enforceable Interfaces.
- **Risk: clean-room drift via capture tooling.** Mitigation: gate capture mechanics until extraction/validation equivalence, validate against provisional scaffold only, explicitly reject prior symbolic artifacts/names, and do not create interpretive chapter capture files.
- **Risk: manifest output drift.** Mitigation: contract fixtures and byte/hash comparison before and after refactor.
- **Risk: governance contradiction.** Mitigation: ADR-0001 remains the highest-level decision; `agent_contract.yaml` is contract evidence checked by stdlib code/constants, not parsed via new dependencies; `CONTEXT.md` remains glossary/context.
- **Risk: external tool brittleness.** Mitigation: Adapters check executable presence and report actionable errors without changing source custody.
- **Risk: private source leakage.** Mitigation: validation continues checking `.gitignore` for source-private full texts and page images.

## Verification steps

Run after implementation:

```bash
python3 -m unittest
python3 tools/extract_scripture.py
python3 tools/extract_pageau.py --render-pages --dpi 120
python3 tools/validate_phase1.py
python3 tools/run_phase1.py --render-pages --dpi 120

git status --short  # informational in this seed repo; many files may be untracked before initial commit
git ls-files --others --exclude-standard | grep -E "(pageau_symbolic_map|pageau_verse_index|chapters\.jsonl|phronema_graph\.duckdb)" && exit 1 || true
git check-ignore -q sources/pageau/language-of-creation.pdf
git check-ignore -q corpus/pageau/chapters/ch001/text.md
git check-ignore -q corpus/pageau/chapters/ch001/pages/page-9.png
```

Use only standard-library `unittest` for the refactor. Do not add `pytest`, PyYAML, or any new dependency. `pyproject.toml` must remain dependency-free (`dependencies = []`) unless a separate explicit approval changes project policy.

## ADR section

### Decision

Adopt a staged, right-sized Phase 1 core package with explicit manifest, pipeline, invariant, and external Adapter Seams while preserving thin `tools/` entrypoints. Capture mechanics are optional and gated until extraction/validation equivalence is proven.

### Drivers

- Protect clean-room boundaries through testable code Interfaces.
- Improve agent Locality and reproducible execution.
- Keep Implementation Depth proportional to the current three-script codebase.

### Alternatives considered

- **Minimal utilities only:** rejected as underpowered for pipeline and invariant duplication.
- **Full workflow framework:** rejected as premature and likely to reduce Locality for Phase 1 agents.
- **Governance auto-generation:** rejected for now because ADR, context, and contract have distinct roles and should not be collapsed before the project stabilizes.

### Why chosen

The chosen design creates the highest-leverage Seams without importing symbolic interpretation, dependencies, or framework complexity. It gives agents stable Interfaces for extraction and validation first; sequential capture mechanics remain gated and local.

### Consequences

- More files, but each file has a narrow responsibility.
- Existing scripts remain supported as stable user/agent entrypoints.
- Validator becomes the enforcement point for clean-room and source custody invariants.
- Future Phase 1 work can attach neutral captures without hardening symbolic schema prematurely, after this refactor proves extraction/validation equivalence.

### Follow-ups

- Write a formal ADR after implementation diff is known.
- Consider richer capture schema only after Chapter 1-4 checkpoint evidence.
- Consider Orthodox witness layer only after initial Pageau+Scripture method stabilizes.
- Consider dependency or packaging changes only when current standard-library approach becomes insufficient.

## Handoff guidance

### Recommended path

Use `$ultragoal` for durable execution because this refactor has multiple dependent deliverables and needs checkpointed validation across code movement, tests, and docs.

Suggested goal lanes:

1. **Tests/contracts lane** — reasoning: high; role: test-engineer/verifier.
2. **Core package/extractor lane** — reasoning: medium-high; role: executor.
3. **Pipeline/adapters lane** — reasoning: medium; role: executor/debugger.
4. **Capture scaffold lane** — reasoning: medium; role: executor with clean-room constraints; start only after equivalence gate, and implement mechanics only.
5. **Final verification/ADR lane** — reasoning: high; role: verifier/writer.

### Goal-Mode Follow-up Suggestions

- `$ultragoal` — default durable follow-up. Use it to track staged completion and checkpoint validation evidence.
- `$team` + `$ultragoal` — preferred if parallel delivery is desired: Team runs disjoint implementation lanes, Ultragoal remains the durable ledger owner.
- `$autoresearch-goal` — not recommended here; this plan is a code architecture/refactor delivery plan, not a research deliverable.
- `$performance-goal` — not recommended here; this plan is not an optimization/benchmark project.
- `$ralph` — explicit fallback only for a single-owner persistent verification/fix loop.

### `$team` path

Use `$team` only if parallel implementation is desired. Suggested staffing:

- `executor`: core package and extractor migration.
- `test-engineer`: behavior fixtures and validation tests.
- `debugger`: pipeline/adapters and external command failure behavior.
- `writer`: ADR and concise agent-native docs after code stabilizes.
- `verifier`: clean-room boundary and output-equivalence review.

Team verification path: no lane is complete until `python3 -m unittest`, `tools/validate_phase1.py`, the new pipeline command, git-ignore checks, manifest shape checks, output-diff checks, and the no-new-dependencies check all pass.

Launch hints:

```bash
# Durable sequential execution
$ultragoal .omx/plans/architecture-refactor-consensus-20260523.md

# Parallel implementation with durable checkpointing
$team .omx/plans/architecture-refactor-consensus-20260523.md

# OMX CLI form if launching from shell
omx team --task "Implement approved architecture refactor plan: .omx/plans/architecture-refactor-consensus-20260523.md"
```

### `$ralph` fallback

Use `$ralph` if a single-owner loop is preferred. Ralph must begin with dependency-free `unittest` contract/fixture tests, then migrate one Seam at a time, validating after each move. Do not implement capture scaffolding until extraction and validation outputs are stable.

### Available agent types

- `explore` for repo lookup and impact mapping.
- `executor` for implementation/refactor.
- `test-engineer` for regression tests and fixtures.
- `debugger` for external tool and pipeline failure cases.
- `verifier` for clean-room, manifest, and validation evidence.
- `writer` for ADR/docs after implementation.
- `critic` for final architecture challenge if the diff grows beyond this plan.

## Stop rule

Stop the refactor when the staged package Seams are in place, existing commands still work, the pipeline command validates the same corpus evidence, source-private custody is enforced, `pyproject.toml` remains dependency-free, and any capture mechanics remain neutral/provisional with no interpretive chapter capture files. Defer all symbolic schema hardening until the Chapter 1-4 checkpoint.


## Applied consensus improvements

- Architect iteration resolved: dependency-free `unittest`, no PyYAML/broad YAML parser, capture gated after equivalence, no new dependency acceptance criterion.
- Architect approval integrated: `loc/contracts.py` framed as code enforcement mirror while ADR-0001 remains normative; capture remains optional and gated.
- Critic approval integrated: explicit output diff/hash comparison, corrected git-ignore page path to `page-9.png`, clarified `git status --short` as informational in the uncommitted seed repo, added product-facing goal-mode suggestions and launch hints.

## Council execution conditions (REVIEW_ID: ae27a961)

Status: approved for execution handoff with surgical conditions. These conditions do not expand scope; they make the first implementation slices falsifiable before code movement.

### Must fold into first implementation slice before moving extractors

1. **Contracts enforcement fidelity**
   - Decide the stdlib-only `loc/contracts.py` mechanism before writing implementation code.
   - Prefer raw presence/shape checks and explicit constants; use a tiny fail-closed loader only if constants alone create drift risk.
   - Cover exact Phase 1 names/fields from `docs/agent_contract.yaml`, `.gitignore`, and the current validator forbidden legacy artifact list.
   - Export only enforcement helpers; docstrings must map each helper to its normative source, with ADR-0001 primary.
   - Add a drift test proving the enforcement mirror still matches current contract evidence.

2. **Adapter command/path safety**
   - Build external command invocations as argument lists only; never shell strings.
   - Keep all file paths ROOT-confined.
   - Capture stderr and return actionable one-line hints for missing binary, return code, page-range, and path failures.
   - Exercise adapters with `unittest.mock` and `tempfile`; unit tests must not require a real PDF.

3. **Machine-enforceable capture gate**
   - Capture mechanics must not be imported or activated from normal pipeline/extractor paths without an explicit successful equivalence sentinel.
   - Add a filesystem/static-grep checklist item proving no normal pipeline path writes interpretive capture files.
   - Prove `.gitignore`/custody policy before any capture file generation.

4. **Pre-flight and output-equivalence scope**
   - Before any `loc/` edit, save pre-refactor fixtures: top manifests, sample chapter manifests, Scripture JSONL SHA, Pageau text/hash metadata, page image lists, and chapter-boundary coverage.
   - Run cheap pre-flight probes for Poppler availability/variance, actual rendered page filename shape, `git ls-files --others --exclude-standard`, and `git check-ignore` coverage.
   - After every code-moving step, run custody/tamper checkpoints and compare manifests/hashes/sample package output, not only top-level counts.

5. **Sequencing / tracer-bullet hygiene**
   - Flesh manifest, contracts, and adapter seams before moving extractor implementation to avoid a second migration pass.
   - Add an explicit import-model checkpoint in the package skeleton step so `python3 tools/*.py` remains green without PYTHONPATH surprises.
   - Create no placeholder Module that lacks a real Interface or enforcement role.

6. **Test ladder**
   - Use only stdlib `unittest`, `unittest.mock`, and `tempfile`.
   - Cover seam-level public Interfaces, error paths for external binaries, capture gate enforcement, custody drift, malformed input, and the equivalence gate helper.

7. **Agent navigation and naming**
   - Decide `loc` vs a clearer package name before implementation; `loc` is allowed because of `[tool.loc]`, but avoid it if it hurts agent Locality.
   - After migration, add a compact agent-native "Phase 1 Agent Execution" pointer in `CONTEXT.md` or `AGENTS.md` mapping goals to commands and Modules.
   - Adapter and pipeline errors should be structured enough for agents and include concise human hints.

### Council-approved execution posture

- First slice: tests/contracts lock plus pre-flight probes.
- Preferred execution: `$team` for parallel lanes with Ultragoal owning durable checkpoints.
- Clean-room constraints remain unchanged: no new dependencies, no PyYAML, no `pytest`, no symbolic interpretation, no old schema imports, ADR-0001 remains normative, `loose_capture` stays provisional, and schema crystallization remains after Chapters 1-4.
