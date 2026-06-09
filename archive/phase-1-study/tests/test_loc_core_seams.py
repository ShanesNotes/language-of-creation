from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from loc_core import contracts
from loc_core.adapters import (
    CommandExecutionError,
    CommandResult,
    CommandRunner,
    GitAdapter,
    PdfPageRange,
    PdfToolsAdapter,
    command_args_are_list,
)
from loc_core.manifests import ManifestValidationError, load_manifest, write_json
from loc_core.paths import PROJECT_ROOT, resolve_inside_root


class LocCoreContractTests(unittest.TestCase):
    def test_contract_mirror_matches_current_agent_contract_and_gitignore(self) -> None:
        self.assertEqual(contracts.validate_agent_contract_file(PROJECT_ROOT), [])
        self.assertEqual(contracts.validate_gitignore_file(PROJECT_ROOT), [])
        self.assertIn("pageau_symbolic_map.json", contracts.FORBIDDEN_OLD_ARTIFACT_NAMES)
        self.assertTrue(contracts.is_forbidden_old_artifact_path("scratch/phronema_graph.duckdb"))

    def test_contract_drift_reports_missing_exact_phase1_names(self) -> None:
        text = "artifact: agent_contract\nstatus: active\nphase: 1\n"
        errors = contracts.validate_agent_contract_text(text)
        self.assertIn("agent contract missing line: mission: clean_room_orthodox_symbolic_intelligence", errors)
        self.assertIn("agent contract missing include_phase_1 name: pageau_pdf_local", errors)
        self.assertIn("agent contract missing exclude_phase_1 name: orthodox_witness_layer", errors)


class LocCoreManifestTests(unittest.TestCase):
    def test_load_manifest_rejects_malformed_or_non_object_input(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bad.json").write_text("not json", encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                load_manifest(root, "bad.json")

            (root / "array.json").write_text("[]", encoding="utf-8")
            with self.assertRaises(ManifestValidationError):
                load_manifest(root, "array.json")

    def test_load_manifest_required_keys_fail_closed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_json(root / "manifest.json", {"artifact": "x"})
            with self.assertRaisesRegex(ManifestValidationError, "missing keys: package_count"):
                load_manifest(root, "manifest.json", required_keys=("artifact", "package_count"))


class FakeRunner:
    def __init__(self, results: list[CommandResult]) -> None:
        self.results = results
        self.calls: list[tuple[str, ...]] = []

    def run(self, argv: tuple[str, ...], *, check: bool = True) -> CommandResult:
        self.calls.append(tuple(argv))
        result = self.results.pop(0)
        if check and result.returncode != 0:
            raise CommandExecutionError(f"command failed ({result.returncode}) for {argv[0]}: {result.stderr}")
        return result


class LocCoreAdapterTests(unittest.TestCase):
    def test_command_runner_rejects_shell_strings_and_reports_stderr(self) -> None:
        runner = CommandRunner(PROJECT_ROOT)
        with self.assertRaises(TypeError):
            runner.run("git status")  # type: ignore[arg-type]

        failed = subprocess.CompletedProcess(("git",), 2, "", "fatal: nope\nsecond line")
        with mock.patch("subprocess.run", return_value=failed):
            with self.assertRaisesRegex(CommandExecutionError, "command failed \\(2\\) for git: fatal: nope second line"):
                runner.run(("git",))

    def test_command_runner_missing_binary_is_actionable_one_line(self) -> None:
        runner = CommandRunner(PROJECT_ROOT)
        with mock.patch("subprocess.run", side_effect=FileNotFoundError):
            with self.assertRaisesRegex(CommandExecutionError, "missing external tool 'pdftotext'"):
                runner.run(("pdftotext", "-v"))

    def test_git_adapter_exposes_only_check_ignore_and_ls_files_lists(self) -> None:
        fake = FakeRunner([
            CommandResult(("git", "check-ignore", "-q", "x"), 0, "", ""),
            CommandResult(("git", "ls-files"), 0, "a.py\nb.py\n", ""),
        ])
        adapter = GitAdapter(PROJECT_ROOT, runner=fake)  # type: ignore[arg-type]
        self.assertTrue(adapter.check_ignored("x"))
        self.assertEqual(adapter.list_files(), ["a.py", "b.py"])
        self.assertEqual(fake.calls[0], ("git", "check-ignore", "-q", "x"))
        self.assertEqual(fake.calls[1], ("git", "ls-files"))

    def test_pdf_adapter_builds_root_confined_list_commands_without_real_pdf(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            pdf = root / "sources/pageau/language-of-creation.pdf"
            pdf.parent.mkdir(parents=True)
            pdf.write_bytes(b"%PDF")
            adapter = PdfToolsAdapter(root, "sources/pageau/language-of-creation.pdf")
            page_range = PdfPageRange(9, 10)
            text_cmd = adapter.text_command(page_range)
            render_cmd = adapter.render_command(page_range, "corpus/pageau/chapters/ch001/pages", 120)
            self.assertTrue(command_args_are_list(text_cmd))
            self.assertTrue(command_args_are_list(render_cmd))
            self.assertEqual(text_cmd[:6], ["pdftotext", "-layout", "-enc", "UTF-8", "-f", "9"])
            self.assertIn("pdftoppm", render_cmd[0])
            self.assertIn(str(pdf), text_cmd)
            self.assertIn(str(root / "corpus/pageau/chapters/ch001/pages/page"), render_cmd)

    def test_root_confinement_rejects_escape_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            with self.assertRaises(ValueError):
                resolve_inside_root(root, "../escape")
            with self.assertRaises(ValueError):
                PdfToolsAdapter(root, "../language-of-creation.pdf")
            with self.assertRaises(ValueError):
                PdfPageRange(10, 9)


if __name__ == "__main__":
    unittest.main()
