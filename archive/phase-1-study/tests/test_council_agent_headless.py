from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Sequence


TOOLS_SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "run_council_agent_headless.py"


def load_helper():
    spec = importlib.util.spec_from_file_location("run_council_agent_headless", TOOLS_SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class CouncilAgentHeadlessTests(unittest.TestCase):
    def test_dry_run_runs_only_requested_agent_and_redacts_prompt(self) -> None:
        helper = load_helper()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            helper.ROOT = root
            helper.LAUNCH_SCRIPT = Path("launch.py")
            helper.SYNTHESIS_SCRIPT = Path("synthesis.py")

            def fake_run(argv: Sequence[str], *, cwd: Path = root):  # type: ignore[no-untyped-def]
                command = [str(part) for part in argv]
                if "synthesis.py" in command:
                    payload = {
                        "artifact": "loc_council_synthesis_check",
                        "status": "failed",
                        "missing": ["agent_wikis/claude/ch073-first-pass.md"],
                        "invalid": [],
                    }
                    return helper.CommandResult(1, json.dumps(payload), "")
                if "launch.py" in command:
                    out_dir = root / ".omx/artifacts/loc-council-study-launch/ch073"
                    out_dir.mkdir(parents=True)
                    (out_dir / "prompt-claude.md").write_text("SOURCE PRIVATE PROMPT BODY", encoding="utf-8")
                    payload = {"artifact": "loc_council_study_launch", "status": "ready", "chapter": 73}
                    return helper.CommandResult(0, json.dumps(payload), "")
                raise AssertionError(f"unexpected command: {command}")

            helper.run = fake_run

            result = helper.run_agent(
                "claude",
                73,
                allow_pending_reader=True,
                force=False,
                dry_run=True,
                launch_root=Path(".omx/artifacts/loc-council-study-launch"),
                log_root=Path(".omx/artifacts/loc-council-agent-headless"),
            )

            self.assertEqual(result["status"], "dry_run")
            self.assertEqual(result["agent"], "claude")
            self.assertEqual(result["journal_path"], "agent_wikis/claude/ch073-first-pass.md")
            command = result["command"]
            self.assertIn("claude", command[0])
            self.assertRegex(command[-1], r"^<prompt bytes=\d+>$")
            self.assertNotIn("SOURCE PRIVATE PROMPT BODY", json.dumps(result))

    def test_existing_valid_journal_is_skipped_before_prompt_launch(self) -> None:
        helper = load_helper()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            helper.ROOT = root
            calls: list[list[str]] = []

            def fake_run(argv: Sequence[str], *, cwd: Path = root):  # type: ignore[no-untyped-def]
                command = [str(part) for part in argv]
                calls.append(command)
                payload = {"artifact": "loc_council_synthesis_check", "status": "passed", "missing": [], "invalid": []}
                return helper.CommandResult(0, json.dumps(payload), "")

            helper.run = fake_run

            result = helper.run_agent(
                "codex",
                73,
                allow_pending_reader=True,
                force=False,
                dry_run=False,
                launch_root=Path(".omx/artifacts/loc-council-study-launch"),
                log_root=Path(".omx/artifacts/loc-council-agent-headless"),
            )

            self.assertEqual(result["status"], "skipped")
            self.assertEqual(result["reason"], "journal_already_valid")
            self.assertEqual(len(calls), 1)


if __name__ == "__main__":
    unittest.main()
