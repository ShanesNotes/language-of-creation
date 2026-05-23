from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from loc_core import paths

ROOT = Path(__file__).resolve().parents[1]


class LocCorePathsTests(unittest.TestCase):
    def test_find_repo_root_points_at_project_root(self) -> None:
        self.assertEqual(paths.find_repo_root(ROOT / "tests"), ROOT)
        self.assertEqual((paths.PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8").splitlines()[0], "[project]")

    def test_resolve_inside_root_accepts_relative_paths_only_inside_root(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_name:
            root = Path(tmp_name)
            resolved = paths.resolve_inside_root(root, "corpus/manifests/scripture_manifest.json")
            self.assertEqual(resolved, root.resolve() / "corpus/manifests/scripture_manifest.json")
            self.assertEqual(paths.relative_to_root(resolved, root), "corpus/manifests/scripture_manifest.json")
            with self.assertRaises(ValueError):
                paths.resolve_inside_root(root, "../escape.txt")
            with self.assertRaises(ValueError):
                paths.relative_to_root(root.parent / "escape.txt", root)

    def test_as_relative_path_rejects_absolute_and_parent_escape_inputs(self) -> None:
        self.assertEqual(paths.as_relative_path("docs/agent_contract.yaml"), Path("docs/agent_contract.yaml"))
        with self.assertRaises(ValueError):
            paths.as_relative_path(Path.cwd() / "absolute.txt")
        with self.assertRaises(ValueError):
            paths.as_relative_path("nested/../escape.txt")


if __name__ == "__main__":
    unittest.main()
