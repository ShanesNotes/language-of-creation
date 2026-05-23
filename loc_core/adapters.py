"""External command adapters for Phase 1 seams.

Adapters use argv lists only, run from the repository root, capture stderr, and
produce one-line actionable errors for agent-readable verification failures.
"""
from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence

from loc_core.paths import PROJECT_ROOT, relative_to_root, resolve_inside_root


@dataclass(frozen=True)
class CommandResult:
    argv: tuple[str, ...]
    returncode: int
    stdout: str
    stderr: str


class CommandExecutionError(RuntimeError):
    """Raised when an external command cannot produce a usable result."""


def _one_line(text: str) -> str:
    return " ".join(text.strip().split())


class CommandRunner:
    """Run list-form commands from a ROOT-confined working directory."""

    def __init__(self, root: Path = PROJECT_ROOT) -> None:
        self.root = Path(root).resolve()

    def run(self, argv: Sequence[str], *, check: bool = True) -> CommandResult:
        """Run an argv list and capture stdout/stderr.

        Shell strings are rejected so adapters cannot smuggle capture mechanics
        or path expansion outside the clean-room command boundary.
        """
        if isinstance(argv, (str, bytes)):
            raise TypeError("command argv must be a sequence of strings, not a shell string")
        if not argv:
            raise ValueError("command argv may not be empty")
        args = tuple(str(part) for part in argv)
        try:
            completed = subprocess.run(args, cwd=self.root, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        except FileNotFoundError as exc:
            raise CommandExecutionError(f"missing external tool '{args[0]}'; install it or adjust PATH") from exc
        result = CommandResult(args, completed.returncode, completed.stdout, completed.stderr)
        if check and result.returncode != 0:
            hint = _one_line(result.stderr) or "no stderr"
            raise CommandExecutionError(f"command failed ({result.returncode}) for {args[0]}: {hint}")
        return result


class GitAdapter:
    """List-only git adapter for source custody checks."""

    def __init__(self, root: Path = PROJECT_ROOT, runner: CommandRunner | None = None) -> None:
        self.root = Path(root).resolve()
        self.runner = runner or CommandRunner(self.root)

    def check_ignored(self, path: str) -> bool:
        """Return whether ``git check-ignore`` protects a repo-relative path."""
        resolve_inside_root(self.root, path)
        result = self.runner.run(("git", "check-ignore", "-q", path), check=False)
        if result.returncode in (0, 1):
            return result.returncode == 0
        hint = _one_line(result.stderr) or "git check-ignore failed"
        raise CommandExecutionError(f"git ignore check failed for {path}: {hint}")

    def list_files(self, *args: str) -> list[str]:
        """Return ``git ls-files`` output; only git's list command is exposed."""
        result = self.runner.run(("git", "ls-files", *args))
        return result.stdout.splitlines()


@dataclass(frozen=True)
class PdfPageRange:
    start: int
    end: int

    def __post_init__(self) -> None:
        if self.start < 1 or self.end < self.start:
            raise ValueError(f"invalid PDF page range: {self.start}-{self.end}")


class PdfToolsAdapter:
    """Build and run ROOT-confined Poppler commands for neutral PDF extraction."""

    def __init__(
        self,
        root: Path = PROJECT_ROOT,
        source_pdf: str | Path = "sources/pageau/language-of-creation.pdf",
        runner: CommandRunner | None = None,
    ) -> None:
        self.root = Path(root).resolve()
        self.source_pdf = resolve_inside_root(self.root, source_pdf)
        self.runner = runner or CommandRunner(self.root)

    def text_command(self, page_range: PdfPageRange) -> list[str]:
        """Build a list-form ``pdftotext`` command for a neutral page span."""
        return [
            "pdftotext",
            "-layout",
            "-enc",
            "UTF-8",
            "-f",
            str(page_range.start),
            "-l",
            str(page_range.end),
            str(self.source_pdf),
            "-",
        ]

    def render_command(self, page_range: PdfPageRange, pages_dir: str | Path, dpi: int) -> list[str]:
        """Build a list-form ``pdftoppm`` command for neutral page PNGs."""
        if dpi <= 0:
            raise ValueError(f"dpi must be positive: {dpi}")
        pages_path = resolve_inside_root(self.root, pages_dir)
        prefix = pages_path / "page"
        return [
            "pdftoppm",
            "-r",
            str(dpi),
            "-png",
            "-f",
            str(page_range.start),
            "-l",
            str(page_range.end),
            str(self.source_pdf),
            str(prefix),
        ]

    def extract_text(self, start: int, end: int) -> str:
        """Run ``pdftotext`` and return stdout or a one-line actionable error."""
        page_range = PdfPageRange(start, end)
        try:
            return self.runner.run(self.text_command(page_range)).stdout
        except CommandExecutionError as exc:
            raise CommandExecutionError(f"PDF text extraction failed for pages {start}-{end}: {exc}") from exc

    def render_pages(self, start: int, end: int, pages_dir: str | Path, dpi: int) -> list[str]:
        """Run ``pdftoppm`` and list generated page PNGs relative to root."""
        page_range = PdfPageRange(start, end)
        pages_path = resolve_inside_root(self.root, pages_dir)
        pages_path.mkdir(parents=True, exist_ok=True)
        try:
            self.runner.run(self.render_command(page_range, pages_path, dpi))
        except CommandExecutionError as exc:
            raise CommandExecutionError(f"PDF page render failed for pages {start}-{end}: {exc}") from exc
        return sorted(relative_to_root(path, self.root) for path in pages_path.glob("page-*.png"))


def command_args_are_list(argv: Iterable[str]) -> bool:
    """Tiny seam test helper proving command builders expose argv parts, not shell."""
    return not isinstance(argv, (str, bytes)) and all(isinstance(part, str) for part in argv)
