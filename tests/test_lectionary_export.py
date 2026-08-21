import copy
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXPORTER_PATH = ROOT / "tools" / "export_lectionary.py"
FIXTURES = ROOT / "tests" / "fixtures" / "lectionary_export"
FIXTURE_READOUTS = FIXTURES / "readouts"
FIXTURE_THREADS = FIXTURES / "threads.yaml"
ORDINARY_DAY = "b90a79dbd71d6139461bf59bd9f6146d0f58a6045029ce7fd22398e4967e2337"

SPEC = importlib.util.spec_from_file_location("export_lectionary", EXPORTER_PATH)
assert SPEC and SPEC.loader
exporter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(exporter)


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


def export_fixtures(target: Path) -> None:
    target.mkdir()
    documents = exporter.build_documents(
        lectionary_root(), readouts=FIXTURE_READOUTS, threads_path=FIXTURE_THREADS
    )
    exporter.write_staging(target, lectionary_root(), documents)
    exporter.run_guard(target, lectionary_root())


class LectionaryExportTests(unittest.TestCase):
    def test_fixture_export_is_deterministic_and_maps_l1_and_l4_thread_claims(self) -> None:
        with tempfile.TemporaryDirectory() as first_temp, tempfile.TemporaryDirectory() as second_temp:
            first = Path(first_temp) / "symbolic"
            second = Path(second_temp) / "symbolic"

            export_fixtures(first)
            export_fixtures(second)

            self.assertEqual(tree_bytes(first), tree_bytes(second))
            self.assertTrue(all(content.endswith(b"\n") for content in tree_bytes(first).values()))

            exported_wrappers = [
                json.loads(path.read_text())
                for path in sorted(first.rglob("*.json"))
                if path.name != "schema.json"
            ]
            self.assertTrue(exported_wrappers)
            self.assertTrue(all(document["threadClaimsRequired"] is True for document in exported_wrappers))

            pericopes = json.loads((first / "pericopes.json").read_text())
            self.assertEqual(len(pericopes["records"]), 1)
            self.assertEqual(
                pericopes["records"][0]["threadClaims"],
                {
                    "test": [
                        "MAT.10:9-MAT.10:15/c1",
                        "MAT.10:9-MAT.10:15/c2",
                    ]
                },
            )

            syntheses = json.loads((first / "syntheses.json").read_text())
            self.assertEqual([record["signatureId"] for record in syntheses["records"]], [ORDINARY_DAY])
            self.assertEqual(
                syntheses["records"][0]["threadClaims"],
                {"test": ["day:2026-06-16/d1", "day:2026-06-16/d2"]},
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
                    "2028-06-20": ORDINARY_DAY,
                },
            )

    def test_missing_thread_claim_mapping_names_source_unit_thread_and_remedy(self) -> None:
        source = FIXTURE_READOUTS / "MAT.10:9-MAT.10:15.md"
        record = exporter.frontmatter(source)
        del record["projection"]["threadClaims"]["test"]

        with self.assertRaises(exporter.ExportError) as raised:
            exporter.pericope_record(record, source, {record["pericopeId"]: ["test"]})

        message = str(raised.exception)
        self.assertIn(str(source), message)
        self.assertIn("unit MAT.10:9-MAT.10:15", message)
        self.assertIn("thread 'test'", message)
        self.assertIn("add projection.threadClaims.test", message)
        self.assertIn("projection.claimIds", message)

    def test_thread_claim_mapping_rejects_non_exact_or_unselected_claims(self) -> None:
        source = FIXTURE_READOUTS / "MAT.10:9-MAT.10:15.md"
        base = exporter.frontmatter(source)
        cases = {
            "empty": {"test": []},
            "duplicate": {"test": ["c1", "c1"]},
            "unselected": {"test": ["c3"]},
            "extra key": {"test": ["c1"], "invert": ["c1"]},
        }
        for label, thread_claims in cases.items():
            with self.subTest(label=label):
                record = copy.deepcopy(base)
                record["projection"]["threadClaims"] = thread_claims
                with self.assertRaises(exporter.ExportError):
                    exporter.projected_thread_claims(
                        record, source, record["pericopeId"], record["pericopeId"]
                    )


if __name__ == "__main__":
    unittest.main()
