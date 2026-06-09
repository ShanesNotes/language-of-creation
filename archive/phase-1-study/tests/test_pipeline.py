from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from loc_core import pipeline


class PipelineSnapshotTests(unittest.TestCase):
    def test_snapshot_comparison_detects_changed_missing_and_extra_artifacts(self) -> None:
        before = {"corpus/manifests/pageau_manifest.json": "old", "corpus/pageau/chapters/ch001/text.md": "same"}
        after = {"corpus/pageau/chapters/ch001/text.md": "same", "corpus/pageau/chapters/ch002/text.md": "new"}

        result = pipeline.compare_snapshots(before, after)

        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["changed"], [])
        self.assertEqual(result["missing"], ["corpus/manifests/pageau_manifest.json"])
        self.assertEqual(result["extra"], ["corpus/pageau/chapters/ch002/text.md"])

    def test_generated_snapshot_hashes_artifacts_beyond_top_level_counts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            chapter = root / "corpus/pageau/chapters/ch001"
            chapter.mkdir(parents=True)
            (root / "corpus/manifests").mkdir(parents=True)
            (root / "corpus/manifests/pageau_manifest.json").write_text("{}", encoding="utf-8")
            (chapter / "manifest.json").write_text("{}", encoding="utf-8")
            (chapter / "text.md").write_text("chapter text", encoding="utf-8")

            snapshot = pipeline.generated_artifact_snapshot(root)

            self.assertEqual(
                sorted(snapshot),
                [
                    "corpus/manifests/pageau_manifest.json",
                    "corpus/pageau/chapters/ch001/manifest.json",
                    "corpus/pageau/chapters/ch001/text.md",
                ],
            )


class PipelineRunTests(unittest.TestCase):
    def test_run_phase1_orders_import_custody_extraction_validation_and_equivalence(self) -> None:
        calls: list[str] = []
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "corpus/manifests").mkdir(parents=True)
            (root / "corpus/scripture").mkdir(parents=True)
            (root / "corpus/manifests/scripture_manifest.json").write_text("scripture", encoding="utf-8")
            (root / "corpus/manifests/pageau_manifest.json").write_text("pageau", encoding="utf-8")
            (root / "corpus/scripture/verses.jsonl").write_text("verse\n", encoding="utf-8")

            def fake_import() -> dict[str, object]:
                calls.append("import")
                return {"imported": ["fake"]}

            def fake_custody(_root: Path) -> list[str]:
                calls.append("custody")
                return []

            def fake_scripture(_root: Path) -> dict[str, object]:
                calls.append("scripture")
                return {"book_count": 1, "verse_count": 1, "sha256": "same"}

            def fake_pageau(_root: Path, *, render_pages: bool, dpi: int) -> dict[str, object]:
                calls.append(f"pageau:{render_pages}:{dpi}")
                return {"package_count": 1, "rendered_pages": render_pages, "dpi": dpi}

            def fake_validation(_root: Path) -> dict[str, object]:
                calls.append("validation")
                return {"artifact": "phase1_validation", "status": "passed", "errors": []}

            with (
                mock.patch.object(pipeline, "check_import_model", side_effect=fake_import),
                mock.patch.object(pipeline, "run_custody_gate", side_effect=fake_custody),
                mock.patch.object(pipeline, "extract_scripture", side_effect=fake_scripture),
                mock.patch.object(pipeline, "extract_pageau", side_effect=fake_pageau),
                mock.patch.object(pipeline, "run_validation", side_effect=fake_validation),
            ):
                result = pipeline.run_phase1(root, render_pages=True, dpi=120)

        self.assertEqual(result["status"], "passed")
        self.assertEqual(calls, ["import", "custody", "scripture", "pageau:True:120", "validation"])
        self.assertEqual(result["equivalence"]["status"], "passed")
        self.assertEqual([step["name"] for step in result["steps"]], [
            "import_model",
            "custody_gate",
            "extract_scripture",
            "extract_pageau",
            "validate_phase1",
            "output_equivalence",
        ])


    def test_loc_core_pipeline_does_not_import_tool_wrapper_modules(self) -> None:
        source = Path(pipeline.__file__).read_text(encoding="utf-8")

        self.assertNotIn("from tools", source)
        self.assertNotIn("tools.validate_phase1", source)
        self.assertEqual(pipeline.validate_phase1.__module__, "loc_core.validation")

    def test_run_phase1_reports_structured_custody_failure_hint(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with (
                mock.patch.object(pipeline, "check_import_model", return_value={"imported": []}),
                mock.patch.object(pipeline, "run_custody_gate", return_value=["source-private path not gitignored: x"]),
            ):
                result = pipeline.run_phase1(root)

        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["steps"][-1]["name"], "custody_gate")
        self.assertIn("hint", result["steps"][-1])
        self.assertIn("source-private path not gitignored: x", result["errors"])


if __name__ == "__main__":
    unittest.main()
