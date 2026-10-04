from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from typing import Sequence

from loc_core.council_orchestrator import (
    AgentSessionConfig,
    CommandResult,
    CouncilOrchestrator,
    DEFAULT_END_CHAPTER,
    OrchestratorConfig,
    OrchestratorError,
    RunOptions,
    ScribeConfig,
    SubprocessRunner,
    TmuxAdapter,
    slug,
)


class FakeRunner(SubprocessRunner):
    def __init__(self, root: Path, *, panes: set[str] | None = None) -> None:
        self.root = root
        self.commands: list[list[str]] = []
        self.panes = set(panes or set())
        self.spawn_count = 0

    def run(self, argv: Sequence[str], *, cwd: Path) -> CommandResult:
        command = [str(part) for part in argv]
        self.commands.append(command)
        if command[:1] == ["python3"] and "build_study_invocations.py" in command[1]:
            return self._launch(command)
        if command[:1] == ["python3"] and "build_council_synthesis.py" in command[1]:
            return self._journal_gate(command)
        if command[:1] == ["tmux"]:
            return self._tmux(command)
        return CommandResult(127, stderr=f"unexpected command: {command}")

    def _arg(self, command: list[str], name: str, default: str | None = None) -> str | None:
        if name not in command:
            return default
        idx = command.index(name)
        return command[idx + 1]

    def _launch(self, command: list[str]) -> CommandResult:
        chapter = int(self._arg(command, "--chapter") or 0)
        agents = (self._arg(command, "--agents") or "codex,claude,grok").split(",")
        output_root = Path(self._arg(command, "--output-root") or ".omx/artifacts/loc-council-study-launch")
        out_dir = self.root / output_root / slug(chapter)
        out_dir.mkdir(parents=True, exist_ok=True)
        invocations = []
        for agent in agents:
            prompt = out_dir / f"prompt-{agent}.md"
            peers = [other for other in agents if other != agent]
            prompt.write_text(
                f"Study chapter {chapter} as {agent}.\n"
                "Before writing, do not read or list peer same-chapter journals.\n"
                + "\n".join(f"agent_wikis/{peer}/{slug(chapter)}-first-pass.md" for peer in peers)
                + "\n",
                encoding="utf-8",
            )
            journal = self.root / "agent_wikis" / agent / f"{slug(chapter)}-first-pass.md"
            invocations.append(
                {
                    "agent": agent,
                    "prompt_path": prompt.relative_to(self.root).as_posix(),
                    "journal_path": journal.relative_to(self.root).as_posix(),
                    "existing_journal": journal.exists(),
                }
            )
        payload = {
            "artifact": "loc_council_study_launch",
            "status": "ready",
            "chapter": chapter,
            "chapter_slug": slug(chapter),
            "agents": agents,
            "warnings": [],
            "invocations": invocations,
        }
        return CommandResult(0, json.dumps(payload))

    def _journal_gate(self, command: list[str]) -> CommandResult:
        chapter = int(self._arg(command, "--chapter") or 0)
        agents = [agent for agent in (self._arg(command, "--agents") or "").split(",") if agent]
        missing: list[str] = []
        invalid: list[dict[str, object]] = []
        for agent in agents:
            rel = Path("agent_wikis") / agent / f"{slug(chapter)}-first-pass.md"
            path = self.root / rel
            if not path.exists():
                missing.append(rel.as_posix())
                continue
            text = path.read_text(encoding="utf-8")
            errors = []
            for needle in (
                "artifact: loc_agent_chapter_journal",
                "status: provisional_first_pass",
                "visibility: independent_before_council",
                f"agent_id: {agent}",
                f"chapter: {chapter}",
                f"chapter_slug: {slug(chapter)}",
            ):
                if needle not in text:
                    errors.append(f"missing {needle}")
            if errors:
                invalid.append({"path": rel.as_posix(), "errors": errors})
        status = "passed" if not missing and not invalid else "failed"
        payload = {
            "artifact": "loc_council_synthesis_check",
            "chapter": chapter,
            "chapter_slug": slug(chapter),
            "agents": agents,
            "status": status,
            "missing": missing,
            "invalid": invalid,
            "output": f"wiki/sources/council-synthesis-{slug(chapter)}.md",
        }
        return CommandResult(0 if status == "passed" else 1, json.dumps(payload))

    def _tmux(self, command: list[str]) -> CommandResult:
        if command[1] == "display-message":
            pane = command[command.index("-t") + 1]
            return CommandResult(0, pane + "\n") if pane in self.panes else CommandResult(1, stderr="missing pane")
        if command[1] == "split-window":
            self.spawn_count += 1
            pane = f"%spawn{self.spawn_count}"
            self.panes.add(pane)
            return CommandResult(0, pane + "\n")
        if command[1] == "load-buffer":
            return CommandResult(0)
        if command[1] == "paste-buffer":
            pane = command[command.index("-t") + 1]
            return CommandResult(0) if pane in self.panes else CommandResult(1, stderr="missing pane")
        if command[1] == "delete-buffer":
            return CommandResult(0)
        if command[1] == "kill-pane":
            pane = command[command.index("-t") + 1]
            if pane in self.panes:
                self.panes.remove(pane)
                return CommandResult(0)
            return CommandResult(1, stderr="missing pane")
        return CommandResult(127, stderr=f"unexpected tmux command: {command}")

    def commands_starting(self, *prefix: str) -> list[list[str]]:
        return [command for command in self.commands if command[: len(prefix)] == list(prefix)]


class GitFakeRunner(FakeRunner):
    """FakeRunner that answers git plumbing and lets a scribe pane "write" synthesis.

    When ``synthesis_on_scribe`` is set, pasting the scribe prompt into ``%scribe``
    creates a valid synthesis for that chapter, modelling the absent->present
    transition the real scribe produces mid-run (which is what triggers the
    auto-commit guardrail).
    """

    def __init__(self, root: Path, *, panes: set[str] | None = None, synthesis_on_scribe: int | None = None) -> None:
        super().__init__(root, panes=panes)
        self.synthesis_on_scribe = synthesis_on_scribe

    def run(self, argv: Sequence[str], *, cwd: Path) -> CommandResult:
        command = [str(part) for part in argv]
        if command[:1] == ["git"]:
            self.commands.append(command)
            if command[1] == "diff":
                return CommandResult(1)  # report differences so a commit happens
            return CommandResult(0)
        if (
            self.synthesis_on_scribe is not None
            and command[:2] == ["tmux", "paste-buffer"]
            and command[command.index("-t") + 1] == "%scribe"
        ):
            write_valid_synthesis(self.root, self.synthesis_on_scribe)
        return super().run(argv, cwd=cwd)


def write_base(root: Path) -> None:
    (root / "AGENTS.md").write_text("# test agent contract\n", encoding="utf-8")
    (root / "GLOSSARY.md").write_text("# test context\n", encoding="utf-8")


def write_valid_synthesis(root: Path, chapter: int) -> None:
    chapter_slug = slug(chapter)
    path = root / "wiki" / "sources" / f"council-synthesis-{chapter_slug}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "---\n"
        "type: source\n"
        "sources: []\n"
        "---\n\n"
        f"# Council Synthesis — Chapter {chapter}\n\n"
        "**Kind:** council-synthesis\n"
        f"**Chapter:** {chapter}\n"
        f"**Chapter slug:** `{chapter_slug}`\n\n"
        "Status: provisional_council_synthesis\n\n"
        "## Source journals\n\n"
        f"- Codex: `agent_wikis/codex/{chapter_slug}-first-pass.md`\n\n"
        "## Key movement\n\n"
        "- Scribe completed synthesis.\n",
        encoding="utf-8",
    )


def write_placeholder_synthesis(root: Path, chapter: int) -> None:
    chapter_slug = slug(chapter)
    path = root / "wiki" / "sources" / f"council-synthesis-{chapter_slug}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "---\n"
        "type: source\n"
        "---\n\n"
        f"# Council Synthesis — Chapter {chapter}\n\n"
        "**Kind:** council-synthesis\n\n"
        "Status: provisional_council_synthesis\n\n"
        f"- Codex: `agent_wikis/codex/{chapter_slug}-first-pass.md`\n\n"
        "- [Scribe: fill this.]\n",
        encoding="utf-8",
    )


def write_journal(root: Path, agent: str, chapter: int) -> None:
    path = root / "agent_wikis" / agent / f"{slug(chapter)}-first-pass.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "---\n"
        "artifact: loc_agent_chapter_journal\n"
        "status: provisional_first_pass\n"
        "visibility: independent_before_council\n"
        f"agent_id: {agent}\n"
        f"chapter: {chapter}\n"
        f"chapter_slug: {slug(chapter)}\n"
        "---\n\n"
        "## What the chapter seemed to be doing\n\nNotes.\n",
        encoding="utf-8",
    )


class CouncilOrchestratorTests(unittest.TestCase):
    def test_config_artifact_roots_are_confined_to_omx(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)

            with self.assertRaisesRegex(OrchestratorError, "state_root must stay under .omx"):
                CouncilOrchestrator(root, config=OrchestratorConfig(state_root=Path("docs/leak")))

            with self.assertRaisesRegex(OrchestratorError, "launch_output_root must be a relative path"):
                CouncilOrchestrator(root, config=OrchestratorConfig(launch_output_root=Path("/tmp/leak")))

    def test_status_detects_next_chapter_and_rejects_placeholder_synthesis(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            for chapter in range(1, 31):
                write_valid_synthesis(root, chapter)
            write_placeholder_synthesis(root, 31)

            status = CouncilOrchestrator(root).status(end=52)

            self.assertEqual(status["completed_through"], 30)
            self.assertEqual(status["next_chapter"], 31)
            self.assertEqual(status["chapters"][30]["phase"], "pending")
            self.assertIn("scaffold placeholders", "\n".join(status["chapters"][30]["synthesis"]["errors"]))

    def test_default_status_covers_full_numbered_pageau_range(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            for chapter in range(1, DEFAULT_END_CHAPTER + 1):
                write_valid_synthesis(root, chapter)

            status = CouncilOrchestrator(root).status()

            self.assertEqual(status["end"], 84)
            self.assertEqual(status["completed_through"], 84)
            self.assertEqual(status["next_chapter"], 85)
            self.assertEqual(status["status"], "complete")

    def test_status_marks_dry_run_or_conflicting_runtime_state_stale(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            write_journal(root, "codex", 31)
            runner = FakeRunner(root)
            orchestrator = CouncilOrchestrator(root, runner=runner, tmux=TmuxAdapter(runner))
            orchestrator.write_state(
                chapter=31,
                phase="waiting_for_journals",
                pending_agents=["codex"],
                prompts={},
                scribe_strategy="manual_gate",
                last_error=None,
                dry_run=True,
            )

            dry_status = orchestrator.status(end=31, agents=("codex",))

            self.assertEqual(dry_status["chapters"][30]["phase"], "pending")
            self.assertTrue(dry_status["chapters"][30]["current_state"]["stale"])
            self.assertEqual(dry_status["chapters"][30]["current_state"]["file_recomputed_phase"], "pending")

            orchestrator.write_state(
                chapter=31,
                phase="waiting_for_journals",
                pending_agents=["codex"],
                prompts={},
                scribe_strategy="manual_gate",
                last_error=None,
                dry_run=False,
            )

            live_status = orchestrator.status(end=31, agents=("codex",))

            self.assertEqual(live_status["chapters"][30]["phase"], "pending")
            self.assertTrue(live_status["chapters"][30]["current_state"]["stale"])
            self.assertEqual(live_status["chapters"][30]["current_state"]["file_recomputed_phase"], "waiting_for_scribe")

    def test_dry_run_writes_prompt_paths_without_tmx_or_final_synthesis(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            runner = FakeRunner(root)
            orchestrator = CouncilOrchestrator(root, runner=runner, tmux=TmuxAdapter(runner))

            result = orchestrator.run(RunOptions(start="31", end=31, dry_run=True))

            self.assertEqual(result["status"], "dry_run")
            chapter = result["results"][0]
            self.assertEqual(chapter["phase"], "waiting_for_journals")
            self.assertEqual({item["agent"] for item in chapter["would_send"]}, {"codex", "claude", "grok"})
            self.assertFalse((root / "wiki/sources/council-synthesis-ch031.md").exists())
            self.assertFalse([command for command in runner.commands if command and command[0] == "tmux"])
            events = (root / ".omx/artifacts/loc-council-orchestrator/events.jsonl").read_text(encoding="utf-8")
            self.assertIn("prompt-codex.md", events)
            self.assertNotIn("Study chapter 31 as codex", events)

    def test_parse_failure_state_and_events_do_not_persist_raw_output(self) -> None:
        class BadJsonRunner(FakeRunner):
            def _launch(self, command: list[str]) -> CommandResult:
                return CommandResult(
                    1,
                    stdout="Study chapter 31 as codex. SOURCE_PRIVATE_PROMPT_BODY",
                    stderr="RAW_STDERR_PROMPT_BODY",
                )

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            runner = BadJsonRunner(root)
            orchestrator = CouncilOrchestrator(root, runner=runner, tmux=TmuxAdapter(runner))

            result = orchestrator.run(RunOptions(start="31", end=31, dry_run=True))

            self.assertEqual(result["results"][0]["reason"], "launch_readiness_failed")
            persisted = (
                root / ".omx/artifacts/loc-council-orchestrator/state.json"
            ).read_text(encoding="utf-8") + (
                root / ".omx/artifacts/loc-council-orchestrator/events.jsonl"
            ).read_text(encoding="utf-8")
            self.assertNotIn("SOURCE_PRIVATE_PROMPT_BODY", persisted)
            self.assertNotIn("RAW_STDERR_PROMPT_BODY", persisted)
            self.assertIn("stdout_bytes", persisted)

    def test_empty_stdout_failure_does_not_persist_raw_stderr(self) -> None:
        class EmptyStdoutFailureRunner(FakeRunner):
            def _launch(self, command: list[str]) -> CommandResult:
                return CommandResult(1, stdout="", stderr="SOURCE_PRIVATE_STDERR_BODY")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            runner = EmptyStdoutFailureRunner(root)
            orchestrator = CouncilOrchestrator(root, runner=runner, tmux=TmuxAdapter(runner))

            result = orchestrator.run(RunOptions(start="31", end=31, dry_run=True))

            self.assertEqual(result["results"][0]["reason"], "launch_readiness_failed")
            persisted = (
                root / ".omx/artifacts/loc-council-orchestrator/state.json"
            ).read_text(encoding="utf-8") + (
                root / ".omx/artifacts/loc-council-orchestrator/events.jsonl"
            ).read_text(encoding="utf-8")
            self.assertNotIn("SOURCE_PRIVATE_STDERR_BODY", persisted)
            self.assertIn("stderr_bytes", persisted)
            self.assertIn("launch command failed", persisted)

    def test_live_missing_agent_session_blocks_actionably(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            runner = FakeRunner(root)
            orchestrator = CouncilOrchestrator(root, runner=runner, tmux=TmuxAdapter(runner))

            result = orchestrator.run(RunOptions(start="31", end=31, agents=("codex",), dry_run=False, allow_pending_reader=True))

            self.assertEqual(result["status"], "blocked")
            self.assertEqual(result["results"][0]["reason"], "blocked_missing_agent_session")
            self.assertEqual(result["results"][0]["detail"]["reason"], "missing_pane_and_spawn_command")

    def test_spawn_missing_uses_tmx_buffer_paste_and_records_waiting_journal_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            runner = FakeRunner(root)
            config = OrchestratorConfig(agents={"codex": AgentSessionConfig(spawn_argv=["codex", "--name", "loc-council-codex"])})
            orchestrator = CouncilOrchestrator(root, config=config, runner=runner, tmux=TmuxAdapter(runner))

            result = orchestrator.run(RunOptions(start="31", end=31, agents=("codex",), spawn_missing=True, allow_pending_reader=True))

            self.assertEqual(result["status"], "waiting_for_journals")
            flat = [" ".join(command) for command in runner.commands]
            self.assertTrue(any("tmux split-window" in command for command in flat))
            self.assertTrue(any("tmux load-buffer -b" in command for command in flat))
            self.assertTrue(any("tmux paste-buffer -b" in command for command in flat))
            self.assertTrue(any("tmux delete-buffer -b" in command for command in flat))

    def test_manual_gate_writes_only_scribe_prompt_under_omx_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            for agent in ("codex", "claude", "grok"):
                write_journal(root, agent, 31)
            runner = FakeRunner(root)
            orchestrator = CouncilOrchestrator(root, runner=runner, tmux=TmuxAdapter(runner))

            result = orchestrator.run(RunOptions(start="31", end=31, allow_pending_reader=True))

            self.assertEqual(result["status"], "waiting_for_scribe")
            chapter = result["results"][0]
            self.assertEqual(chapter["phase"], "waiting_for_scribe")
            scribe_prompt = root / chapter["scribe_prompt"]
            self.assertTrue(scribe_prompt.exists())
            self.assertTrue(chapter["scribe_prompt"].startswith(".omx/artifacts/loc-council-orchestrator/ch031/"))
            self.assertFalse((root / "wiki/sources/council-synthesis-ch031.md").exists())
            self.assertNotIn("--write", scribe_prompt.read_text(encoding="utf-8"))

    def test_scribe_pane_sends_prompt_after_journal_gate_passes_once(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            write_journal(root, "codex", 31)
            runner = FakeRunner(root, panes={"%scribe"})
            config = OrchestratorConfig(scribe=ScribeConfig(mode="scribe_pane", pane="%scribe"))
            orchestrator = CouncilOrchestrator(root, config=config, runner=runner, tmux=TmuxAdapter(runner))

            result = orchestrator.run(RunOptions(start="31", end=31, agents=("codex",), allow_pending_reader=True))

            self.assertEqual(result["status"], "waiting_for_synthesis")
            pastes = [command for command in runner.commands if command[:2] == ["tmux", "paste-buffer"]]
            self.assertEqual(len(pastes), 1)
            self.assertTrue((root / ".omx/artifacts/loc-council-orchestrator/ch031/scribe-prompt.md").exists())

    def test_scribe_pane_resume_waits_without_resending_prompt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            write_journal(root, "codex", 31)
            prompt = root / ".omx/artifacts/loc-council-orchestrator/ch031/scribe-prompt.md"
            prompt.parent.mkdir(parents=True)
            prompt.write_text("existing scribe prompt\n", encoding="utf-8")
            runner = FakeRunner(root, panes={"%scribe"})
            config = OrchestratorConfig(scribe=ScribeConfig(mode="scribe_pane", pane="%scribe"))
            orchestrator = CouncilOrchestrator(root, config=config, runner=runner, tmux=TmuxAdapter(runner))
            orchestrator.write_state(
                chapter=31,
                phase="waiting_for_synthesis",
                pending_agents=[],
                prompts={"scribe": ".omx/artifacts/loc-council-orchestrator/ch031/scribe-prompt.md"},
                scribe_strategy="scribe_pane",
                last_error=None,
                dry_run=False,
            )

            result = orchestrator.run(RunOptions(start="31", end=31, agents=("codex",), allow_pending_reader=True))

            self.assertEqual(result["status"], "waiting_for_synthesis")
            pastes = [command for command in runner.commands if command[:2] == ["tmux", "paste-buffer"]]
            self.assertEqual(pastes, [])

    def test_valid_synthesis_passes_and_compaction_hooks_run_after_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            write_journal(root, "codex", 31)
            write_valid_synthesis(root, 31)
            runner = FakeRunner(root, panes={"%codex"})
            config = OrchestratorConfig(agents={"codex": AgentSessionConfig(pane="%codex", compact_text="/compact")})
            orchestrator = CouncilOrchestrator(root, config=config, runner=runner, tmux=TmuxAdapter(runner))

            result = orchestrator.run_compaction_hooks(31, RunOptions(compact_between_chapters=True))

            self.assertEqual(result["status"], "passed")
            self.assertEqual(result["events"][0]["prompt_path"], ".omx/artifacts/loc-council-orchestrator/ch031/compact-codex.txt")
            flat = [" ".join(command) for command in runner.commands]
            self.assertTrue(any("paste-buffer" in command for command in flat))

    def test_tmux_teardown_kills_only_created_panes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            runner = FakeRunner(root, panes={"%configured"})
            tmux = TmuxAdapter(runner)
            spawned = tmux.spawn(["claude", "--name", "loc"], cwd=root)

            killed = tmux.teardown_created(cwd=root)

            self.assertEqual(spawned, "%spawn1")
            self.assertEqual(killed, ["%spawn1"])
            self.assertIn("%configured", runner.panes)
            kill_commands = [command for command in runner.commands if command[:2] == ["tmux", "kill-pane"]]
            self.assertEqual(kill_commands, [["tmux", "kill-pane", "-t", "%spawn1"]])

    def test_completed_chapter_auto_commits_synthesis_and_journals(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            for agent in ("codex", "claude", "grok"):
                write_journal(root, agent, 31)
            runner = GitFakeRunner(root, panes={"%scribe"}, synthesis_on_scribe=31)
            config = OrchestratorConfig(scribe=ScribeConfig(mode="scribe_pane", pane="%scribe"))
            orchestrator = CouncilOrchestrator(root, config=config, runner=runner, tmux=TmuxAdapter(runner))

            result = orchestrator.run(RunOptions(start="31", end=31, allow_pending_reader=True))

            self.assertEqual(result["status"], "complete")
            chapter = result["results"][0]
            self.assertEqual(chapter["status"], "completed")
            self.assertEqual(chapter["auto_commit"]["status"], "committed")
            self.assertIn("wiki/sources/council-synthesis-ch031.md", chapter["auto_commit"]["paths"])
            self.assertIn("agent_wikis/grok/ch031-first-pass.md", chapter["auto_commit"]["paths"])

            commit_commands = runner.commands_starting("git", "commit")
            self.assertEqual(len(commit_commands), 1)
            self.assertIn("wiki/sources/council-synthesis-ch031.md", commit_commands[0])
            self.assertIn("agent_wikis/codex/ch031-first-pass.md", commit_commands[0])

            events = (root / ".omx/artifacts/loc-council-orchestrator/events.jsonl").read_text(encoding="utf-8")
            self.assertIn("auto_commit", events)
            self.assertIn("committed", events)

    def test_no_auto_commit_option_skips_git(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_base(root)
            for agent in ("codex", "claude", "grok"):
                write_journal(root, agent, 31)
            runner = GitFakeRunner(root, panes={"%scribe"}, synthesis_on_scribe=31)
            config = OrchestratorConfig(scribe=ScribeConfig(mode="scribe_pane", pane="%scribe"))
            orchestrator = CouncilOrchestrator(root, config=config, runner=runner, tmux=TmuxAdapter(runner))

            result = orchestrator.run(RunOptions(start="31", end=31, allow_pending_reader=True, auto_commit=False))

            chapter = result["results"][0]
            self.assertEqual(chapter["status"], "completed")
            self.assertEqual(chapter["auto_commit"]["reason"], "auto_commit_disabled")
            self.assertEqual(runner.commands_starting("git"), [])


if __name__ == "__main__":
    unittest.main()
