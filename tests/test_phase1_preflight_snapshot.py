from __future__ import annotations

import hashlib
import json
import re
import subprocess
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "tests/fixtures/phase1_preflight_snapshot.json"
CHAPTER_KEYS = {
    "artifact",
    "chapter_number",
    "chapter_slug",
    "title",
    "start_page",
    "end_page",
    "page_count",
    "text_path",
    "text_sha256",
    "char_count",
    "page_images",
    "interpretation_status",
}
SUMMARY_KEYS = {
    "chapter_number",
    "chapter_slug",
    "title",
    "start_page",
    "end_page",
    "page_count",
    "char_count",
    "text_sha256",
}


def load_json(rel_path: str) -> dict[str, object]:
    return json.loads((ROOT / rel_path).read_text(encoding="utf-8"))


def file_sha256(rel_path: str) -> str:
    return hashlib.sha256((ROOT / rel_path).read_bytes()).hexdigest()


class Phase1PreflightSnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))

    def test_committed_manifest_hashes_match_pre_refactor_snapshot(self) -> None:
        snapshot = self.snapshot
        self.assertTrue(snapshot["source_private_content_included"])
        scripture = load_json(snapshot["manifests"]["scripture"]["path"])
        pageau = load_json(snapshot["manifests"]["pageau"]["path"])

        self.assertEqual(file_sha256(snapshot["manifests"]["scripture"]["path"]), snapshot["manifests"]["scripture"]["file_sha256"])
        self.assertEqual(file_sha256(snapshot["manifests"]["pageau"]["path"]), snapshot["manifests"]["pageau"]["file_sha256"])
        self.assertEqual(scripture["book_count"], snapshot["manifests"]["scripture"]["book_count"])
        self.assertEqual(scripture["verse_count"], snapshot["manifests"]["scripture"]["verse_count"])
        self.assertEqual(scripture["sha256"], snapshot["manifests"]["scripture"]["output_sha256"])
        self.assertEqual(pageau["source_pdf_sha256"], snapshot["manifests"]["pageau"]["source_pdf_sha256"])
        self.assertEqual(pageau["package_count"], snapshot["manifests"]["pageau"]["package_count"])
        self.assertEqual(sum(chapter["page_count"] for chapter in pageau["chapters"]), snapshot["manifests"]["pageau"]["total_page_images"])

    def test_pageau_chapter_manifest_shape_and_boundary_coverage(self) -> None:
        pageau = load_json("corpus/manifests/pageau_manifest.json")
        boundaries = load_json("sources/pageau/chapter_boundaries.json")
        summary = self.snapshot["chapter_boundary_summary"]

        self.assertEqual(file_sha256(summary["path"]), summary["file_sha256"])
        self.assertEqual(pageau["package_count"], 85)
        self.assertEqual(len(pageau["chapters"]), 85)
        self.assertEqual(len(boundaries["chapters"]), summary["chapter_count"])
        self.assertEqual(boundaries["total_pages"], summary["total_pages"])
        self.assertEqual(boundaries["pdfinfo_pages"], summary["pdfinfo_pages"])
        self.assertEqual(boundaries["total_pages_prior_manifest"], summary["total_pages_prior_manifest"])
        self.assertLessEqual(boundaries["chapters"][-1]["end_page"], boundaries["pdfinfo_pages"])
        self.assertEqual(boundaries["chapters"][-1]["prior_end_page"], summary["last_chapter"]["prior_end_page"])

        chapter_manifests = sorted((ROOT / "corpus/pageau/chapters").glob("*/manifest.json"))
        self.assertEqual(len(chapter_manifests), 85)
        for chapter in pageau["chapters"]:
            self.assertEqual(set(chapter), SUMMARY_KEYS)
            package = load_json(f"corpus/pageau/chapters/{chapter['chapter_slug']}/manifest.json")
            self.assertEqual(set(package), CHAPTER_KEYS)
            self.assertEqual(package["artifact"], "pageau_chapter_package")
            self.assertEqual(package["interpretation_status"], "not_started_neutral_extraction_only")
            self.assertEqual(package["chapter_number"], chapter["chapter_number"])
            self.assertEqual(package["chapter_slug"], chapter["chapter_slug"])
            self.assertEqual(package["text_sha256"], chapter["text_sha256"])
            self.assertEqual(package["page_count"], chapter["page_count"])

    def test_representative_chapter_hashes_and_page_image_pattern_are_locked(self) -> None:
        samples = self.snapshot["chapter_manifest_samples"]
        for sample in samples.values():
            package = load_json(sample["path"])
            self.assertEqual(file_sha256(sample["path"]), sample["file_sha256"])
            for key in ("chapter_number", "chapter_slug", "title", "start_page", "end_page", "page_count", "text_sha256", "char_count", "interpretation_status"):
                self.assertEqual(package[key], sample[key])

        ch001 = load_json(samples["ch001"]["path"])
        pattern = re.compile(self.snapshot["page_image_manifest_pattern"]["regex"])
        basenames = [Path(path).name for path in ch001["page_images"]]
        self.assertEqual(basenames, self.snapshot["page_image_manifest_pattern"]["sample_basenames"])
        self.assertTrue(all(pattern.fullmatch(name) for name in basenames))
        self.assertNotIn("page-9.png", basenames)

    def test_source_custody_and_forbidden_artifact_names_remain_enforced(self) -> None:
        self.assertEqual(self.snapshot["custody_policy"], "source-private-artifact-versioned")
        tracked = set(subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines())
        for rel_path in self.snapshot["source_private_custody_probe_paths"]:
            with self.subTest(rel_path=rel_path):
                self.assertTrue((ROOT / rel_path).exists(), f"missing custody path: {rel_path}")
                self.assertIn(rel_path, tracked, f"custody path not tracked: {rel_path}")

        forbidden = set(self.snapshot["forbidden_old_artifact_names"])
        tracked = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
        untracked = subprocess.check_output(["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT, text=True).splitlines()
        for rel_path in tracked + untracked:
            self.assertNotIn(Path(rel_path).name, forbidden)

    def test_project_dependency_boundary_is_empty(self) -> None:
        pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(pyproject["project"].get("dependencies"), [])
        self.assertTrue(self.snapshot["equivalence_contract"]["compare_manifest_file_sha256"])
        self.assertTrue(self.snapshot["equivalence_contract"]["compare_generated_output_sha256"])
        self.assertTrue(self.snapshot["equivalence_contract"]["compare_representative_chapter_manifest_sha256"])


if __name__ == "__main__":
    unittest.main()
