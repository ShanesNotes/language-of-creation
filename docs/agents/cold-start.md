# Cold Agent Start

Use this when you need to make a small verified change without vault context.

## First Read

1. `AGENTS.md` for hard boundaries and current study workflow.
2. `GLOSSARY.md` for domain terms, accepted decisions, and command map.
3. Relevant ADRs under `docs/adr/` before changing custody, extraction,
   capture, source-prep, schemas, or workflow rules.
4. `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md` before
   opening or updating `.scratch/` work.

Preserve dirty work. Treat existing modifications as user work unless you can
prove they were created by a command you just ran.

## Task Map

| Task | Start in | Behavior specs | Main checks |
| --- | --- | --- | --- |
| Diagnose Phase 1 validation | `tools/validate_phase1.py`, `loc_core/validation.py`, `loc_core/contracts.py` | `tests/test_validate_phase1.py`, `tests/test_loc_core_contracts.py` | `python3 tools/validate_phase1.py`; test command below |
| Change extraction or pipeline behavior | `loc_core/scripture_extraction.py`, `loc_core/pageau_extraction.py`, `loc_core/pipeline.py` | `tests/test_extractor_modules.py`, `tests/test_pipeline.py`, `tests/test_run_phase1_cli.py` | `python3 tools/run_phase1.py` only when regeneration is intended; validators after |
| Change Pageau reader prep | `loc_core/pageau_readers.py`, `tools/prepare_pageau_readers.py` | `tests/test_pageau_readers.py` | `python3 tools/prepare_pageau_readers.py --validate-readers` |
| Change loose capture mechanics | `loc_core/capture.py`, `tools/capture.py`, `schemas/` | `tests/test_capture.py` | `python3 tools/capture.py check-gate`; targeted capture validation |
| Change Orthodox source-prep indexes | `tools/build_orthodox_source_index.py`, `tools/validate_orthodox_sources.py`, `sources/orthodox/`, `corpus/orthodox/` | source validators and JSON/JSONL parse checks | Orthodox source checks below; index rebuild only when writes are intended |
| Change council orchestration | `loc_core/council_orchestrator.py`, `tools/run_council_loop.py`, `tools/run_council_agent_headless.py` | `tests/test_council_orchestrator.py`, `tests/test_council_agent_headless.py` | test command below |
| Answer what could break | `AGENTS.md`, `GLOSSARY.md`, relevant ADR, matching tests | test names usually describe protected behavior | run the smallest matching test, then baseline validators |

## Read-Only Baseline

These checks should not intentionally rewrite tracked repo artifacts:

```bash
python3 tools/validate_phase1.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/validate_orthodox_sources.py
PYTHONDONTWRITEBYTECODE=1 python3 sources/orthodox/patristics/scripts/validate_patristics.py sources/orthodox
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

`python3 -m pytest tests/ -q` is also used in this repo when pytest is
available, but `unittest` is the dependency-free test command.

## Mutating Commands

Run these only when you intend to regenerate or scaffold artifacts, and inspect
the resulting diff afterward:

```bash
python3 tools/build_orthodox_source_index.py
python3 tools/run_phase1.py
python3 tools/capture.py scaffold --chapter N --dry-run
python3 tools/capture.py scaffold --chapter N
```

`tools/build_orthodox_source_index.py` rewrites generated browse indexes under
`corpus/orthodox/` and `sources/orthodox/INDEX.md`.
