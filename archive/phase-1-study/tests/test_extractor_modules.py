from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from loc_core import pageau_extraction, scripture_extraction


class ScriptureExtractionTests(unittest.TestCase):
    def test_extract_scripture_writes_current_manifest_shape(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / scripture_extraction.SCRIPTURE_SOURCE / "OT"
            source.mkdir(parents=True)
            (source / "01_GEN.md").write_text(
                "---\n"
                "testament: OT\n"
                "book_code: GEN\n"
                "book_name: Genesis\n"
                "canon_position: 1\n"
                "---\n"
                "[[GEN.1:1]] In the beginning\n"
                "not a verse\n"
                "[[GEN.1:2]] And the earth\n",
                encoding="utf-8",
            )

            manifest = scripture_extraction.extract_scripture(root)

            output = root / scripture_extraction.SCRIPTURE_OUTPUT
            self.assertEqual(output.read_text(encoding="utf-8").count("\n"), 2)
            self.assertEqual(manifest["artifact"], "scripture_manifest")
            self.assertEqual(manifest["source"], "sources/scripture/osb_markdown")
            self.assertEqual(manifest["output"], "corpus/scripture/verses.jsonl")
            self.assertEqual(manifest["book_count"], 1)
            self.assertEqual(manifest["verse_count"], 2)
            first = json.loads(output.read_text(encoding="utf-8").splitlines()[0])
            self.assertEqual(first["source_file"], "sources/scripture/osb_markdown/OT/01_GEN.md")
            self.assertEqual(first["canon_position"], 1)
            written = json.loads((root / scripture_extraction.SCRIPTURE_MANIFEST).read_text(encoding="utf-8"))
            self.assertEqual(written, manifest)

    def test_extract_scripture_rejects_duplicate_anchors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / scripture_extraction.SCRIPTURE_SOURCE
            source.mkdir(parents=True)
            (source / "GEN.md").write_text(
                "[[GEN.1:1]] first\n[[GEN.1:1]] duplicate\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "duplicate anchors"):
                scripture_extraction.extract_scripture(root)


class FakePdf:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.text_calls: list[tuple[int, int]] = []
        self.render_calls: list[tuple[int, int, int]] = []

    def extract_text(self, start: int, end: int) -> str:
        self.text_calls.append((start, end))
        return f"  pages {start}-{end}\\n"

    def render_pages(self, start: int, end: int, pages_dir: str | Path, dpi: int) -> list[str]:
        self.render_calls.append((start, end, dpi))
        pages_path = Path(pages_dir)
        pages_path.mkdir(parents=True, exist_ok=True)
        rendered = []
        for page in range(start, end + 1):
            image = pages_path / f"page-{page:03d}.png"
            image.write_bytes(b"png")
            rendered.append(image.relative_to(self.root).as_posix())
        return rendered


class PageauExtractionTests(unittest.TestCase):
    def make_pageau_root(self) -> tuple[tempfile.TemporaryDirectory[str], Path]:
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        pdf = root / pageau_extraction.PAGEAU_PDF
        pdf.parent.mkdir(parents=True)
        pdf.write_bytes(b"source-private-test-pdf")
        boundaries = root / pageau_extraction.PAGEAU_BOUNDARIES
        boundaries.write_text(
            json.dumps(
                {
                    "chapters": [
                        {"ch": 0, "title": "Introduction", "start_page": 1, "end_page": 1},
                        {"ch": 1, "title": "Chapter One", "start_page": 2, "end_page": 3},
                    ]
                }
            ),
            encoding="utf-8",
        )
        return tmp, root

    def test_extract_pageau_writes_packages_and_top_manifest(self) -> None:
        tmp, root = self.make_pageau_root()
        with tmp:
            fake = FakePdf(root)
            manifest = pageau_extraction.extract_pageau(root, render_pages=True, dpi=120, pdf=fake)

            self.assertEqual(fake.text_calls, [(1, 1), (2, 3)])
            self.assertEqual(fake.render_calls, [(1, 1, 120), (2, 3, 120)])
            self.assertEqual(manifest["artifact"], "pageau_manifest")
            self.assertEqual(manifest["source_pdf"], "sources/pageau/language-of-creation.pdf")
            self.assertEqual(manifest["chapter_boundaries"], "sources/pageau/chapter_boundaries.json")
            self.assertEqual(manifest["package_count"], 2)
            self.assertTrue(manifest["rendered_pages"])
            self.assertEqual(manifest["dpi"], 120)
            intro_package = json.loads(
                (root / "corpus/pageau/chapters/intro/manifest.json").read_text(encoding="utf-8")
            )
            self.assertEqual(intro_package["interpretation_status"], "not_started_neutral_extraction_only")
            self.assertEqual(intro_package["text_path"], "corpus/pageau/chapters/intro/text.md")
            self.assertEqual(intro_package["page_images"], ["corpus/pageau/chapters/intro/pages/page-001.png"])
            written = json.loads((root / pageau_extraction.PAGEAU_MANIFEST).read_text(encoding="utf-8"))
            self.assertEqual(written, manifest)

    def test_extract_pageau_missing_pdf_preserves_cli_error_text(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / pageau_extraction.PAGEAU_BOUNDARIES).parent.mkdir(parents=True)
            (root / pageau_extraction.PAGEAU_BOUNDARIES).write_text('{"chapters":[]}', encoding="utf-8")

            with self.assertRaisesRegex(FileNotFoundError, "missing PDF:"):
                pageau_extraction.extract_pageau(root)


if __name__ == "__main__":
    unittest.main()
