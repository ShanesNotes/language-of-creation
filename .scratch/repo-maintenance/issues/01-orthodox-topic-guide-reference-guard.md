Status: ready-for-agent
Type: AFK
Feature: repo-maintenance

# Add Orthodox topic-guide reference guard

## Dependency

Depends on `02-decide-warrior-saints-private-custody.md` settling the exact
status language for private-substrate pending commit / private remote
confirmation.

## What to build

Extend the source-prep validator so tracked topic-guide metadata cannot silently
point at missing or ignored local files while claiming they are prepared private
substrate.

## Acceptance criteria

- [ ] `tools/validate_orthodox_sources.py` scans tracked warrior-saints JSONL,
      YAML, and README route surfaces for local path fields and inline local
      route references.
- [ ] A referenced local path passes when it is tracked, or when the referencing
      record/nearby plan text explicitly marks it as private-substrate pending
      commit/private remote confirmation or equivalent pending publication
      language.
- [ ] A test fixture proves the validator reports an error for an untracked or
      ignored referenced path that lacks pending-publication language.
- [ ] Current repo state passes:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 tools/validate_orthodox_sources.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q
```

## Out of scope

- Deciding whether the existing ignored route/body files should be force-added.
- Fetching or ingesting new Orthodox witness bodies.

## Comments

- Created 2026-07-04 after value-pass reconciliation of warrior-saints pending
  custody metadata.
- Updated 2026-07-04 after the user chose private custody for the local
  deliverables.
