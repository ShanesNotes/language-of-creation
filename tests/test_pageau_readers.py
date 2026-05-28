from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from loc_core import pageau_readers


class PageauReaderTests(unittest.TestCase):
    def package(self, root: Path, *, chapter: int = 1, start: int = 9, end: int = 10) -> dict[str, object]:
        slug = "intro" if chapter == 0 else f"ch{chapter:03d}"
        chapter_dir = root / "corpus/pageau/chapters" / slug
        chapter_dir.mkdir(parents=True)
        text_path = chapter_dir / "text.md"
        text_path.write_text(
            "CHAPTER 1\n"
            "\n"
            "Page nine body\n"
            "\n"
            "                                   9\n"
            "\n"
            "Page ten body\n",
            encoding="utf-8",
        )
        package = {
            "artifact": "pageau_chapter_package",
            "chapter_number": chapter,
            "chapter_slug": slug,
            "title": "Reader Test",
            "start_page": start,
            "end_page": end,
            "page_count": end - start + 1,
            "text_path": text_path.relative_to(root).as_posix(),
            "text_sha256": "synthetic",
            "char_count": text_path.stat().st_size,
            "page_images": [
                f"corpus/pageau/chapters/{slug}/pages/page-{page:03d}.png" for page in range(start, end + 1)
            ],
            "interpretation_status": "not_started_neutral_extraction_only",
        }
        (chapter_dir / "manifest.json").write_text(json.dumps(package), encoding="utf-8")
        return package

    def test_split_page_text_accepts_missing_final_footer_only(self) -> None:
        text = "First page\n 9\n\nSecond page without final footer\n"

        slices = pageau_readers.split_page_text(text, start_page=9, end_page=10)

        self.assertEqual([page.text for page in slices], ["First page", "Second page without final footer"])
        self.assertEqual([(page.start_line, page.end_line) for page in slices], [(1, 1), (4, 4)])
        with self.assertRaisesRegex(ValueError, "missing non-final page footer markers"):
            pageau_readers.split_page_text("First page\n\nSecond page\n 10\n", start_page=9, end_page=10)

    def test_render_reader_interleaves_text_images_and_pending_visual_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            package = self.package(root)
            text = (root / str(package["text_path"])).read_text(encoding="utf-8")

            reader = pageau_readers.render_reader(package, text)

        self.assertIn("artifact: pageau_chapter_reader", reader)
        self.assertIn("source_private: true", reader)
        self.assertIn("## Page 9", reader)
        self.assertIn("![Page 9](pages/page-009.png)", reader)
        self.assertIn("```pageau-text\nCHAPTER 1\n\nPage nine body\n```", reader)
        self.assertIn("## Page 10", reader)
        self.assertIn("![Page 10](pages/page-010.png)", reader)
        self.assertIn("status: pending_visual_review", reader)
        self.assertIn("visible_structure: []", reader)
        self.assertNotIn("instruction:", reader)
        self.assertNotIn("\n                                   9\n", reader)

    def test_prepare_pageau_readers_is_idempotent_without_force(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.package(root)
            reader_path = root / "corpus/pageau/chapters/ch001/reader.md"

            first = pageau_readers.prepare_pageau_readers(root)
            reader_path.write_text(reader_path.read_text(encoding="utf-8") + "\nCOMPLETED_TRANSCRIPT\n", encoding="utf-8")
            second = pageau_readers.prepare_pageau_readers(root)
            preserved = reader_path.read_text(encoding="utf-8")
            forced = pageau_readers.prepare_pageau_readers(root, force=True)
            overwritten = reader_path.read_text(encoding="utf-8")

        self.assertEqual([result.status for result in first], ["written"])
        self.assertEqual([result.status for result in second], ["skipped_existing"])
        self.assertIn("COMPLETED_TRANSCRIPT", preserved)
        self.assertEqual([result.status for result in forced], ["written"])
        self.assertNotIn("COMPLETED_TRANSCRIPT", overwritten)

    def test_prepare_one_chapter_dry_run_does_not_write_reader(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.package(root)

            results = pageau_readers.prepare_pageau_readers(root, chapter=1, dry_run=True)

            self.assertEqual([result.status for result in results], ["would_write"])
            self.assertFalse((root / "corpus/pageau/chapters/ch001/reader.md").exists())

    def test_validate_reader_rejects_source_layer_prompts_and_interpretation(self) -> None:
        reader = (
            "---\n"
            "artifact: pageau_chapter_reader\n"
            "source_private: true\n"
            "interpretation_status: neutral_reader_only\n"
            "---\n\n"
            "```neutral-visual-transcript\n"
            "status: complete_neutral_visual_transcript\n"
            "instruction: interpret this\n"
            "visible_structure:\n"
            "  - This represents a symbolic meaning.\n"
            "```\n"
        )

        errors, pending = pageau_readers.validate_reader_text(reader)

        self.assertEqual(pending, 0)
        joined = "\n".join(errors)
        self.assertIn("forbidden source-layer marker: instruction:", joined)
        self.assertIn("interpretive phrase: this represents", joined)
        self.assertIn("interpretive phrase: symbolic meaning", joined)

    def test_validate_pageau_readers_reports_pending_until_stage_two_completion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.package(root)
            pageau_readers.prepare_pageau_readers(root)

            permissive = pageau_readers.validate_pageau_readers(root, chapter=1)
            strict = pageau_readers.validate_pageau_readers(root, chapter=1, require_complete=True)

            reader_path = root / "corpus/pageau/chapters/ch001/reader.md"
            completed = reader_path.read_text(encoding="utf-8").replace(
                "status: pending_visual_review\nvisible_structure: []",
                "status: no_diagram_noted\nvisible_structure: []",
            )
            reader_path.write_text(completed, encoding="utf-8")
            strict_after_prep = pageau_readers.validate_pageau_readers(root, chapter=1, require_complete=True)

        self.assertEqual(permissive[0].status, "passed")
        self.assertEqual(permissive[0].pending_visual_transcripts, 2)
        self.assertEqual(strict[0].status, "failed")
        self.assertIn("pending visual transcripts", "\n".join(strict[0].errors))
        self.assertEqual(strict_after_prep[0].status, "passed")


if __name__ == "__main__":
    unittest.main()
