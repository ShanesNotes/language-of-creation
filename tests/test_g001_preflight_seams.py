from __future__ import annotations

import unittest
from pathlib import Path

from loc_core import contracts, manifests
from tools import g001_preflight

ROOT = Path(__file__).resolve().parents[1]


class G001PreflightSeamTests(unittest.TestCase):
    def test_preflight_uses_shared_contract_values(self) -> None:
        self.assertEqual(g001_preflight.REQUIRED_IGNORED_PATHS, contracts.REQUIRED_IGNORED_PATHS)
        self.assertEqual(g001_preflight.FORBIDDEN_OLD_ARTIFACT_NAMES, contracts.FORBIDDEN_OLD_ARTIFACT_NAMES)

    def test_preflight_manifest_helpers_match_shared_manifest_helpers(self) -> None:
        for rel_path in (
            "corpus/manifests/scripture_manifest.json",
            "corpus/manifests/pageau_manifest.json",
            "sources/pageau/chapter_boundaries.json",
        ):
            with self.subTest(rel_path=rel_path):
                self.assertEqual(g001_preflight.json_load(ROOT, rel_path), manifests.load_json(ROOT / rel_path))
                self.assertEqual(g001_preflight.sha256(ROOT / rel_path), manifests.sha256_file(ROOT / rel_path))


if __name__ == "__main__":
    unittest.main()
