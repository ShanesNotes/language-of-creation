# Handoff: Create LOC Project-Local Skills

Status: wontfix
Date: 2026-05-23
Source: Claude Code architecture review + council-approved refactor
Target runtime: Codex (primary), Claude Code (via AGENTS.md)

Archive note: this handoff is retained for provenance only. Do not execute it
as active work. Current repo-local study skills, command references, and
capture workflow are governed by `AGENTS.md`, `GLOSSARY.md`, and
`docs/agents/cold-start.md`.

## 2026-05-24 update

The earlier broad Phase 1 skill plan is superseded for study work by a simpler
chapter-N session skill:

- `.codex/skills/loc-chapter-study-session/`

This skill starts a dialogic Pageau chapter study session, supports independent
Codex/Claude/Grok first-pass journals, and keeps captures/wiki split cleanly.
The older pipeline/review helper ideas may still be useful later, but the active
learning workflow should not be framed as generic "initiate Phase 1".

## Context

The `language-of-creation` project completed a Phase 1 architecture refactor. Three repo-local skills are needed to encode procedural knowledge around the existing deterministic tooling. Skills are thin procedural adapters — they tell agents WHEN, HOW, and WHY to call the repo's tools. They must not reimplement logic.

### Current tool surface

```
tools/run_phase1.py       # Ordered extract → validate pipeline
tools/validate_phase1.py  # Validation only (counts, custody, forbidden artifacts)
tools/capture.py          # Gated loose-capture scaffold/list/validate
tools/extract_scripture.py  # Thin CLI → loc_core/scripture_extraction.py
tools/extract_pageau.py     # Thin CLI → loc_core/pageau_extraction.py
```

### Module surface

```
loc_core/paths.py              # PROJECT_ROOT, path helpers
loc_core/contracts.py          # Phase 1 invariants (76 books, 35996 verses, 85 packages)
loc_core/manifests.py          # Typed manifest contracts, JSON/checksum helpers
loc_core/adapters.py           # pdftotext, pdftoppm, git-check-ignore wrappers
loc_core/scripture_extraction.py
loc_core/pageau_extraction.py
loc_core/pipeline.py           # run_phase1() orchestration
loc_core/capture.py            # Gated capture mechanics
```

### Key governance

- ADR-0001: hard clean-room boundary (no old symbolic schemas)
- ADR-0002: Phase 1 core seams and gated capture
- `GLOSSARY.md`: domain glossary (clean_room, source_private, neutral_extraction, loose_capture, schema_crystallization)
- `docs/agent_contract.yaml`: Phase 1 policy
- `pyproject.toml`: `dependencies = []` (no new deps allowed)

## Task 1: Update AGENTS.md

Add a `## Phase 1 command reference` section to `AGENTS.md` (after the existing `## Agent skills` section). This makes the procedural knowledge available to Claude Code, which always loads AGENTS.md.

Content must include:
- Pipeline command with flags, required inputs, expected outputs, failure triage order
- Validation-only command
- Capture CLI subcommands with hard constraints
- Test command
- Clean-room review checklist

Reference the actual CLI help output (`--help`) to ensure flag accuracy. Do not hardcode flag names without verifying.

## Task 2: Create `.codex/skills/loc-phase1-pipeline/`

### Init command

```bash
python3 /home/ark/.codex/skills/.system/skill-creator/scripts/init_skill.py \
  loc-phase1-pipeline \
  --path ./.codex/skills \
  --resources references \
  --interface display_name="LOC Phase 1 Pipeline" \
  --interface short_description="Run, diagnose, and verify clean-room Phase 1 extraction and validation." \
  --interface default_prompt="Run the Phase 1 pipeline and report validation, custody, and equivalence evidence."
```

### SKILL.md content requirements

Frontmatter:
- name: loc-phase1-pipeline
- description: must include triggers: "run Phase 1", "regenerate corpus", "validate extraction", "check custody", "why did pipeline fail?", "prove no drift", "run tests"

Body (under 200 lines):
1. Pipeline command: `python3 tools/run_phase1.py --render-pages --dpi 120`
2. Prerequisites: source-private inputs must exist locally (PDF, Scripture markdown)
3. Expected passing output: 76 books, 35996 verses, 85 packages, 278 images, equivalence passed
4. Where to inspect results: pipeline prints JSON; manifests at `corpus/manifests/`
5. Failure triage order (most common first):
   - Missing source-private files
   - External tool missing (pdftotext/pdftoppm → install poppler-utils)
   - Equivalence hash mismatch → compare manifests against `tests/fixtures/`
   - Count mismatch → check `loc_core/contracts.py`
   - Custody failure → check `.gitignore`
6. Validation-only path: `python3 tools/validate_phase1.py`
7. Test suite: `python3 -m unittest discover -s tests` (52 tests, stdlib only)
8. What NOT to do: do not reimplement pipeline logic; do not add deps; do not modify loc_core/ to fix pipeline failures without understanding the contract

### references/

- `references/expected_counts.md`: Document the three invariant counts (76/35996/85) and where they come from (`loc_core/contracts.py`, locked by G001 preflight fixtures)

### Validate

```bash
python3 /home/ark/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  ./.codex/skills/loc-phase1-pipeline
```

## Task 3: Create `.codex/skills/loc-clean-room-review/`

### Init command

```bash
python3 /home/ark/.codex/skills/.system/skill-creator/scripts/init_skill.py \
  loc-clean-room-review \
  --path ./.codex/skills \
  --resources references \
  --interface display_name="LOC Clean-Room Review" \
  --interface short_description="Review diffs and commits for Phase 1 clean-room safety." \
  --interface default_prompt="Review the current changes for clean-room compliance."
```

### SKILL.md content requirements

Frontmatter:
- name: loc-clean-room-review
- description: must include triggers: "review this change", "is this clean-room safe?", "can this be committed?", "review for clean-room", and context: "source/corpus/schema/capture changes"

Body (under 150 lines):
1. What to check (checklist):
   - No old symbolic artifacts tracked (names from `loc_core/contracts.py FORBIDDEN_OLD_ARTIFACT_NAMES`)
   - No source-private material in git (`REQUIRED_IGNORED_PATHS`)
   - No new dependencies (`pyproject.toml dependencies = []`)
   - No premature schema_crystallization (capture fields remain `provisional_not_schema`)
   - Tools stay thin CLIs; logic stays in `loc_core/`
   - `python3 tools/validate_phase1.py` passes after changes
   - No forbidden capture keys (`loc_core/capture.py FORBIDDEN_CAPTURE_KEYS`)
2. How to run the check:
   - `git diff --cached` or `git diff HEAD~1..HEAD` to see changes
   - `python3 tools/validate_phase1.py` for automated invariants
   - Manual review for architectural concerns (thin tools, no interpretation leaking in)
3. When to escalate: if changes touch `GLOSSARY.md` terms, `docs/adr/`, or `schemas/`, the reviewer should confirm alignment with ADR-0001 and the agent contract

### references/

- `references/forbidden_lists.md`: Document FORBIDDEN_OLD_ARTIFACT_NAMES, FORBIDDEN_CAPTURE_KEYS, and REQUIRED_IGNORED_PATHS with their sources

### Validate

```bash
python3 /home/ark/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  ./.codex/skills/loc-clean-room-review
```

## Task 4: Create `.codex/skills/loc-loose-capture/`

### Init command

```bash
python3 /home/ark/.codex/skills/.system/skill-creator/scripts/init_skill.py \
  loc-loose-capture \
  --path ./.codex/skills \
  --resources references \
  --interface display_name="LOC Loose Capture" \
  --interface short_description="Guide sequential Pageau chapter reading with gated loose capture scaffolding." \
  --interface default_prompt="Check the capture gate and scaffold the next chapter for loose capture."
```

### SKILL.md content requirements

Frontmatter:
- name: loc-loose-capture
- description: must include triggers: "start chapter reading", "scaffold capture", "validate capture", "Pageau chapter N", "loose capture", "next chapter"

Body (under 200 lines):
1. Gate check (always first): `python3 tools/capture.py check-gate`
   - If gate missing: run `python3 tools/run_phase1.py --render-pages --dpi 120` first, then `python3 tools/capture.py gate <pipeline_output.json>`
2. Scaffold workflow:
   - `python3 tools/capture.py scaffold --chapter N --dry-run` (preview)
   - `python3 tools/capture.py scaffold --chapter N` (create)
   - Sequential enforcement: Chapter 1 must exist before Chapter 2
3. Validate: `python3 tools/capture.py validate captures/pageau/loose/ch001_loose_capture.yaml`
4. List status: `python3 tools/capture.py list`
5. Hard constraints (RED STOP section):
   - No capture until equivalence gate exists
   - Start at Chapter 1, not intro
   - No symbolic schema hardening
   - No prior polarity/scale/operation categories (FORBIDDEN_CAPTURE_KEYS)
   - ARCHIVAL/OBSOLETE: this draft used a fixed Chapters 1-4 schema checkpoint.
     Current policy is ADR-0003: no fixed chapter-count moratorium.
   - Seed status must remain `provisional_not_schema`
6. What a capture file looks like: reference `schemas/loose_capture.seed.yaml` field list
7. What NOT to do: do not populate symbolic claims; do not import old schemas; do not skip chapters

### references/

- `references/seed_fields.md`: Document the loose_capture.seed.yaml fields, their purpose, and what constitutes appropriate vs. inappropriate content for each

### Validate

```bash
python3 /home/ark/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  ./.codex/skills/loc-loose-capture
```

## Task 5: Verify

After all skills are created:

1. Run quick_validate.py on each skill
2. Verify AGENTS.md command reference matches actual CLI help output
3. Verify no content duplication between AGENTS.md and skill SKILL.md bodies
4. Confirm `.codex/skills/` is not gitignored (these should be tracked)
5. Verify skills do not import or reference old symbolic artifacts

## Design constraints

- Skills contain procedural knowledge only. No reimplemented logic.
- AGENTS.md is the single source of procedural truth. Codex skills reference it, not duplicate it.
- No new dependencies. No pytest. No PyYAML.
- Clean-room boundary applies to skill content too — do not reference old symbolic schemas even as examples of what not to do (the forbidden lists in loc_core/ handle that programmatically).
- ARCHIVAL/OBSOLETE: the draft `loc-schema-crystallization` deferral used a
  fixed Chapter 1-4 checkpoint. Current policy is ADR-0003 and `GLOSSARY.md`:
  no fixed chapter-count moratorium.

## Skill quality checks

Each skill should pass:
- [ ] Frontmatter has name and description only
- [ ] Description includes all listed triggers
- [ ] Body is under stated line limit
- [ ] No duplicated implementation (calls tools, doesn't rewrite them)
- [ ] References exist and are referenced from SKILL.md
- [ ] quick_validate.py passes
- [ ] agents/openai.yaml generated with correct interface fields
