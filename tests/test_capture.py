from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from loc_core import capture


class CaptureGateTests(unittest.TestCase):
    def write_seed_and_manifest(self, root: Path) -> None:
        (root / "schemas").mkdir(parents=True)
        (root / "schemas/loose_capture.seed.yaml").write_text(
            "artifact: loose_capture_seed\n"
            "status: provisional_not_schema\n"
            "warning: Do not force chapters into these fields. Use only as capture scaffolding.\n"
            "fields:\n"
            "  chapter:\n"
            "  source_observations:\n"
            "  concrete_examples:\n"
            "  transformations_noticed:\n"
            "  symbolic_fields_noticed:\n"
            "  new_primitives_noticed:\n"
            "  agent_perceptual_shift:\n"
            "  open_questions:\n"
            "  anti_overreach_notes:\n"
            "  next_chapter_dependencies:\n",
            encoding="utf-8",
        )
        (root / "corpus/manifests").mkdir(parents=True)
        (root / "corpus/manifests/pageau_manifest.json").write_text(
            json.dumps(
                {
                    "artifact": "pageau_manifest",
                    "chapters": [
                        {
                            "chapter_number": 1,
                            "chapter_slug": "ch001",
                            "title": "Chapter One",
                            "start_page": 9,
                            "end_page": 13,
                            "page_count": 5,
                            "char_count": 100,
                            "text_sha256": "abc",
                        },
                        {
                            "chapter_number": 2,
                            "chapter_slug": "ch002",
                            "title": "Chapter Two",
                            "start_page": 14,
                            "end_page": 18,
                            "page_count": 5,
                            "char_count": 100,
                            "text_sha256": "def",
                        }
                    ],
                }
            ),
            encoding="utf-8",
        )

    def write_pipeline_json(self, root: Path, *, status: str = "passed", equivalence: str = "passed") -> Path:
        pipeline_json = root / ".omx/ultragoal/pipeline.json"
        pipeline_json.parent.mkdir(parents=True, exist_ok=True)
        pipeline_json.write_text(
            json.dumps(
                {
                    "artifact": "phase1_pipeline",
                    "status": status,
                    "validation": {"status": "passed"},
                    "equivalence": {"status": equivalence, "before_count": 451, "after_count": 451},
                }
            ),
            encoding="utf-8",
        )
        return pipeline_json

    def write_council_synthesis(self, root: Path, chapter_slug: str = "ch001") -> Path:
        path = root / "wiki" / "sources" / f"council-synthesis-{chapter_slug}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        chapter = int(chapter_slug.removeprefix("ch"))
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
            "- Scribe completed synthesis.\n\n"
            "## Convergences\n\n"
            "- Scribe completed synthesis.\n",
            encoding="utf-8",
        )
        return path

    def test_capture_requires_explicit_successful_equivalence_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_seed_and_manifest(root)

            with self.assertRaisesRegex(capture.CaptureGateError, "capture gate missing"):
                capture.scaffold_capture(1, root)

            failing = self.write_pipeline_json(root, equivalence="skipped")
            with self.assertRaisesRegex(capture.CaptureGateError, "equivalence status is not passed"):
                capture.create_gate_from_pipeline_result(failing, root)

            passing = self.write_pipeline_json(root)
            gate = capture.create_gate_from_pipeline_result(passing, root)
            self.assertEqual(gate["status"], "passed")
            self.assertEqual(capture.require_gate(root)["equivalence_status"], "passed")

    def test_scaffold_writes_empty_provisional_capture_fields_only_after_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_seed_and_manifest(root)
            capture.create_gate_from_pipeline_result(self.write_pipeline_json(root), root)

            result = capture.scaffold_capture(1, root)

            self.assertEqual(result["status"], "written")
            path = root / result["path"]
            payload = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(payload["artifact"], "loose_capture")
            self.assertEqual(payload["status"], "empty_scaffold")
            self.assertEqual(payload["chapter"], 1)
            self.assertEqual(payload["chapter_slug"], "ch001")
            self.assertEqual(payload["source_observations"], [])
            self.assertEqual(payload["symbolic_fields_noticed"], [])
            validation = capture.validate_capture_file(result["path"], root)
            self.assertEqual(validation["status"], "passed")

    def test_validate_rejects_prior_schema_keys_without_hardening_extra_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_seed_and_manifest(root)
            payload = {
                "artifact": "loose_capture",
                "seed_status": "provisional_not_schema",
                "chapter": 1,
                "source_observations": [],
                "concrete_examples": [],
                "transformations_noticed": [],
                "symbolic_fields_noticed": [],
                "new_primitives_noticed": [],
                "agent_perceptual_shift": "",
                "open_questions": [],
                "anti_overreach_notes": [],
                "next_chapter_dependencies": [],
                "extra_loose_note": "allowed",
                "polarity": "forbidden",
            }

            errors = capture.validate_capture_payload(payload, root)

            self.assertIn("capture contains forbidden prior-schema key: polarity", errors)
            self.assertNotIn("extra_loose_note", "\n".join(errors))

    def test_scaffold_enforces_strict_sequential_reading_from_chapter_one(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_seed_and_manifest(root)
            capture.create_gate_from_pipeline_result(self.write_pipeline_json(root), root)

            with self.assertRaisesRegex(capture.CaptureGateError, "starts at Pageau chapter 1"):
                capture.scaffold_capture(0, root, dry_run=True)

            with self.assertRaisesRegex(capture.CaptureGateError, "requires chapter 1 council synthesis or valid capture before chapter 2"):
                capture.scaffold_capture(2, root, dry_run=True)

            capture.scaffold_capture(1, root)
            result = capture.scaffold_capture(2, root, dry_run=True)
            self.assertEqual(result["status"], "dry_run")
            self.assertEqual(result["capture"]["chapter"], 2)

    def test_prior_council_synthesis_unblocks_next_chapter_capture_scaffold(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_seed_and_manifest(root)
            capture.create_gate_from_pipeline_result(self.write_pipeline_json(root), root)
            self.write_council_synthesis(root, "ch001")

            result = capture.scaffold_capture(2, root, dry_run=True)

            self.assertEqual(result["status"], "dry_run")
            self.assertEqual(result["capture"]["chapter"], 2)
            self.assertEqual(
                capture.council_synthesis_path_for("ch001", root).relative_to(root).as_posix(),
                "wiki/sources/council-synthesis-ch001.md",
            )

    def test_empty_or_scaffold_council_synthesis_does_not_unlock_progression(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_seed_and_manifest(root)
            capture.create_gate_from_pipeline_result(self.write_pipeline_json(root), root)
            path = capture.council_synthesis_path_for("ch001", root)
            path.parent.mkdir(parents=True)
            path.write_text("", encoding="utf-8")

            self.assertFalse(capture.council_synthesis_exists_for("ch001", root))
            with self.assertRaisesRegex(capture.CaptureGateError, "requires chapter 1 council synthesis or valid capture"):
                capture.scaffold_capture(2, root, dry_run=True)

            path.write_text(
                "---\n"
                "type: source\n"
                "---\n\n"
                "# Council Synthesis — Chapter 1\n\n"
                "**Kind:** council-synthesis\n\n"
                "Status: provisional_council_synthesis\n\n"
                "## Source journals\n\n"
                "- Codex: `agent_wikis/codex/ch001-first-pass.md`\n\n"
                "## Key movement\n\n"
                "- [User-designated scribe: summarize later.]\n",
                encoding="utf-8",
            )

            validation = capture.validate_council_synthesis_file(path, root)
            self.assertEqual(validation["status"], "failed")
            self.assertIn("scaffold placeholders", "\n".join(validation["errors"]))
            with self.assertRaisesRegex(capture.CaptureGateError, "requires chapter 1 council synthesis or valid capture"):
                capture.scaffold_capture(2, root, dry_run=True)

    def test_valid_synthesis_does_not_hide_corrupt_prior_capture(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_seed_and_manifest(root)
            capture.create_gate_from_pipeline_result(self.write_pipeline_json(root), root)
            self.write_council_synthesis(root, "ch001")
            corrupt_capture = root / "captures/pageau/loose/ch001.json"
            corrupt_capture.parent.mkdir(parents=True)
            corrupt_capture.write_text(json.dumps({"artifact": "loose_capture"}), encoding="utf-8")

            with self.assertRaisesRegex(capture.CaptureGateError, "previous capture must validate"):
                capture.scaffold_capture(2, root, dry_run=True)

    def test_validate_file_requires_gate_like_other_capture_commands(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_seed_and_manifest(root)
            capture_file = root / "captures/pageau/loose/ch001.json"
            capture_file.parent.mkdir(parents=True)
            capture_file.write_text(
                json.dumps(
                    {
                        "artifact": "loose_capture",
                        "seed_status": "provisional_not_schema",
                        "chapter": 1,
                        "source_observations": [],
                        "concrete_examples": [],
                        "transformations_noticed": [],
                        "symbolic_fields_noticed": [],
                        "new_primitives_noticed": [],
                        "agent_perceptual_shift": "",
                        "open_questions": [],
                        "anti_overreach_notes": [],
                        "next_chapter_dependencies": [],
                    }
                ),
                encoding="utf-8",
            )

            with self.assertRaisesRegex(capture.CaptureGateError, "capture gate missing"):
                capture.validate_capture_file(capture_file.relative_to(root), root)

            capture.create_gate_from_pipeline_result(self.write_pipeline_json(root), root)
            result = capture.validate_capture_file(capture_file.relative_to(root), root)
            self.assertEqual(result["status"], "passed")

    def test_normal_pipeline_and_extractors_do_not_import_capture(self) -> None:
        root = Path(__file__).resolve().parents[1]
        normal_paths = [
            root / "loc_core/pipeline.py",
            root / "loc_core/scripture_extraction.py",
            root / "loc_core/pageau_extraction.py",
            root / "tools/run_phase1.py",
            root / "tools/extract_scripture.py",
            root / "tools/extract_pageau.py",
        ]
        for path in normal_paths:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("loc_core.capture", text, path)
            self.assertNotIn("tools/capture", text, path)


if __name__ == "__main__":
    unittest.main()
