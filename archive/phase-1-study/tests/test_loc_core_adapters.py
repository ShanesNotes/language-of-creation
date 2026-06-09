from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from loc_core import adapters


class LocCoreAdapterTests(unittest.TestCase):
    def test_command_runner_uses_argv_lists_without_shell(self) -> None:
        completed = subprocess.CompletedProcess(("git", "status"), 0, stdout="ok\n", stderr="")
        with tempfile.TemporaryDirectory() as tmp_name:
            root = Path(tmp_name)
            with mock.patch("subprocess.run", return_value=completed) as run:
                result = adapters.CommandRunner(root).run(["git", "status"])

        self.assertEqual(result.stdout, "ok\n")
        kwargs = run.call_args.kwargs
        self.assertEqual(run.call_args.args[0], ("git", "status"))
        self.assertIs(kwargs.get("shell", False), False)
        self.assertEqual(kwargs["stdout"], subprocess.PIPE)
        self.assertEqual(kwargs["stderr"], subprocess.PIPE)
        with self.assertRaises(TypeError):
            adapters.CommandRunner(Path.cwd()).run("git status")  # type: ignore[arg-type]

    def test_command_runner_raises_one_line_actionable_errors(self) -> None:
        failed = subprocess.CompletedProcess(("pdftotext",), 2, stdout="", stderr="bad page range\nsecond line")
        with tempfile.TemporaryDirectory() as tmp_name:
            root = Path(tmp_name)
            with mock.patch("subprocess.run", return_value=failed):
                with self.assertRaises(adapters.CommandExecutionError) as error:
                    adapters.CommandRunner(root).run(["pdftotext"])
        message = str(error.exception)
        self.assertNotIn("\n", message)
        self.assertIn("pdftotext", message)
        self.assertIn("bad page range second line", message)

        with tempfile.TemporaryDirectory() as tmp_name:
            root = Path(tmp_name)
            with mock.patch("subprocess.run", side_effect=FileNotFoundError("pdftoppm")):
                with self.assertRaises(adapters.CommandExecutionError) as missing:
                    adapters.CommandRunner(root).run(["pdftoppm", "-v"])
        self.assertIn("missing external tool", str(missing.exception))
        self.assertIn("pdftoppm", str(missing.exception))

    def test_git_adapter_confines_paths_and_lists_files(self) -> None:
        class FakeRunner:
            def __init__(self) -> None:
                self.calls: list[tuple[str, ...]] = []

            def run(self, argv: tuple[str, ...], *, check: bool = True) -> adapters.CommandResult:
                self.calls.append(argv)
                if argv[:2] == ("git", "check-ignore"):
                    return adapters.CommandResult(argv=argv, returncode=0, stdout="", stderr="")
                return adapters.CommandResult(argv=argv, returncode=0, stdout="a.py\nb.py\n", stderr="")

        with tempfile.TemporaryDirectory() as tmp_name:
            root = Path(tmp_name)
            runner = FakeRunner()
            git = adapters.GitAdapter(root, runner=runner)  # type: ignore[arg-type]
            self.assertTrue(git.check_ignored("corpus/scripture/verses.jsonl"))
            self.assertEqual(git.list_files("--others", "--exclude-standard"), ["a.py", "b.py"])
            with self.assertRaises(ValueError):
                git.check_ignored("../outside.txt")

        self.assertEqual(runner.calls[0], ("git", "check-ignore", "-q", "corpus/scripture/verses.jsonl"))
        self.assertEqual(runner.calls[1], ("git", "ls-files", "--others", "--exclude-standard"))

    def test_pdf_adapter_builds_root_confined_argv_lists(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_name:
            root = Path(tmp_name)
            pdf = root / "sources/pageau/language-of-creation.pdf"
            output_dir = root / "corpus/pageau/chapters/ch001/pages"
            adapter = adapters.PdfToolsAdapter(root, source_pdf=pdf)
            page_range = adapters.PdfPageRange(9, 10)
            text_cmd = adapter.text_command(page_range)
            image_cmd = adapter.render_command(page_range, output_dir, dpi=120)

            self.assertEqual(text_cmd[:8], ["pdftotext", "-layout", "-enc", "UTF-8", "-f", "9", "-l", "10"])
            self.assertEqual(text_cmd[-1], "-")
            self.assertEqual(image_cmd[:8], ["pdftoppm", "-r", "120", "-png", "-f", "9", "-l", "10"])
            self.assertTrue(adapters.command_args_are_list(text_cmd))
            self.assertTrue(adapters.command_args_are_list(image_cmd))
            with self.assertRaises(ValueError):
                adapters.PdfToolsAdapter(root, source_pdf=root.parent / "outside.pdf")
            with self.assertRaises(ValueError):
                adapter.render_command(page_range, root.parent / "out", dpi=120)
            with self.assertRaises(ValueError):
                adapters.PdfPageRange(0, 1)
            with self.assertRaises(ValueError):
                adapters.PdfPageRange(2, 1)
            with self.assertRaises(ValueError):
                adapter.render_command(page_range, output_dir, dpi=0)


if __name__ == "__main__":
    unittest.main()
