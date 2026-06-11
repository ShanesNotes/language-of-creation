---
artifact: adr
id: ADR-0004
status: accepted
date: 2026-06-08
---

# ADR-0004: Private remote versioned substrate

## Decision

This repository may version source-private Phase 1 substrate in a **private remote only**. The private GitHub remote is the complete remote workspace: Scripture mirror, Pageau PDF and neutral extraction, chapter readers, study wiki workshop files, OMX runtime artifacts, and council history.

`.gitignore` patterns remain as defense-in-depth for untracked copies. Tracked versioned paths override ignore rules per normal git behavior.

## Rationale

A gitignored-only custody model made fresh clones incomplete for council study continuation. The user confirmed the remote is private and requested the full working substrate be mirrorable without re-running extraction locally.

## Consequences

- `pyproject.toml` `[tool.loc].source_policy` is `source-private-artifact-versioned`.
- `docs/agent_contract.yaml` custody mode is `private_remote_versioned`.
- `tools/validate_phase1.py` checks custody paths exist and are tracked, not merely gitignored.
- **Do not publish this repository publicly.** Source-private corpus and study substrate must not be redistributed.
- Public-fork or publish-safe variants would revert to gitignored-only custody and strip versioned substrate.

## Related

- ADR-0001 clean-room boundary (symbolic schema exclusions unchanged)
- Commit `974aa53` — mirror the full private study substrate