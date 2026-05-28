from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from loc_core import contracts

ROOT = Path(__file__).resolve().parents[1]


class LocCoreContractsTests(unittest.TestCase):
    def test_contract_constants_match_phase1_evidence(self) -> None:
        self.assertEqual(contracts.EXPECTED_SCRIPTURE_BOOKS, 76)
        self.assertEqual(contracts.EXPECTED_SCRIPTURE_VERSES, 35_996)
        self.assertEqual(contracts.EXPECTED_PAGEAU_PACKAGES, 85)
        self.assertEqual(
            tuple(contracts.REQUIRED_IGNORED_PATHS),
            (
                "sources/pageau/language-of-creation.pdf",
                "sources/scripture/osb_markdown/OT/01_GEN.md",
                "corpus/scripture/verses.jsonl",
                "corpus/pageau/chapters/ch001/text.md",
                "corpus/pageau/chapters/ch001/reader.md",
                "corpus/pageau/chapters/ch001/pages/page-009.png",
            ),
        )
        self.assertEqual(
            tuple(contracts.FORBIDDEN_OLD_ARTIFACT_NAMES),
            (
                "pageau_symbolic_map.json",
                "pageau_verse_index.json",
                "chapters.jsonl",
                "phronema_graph.duckdb",
            ),
        )
        self.assertIn("prior_symbolic_embeddings", contracts.EXCLUDE_PHASE_1_NAMES)
        self.assertIn("manifests_without_full_verbatim_text", contracts.COMMIT_WORTHY_NAMES)

    def test_agent_contract_and_gitignore_have_no_drift_against_committed_evidence(self) -> None:
        self.assertEqual(contracts.validate_agent_contract_file(ROOT), [])
        self.assertEqual(contracts.validate_gitignore_file(ROOT), [])

    def test_contract_checks_fail_closed_when_sources_drift(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_name:
            tmp = Path(tmp_name)
            shutil.copytree(ROOT / "docs", tmp / "docs")
            (tmp / ".gitignore").write_text(
                (ROOT / ".gitignore").read_text(encoding="utf-8").replace(
                    "corpus/pageau/chapters/**/pages/\n", ""
                ),
                encoding="utf-8",
            )
            contract_path = tmp / "docs" / "agent_contract.yaml"
            contract_path.write_text(
                contract_path.read_text(encoding="utf-8").replace(
                    "    - prior_symbolic_embeddings\n", ""
                ),
                encoding="utf-8",
            )

            contract_errors = contracts.validate_agent_contract_file(tmp)
            gitignore_errors = contracts.validate_gitignore_file(tmp)

        self.assertTrue(any("prior_symbolic_embeddings" in error for error in contract_errors), contract_errors)
        self.assertTrue(any("corpus/pageau/chapters/**/pages/" in error for error in gitignore_errors), gitignore_errors)

    def test_forbidden_artifact_errors_report_tracked_and_trackable_paths(self) -> None:
        errors = contracts.forbidden_artifact_errors(
            ["scratch/pageau_symbolic_map.json", "notes/readme.md", "tmp/phronema_graph.duckdb"],
            "trackable",
        )
        self.assertEqual(
            errors,
            [
                "forbidden old generated artifact is trackable: scratch/pageau_symbolic_map.json",
                "forbidden old generated artifact is trackable: tmp/phronema_graph.duckdb",
            ],
        )

    def test_public_enforcement_docstrings_cite_clean_room_sources(self) -> None:
        docs = [
            contracts.validate_agent_contract_text.__doc__ or "",
            contracts.validate_gitignore_file.__doc__ or "",
            contracts.is_forbidden_old_artifact_path.__doc__ or "",
        ]
        joined = "\n".join(docs)
        self.assertIn("ADR-0001", joined)
        self.assertIn("docs/agent_contract.yaml", joined)
        self.assertIn(".gitignore", joined)


if __name__ == "__main__":
    unittest.main()
