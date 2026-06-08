---
artifact: prd
slug: loc-council-orchestrator
status: revised_after_architect_iteration_2
created_utc: 2026-05-28T03:30:00Z
context: .omx/context/loc-council-orchestrator-20260528T031423Z.md
---

# PRD — LOC Council Study Orchestrator

## Outcome

Implement a dependency-free local orchestrator for `/home/ark/language-of-creation` that automates the current council chapter-study loop from the next incomplete synthesis through a requested end chapter, defaulting to Chapters 31–52 when run in the current repo state.

The orchestrator must preserve the existing study contract: three independent first-pass agents (`codex`, `claude`, `grok`) encounter Pageau Chapter N in parallel, write independent journals, then an OMX/Codex scribe writes `wiki/sources/council-synthesis-chNNN.md`; only after the completed synthesis validates may the next chapter begin.

## Evidence anchors

- `CONTEXT.md:163-180` defines council agents, independent first-pass journals, user-designated scribe, and synthesis artifact.
- `.codex/skills/loc-council-study-launch/scripts/build_study_invocations.py` already generates equal per-agent prompts and validates launch readiness.
- `.codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py` validates journals and writes synthesis scaffolds.
- `loc_core/capture.py:98-145` validates synthesis completion and rejects scaffold placeholders.
- `/home/ark/.agents/skills/grill-with-docs/SKILL.md:120-145` gives a known persistent Claude tmux launch pattern.
- `pyproject.toml` has no dependencies; implementation remains standard-library only.

## Users and operators

- Primary operator: user running OMX/Codex locally.
- Automated participants: configured terminal-backed agent sessions for `codex`, `claude`, `grok`; default scribe is the current OMX/Codex session or a configured scribe command/pane.

## Scope

### In scope

1. A new standard-library orchestration module, tentatively `loc_core/council_orchestrator.py`, with:
   - chapter range planning and resume detection;
   - subprocess wrappers for existing launch and synthesis scripts;
   - tmux adapter for pane existence, optional spawn, prompt send, and optional teardown of panes it created;
   - file gates for journal existence/validity and synthesis completion;
   - durable JSONL event log and JSON state snapshot under `.omx/artifacts/loc-council-orchestrator/`;
   - configurable agent commands/panes/hooks without hardcoding Grok CLI assumptions.
2. A CLI wrapper, tentatively `tools/run_council_loop.py`, supporting dry-run, status, range execution, attach/reuse panes, optional spawn, and resume.
3. Tests using fake filesystem/subprocess/tmux adapters; no real Claude/Grok/tmux execution in unit tests.
4. Operator runbook documenting pane config, persistent vs spawn behavior, compaction hooks, recovery, and clean-room constraints.

### Out of scope

- Writing actual Chapter 31–52 journals or syntheses during implementation.
- Importing old symbolic schemas, maps, embeddings, graph annotations, or external commentary.
- Adding dependencies or background daemons.
- Forcing persistent terminals as the only future architecture.
- Destructive cleanup/overwrite of existing journals/syntheses without an explicit future force design.

## Proposed behavior

### CLI shape

```bash
python3 tools/run_council_loop.py --start auto --end 52 --agents codex,claude,grok --scribe codex --dry-run
python3 tools/run_council_loop.py --start 31 --end 52 --config .omx/council-orchestrator.json
python3 tools/run_council_loop.py status --end 52
```

Recommended minimal options:

- `--start auto|N`: `auto` detects the first chapter after the last completed council synthesis.
- `--end N`: inclusive end chapter.
- `--agents codex,claude,grok`: agent IDs, defaulting to current council.
- `--config PATH`: optional JSON config for panes/commands/hooks.
- `--dry-run`: generate plan and prompts, but do not send terminal input or write synthesis.
- `--no-spawn`: require configured panes to exist; fail clearly if not found.
- `--spawn-missing`: spawn panes using configured command templates.
- `--compact-between-chapters`: run configured per-agent compaction hooks after each validated synthesis.
- `--poll-seconds N`, `--timeout-minutes N`: gate polling controls.

### Config shape

Commit a template, not secrets or machine-specific handles, for example `docs/loc-council-orchestrator.runbook.md` plus an ignored/local config recommendation:

```json
{
  "agents": {
    "codex": {"pane": "%12", "send": "tmux_paste"},
    "claude": {
      "pane": "%13",
      "spawn_argv": ["claude", "--effort", "xhigh", "--dangerously-skip-permissions", "--name", "loc-council-claude"],
      "compact_text": "/compact"
    },
    "grok": {
      "pane": "%14",
      "spawn_argv": ["<operator>", "<fills>", "<local>", "<grok>", "<command>"],
      "compact_text": "<optional>"
    }
  },
  "scribe": {
    "mode": "manual_gate",
    "agent_id": "codex",
    "pane": null
  }
}
```

Implementation must tolerate missing `spawn_command` by reporting `blocked_missing_agent_session` with recovery instructions.


### Scribe execution strategy

Synthesis is interpretive work, not just mechanical scaffolding. The orchestrator must model it explicitly with a `ScribeExecutionStrategy` and chapter state names:

- `manual_gate` (default): after journal gate passes, write `.omx/artifacts/loc-council-orchestrator/chNNN/scribe-prompt.md`, print the exact command/prompt for the user-designated OMX scribe, enter `waiting_for_scribe`, and poll `validate_council_synthesis_file`. This is supervised automation, not unattended execution.
- `scribe_pane`: send the scribe prompt to a configured tmux pane with newline-safe paste semantics, then enter `waiting_for_scribe` and poll the synthesis gate.
- `scribe_command`: optional implementation seam for a configured argv command; include only if trivial after `manual_gate`/`scribe_pane`, otherwise leave as documented future extension.

The orchestrator must never mechanically write a scaffold into the final `wiki/sources/council-synthesis-chNNN.md` gate path. Scribe aids belong only under `.omx/artifacts/loc-council-orchestrator/chNNN/` (for example `scribe-prompt.md` and optional `synthesis-scaffold.md` captured from non-writing/stdout generation). The final `wiki/sources/` synthesis file is created or edited only by the configured user-designated scribe path (`manual_gate`, `scribe_pane`, or a future explicit `scribe_command`), and chapter advancement still requires a placeholder-free `loc_core.capture.validate_council_synthesis_file` pass.

Range-level scribe designation is allowed only because this task explicitly asks for Chapter 31–52 automation; the runbook must say the configured scribe is the user-designated scribe for that run/range.

### Terminal adapter contract

Use argv-list subprocess calls for spawn commands where possible. For multi-line prompt delivery, prefer tmux buffer/paste (`load-buffer`/`paste-buffer`) or an equivalent newline-safe adapter over shell-quoted `send-keys` strings. Use named temporary tmux buffers, clear/delete them after paste, and log only prompt path plus pane id, not source-private prompt contents. Record pane IDs returned from tmux and distinguish configured panes from panes created by the orchestrator; teardown only created panes.

### Chapter loop

For each chapter:

1. Verify previous chapter gate where applicable using `validate_council_synthesis_file` or the existing capture fallback.
2. Run `build_study_invocations.py --chapter N --agents ...` and record JSON output.
3. For each agent whose valid journal is absent, send that agent's generated prompt to its configured pane/session.
4. Poll journal gate by running `build_council_synthesis.py --chapter N --check-only --json` or equivalent library wrapper until all journals exist and validate.
5. Invoke the configured `ScribeExecutionStrategy` only after journal gate passes. Default `manual_gate` writes a scribe prompt artifact under `.omx/artifacts/...` and waits; `scribe_pane` sends that prompt to a configured pane; neither mode mechanically writes placeholder synthesis content to `wiki/sources/`. The scribe prompt may instruct the user-designated scribe to run the existing synthesis script and fill the final page, but the orchestrator proceeds only after the final synthesis gate passes.
6. Poll final synthesis gate using `loc_core.capture.validate_council_synthesis_file` until status passes.
7. Append run events, update state, optionally send compaction hooks, and continue to next chapter.

## RALPLAN-DR short-mode summary

### Principles

1. File-gated truth over terminal optimism: progress only when journal/synthesis artifacts validate.
2. Preserve first-pass independence: no peer same-chapter journal access before each agent writes its own journal.
3. Reuse existing study scripts/gates instead of duplicating prompt and validation logic.
4. Terminal integration must be configurable and recoverable; persistent sessions are supported but not architecturally required.
5. Clean-room and source-private boundaries remain invariant.

### Top decision drivers

1. Reliability across long Chapter 31–52 runs with resume after interruption.
2. Safe integration with heterogeneous CLIs, especially unknown Grok launch/compaction behavior.
3. Minimal maintainability burden in a dependency-free Phase 1 repo.

### Viable options

#### Option A — File-gated tmux orchestrator with configurable persistent panes (chosen)

Pros:
- Matches current four-terminal practice and the proven Claude tmux pattern.
- Avoids hardcoding provider-specific CLI details by requiring config for Grok/spawn.
- Supports resume, dry-run, supervised/manual scribe gates, and optional compaction without making persistence mandatory.
- Keeps correctness tied to repository artifacts and existing validators.

Cons:
- Requires operator setup for pane IDs or spawn commands; default scribe mode is supervised rather than fully unattended.
- Still depends on terminal send semantics for live agent prompts.
- Full end-to-end testing requires manual smoke with actual CLIs.

#### Option B — Ephemeral one-shot CLI per agent per chapter

Pros:
- Simpler lifecycle and fewer stale-session/compaction concerns.
- Easier to reason about per-chapter isolation.

Cons:
- May not work for Grok/Claude interactive workflows or long study sessions.
- Loses current operator practice of persistent sessions.
- More likely to suffer auth/startup overhead and CLI-specific differences.

#### Option C — Pure prompt generator plus manual terminal runbook

Pros:
- Lowest implementation risk.
- No tmux automation risk.

Cons:
- Does not automate the biggest barrier: opening/reusing Claude/Grok terminals.
- Still leaves the user doing most orchestration and readiness polling manually.

### Chosen option

Choose Option A, with explicit fallback behavior from spawn to attach-only/manual recovery. This automates the current flow while avoiding the brittle assumption that persistent panes or Grok spawn semantics are universal.

## Concrete files

Add:

- `loc_core/council_orchestrator.py`
- `tools/run_council_loop.py`
- `tests/test_council_orchestrator.py`
- `docs/loc-council-orchestrator.runbook.md`

Potentially update:

- `CONTEXT.md` with a short note that chapter progression may be automated by a file-gated orchestrator once implemented, while preserving user-designated scribe semantics for the configured run.
- `.gitignore` only if needed to ignore local `.omx/council-orchestrator*.json` config; verify current ignore behavior first.

## PRD acceptance criteria

1. `status --end 52` reports completed, pending, blocked, waiting_for_scribe, and next chapter based on real files; in current state it should identify Chapter 31 as next if syntheses validate through Chapter 30.
2. Dry-run for `--start 31 --end 52` generates per-chapter launch intent without sending tmux input or writing syntheses.
3. Orchestrator reuses `build_study_invocations.py` outputs for prompts and does not duplicate per-agent prompt text.
4. Orchestrator blocks synthesis until all required first-pass journals exist and validate.
5. Orchestrator treats a scaffold synthesis with placeholders as incomplete by using `validate_council_synthesis_file`, and the orchestrator itself does not create placeholder synthesis files under `wiki/sources/`.
6. Missing Claude/Grok pane or missing spawn command produces actionable blocked state, not silent success; default manual scribe mode produces a prompt and waiting state, not false completion.
7. Existing valid journals/syntheses are skipped/resumed without overwrite.
8. Optional compaction hooks run only after validated synthesis and are disabled by default.
9. First-pass independence remains prompt/procedure enforced unless a later journal attestation schema is added; the orchestrator must not claim machine proof of which files an external CLI read.
9. All committed code remains dependency-free and clean-room compliant.

## Risks and mitigations

- Unknown Grok CLI: make Grok command configurable; default to attach-only/missing-session blocker.
- Terminal prompt delivery fragility: use newline-safe tmux paste, log every prompt path and pane target, and make dry-run/manual recovery replayable.
- Scribe self-designation conflict: treat user request/config as range-level scribe designation; document this explicitly and make manual_gate the default.
- Accidental peer-journal contamination: rely on equal generated prompts and avoid orchestrator reading peer journals until validation/synthesis phase.
- Placeholder synthesis mistaken as done: use existing capture validation gate.
- Long-running loop interruption: JSON state and JSONL events allow resume from file gates.
- Source-private leakage: runbook and logs store prompt paths/status, not raw Pageau text.

## ADR

### Decision

Implement a dependency-free, file-gated tmux council orchestrator with configurable persistent-pane attach/spawn support, explicit scribe execution strategies, and existing-script reuse.

### Drivers

- Automate the current four-terminal Chapter N loop through Chapter 52.
- Reduce the highest-friction terminal management while preserving recoverability.
- Preserve Phase 1 clean-room, source-private, and first-pass independence rules.

### Alternatives considered

- Ephemeral one-shot CLI sessions per agent: rejected as too brittle for current persistent-session practice and uncertain Grok/Claude behavior.
- Prompt generator/runbook only: rejected because it does not remove the main operational barrier.
- Full daemon/scheduler: rejected as unnecessary and too heavy for a local Phase 1 study workflow.

### Why chosen

The chosen design automates enough to materially reduce operator burden while leaving correctness to existing repository artifact gates and keeping provider-specific terminal behavior configurable.

### Consequences

- Operator must provide or confirm pane/session config before live runs.
- Unit tests can cover orchestration state and gates, but actual multi-agent terminal execution needs a manual smoke test.
- Persistent terminals remain supported but can be replaced later by ephemeral commands behind the same adapter boundary.

### Follow-ups

- After implementation, run one chapter in dry-run, then one live pilot chapter before attempting the full Chapter 31–52 range.
- Consider adding richer terminal health probes only after observing real Claude/Grok behavior.


## Architect iteration notes

- Iteration 1 Architect verdict: ITERATE. Blocking issue was scaffold/gate artifact conflation. Plan revised so orchestrator-owned scribe aids live under `.omx/artifacts/` only, while final `wiki/sources/` synthesis files are created/edited only by the configured user-designated scribe path.
- Added tmux buffer cleanup requirement and clarified that first-pass independence is prompt/procedure enforced, not fully machine-proven by the orchestrator.

The Architect review identified the original scribe seam as under-specified. This revision makes `manual_gate` the default, separates mechanical orchestration from interpretive scribe work, adds `scribe_pane` as the unattended/supervised-pane path, and avoids claiming full unattended execution unless a concrete scribe pane/command strategy is configured.

## RALPLAN final handoff guidance

### Available agent-types roster

- `executor`: implementation/refactoring for `loc_core/council_orchestrator.py` and `tools/run_council_loop.py`; suggested reasoning `medium`.
- `test-engineer`: fake-adapter tests, CLI dry-run/status coverage, resume/gate edge cases; suggested reasoning `medium`.
- `writer`: operator runbook and config template guidance; suggested reasoning `high`.
- `verifier`: final evidence pass over tests, dry-run, status, and manual Chapter 31 pilot checklist; suggested reasoning `high`.
- `architect`: follow-up design review only if implementation changes the scribe or terminal boundary; suggested reasoning `high`.
- `critic`: plan/test adequacy review if scope expands beyond this PRD; suggested reasoning `high`.

### Follow-up staffing guidance

Recommended default path: `$ultragoal` owns durable sequential implementation tracking. Use `$team` inside/alongside Ultragoal if parallel delivery is desired.

Suggested `$team` staffing:

1. `executor` lane: implement orchestrator module and CLI. Owns `loc_core/council_orchestrator.py`, `tools/run_council_loop.py`.
2. `test-engineer` lane: implement `tests/test_council_orchestrator.py` with fake subprocess/tmux/filesystem seams. Owns test file only.
3. `writer` lane: write `docs/loc-council-orchestrator.runbook.md` and local config template guidance. Owns docs only.
4. `verifier` lane: after integration, run `python3 -m pytest tests/test_council_orchestrator.py`, `python3 tools/run_council_loop.py status --end 52 --json`, and `python3 tools/run_council_loop.py --start 31 --end 31 --dry-run --json`.

### Launch hints

Default durable implementation:

```bash
$ultragoal implement .omx/plans/prd-loc-council-orchestrator.md with test spec .omx/plans/test-spec-loc-council-orchestrator.md
```

Parallel delivery option:

```bash
$team implement .omx/plans/prd-loc-council-orchestrator.md with executor,test-engineer,writer,verifier lanes; keep manual_gate default and do not write placeholder syntheses to wiki/sources
```

Explicit single-owner fallback only:

```bash
$ralph implement .omx/plans/prd-loc-council-orchestrator.md after consensus handoff .omx/plans/ralplan-consensus-loc-council-orchestrator.json
```

### Team verification path

Team must prove:

- unit tests pass for fake adapter/gate/state behavior;
- dry-run sends no tmux input and writes no final synthesis placeholders;
- status detects Chapter 31 as next from current repo state;
- manual/live Chapter 31 pilot checklist is documented but not claimed as automated unless actually run;
- event logs/state avoid prompt bodies and source-private text.

Ultragoal should checkpoint those as durable completion evidence before any Chapter 31–52 live batch.

### Goal-mode follow-up suggestions

- `$ultragoal`: recommended default. This is implementation work with durable checkpoints.
- `$team`: recommended when splitting module/CLI, tests, docs, and verification lanes.
- `$autoresearch-goal`: not recommended; this is not a research deliverable.
- `$performance-goal`: not recommended; this is not an optimization project.
- `$ralph`: fallback only if explicitly choosing a single-owner persistence loop instead of Ultragoal.

### Consensus improvement changelog

- Applied Architect iteration: orchestrator-owned scribe aids stay under `.omx/artifacts/`; final `wiki/sources/` synthesis files are scribe-owned and validator-gated.
- Added tmux buffer cleanup and prompt-body logging constraint.
- Clarified first-pass independence as prompt/procedure enforced, not machine-proven from external CLI file reads.
- Added handoff roster, staffing, launch hints, and team verification path.
