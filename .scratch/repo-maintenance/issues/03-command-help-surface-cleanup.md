Status: ready-for-agent
Type: AFK
Feature: repo-maintenance

# Clean up command help surface

## What to build

Make thin CLI wrappers behave predictably when called with `--help`, so cold
agents can inspect command surfaces without accidentally running validators or
extractors.

## Acceptance criteria

- [ ] `python3 tools/validate_phase1.py --help` prints usage text and does not
      run validation.
- [ ] `python3 tools/extract_scripture.py --help` prints usage text and does
      not run extraction.
- [ ] Existing normal commands still pass:

```bash
python3 tools/validate_phase1.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q
```

## Out of scope

- Renaming commands.
- Changing validation rules or extraction behavior.

## Comments

- Created 2026-07-04 from housekeeping scout finding that `--help` currently
  executes normal behavior for some wrappers.
