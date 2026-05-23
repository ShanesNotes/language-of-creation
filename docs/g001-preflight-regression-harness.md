---
artifact: g001_preflight_regression_harness_runbook
status: active
phase: 1
updated: 2026-05-23
---

# G001 Preflight Regression Harness

## Purpose

G001 locks the current clean-room extraction baseline before any extractor migration. It records enough source-private-safe evidence to compare later refactors while preserving ADR-0001 custody rules.

## Scope

G001 may add evidence, tests, and documentation only. It must not move extractor code, introduce dependencies, mutate `.omx/ultragoal`, interpret Pageau, or create symbolic capture content.

## Source-private semantics

Worker worktrees may intentionally omit ignored source-private files:

- `sources/pageau/language-of-creation.pdf`
- `sources/scripture/osb_markdown/`
- `corpus/scripture/verses.jsonl`
- `corpus/pageau/chapters/**/text.md`
- `corpus/pageau/chapters/**/pages/`

Missing source-private files in a worker worktree are not a project failure. Dependency-free regression tests and fixture checks should use committed manifests and synthetic temporary fixtures rather than reading source-private content. Full extraction or source-private validation must run in the leader workspace when those files are present.

Generated committed-safe manifests are strict regression inputs. If `corpus/manifests/*.json` or `corpus/pageau/chapters/*/manifest.json` are missing or malformed, treat that as a harness failure.

## Committed-safe evidence checklist

Record these values without committing full text or images:

- `corpus/manifests/scripture_manifest.json`
  - `artifact == scripture_manifest`
  - `book_count == 76`
  - `verse_count == 35996`
  - `sha256 == e3469de79043126da88688a92c9f234a4341bb60a00940da3cfe7ba54ca5900e`
- `corpus/manifests/pageau_manifest.json`
  - `artifact == pageau_manifest`
  - `package_count == 85`
  - `rendered_pages == true`
  - `dpi == 120`
  - `source_pdf_sha256 == 7b5bf19b2b9f893562c65647b8585b274ce25bda2d027405ff8dc1c43525a5a8`
- representative Pageau package manifests:
  - `corpus/pageau/chapters/intro/manifest.json`
  - `corpus/pageau/chapters/ch001/manifest.json`
  - `corpus/pageau/chapters/ch084/manifest.json`
- chapter-boundary coverage:
  - `sources/pageau/chapter_boundaries.json` has 85 chapter entries
  - first entry is Introduction, pages 7-8
  - last entry is Chapter 84, pages 284-285
- page image naming convention from manifests:
  - canonical rendered names are zero-padded, for example `page-009.png`
  - ignore probes may use sample paths only to prove policy coverage; they should not redefine the rendered filename convention

## Local worker-safe checks

These checks do not require source-private files:

```bash
python3 -m py_compile tools/*.py
python3 -m unittest discover -v
git check-ignore -q sources/pageau/language-of-creation.pdf
git check-ignore -q sources/scripture/osb_markdown/OT/01_GEN.md
git check-ignore -q corpus/scripture/verses.jsonl
git check-ignore -q corpus/pageau/chapters/ch001/text.md
git check-ignore -q corpus/pageau/chapters/ch001/pages/page-009.png
git ls-files --others --exclude-standard | grep -E '(pageau_symbolic_map|pageau_verse_index|chapters\.jsonl|phronema_graph\.duckdb)' && exit 1 || true
```

Interpretation:

- `py_compile` must pass for changed Python files.
- `unittest discover` should pass once G001 tests exist. A no-tests exit is a harness gap, not success.
- `git check-ignore` must exit 0 for each source-private custody path.
- The forbidden legacy artifact probe must find no trackable legacy names.

## Strict validator check

Run this when generated source-private artifacts are available:

```bash
python3 tools/validate_phase1.py
```

Expected successful summary:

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

If `corpus/scripture/verses.jsonl` or rendered page images are absent in a worker worktree, the current validator may fail because it is strict about generated source-private outputs. Report that as a local-worktree custody limitation and run the leader-only command below instead of treating missing private files as a project failure.

## Leader-only source-private command

When the leader workspace has the ignored sources and generated outputs, run from `/home/ark/language-of-creation`:

```bash
python3 tools/extract_scripture.py && \
python3 tools/extract_pageau.py --render-pages --dpi 120 && \
python3 tools/validate_phase1.py
```

This is the command that proves full extraction plus validation with source-private custody available. Do not run it in worker worktrees that intentionally omit source-private files.

## Review findings to track after G001

These findings should be addressed by the implementation/test lanes before extractor migration:

1. `tools/validate_phase1.py` currently hard-crashes on missing `corpus/scripture/verses.jsonl`; a regression harness should report missing generated inputs as structured validation errors.
2. Forbidden legacy artifact checks currently inspect untracked non-ignored files. A stronger check should also fail if a forbidden legacy artifact is tracked.
3. Page image validation currently checks only global count. A stronger check should verify each chapter manifest's `page_images` entries against actual rendered filenames when pages are present.
4. `tools/extract_scripture.py` can silently produce an empty corpus if the Scripture source mirror is absent; extraction preflight should fail clearly before writing empty outputs.
5. `tools/extract_pageau.py` should produce actionable diagnostics for missing PDF tools, missing PDF, or malformed boundaries.
