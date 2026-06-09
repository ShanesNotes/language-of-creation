# archive/phase-1-study/

Phase 1 study **machinery**, archived during the Phase 2 transition (ADR-0004).
This is *how the study ran*; the study's *findings* stay live in `wiki/`,
`agent_wikis/`, `corpus/`, `sources/`, and `omx_wiki/`.

`pyproject.toml` has no build backend (imports are by path), so the suite still
runs from inside this directory:

    python3 -m pytest archive/phase-1-study/tests -q

Suite status at archival time: NOT YET RECORDED — run the line above and note the
pass/fail result here.

Contents: `loc_core/`, `tools/`, `tests/`, method ADRs 0001-0003,
`docs/agent-prompts/`, the G001/G002 build docs, the council orchestrator runbook,
the provisional study protocol, the superseded `agent_contract.yaml`, the capture
seed schema, and a snapshot of the LOC study skills under `skills/{codex,claude,grok}/`.

Archival method note: moves were performed as plain renames from the Cowork
sandbox (the mount blocks git-index writes); `git add -A` at commit time records
them as renames via content similarity — history via `git log --follow` is
preserved identically to `git mv`.
