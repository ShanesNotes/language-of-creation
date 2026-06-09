from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from loc_core import manifests

ROOT = Path(__file__).resolve().parents[1]


class LocCoreManifestTests(unittest.TestCase):
    def test_load_json_preserves_committed_manifest_shape(self) -> None:
        scripture = manifests.load_json(ROOT / "corpus/manifests/scripture_manifest.json")
        pageau = manifests.load_json(ROOT / "corpus/manifests/pageau_manifest.json")
        chapter = manifests.load_json(ROOT / "corpus/pageau/chapters/ch001/manifest.json")

        self.assertEqual(manifests.validate_scripture_manifest_shape(scripture), [])
        self.assertEqual(manifests.validate_pageau_manifest_shape(pageau), [])
        self.assertEqual(scripture["artifact"], "scripture_manifest")
        self.assertEqual(scripture["book_count"], 76)
        self.assertEqual(scripture["verse_count"], 35996)
        self.assertEqual(pageau["artifact"], "pageau_manifest")
        self.assertEqual(pageau["package_count"], 85)
        self.assertEqual(sum(item["page_count"] for item in pageau["chapters"]), 278)
        self.assertEqual(chapter["artifact"], "pageau_chapter_package")
        self.assertEqual(chapter["interpretation_status"], "not_started_neutral_extraction_only")

    def test_sha256_matches_preflight_fixture_hashes(self) -> None:
        fixture = manifests.load_json(ROOT / "tests/fixtures/g001/preflight_evidence.json")
        for section in ("scripture", "pageau", "chapter_boundaries"):
            with self.subTest(section=section):
                evidence = fixture["top_manifests"][section]
                self.assertEqual(manifests.sha256_file(ROOT / evidence["path"]), evidence["file_sha256"])

    def test_write_json_is_stable_utf8_pretty_json_with_trailing_newline(self) -> None:
        data = {"artifact": "probe", "title": "Δοκιμή", "items": [2, 1]}
        with tempfile.TemporaryDirectory() as tmp_name:
            path = Path(tmp_name) / "nested" / "manifest.json"
            manifests.write_json(path, data)
            self.assertEqual(
                path.read_text(encoding="utf-8"),
                json.dumps(data, indent=2, ensure_ascii=False) + "\n",
            )
            self.assertEqual(manifests.load_json(path), data)

    def test_load_json_reports_malformed_and_non_object_inputs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_name:
            tmp = Path(tmp_name)
            malformed = tmp / "bad.json"
            malformed.write_text('{"artifact": ', encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                manifests.load_json(malformed)

            non_object = tmp / "list.json"
            non_object.write_text("[]", encoding="utf-8")
            with self.assertRaises(manifests.ManifestValidationError) as shape_error:
                manifests.load_json(non_object)
            self.assertIn("JSON object", str(shape_error.exception))

    def test_load_manifest_reports_missing_required_keys(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_name:
            root = Path(tmp_name)
            rel_path = "manifest.json"
            (root / rel_path).write_text('{"artifact": "probe"}', encoding="utf-8")
            with self.assertRaises(manifests.ManifestValidationError) as error:
                manifests.load_manifest(root, rel_path, required_keys=("artifact", "text_sha256"))
        self.assertIn("missing keys: text_sha256", str(error.exception))

    def test_shape_helpers_report_wrong_artifact_and_types(self) -> None:
        self.assertIn(
            "scripture manifest artifact must be scripture_manifest",
            manifests.validate_scripture_manifest_shape({"artifact": "wrong", "book_count": 76, "verse_count": 35996}),
        )
        pageau_errors = manifests.validate_pageau_manifest_shape({"artifact": "wrong", "package_count": "85", "chapters": {}})
        self.assertIn("pageau manifest artifact must be pageau_manifest", pageau_errors)
        self.assertIn("pageau manifest field must be an integer: package_count", pageau_errors)
        self.assertIn("pageau manifest field must be a list: chapters", pageau_errors)


if __name__ == "__main__":
    unittest.main()
