import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXPORTER = ROOT / "tools" / "export_lectionary.py"
TRANSFIGURATION = "bc369c471f4375ef8c6ab57bb01bde7498cde7c9d07a435614502415585a9426"
ORDINARY_DAY = "b90a79dbd71d6139461bf59bd9f6146d0f58a6045029ce7fd22398e4967e2337"


def lectionary_root() -> Path:
    configured = os.environ.get("LECTIONARY_ROOT")
    candidates = [
        Path(configured) if configured else None,
        ROOT.parent / ROOT.name.removesuffix("loc"),
        ROOT.parent / "lectionary",
        Path("/home/ark/lectionary"),
    ]
    for candidate in candidates:
        if candidate and (candidate / "content/tools/symbolic-guard.mjs").is_file():
            return candidate
    raise AssertionError("lectionary worktree with symbolic-guard.mjs not found")


def tree_bytes(root: Path) -> dict[str, bytes]:
    return {
        str(path.relative_to(root)): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


class LectionaryExportTests(unittest.TestCase):
    def test_export_is_deterministic_and_reproduces_frozen_signatures(self) -> None:
        with tempfile.TemporaryDirectory() as first_temp, tempfile.TemporaryDirectory() as second_temp:
            first = Path(first_temp) / "symbolic"
            second = Path(second_temp) / "symbolic"
            command = [sys.executable, str(EXPORTER), "--lectionary-root", str(lectionary_root())]

            subprocess.run([*command, "--out", str(first)], cwd=ROOT, check=True)
            subprocess.run([*command, "--out", str(second)], cwd=ROOT, check=True)

            self.assertEqual(tree_bytes(first), tree_bytes(second))
            self.assertTrue(all(content.endswith(b"\n") for content in tree_bytes(first).values()))

            pericopes = json.loads((first / "pericopes.json").read_text())
            syntheses = json.loads((first / "syntheses.json").read_text())
            self.assertGreaterEqual(len(pericopes["records"]), 45)
            operators = {record["pericopeId"]: record["operators"] for record in pericopes["records"]}
            self.assertEqual(
                {key: operators[key] for key in (
                    "EXO.24:12-EXO.24:18",
                    "LUK.9:28-LUK.9:36",
                    "MAT.10:9-MAT.10:15",
                    "MAT.17:1-MAT.17:9",
                    "ROM.7:14-ROM.8:2",
                )},
                {
                    "EXO.24:12-EXO.24:18": ["bound-contain"],
                    "LUK.9:28-LUK.9:36": ["bound-contain", "test", "transgress"],
                    "MAT.10:9-MAT.10:15": ["bound-contain", "invert", "test"],
                    "MAT.17:1-MAT.17:9": ["bound-contain", "descend-return", "transgress"],
                    "ROM.7:14-ROM.8:2": ["bound-contain", "test"],
                },
            )
            self.assertEqual(
                [record["signatureId"] for record in syntheses["records"]],
                [ORDINARY_DAY, TRANSFIGURATION],
            )
            self.assertEqual(json.loads((first / "chapters.json").read_text())["records"], [])
            self.assertEqual(json.loads((first / "books.json").read_text())["records"], [])

            indexed_days = {
                record["date"]: record["signatureId"]
                for year_file in sorted((first / "days").glob("*.json"))
                for record in json.loads(year_file.read_text())["records"]
            }
            self.assertEqual(
                indexed_days,
                {
                    "2026-06-16": ORDINARY_DAY,
                    "2026-08-06": TRANSFIGURATION,
                    "2028-06-20": ORDINARY_DAY,
                },
            )


if __name__ == "__main__":
    unittest.main()
