# Language of Creation

Clean-room, agent-native Orthodox symbolic intelligence laboratory. Phase 1 studies Matthieu Pageau's *The Language of Creation* alongside a local Orthodox Scripture mirror, chapter by chapter, without importing prior symbolic schemas.

**Repository status:** private remote with versioned study substrate (ADR-0004). Do not publish publicly.

## Start here

| Surface | Purpose |
|---------|---------|
| [AGENTS.md](AGENTS.md) | Agent contract, study workflow, hard boundaries |
| [CONTEXT.md](CONTEXT.md) | Domain terms, accepted decisions, command map |
| [docs/agent_contract.yaml](docs/agent_contract.yaml) | Machine-readable Phase 1 contract |
| [omx_wiki/project-index.md](omx_wiki/project-index.md) | Project-development wiki navigation |

## Current state (2026-06-27)

- **Pageau study:** Chapters 1–84 council synthesis complete; final closure at `wiki/sources/council-synthesis-parts-i-vi.md`
- **Active focus:** Orthodox witness source-prep archive, study protocol crystallization, loose captures, eval design
- **Orthodox witness archive:** `sources/orthodox/` + `corpus/orthodox/`, imported from `orthodoxphronema` as source-prep only; no graph, embeddings, old Pageau symbolic maps, or schema import
- **Game seed:** `game-seed/` — factory-ready ANTIPHON roguelite seed (`GAME_SEED.md`, `LEXICON.md`); see `game-seed/README.md`
- **Deferred:** MCP product design and governed Orthodox-witness interpretive integration

## Verify the workspace

```bash
python3 tools/validate_phase1.py
python3 tools/build_orthodox_source_index.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/validate_orthodox_sources.py
PYTHONDONTWRITEBYTECODE=1 python3 sources/orthodox/patristics/scripts/validate_patristics.py sources/orthodox
python3 -m pytest tests/ -q
```

## Study artifacts

| Path | Role |
|------|------|
| `agent_wikis/{agent_id}/` | Independent first-pass journals (committed) |
| `wiki/sources/` | Council synthesis chapter gates (committed) |
| `wiki/concepts/`, `wiki/entities/`, `wiki/questions/` | Recurrence workshop (versioned in private remote) |
| `captures/pageau/loose/` | Scribe-owned structured distillation (local/gitignored) |
| `sources/orthodox/` | Source-private Orthodox witness archive: patristics, received texts, Classics witnesses, legacy Fathers, liturgy, OSB study/reference, iconography |
| `corpus/orthodox/` | Generated manifest-first navigation indexes for the Orthodox witness archive |
| `omx_wiki/` | Project-development memory |

## Key commands

```bash
# Phase 1 extraction pipeline (leader workspace)
python3 tools/run_phase1.py

# Council synthesis (after independent first-pass journals exist)
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --check-only
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter N --write
```

See [AGENTS.md](AGENTS.md) for the full study session reference.
