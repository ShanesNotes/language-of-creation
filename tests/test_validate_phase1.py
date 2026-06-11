from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
import warnings
from pathlib import Path
from unittest import mock

from loc_core import contracts
from tools import validate_phase1


class ValidatePhase1Tests(unittest.TestCase):
    def make_valid_corpus(self) -> tuple[tempfile.TemporaryDirectory[str], Path]:
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        (root / "docs").mkdir(parents=True, exist_ok=True)
        (root / "docs/agent_contract.yaml").write_text(
            (Path(__file__).resolve().parents[1] / "docs/agent_contract.yaml").read_text(encoding="utf-8"),
            encoding="utf-8",
        )
        (root / ".gitignore").write_text(
            (Path(__file__).resolve().parents[1] / ".gitignore").read_text(encoding="utf-8"),
            encoding="utf-8",
        )
        (root / "pyproject.toml").write_text(
            (Path(__file__).resolve().parents[1] / "pyproject.toml").read_text(encoding="utf-8"),
            encoding="utf-8",
        )
        (root / "corpus/manifests").mkdir(parents=True, exist_ok=True)
        (root / "corpus/scripture").mkdir(parents=True, exist_ok=True)
        for path in contracts.REQUIRED_CUSTODY_PATHS:
            if path.endswith(".png"):
                continue
            target = root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            if path.endswith(".pdf"):
                target.write_bytes(b"%PDF-1.4")
            else:
                target.write_text("custody-fixture\n", encoding="utf-8")
        verse_count = contracts.EXPECTED_SCRIPTURE_VERSES
        (root / "corpus/scripture/verses.jsonl").write_text(
            ''.join(f'{{"anchor":"TST.{index}"}}\n' for index in range(verse_count)), encoding="utf-8"
        )
        (root / "corpus/manifests/scripture_manifest.json").write_text(
            json.dumps({"artifact": "scripture_manifest", "book_count": 76, "verse_count": verse_count}),
            encoding="utf-8",
        )
        chapters = []
        for index in range(85):
            slug = "intro" if index == 0 else f"ch{index:03d}"
            chapter_dir = root / "corpus/pageau/chapters" / slug
            (chapter_dir / "pages").mkdir(parents=True, exist_ok=True)
            (chapter_dir / "manifest.json").write_text(
                json.dumps({"artifact": "pageau_chapter_package", "chapter_slug": slug}),
                encoding="utf-8",
            )
            page_name = "page-009.png" if slug == "ch001" else f"page-{index + 1:03d}.png"
            (chapter_dir / "pages" / page_name).write_bytes(b"png")
            chapters.append({"chapter_slug": slug, "page_count": 1})
        (root / "corpus/manifests/pageau_manifest.json").write_text(
            json.dumps({"artifact": "pageau_manifest", "package_count": 85, "chapters": chapters}),
            encoding="utf-8",
        )
        return tmp, root

    def run_validator(
        self,
        root: Path,
        *,
        ignored: bool | set[str] = True,
        untracked_output: str = "",
        tracked_paths: list[str] | None = None,
    ) -> tuple[int, dict[str, object]]:
        if isinstance(ignored, set):
            def is_ignored(path: str, **_: object) -> bool:
                return path in ignored
        else:
            def is_ignored(path: str, **_: object) -> bool:
                return ignored

        def list_files(_root: Path, *args: str) -> list[str]:
            if args == ("--others", "--exclude-standard"):
                return untracked_output.splitlines()
            if tracked_paths is not None:
                return list(tracked_paths)
            return list(contracts.REQUIRED_CUSTODY_PATHS)

        stdout = io.StringIO()
        with (
            mock.patch.object(validate_phase1, "ROOT", root),
            mock.patch.object(validate_phase1, "git_ignored", side_effect=is_ignored),
            mock.patch.object(validate_phase1, "git_list_files", side_effect=list_files),
            contextlib.redirect_stdout(stdout),
            warnings.catch_warnings(),
        ):
            warnings.simplefilter("ignore", ResourceWarning)
            code = validate_phase1.main()
        return code, json.loads(stdout.getvalue())

    def test_valid_corpus_passes_with_structured_summary(self) -> None:
        tmp, root = self.make_valid_corpus()
        with tmp:
            code, result = self.run_validator(root)
        self.assertEqual(code, 0)
        self.assertEqual(result["status"], "passed")
        self.assertEqual(result["scripture_books"], 76)
        self.assertEqual(result["scripture_verses"], contracts.EXPECTED_SCRIPTURE_VERSES)
        self.assertEqual(result["pageau_packages"], 85)
        self.assertEqual(result["pageau_page_images"], 85)
        self.assertEqual(result["errors"], [])

    def test_validator_reports_count_and_source_custody_errors(self) -> None:
        tmp, root = self.make_valid_corpus()
        with tmp:
            manifest_path = root / "corpus/manifests/pageau_manifest.json"
            pageau = json.loads(manifest_path.read_text(encoding="utf-8"))
            pageau["package_count"] = 84
            manifest_path.write_text(json.dumps(pageau), encoding="utf-8")
            tracked = sorted({
                "sources/pageau/language-of-creation.pdf",
                "sources/scripture/osb_markdown/OT/01_GEN.md",
                "corpus/scripture/verses.jsonl",
                "corpus/pageau/chapters/ch001/text.md",
                "corpus/pageau/chapters/ch001/reader.md",
            })
            code, result = self.run_validator(root, tracked_paths=tracked)
        self.assertEqual(code, 1)
        errors = result["errors"]
        self.assertIn("expected 85 Pageau packages, got 84", errors)
        self.assertIn("source-private custody path not tracked: corpus/pageau/chapters/ch001/pages/page-009.png", errors)

    def test_validator_enforces_expected_scripture_verse_count(self) -> None:
        tmp, root = self.make_valid_corpus()
        with tmp:
            verse_count = contracts.EXPECTED_SCRIPTURE_VERSES - 1
            (root / "corpus/scripture/verses.jsonl").write_text(
                "".join(f'{{"anchor":"TST.{index}"}}\n' for index in range(verse_count)), encoding="utf-8"
            )
            (root / "corpus/manifests/scripture_manifest.json").write_text(
                json.dumps({"artifact": "scripture_manifest", "book_count": 76, "verse_count": verse_count}),
                encoding="utf-8",
            )
            code, result = self.run_validator(root)
        self.assertEqual(code, 1)
        self.assertIn(
            f"expected {contracts.EXPECTED_SCRIPTURE_VERSES} scripture verses, got {verse_count}",
            result["errors"],
        )

    def test_forbidden_old_untracked_artifact_names_fail_validation(self) -> None:
        tmp, root = self.make_valid_corpus()
        with tmp:
            code, result = self.run_validator(
                root,
                untracked_output=(
                    "scratch/pageau_symbolic_map.json\n"
                    "notes/readme.md\n"
                    "tmp/phronema_graph.duckdb\n"
                ),
            )
        self.assertEqual(code, 1)
        self.assertIn(
            "forbidden old generated artifact is trackable: scratch/pageau_symbolic_map.json",
            result["errors"],
        )
        self.assertIn(
            "forbidden old generated artifact is trackable: tmp/phronema_graph.duckdb",
            result["errors"],
        )

    def test_validator_uses_shared_contract_seam_values(self) -> None:
        self.assertEqual(validate_phase1.EXPECTED_SCRIPTURE_BOOKS, contracts.EXPECTED_SCRIPTURE_BOOKS)
        self.assertEqual(validate_phase1.EXPECTED_SCRIPTURE_VERSES, contracts.EXPECTED_SCRIPTURE_VERSES)
        self.assertEqual(validate_phase1.EXPECTED_PAGEAU_PACKAGES, contracts.EXPECTED_PAGEAU_PACKAGES)
        self.assertEqual(validate_phase1.REQUIRED_IGNORED_PATHS, contracts.REQUIRED_CUSTODY_PATHS)
        self.assertEqual(validate_phase1.FORBIDDEN_OLD_ARTIFACT_NAMES, contracts.FORBIDDEN_OLD_ARTIFACT_NAMES)


if __name__ == "__main__":
    unittest.main()
