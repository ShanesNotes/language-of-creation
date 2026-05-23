---
artifact: g002_contracts_manifests_adapters_seams_runbook
status: active
phase: 1
updated: 2026-05-23
---

# G002 Contracts, Manifests, and Adapters Seams

## Purpose

G002 introduces only the core seams needed to make Phase 1 validation safer
and easier for agents to maintain:

- `loc_core/paths.py`
- `loc_core/contracts.py`
- `loc_core/manifests.py`
- `loc_core/adapters.py`

The package name is `loc_core`. Do not use `loc`, because the team decision
reserved the clearer name for Language of Creation core code.

## Scope

G002 may centralize path helpers, clean-room contract constants, manifest
JSON/checksum utilities, and external command adapters. It may wire those
seams into `tools/validate_phase1.py` and `tools/g001_preflight.py` so the
package is real and tested.

G002 must not:

- move extractor implementation out of `tools/extract_scripture.py` or
  `tools/extract_pageau.py`;
- introduce capture mechanics, symbolic schema hardening, or interpretive
  Pageau content;
- add dependencies, including `pytest` or `PyYAML`;
- mutate `.omx/ultragoal`;
- commit source-private text, PDF bytes, image bytes, or generated full-text
  extractions.

## Normative sources

`loc_core` is an enforcement mirror, not a replacement for governance docs.
Each seam should keep source comments or docstrings mapped to these sources:

- `docs/adr/0001-clean-room-boundary.md` — clean-room boundary and excluded
  prior symbolic artifacts.
- `docs/agent_contract.yaml` — active Phase 1 source policy and custody
  categories.
- `.gitignore` — source-private custody paths that must remain ignored.
- `corpus/manifests/scripture_manifest.json` — committed-safe Scripture
  manifest evidence: 76 books and 35,996 verses.
- `corpus/manifests/pageau_manifest.json` — committed-safe Pageau manifest
  evidence: 85 chapter packages.
- `docs/g001-preflight-regression-harness.md` — worker-safe and leader-only
  verification split.

## Required seam contracts

### `loc_core.paths`

Required behavior:

- expose the repository root as an explicit `Path`;
- provide root-relative path helpers;
- reject paths that escape the repository when used by command adapters or
  validation code;
- be used by at least one production tool or test.

Review checks:

- no current working directory assumptions leak into validation;
- helper names stay small and concrete;
- no hidden reads of source-private content are introduced.

### `loc_core.contracts`

Required behavior:

- export expected counts:
  - `EXPECTED_SCRIPTURE_BOOKS = 76`
  - `EXPECTED_PAGEAU_PACKAGES = 85`
- export required ignored paths, including the zero-padded Pageau image probe
  `corpus/pageau/chapters/ch001/pages/page-009.png`;
- export forbidden old artifact names:
  - `pageau_symbolic_map.json`
  - `pageau_verse_index.json`
  - `chapters.jsonl`
  - `phronema_graph.duckdb`
- keep ADR-0001 normative while documenting which constants mirror
  `docs/agent_contract.yaml`, `.gitignore`, and committed manifest evidence.

Review checks:

- no broad YAML parser is added;
- no symbolic categories or Orthodox witness layer mechanics appear;
- validator errors remain structured instead of hard-crashing on malformed or
  missing committed-safe inputs.

### `loc_core.manifests`

Required behavior:

- provide standard-library JSON load/write helpers;
- provide SHA-256 helpers for committed-safe files;
- define simple manifest aliases or shape checks for the existing Scripture,
  Pageau corpus, and Pageau chapter package manifests;
- fail with one-line actionable errors for malformed JSON or unexpected
  manifest shape.

Review checks:

- generated output field names remain stable;
- helpers do not read full text or image bytes unless a caller explicitly
  passes a source-private path for leader-only evidence;
- `tools/g001_preflight.py` or `tools/validate_phase1.py` imports the module
  so it is not a placeholder.

### `loc_core.adapters`

Required behavior:

- define a `CommandRunner` that captures stdout, stderr, and exit status;
- define a `GitAdapter` used by validation or preflight code for list-only
  git commands;
- define PDF command builders or adapters for `pdftotext` and `pdftoppm`
  without moving Pageau extractor implementation;
- keep commands root-confined and list-based, never shell strings;
- return one-line actionable errors for missing tools or failed commands.

Review checks:

- allowed git commands are list-only reads such as `check-ignore` and
  `ls-files`;
- command paths cannot escape the repository root;
- stderr is available to callers without leaking source-private content into
  committed artifacts;
- tests cover missing binary and non-zero exit behavior with fake runners.

## Review checklist

Use this checklist before marking G002 complete:

1. `loc_core` exists and imports as a package.
2. Each target module is used by production code or tests; no placeholder
   modules are committed.
3. `tools/validate_phase1.py` and/or `tools/g001_preflight.py` consume the
   contracts/manifests/adapters seams.
4. Extractor implementation remains in `tools/extract_scripture.py` and
   `tools/extract_pageau.py`.
5. No capture module, capture CLI, symbolic graph, embedding, prior analysis,
   or Orthodox witness layer is introduced.
6. `pyproject.toml` still has `dependencies = []`.
7. No `pytest`, `PyYAML`, or new dependency appears in code or docs as an
   implementation requirement.
8. Required ignored paths and forbidden old artifact names stay aligned with
   `.gitignore`, `docs/agent_contract.yaml`, and G001 evidence.
9. Unit tests use committed fixtures or temporary directories; worker tests do
   not require source-private files.
10. Leader-only validation is clearly separated when ignored sources or full
    generated outputs are required.

## Verification commands

Worker-safe commands:

```bash
python3 -m py_compile tools/*.py loc_core/*.py
python3 -m unittest discover -s tests -v
python3 tools/g001_preflight.py --output /tmp/g001_preflight_evidence.json
git check-ignore -q sources/pageau/language-of-creation.pdf
git check-ignore -q sources/scripture/osb_markdown/OT/01_GEN.md
git check-ignore -q corpus/scripture/verses.jsonl
git check-ignore -q corpus/pageau/chapters/ch001/text.md
git check-ignore -q corpus/pageau/chapters/ch001/pages/page-009.png
git ls-files --others --exclude-standard | grep -E '(pageau_symbolic_map|pageau_verse_index|chapters\.jsonl|phronema_graph\.duckdb)' && exit 1 || true
```

Leader-only command when source-private files and generated outputs are
present:

```bash
python3 tools/validate_phase1.py
```

If G002 changes validation behavior, the successful JSON summary should still
report:

```json
{
  "artifact": "phase1_validation",
  "status": "passed",
  "scripture_books": 76,
  "scripture_verses": 35996,
  "pageau_packages": 85,
  "pageau_page_images": 278,
  "errors": []
}
```

## Current code review snapshot

At the start of this review lane, the worker-3 worktree still has the G001
layout: `tools/validate_phase1.py` owns clean-room constants, JSON helpers, and
git subprocess calls; `tools/g001_preflight.py` owns separate SHA-256, JSON,
git, and Poppler probes. That duplication is the precise G002 seam target.

The safest first migration is:

1. add `loc_core/contracts.py` and update both tools to import the shared
   expected counts, ignored paths, and forbidden artifact names;
2. add `loc_core/manifests.py` and update JSON/SHA helpers without changing
   output shape;
3. add `loc_core/adapters.py` and wire validation/preflight git calls through
   `GitAdapter`;
4. keep PDF adapter coverage test-only in G002 unless Pageau extractor imports
   it without moving extraction behavior.

Do not proceed to extractor package moves, pipeline orchestration, or capture
scaffolding in this story.

## Review findings to burn down during implementation

These are code-quality findings observed against the pre-G002 G001 layout.
They should be resolved by the contracts/manifests/adapters seams without
moving extractor implementation:

1. `tools/validate_phase1.py` duplicates Phase 1 counts, source-private ignore
   probes, forbidden artifact names, JSON loading, and git subprocess calls.
   Move the policy constants to `loc_core.contracts`, JSON helpers to
   `loc_core.manifests`, and git reads to `loc_core.adapters`.
2. `tools/g001_preflight.py` imports contract constants from the validator.
   That makes a CLI validator act as the shared contract source. Import from
   `loc_core.contracts` instead.
3. `tools/g001_preflight.py` keeps separate SHA-256, JSON, git, and Poppler
   helpers. Reuse `loc_core.manifests` and `loc_core.adapters` while preserving
   its source-private-safe evidence output.
4. `tools/extract_pageau.py` calls `pdftotext` and `pdftoppm` directly and
   suppresses rendering stderr. Add testable PDF command builders/adapters in
   `loc_core.adapters`; do not move the extraction workflow in G002.
5. `tools/extract_scripture.py` can still proceed from an absent source mirror.
   If G002 touches this path, add only import-safe preflight support or
   document the leader-only extraction requirement; do not move parser logic.
6. `tools/validate_phase1.py` checks aggregate Pageau image count only. Keep
   the aggregate check, then add per-chapter manifest/image checks in the test
   lane when source-private pages are present or when synthetic fixtures are
   used.
7. The approved team plan overrides the older consensus artifact's `loc/`
   examples. Treat `loc_core/` as authoritative for G002 package code, while
   leaving `[tool.loc]` policy metadata unchanged unless a separate task
   explicitly renames project configuration.

## Subagent probe synthesis

Two bounded read-only probes agreed on the same implementation shape:

- create `loc_core/` with only paths, contracts, manifests, and adapters;
- wire the seams first through `tools/validate_phase1.py` and
  `tools/g001_preflight.py`;
- keep extractor code in place;
- keep tests worker-safe with committed fixtures and temporary directories;
- preserve zero-padded Pageau image probes such as
  `corpus/pageau/chapters/ch001/pages/page-009.png`;
- keep `pyproject.toml` dependency-free and avoid YAML parsing dependencies.
