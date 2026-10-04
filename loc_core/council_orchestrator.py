"""File-gated orchestration for LOC council chapter study.

The orchestrator coordinates terminal-backed first-pass study agents, but it
trusts repository artifacts rather than terminal optimism. It reuses the
existing council launch/synthesis scripts and validates final chapter progress
with ``loc_core.capture.validate_council_synthesis_file``.
"""
from __future__ import annotations

import json
import shlex
import subprocess
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from loc_core.capture import validate_council_synthesis_file

DEFAULT_AGENTS = ("codex", "claude", "grok")
DEFAULT_END_CHAPTER = 84
DEFAULT_STATE_ROOT = Path(".omx/artifacts/loc-council-orchestrator")
DEFAULT_LAUNCH_SCRIPT = Path(".codex/skills/loc-council-study-launch/scripts/build_study_invocations.py")
DEFAULT_SYNTHESIS_SCRIPT = Path(".codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py")

JsonObject = dict[str, Any]
SENSITIVE_LOG_KEYS = {"stdout", "stderr", "text", "content", "body", "prompt"}


class OrchestratorError(RuntimeError):
    """Raised for unrecoverable orchestrator configuration errors."""


@dataclass(frozen=True)
class CommandResult:
    """Small subprocess result value used by fake adapters in tests."""

    returncode: int
    stdout: str = ""
    stderr: str = ""


class SubprocessRunner:
    """Thin argv-list subprocess adapter."""

    def run(self, argv: Sequence[str], *, cwd: Path) -> CommandResult:
        proc = subprocess.run(
            list(argv),
            cwd=cwd,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        return CommandResult(proc.returncode, proc.stdout, proc.stderr)


@dataclass
class AgentSessionConfig:
    """Runtime handle for a terminal-backed study agent."""

    pane: str | None = None
    spawn_argv: list[str] | None = None
    compact_text: str | None = None
    send: str = "tmux_paste"

    @classmethod
    def from_mapping(cls, raw: Mapping[str, Any] | None) -> "AgentSessionConfig":
        raw = raw or {}
        spawn = raw.get("spawn_argv") or raw.get("spawn_command")
        if isinstance(spawn, str):
            spawn_argv = shlex.split(spawn)
        elif isinstance(spawn, list):
            spawn_argv = [str(part) for part in spawn]
        else:
            spawn_argv = None
        return cls(
            pane=str(raw["pane"]) if raw.get("pane") else None,
            spawn_argv=spawn_argv,
            compact_text=str(raw["compact_text"]) if raw.get("compact_text") else None,
            send=str(raw.get("send") or "tmux_paste"),
        )


@dataclass
class ScribeConfig:
    """How the user-designated scribe is invoked for a run/range."""

    mode: str = "manual_gate"
    agent_id: str = "codex"
    pane: str | None = None
    compact_text: str | None = None

    @classmethod
    def from_mapping(cls, raw: Mapping[str, Any] | None) -> "ScribeConfig":
        raw = raw or {}
        return cls(
            mode=str(raw.get("mode") or "manual_gate"),
            agent_id=str(raw.get("agent_id") or "codex"),
            pane=str(raw["pane"]) if raw.get("pane") else None,
            compact_text=str(raw["compact_text"]) if raw.get("compact_text") else None,
        )


@dataclass
class OrchestratorConfig:
    """Local, machine-specific council orchestrator configuration."""

    agents: dict[str, AgentSessionConfig] = field(default_factory=dict)
    scribe: ScribeConfig = field(default_factory=ScribeConfig)
    state_root: Path = DEFAULT_STATE_ROOT
    launch_output_root: Path = Path(".omx/artifacts/loc-council-study-launch")
    compaction_failure_policy: str = "block"

    @classmethod
    def default(cls) -> "OrchestratorConfig":
        return cls()

    @classmethod
    def from_file(cls, path: str | Path | None) -> "OrchestratorConfig":
        if path is None:
            return cls.default()
        config_path = Path(path)
        if not config_path.exists():
            raise OrchestratorError(f"config file not found: {config_path}")
        raw = json.loads(config_path.read_text(encoding="utf-8"))
        agents = {
            str(agent_id): AgentSessionConfig.from_mapping(agent_raw)
            for agent_id, agent_raw in dict(raw.get("agents") or {}).items()
        }
        return cls(
            agents=agents,
            scribe=ScribeConfig.from_mapping(raw.get("scribe")),
            state_root=confined_omx_path(raw.get("state_root") or DEFAULT_STATE_ROOT, "state_root"),
            launch_output_root=confined_omx_path(
                raw.get("launch_output_root") or ".omx/artifacts/loc-council-study-launch",
                "launch_output_root",
            ),
            compaction_failure_policy=str(raw.get("compaction_failure_policy") or "block"),
        )


@dataclass(frozen=True)
class RunOptions:
    """Execution options for one orchestrator invocation."""

    start: str = "auto"
    end: int = DEFAULT_END_CHAPTER
    agents: tuple[str, ...] = DEFAULT_AGENTS
    dry_run: bool = False
    spawn_missing: bool = False
    compact_between_chapters: bool = False
    poll_seconds: float = 5.0
    timeout_minutes: float = 0.0
    allow_pending_reader: bool = False
    auto_commit: bool = True


class TmuxAdapter:
    """Newline-safe tmux prompt delivery."""

    def __init__(self, runner: SubprocessRunner | None = None) -> None:
        self.runner = runner or SubprocessRunner()
        self.created_panes: set[str] = set()

    def pane_exists(self, pane: str, *, cwd: Path) -> bool:
        result = self.runner.run(["tmux", "display-message", "-p", "-t", pane, "#{pane_id}"], cwd=cwd)
        return result.returncode == 0

    def spawn(self, spawn_argv: Sequence[str], *, cwd: Path) -> str | None:
        if not spawn_argv:
            return None
        shell_command = shlex.join([str(part) for part in spawn_argv])
        result = self.runner.run(
            ["tmux", "split-window", "-h", "-P", "-F", "#{pane_id}", "-c", str(cwd), shell_command],
            cwd=cwd,
        )
        if result.returncode != 0:
            return None
        pane = result.stdout.strip().splitlines()[-1] if result.stdout.strip() else ""
        if pane:
            self.created_panes.add(pane)
            return pane
        return None

    def paste_file(self, pane: str, prompt_path: Path, *, cwd: Path) -> CommandResult:
        if not prompt_path.exists():
            return CommandResult(1, stderr=f"prompt file not found: {prompt_path}")
        buffer_name = f"loc-council-{uuid.uuid4().hex}"
        load = self.runner.run(["tmux", "load-buffer", "-b", buffer_name, str(prompt_path)], cwd=cwd)
        if load.returncode != 0:
            self.runner.run(["tmux", "delete-buffer", "-b", buffer_name], cwd=cwd)
            return load
        paste = self.runner.run(["tmux", "paste-buffer", "-b", buffer_name, "-t", pane], cwd=cwd)
        delete = self.runner.run(["tmux", "delete-buffer", "-b", buffer_name], cwd=cwd)
        if paste.returncode != 0:
            return paste
        if delete.returncode != 0:
            return CommandResult(delete.returncode, paste.stdout, delete.stderr)
        return paste

    def teardown_created(self, *, cwd: Path) -> list[str]:
        killed: list[str] = []
        for pane in sorted(self.created_panes):
            result = self.runner.run(["tmux", "kill-pane", "-t", pane], cwd=cwd)
            if result.returncode == 0:
                killed.append(pane)
        self.created_panes.difference_update(killed)
        return killed


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def slug(chapter: int) -> str:
    return f"ch{int(chapter):03d}"


def confined_omx_path(raw: str | Path, field_name: str) -> Path:
    """Return a repo-relative path that is confined to `.omx/`."""
    path = Path(raw)
    if path.is_absolute():
        raise OrchestratorError(f"{field_name} must be a relative path under .omx/: {path}")
    if ".." in path.parts or not path.parts or path.parts[0] != ".omx":
        raise OrchestratorError(f"{field_name} must stay under .omx/: {path}")
    return path


def parse_agents(raw: str | Iterable[str]) -> tuple[str, ...]:
    if isinstance(raw, str):
        agents = tuple(part.strip().lower() for part in raw.split(",") if part.strip())
    else:
        agents = tuple(str(part).strip().lower() for part in raw if str(part).strip())
    if not agents:
        raise OrchestratorError("at least one agent is required")
    if len(set(agents)) != len(agents):
        raise OrchestratorError(f"duplicate agents: {agents}")
    return agents


def find_repo_root(start: Path | None = None) -> Path:
    current = (start or Path.cwd()).resolve()
    for path in (current, *current.parents):
        if (path / "AGENTS.md").exists() and (path / "GLOSSARY.md").exists():
            return path
    raise OrchestratorError(f"could not find repository root from {current}")


def _json_from_stdout(result: CommandResult) -> JsonObject:
    if not result.stdout.strip():
        return {}
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        return {
            "artifact": "command_json_parse_error",
            "status": "failed",
            "errors": [str(exc)],
            "stdout_bytes": len(result.stdout.encode("utf-8")),
            "stderr_bytes": len(result.stderr.encode("utf-8")),
        }
    if isinstance(payload, dict):
        return payload
    return {"artifact": "command_json_parse_error", "status": "failed", "errors": ["stdout JSON was not an object"]}


def command_output_sizes(result: CommandResult) -> JsonObject:
    return {
        "stdout_bytes": len(result.stdout.encode("utf-8")),
        "stderr_bytes": len(result.stderr.encode("utf-8")),
    }


def _safe_rel(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def sanitize_for_state_or_event(value: Any, key: str | None = None) -> Any:
    """Remove raw command/prompt bodies from persisted state and event logs."""
    if isinstance(value, Mapping):
        return {
            str(child_key): sanitize_for_state_or_event(child_value, str(child_key))
            for child_key, child_value in value.items()
        }
    if isinstance(value, list):
        return [sanitize_for_state_or_event(item, key) for item in value]
    if isinstance(value, str) and key:
        normalized = key.lower()
        if normalized in SENSITIVE_LOG_KEYS:
            return {"redacted": True, "bytes": len(value.encode("utf-8"))}
    return value


class CouncilOrchestrator:
    """Local chapter-loop orchestrator."""

    def __init__(
        self,
        root: Path | None = None,
        config: OrchestratorConfig | None = None,
        runner: SubprocessRunner | None = None,
        tmux: TmuxAdapter | None = None,
    ) -> None:
        self.root = find_repo_root(root or Path.cwd())
        self.config = config or OrchestratorConfig.default()
        self.config.state_root = confined_omx_path(self.config.state_root, "state_root")
        self.config.launch_output_root = confined_omx_path(self.config.launch_output_root, "launch_output_root")
        self.runner = runner or SubprocessRunner()
        self.tmux = tmux or TmuxAdapter(self.runner)
        self.state_root = self.root / self.config.state_root
        self.state_path = self.state_root / "state.json"
        self.events_path = self.state_root / "events.jsonl"

    def status(self, *, end: int = DEFAULT_END_CHAPTER, agents: Iterable[str] = DEFAULT_AGENTS) -> JsonObject:
        agent_tuple = parse_agents(tuple(agents))
        chapters: list[JsonObject] = []
        first_incomplete: int | None = None
        completed_count = 0
        for chapter in range(1, int(end) + 1):
            synthesis = self.synthesis_gate(chapter)
            phase = "completed" if synthesis.get("status") == "passed" else "pending"
            if phase == "completed" and first_incomplete is None:
                completed_count = chapter
            elif first_incomplete is None:
                first_incomplete = chapter
            chapters.append({"chapter": chapter, "chapter_slug": slug(chapter), "phase": phase, "synthesis": synthesis})
        current_state = self.read_state()
        if current_state:
            for record in chapters:
                if record["chapter"] == current_state.get("chapter") and record["phase"] != "completed":
                    runtime = self.annotate_runtime_state(current_state, agent_tuple)
                    if not runtime.get("stale") and not runtime.get("dry_run"):
                        record["phase"] = runtime.get("phase", record["phase"])
                    record["current_state"] = runtime
        next_chapter = first_incomplete if first_incomplete is not None else int(end) + 1
        return {
            "artifact": "loc_council_orchestrator_status",
            "status": "complete" if first_incomplete is None else "pending",
            "end": int(end),
            "agents": list(agent_tuple),
            "completed_through": completed_count,
            "next_chapter": next_chapter,
            "chapters": chapters,
            "state_path": _safe_rel(self.state_path, self.root),
        }

    def annotate_runtime_state(self, state: JsonObject, agents: Iterable[str]) -> JsonObject:
        """Attach file-gate reconciliation notes to persisted runtime state."""
        runtime = dict(state)
        runtime["stale"] = bool(runtime.get("dry_run"))
        runtime.pop("last_error", None)
        phase = runtime.get("phase")
        chapter = runtime.get("chapter")
        if isinstance(chapter, int) and phase == "waiting_for_journals":
            gate = self.journal_gate(chapter, agents)
            runtime["journal_gate"] = self._slim_gate(gate)
            if gate.get("status") == "passed":
                runtime["stale"] = True
                runtime["file_recomputed_phase"] = "waiting_for_scribe"
        if runtime.get("dry_run"):
            runtime["file_recomputed_phase"] = "pending"
        return runtime

    def run(self, options: RunOptions) -> JsonObject:
        start = self.resolve_start(options.start, options.end)
        results: list[JsonObject] = []
        if start > options.end:
            return {"artifact": "loc_council_orchestrator_run", "status": "complete", "start": start, "end": options.end, "results": results}
        for chapter in range(start, options.end + 1):
            result = self.run_chapter(chapter, options)
            results.append(result)
            status = str(result.get("status"))
            if options.dry_run:
                continue
            if status not in {"completed", "skipped"}:
                break
        overall = "blocked" if any(r.get("status") == "blocked" for r in results) else "complete"
        if results and results[-1].get("status") in {"waiting_for_journals", "waiting_for_scribe", "waiting_for_synthesis"}:
            overall = str(results[-1]["status"])
        if options.dry_run:
            overall = "dry_run"
        return {"artifact": "loc_council_orchestrator_run", "status": overall, "start": start, "end": options.end, "dry_run": options.dry_run, "results": results}

    def resolve_start(self, start: str, end: int) -> int:
        if str(start).lower() != "auto":
            return int(start)
        return int(self.status(end=end)["next_chapter"])

    def run_chapter(self, chapter: int, options: RunOptions) -> JsonObject:
        chapter_slug = slug(chapter)
        synthesis = self.synthesis_gate(chapter)
        if synthesis.get("status") == "passed":
            result = {"chapter": chapter, "chapter_slug": chapter_slug, "status": "skipped", "phase": "completed"}
            self.append_event("chapter_skipped", result)
            return result

        entry_state = self.read_state() or {}
        self.append_event("chapter_started", {"chapter": chapter, "chapter_slug": chapter_slug, "dry_run": options.dry_run})
        if not (
            entry_state.get("chapter") == chapter
            and entry_state.get("phase") in {"waiting_for_scribe", "waiting_for_synthesis"}
        ):
            self.write_state(
                chapter=chapter,
                phase="launching",
                pending_agents=list(options.agents),
                prompts={},
                scribe_strategy=self.config.scribe.mode,
                last_error=None,
                dry_run=options.dry_run,
            )

        launch = self.run_launch(
            chapter,
            options.agents,
            allow_pending_reader=options.allow_pending_reader or options.dry_run,
        )
        if launch.get("status") not in {"ready", "ready_with_warnings"}:
            if options.dry_run:
                payload = {"chapter": chapter, "chapter_slug": chapter_slug, "status": "dry_run", "phase": "blocked", "reason": "launch_readiness_failed", "detail": launch}
                self.write_state(chapter=chapter, phase="blocked", pending_agents=list(options.agents), prompts={}, scribe_strategy=self.config.scribe.mode, last_error=payload, dry_run=True)
                self.append_event("dry_run_blocked", payload)
                return payload
            return self.blocked(chapter, "launch_readiness_failed", launch)

        invocations = list(launch.get("invocations") or [])
        prompt_paths = {str(item.get("agent")): str(item.get("prompt_path")) for item in invocations}
        pending_invocations: list[JsonObject] = []
        journal_checks: dict[str, JsonObject] = {}
        for invocation in invocations:
            agent = str(invocation.get("agent"))
            check = self.journal_gate(chapter, (agent,))
            journal_checks[agent] = check
            if check.get("status") != "passed":
                pending_invocations.append(invocation)

        if options.dry_run:
            payload = {
                "chapter": chapter,
                "chapter_slug": chapter_slug,
                "status": "dry_run",
                "phase": "waiting_for_journals" if pending_invocations else "waiting_for_scribe",
                "prompts": prompt_paths,
                "would_send": [
                    {"agent": item.get("agent"), "prompt_path": item.get("prompt_path"), "journal_path": item.get("journal_path")}
                    for item in pending_invocations
                ],
                "journal_checks": journal_checks,
            }
            self.write_state(chapter=chapter, phase=str(payload["phase"]), pending_agents=[str(item.get("agent")) for item in pending_invocations], prompts=prompt_paths, scribe_strategy=self.config.scribe.mode, last_error=None, dry_run=True)
            self.append_event("prompts_planned", payload)
            return payload

        sent: list[JsonObject] = []
        for invocation in pending_invocations:
            agent = str(invocation.get("agent"))
            prompt_path = self.root / str(invocation.get("prompt_path"))
            send_result = self.send_prompt_to_agent(agent, prompt_path, options)
            if send_result.get("status") != "sent":
                return self.blocked(chapter, "blocked_missing_agent_session", send_result)
            sent.append(send_result)
        if sent:
            self.append_event("prompts_sent", {"chapter": chapter, "sent": sent})

        gate = self.wait_for_journal_gate(chapter, options.agents, options)
        if gate.get("status") != "passed":
            self.write_state(chapter=chapter, phase="waiting_for_journals", pending_agents=list(options.agents), prompts=prompt_paths, scribe_strategy=self.config.scribe.mode, last_error=gate, dry_run=False)
            return {"chapter": chapter, "chapter_slug": chapter_slug, "status": "waiting_for_journals", "phase": "waiting_for_journals", "prompts": prompt_paths, "journal_gate": gate}
        self.append_event("journal_gate_passed", {"chapter": chapter, "gate": self._slim_gate(gate)})

        scribe_result = self.start_scribe_phase(chapter, options, existing_state=entry_state)
        if scribe_result.get("status") != "passed":
            return scribe_result

        commit = self.commit_chapter_artifacts(chapter, options.agents) if options.auto_commit else {"status": "skipped", "reason": "auto_commit_disabled"}

        compaction = self.run_compaction_hooks(chapter, options) if options.compact_between_chapters else {"status": "skipped"}
        if compaction.get("status") == "blocked":
            return self.blocked(chapter, "compaction_hook_failed", compaction)

        result = {"chapter": chapter, "chapter_slug": chapter_slug, "status": "completed", "phase": "completed", "synthesis_gate": scribe_result.get("synthesis_gate"), "auto_commit": commit, "compaction": compaction}
        self.write_state(chapter=chapter, phase="completed", pending_agents=[], prompts=prompt_paths, scribe_strategy=self.config.scribe.mode, last_error=None, dry_run=False)
        self.append_event("chapter_completed", result)
        return result

    def run_launch(self, chapter: int, agents: Iterable[str], *, allow_pending_reader: bool = False) -> JsonObject:
        argv = ["python3", str(DEFAULT_LAUNCH_SCRIPT), "--chapter", str(chapter), "--agents", ",".join(parse_agents(agents)), "--output-root", self.config.launch_output_root.as_posix()]
        if allow_pending_reader:
            argv.append("--allow-pending-reader")
        result = self.runner.run(argv, cwd=self.root)
        payload = _json_from_stdout(result)
        payload.setdefault("returncode", result.returncode)
        if result.returncode != 0 and payload.get("status") not in {"blocked", "failed"}:
            payload["status"] = "failed"
            payload.setdefault("errors", []).append("launch command failed")
            payload.update(command_output_sizes(result))
        return payload

    def journal_gate(self, chapter: int, agents: Iterable[str]) -> JsonObject:
        argv = ["python3", str(DEFAULT_SYNTHESIS_SCRIPT), "--chapter", str(chapter), "--agents", ",".join(parse_agents(agents)), "--check-only", "--json"]
        result = self.runner.run(argv, cwd=self.root)
        payload = _json_from_stdout(result)
        payload.setdefault("returncode", result.returncode)
        if result.returncode != 0 and payload.get("status") not in {"failed", "blocked"}:
            payload["status"] = "failed"
            payload.setdefault("errors", []).append("journal gate command failed")
            payload.update(command_output_sizes(result))
        return payload

    def synthesis_gate(self, chapter: int) -> JsonObject:
        rel = Path("wiki") / "sources" / f"council-synthesis-{slug(chapter)}.md"
        return validate_council_synthesis_file(rel, self.root)

    def commit_chapter_artifacts(self, chapter: int, agents: Iterable[str]) -> JsonObject:
        """Commit the chapter's council synthesis and first-pass journals once the gate passes.

        Keeps the git record in lockstep with the study record so an autonomous
        run cannot leave chapter gates uncommitted. A git failure is reported but
        does not block chapter completion; the synthesis files are already on disk.
        """
        chapter_slug = slug(chapter)
        candidates = [(Path("wiki") / "sources" / f"council-synthesis-{chapter_slug}.md").as_posix()]
        candidates.extend(f"agent_wikis/{agent}/{chapter_slug}-first-pass.md" for agent in parse_agents(agents))
        existing = [rel for rel in candidates if (self.root / rel).exists()]
        if not existing:
            return self._auto_commit_event(chapter, {"status": "skipped", "reason": "no_artifacts", "paths": []})

        add = self.runner.run(["git", "add", "--", *existing], cwd=self.root)
        if add.returncode != 0:
            return self._auto_commit_event(chapter, {"status": "failed", "reason": "git_add_failed", "paths": existing, **command_output_sizes(add)})

        staged = self.runner.run(["git", "diff", "--cached", "--quiet", "--", *existing], cwd=self.root)
        if staged.returncode == 0:
            return self._auto_commit_event(chapter, {"status": "skipped", "reason": "no_changes", "paths": existing})

        message = (
            f"Council synthesis: Pageau Chapter {chapter}\n\n"
            "Auto-committed by the council orchestrator after the synthesis gate passed.\n"
        )
        commit = self.runner.run(["git", "commit", "-m", message, "--", *existing], cwd=self.root)
        if commit.returncode != 0:
            return self._auto_commit_event(chapter, {"status": "failed", "reason": "git_commit_failed", "paths": existing, **command_output_sizes(commit)})
        return self._auto_commit_event(chapter, {"status": "committed", "paths": existing})

    def _auto_commit_event(self, chapter: int, payload: JsonObject) -> JsonObject:
        self.append_event("auto_commit", {"chapter": chapter, **payload})
        return payload

    def wait_for_journal_gate(self, chapter: int, agents: Iterable[str], options: RunOptions) -> JsonObject:
        return self._wait(lambda: self.journal_gate(chapter, agents), options)

    def wait_for_synthesis_gate(self, chapter: int, options: RunOptions) -> JsonObject:
        return self._wait(lambda: self.synthesis_gate(chapter), options)

    def _wait(self, check, options: RunOptions) -> JsonObject:  # type: ignore[no-untyped-def]
        deadline = time.monotonic() + max(0.0, options.timeout_minutes) * 60.0
        first = True
        last: JsonObject = {}
        while first or time.monotonic() < deadline:
            first = False
            last = check()
            if last.get("status") == "passed":
                return last
            if options.timeout_minutes <= 0:
                break
            time.sleep(max(0.0, options.poll_seconds))
        last.setdefault("status", "failed")
        last["timed_out"] = options.timeout_minutes > 0
        return last

    def send_prompt_to_agent(self, agent: str, prompt_path: Path, options: RunOptions) -> JsonObject:
        session = self.ensure_agent_session(agent, options)
        if session.get("status") != "ready":
            session["agent"] = agent
            session["prompt_path"] = _safe_rel(prompt_path, self.root)
            return session
        pane = str(session["pane"])
        result = self.tmux.paste_file(pane, prompt_path, cwd=self.root)
        if result.returncode != 0:
            return {
                "status": "blocked",
                "reason": "prompt_paste_failed",
                "agent": agent,
                "pane": pane,
                "prompt_path": _safe_rel(prompt_path, self.root),
                **command_output_sizes(result),
            }
        return {"status": "sent", "agent": agent, "pane": pane, "prompt_path": _safe_rel(prompt_path, self.root), "created_pane": session.get("created_pane", False)}

    def ensure_agent_session(self, agent: str, options: RunOptions) -> JsonObject:
        cfg = self.config.agents.get(agent, AgentSessionConfig())
        if cfg.pane and self.tmux.pane_exists(cfg.pane, cwd=self.root):
            return {"status": "ready", "agent": agent, "pane": cfg.pane, "created_pane": False}
        if cfg.pane and not options.spawn_missing:
            return {"status": "blocked", "reason": "configured_pane_missing", "agent": agent, "pane": cfg.pane}
        if options.spawn_missing and cfg.spawn_argv:
            pane = self.tmux.spawn(cfg.spawn_argv, cwd=self.root)
            if pane:
                cfg.pane = pane
                self.config.agents[agent] = cfg
                return {"status": "ready", "agent": agent, "pane": pane, "created_pane": True}
            return {"status": "blocked", "reason": "spawn_failed", "agent": agent, "spawn_argv": cfg.spawn_argv}
        if cfg.pane:
            return {"status": "blocked", "reason": "configured_pane_missing", "agent": agent, "pane": cfg.pane}
        return {"status": "blocked", "reason": "missing_pane_and_spawn_command", "agent": agent}

    def start_scribe_phase(
        self,
        chapter: int,
        options: RunOptions,
        *,
        existing_state: JsonObject | None = None,
    ) -> JsonObject:
        mode = self.config.scribe.mode
        existing = existing_state if existing_state is not None else self.read_state() or {}
        existing_prompt = Path(str(existing.get("prompts", {}).get("scribe", "")))
        if existing.get("chapter") == chapter and existing.get("phase") == "waiting_for_synthesis":
            prompt_rel = existing_prompt.as_posix() if existing_prompt.as_posix() != "." else ""
            gate = self.wait_for_synthesis_gate(chapter, options)
            if gate.get("status") != "passed":
                self.append_event(
                    "scribe_prompt_resume_poll",
                    {"chapter": chapter, "mode": mode, "prompt_path": prompt_rel, "gate": self._slim_gate(gate)},
                )
                return {
                    "chapter": chapter,
                    "chapter_slug": slug(chapter),
                    "status": "waiting_for_synthesis",
                    "phase": "waiting_for_synthesis",
                    "scribe_prompt": prompt_rel,
                    "synthesis_gate": gate,
                }
            self.append_event("synthesis_gate_passed", {"chapter": chapter, "gate": self._slim_gate(gate)})
            return {"status": "passed", "synthesis_gate": gate, "scribe_prompt": prompt_rel}

        if existing.get("chapter") == chapter and existing.get("phase") == "waiting_for_scribe":
            prompt_rel = existing_prompt.as_posix() if existing_prompt.as_posix() != "." else ""
            gate = self.wait_for_synthesis_gate(chapter, options)
            if gate.get("status") != "passed":
                return {
                    "chapter": chapter,
                    "chapter_slug": slug(chapter),
                    "status": "waiting_for_scribe",
                    "phase": "waiting_for_scribe",
                    "scribe_prompt": prompt_rel,
                    "synthesis_gate": gate,
                }
            self.append_event("synthesis_gate_passed", {"chapter": chapter, "gate": self._slim_gate(gate)})
            return {"status": "passed", "synthesis_gate": gate, "scribe_prompt": prompt_rel}

        prompt_path = self.write_scribe_prompt(chapter, options.agents)
        if mode == "manual_gate":
            self.write_state(chapter=chapter, phase="waiting_for_scribe", pending_agents=[], prompts={"scribe": _safe_rel(prompt_path, self.root)}, scribe_strategy=mode, last_error=None, dry_run=False)
            self.append_event("scribe_prompt_ready", {"chapter": chapter, "prompt_path": _safe_rel(prompt_path, self.root), "mode": mode})
            gate = self.wait_for_synthesis_gate(chapter, options)
            if gate.get("status") != "passed":
                return {"chapter": chapter, "chapter_slug": slug(chapter), "status": "waiting_for_scribe", "phase": "waiting_for_scribe", "scribe_prompt": _safe_rel(prompt_path, self.root), "synthesis_gate": gate}
            self.append_event("synthesis_gate_passed", {"chapter": chapter, "gate": self._slim_gate(gate)})
            return {"status": "passed", "synthesis_gate": gate, "scribe_prompt": _safe_rel(prompt_path, self.root)}

        if mode == "scribe_pane":
            pane = self.config.scribe.pane or self.config.agents.get(self.config.scribe.agent_id, AgentSessionConfig()).pane
            if not pane:
                return self.blocked(chapter, "missing_scribe_pane", {"mode": mode, "agent_id": self.config.scribe.agent_id})
            if not self.tmux.pane_exists(pane, cwd=self.root):
                return self.blocked(chapter, "configured_scribe_pane_missing", {"mode": mode, "pane": pane})
            result = self.tmux.paste_file(pane, prompt_path, cwd=self.root)
            if result.returncode != 0:
                return self.blocked(
                    chapter,
                    "scribe_prompt_paste_failed",
                    {"mode": mode, "pane": pane, **command_output_sizes(result)},
                )
            self.write_state(chapter=chapter, phase="waiting_for_synthesis", pending_agents=[], prompts={"scribe": _safe_rel(prompt_path, self.root)}, scribe_strategy=mode, last_error=None, dry_run=False)
            self.append_event("scribe_prompt_sent", {"chapter": chapter, "pane": pane, "prompt_path": _safe_rel(prompt_path, self.root), "mode": mode})
            gate = self.wait_for_synthesis_gate(chapter, options)
            if gate.get("status") != "passed":
                return {"chapter": chapter, "chapter_slug": slug(chapter), "status": "waiting_for_synthesis", "phase": "waiting_for_synthesis", "scribe_prompt": _safe_rel(prompt_path, self.root), "synthesis_gate": gate}
            self.append_event("synthesis_gate_passed", {"chapter": chapter, "gate": self._slim_gate(gate)})
            return {"status": "passed", "synthesis_gate": gate, "scribe_prompt": _safe_rel(prompt_path, self.root)}

        return self.blocked(chapter, "unsupported_scribe_mode", {"mode": mode})

    def write_scribe_prompt(self, chapter: int, agents: Iterable[str]) -> Path:
        chapter_slug = slug(chapter)
        out_dir = self.state_root / chapter_slug
        out_dir.mkdir(parents=True, exist_ok=True)
        prompt = out_dir / "scribe-prompt.md"
        agent_tuple = parse_agents(agents)
        agent_list = ",".join(agent_tuple)
        synthesis_path = Path("wiki") / "sources" / f"council-synthesis-{chapter_slug}.md"
        journal_lines = "\n".join(f"- `agent_wikis/{agent}/{chapter_slug}-first-pass.md`" for agent in agent_tuple)
        prompt.write_text(
            f"""In `{self.root.as_posix()}`, act as the user-designated council scribe for Pageau Chapter {chapter}.

First verify all independent journals are present and valid:

```bash
python3 .codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py --chapter {chapter} --agents {agent_list} --check-only --json
```

Source first-pass journals:

{journal_lines}

Write the final council synthesis at:

- `{synthesis_path.as_posix()}`

Use the project-local `loc-council-synthesis` workflow and preserve Phase 1 clean-room boundaries. Do not leave `[Scribe:` or `[User-designated scribe:` scaffold placeholders in the final page. Do not write `captures/pageau/loose/{chapter_slug}.json` unless separately acting as the council scribe for the optional capture step.

Validate the final page before reporting completion:

```bash
python3 - <<'PY'
from pathlib import Path
from loc_core.capture import validate_council_synthesis_file
print(validate_council_synthesis_file(Path('{synthesis_path.as_posix()}'), Path.cwd()))
PY
```

End by reporting the synthesis path and whether validation passed.
""",
            encoding="utf-8",
        )
        return prompt

    def run_compaction_hooks(self, chapter: int, options: RunOptions) -> JsonObject:
        if options.dry_run:
            return {"status": "skipped", "reason": "dry_run"}
        events: list[JsonObject] = []
        for agent, cfg in sorted(self.config.agents.items()):
            if not cfg.compact_text:
                continue
            if not cfg.pane or not self.tmux.pane_exists(cfg.pane, cwd=self.root):
                failure = {"agent": agent, "status": "failed", "reason": "compact_pane_missing", "pane": cfg.pane}
                events.append(failure)
                if self.config.compaction_failure_policy == "block":
                    return {"status": "blocked", "events": events}
                continue
            hook_path = self.write_hook_prompt(chapter, agent, cfg.compact_text)
            result = self.tmux.paste_file(cfg.pane, hook_path, cwd=self.root)
            event = {"agent": agent, "pane": cfg.pane, "prompt_path": _safe_rel(hook_path, self.root), "status": "sent" if result.returncode == 0 else "failed"}
            if result.returncode != 0:
                event.update(command_output_sizes(result))
                events.append(event)
                if self.config.compaction_failure_policy == "block":
                    return {"status": "blocked", "events": events}
            else:
                events.append(event)
        status = "passed" if events else "skipped"
        payload = {"status": status, "events": events}
        self.append_event("compaction_hooks", {"chapter": chapter, **payload})
        return payload

    def write_hook_prompt(self, chapter: int, agent: str, text: str) -> Path:
        out_dir = self.state_root / slug(chapter)
        out_dir.mkdir(parents=True, exist_ok=True)
        path = out_dir / f"compact-{agent}.txt"
        body = text if text.endswith("\n") else text + "\n"
        path.write_text(body, encoding="utf-8")
        return path

    def blocked(self, chapter: int, reason: str, detail: JsonObject) -> JsonObject:
        payload = {"chapter": chapter, "chapter_slug": slug(chapter), "status": "blocked", "phase": "blocked", "reason": reason, "detail": detail}
        self.write_state(chapter=chapter, phase="blocked", pending_agents=[], prompts={}, scribe_strategy=self.config.scribe.mode, last_error=payload, dry_run=False)
        self.append_event("blocked", payload)
        return payload

    def read_state(self) -> JsonObject | None:
        if not self.state_path.exists():
            return None
        try:
            payload = json.loads(self.state_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return None
        return payload if isinstance(payload, dict) else None

    def write_state(self, *, chapter: int, phase: str, pending_agents: list[str], prompts: Mapping[str, Any], scribe_strategy: str, last_error: Any, dry_run: bool) -> None:
        self.state_root.mkdir(parents=True, exist_ok=True)
        payload = {
            "artifact": "loc_council_orchestrator_state",
            "updated_at": utc_now(),
            "chapter": chapter,
            "chapter_slug": slug(chapter),
            "phase": phase,
            "pending_agents": pending_agents,
            "prompts": dict(prompts),
            "scribe_strategy": scribe_strategy,
            "last_error": last_error,
            "dry_run": dry_run,
            "state_root": _safe_rel(self.state_root, self.root),
            "created_panes": sorted(self.tmux.created_panes),
        }
        payload = sanitize_for_state_or_event(payload)
        self.state_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    def append_event(self, event: str, payload: Mapping[str, Any]) -> None:
        self.state_root.mkdir(parents=True, exist_ok=True)
        record = sanitize_for_state_or_event({"ts": utc_now(), "event": event, **dict(payload)})
        with self.events_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, sort_keys=True) + "\n")

    @staticmethod
    def _slim_gate(gate: Mapping[str, Any]) -> JsonObject:
        return {"artifact": gate.get("artifact"), "status": gate.get("status"), "missing": gate.get("missing"), "invalid": gate.get("invalid"), "path": gate.get("path"), "errors": gate.get("errors")}
