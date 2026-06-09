from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONTRACT_FILES = (
    ".codex/skills/loc-study-wiki/SKILL.md",
    ".codex/skills/loc-council-synthesis/SKILL.md",
    ".codex/skills/loc-study-wiki/references/study-wiki-schema-summary.md",
    ".codex/skills/loc-study-wiki/scripts/init_study_wiki.py",
    ".codex/skills/loc-study-wiki/scripts/lint_study_wiki.py",
    ".codex/skills/loc-council-synthesis/references/council-synthesis-template.md",
    ".codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py",
)


class LocStudyWikiSkillContractTests(unittest.TestCase):
    def read(self, rel: str) -> str:
        return (ROOT / rel).read_text(encoding="utf-8")

    def test_wiki_skills_do_not_reintroduce_fixed_second_appearance_threshold(self) -> None:
        forbidden = (
            "second independent chapter/source",
            "2+ independent chapter/source",
            "repeated enough to track",
            "first sighting stays",
        )
        for rel in CONTRACT_FILES:
            text = self.read(rel)
            for phrase in forbidden:
                self.assertNotIn(phrase, text, f"{rel} still contains stale recurrence threshold: {phrase!r}")

    def test_wiki_skills_match_live_schema_concept_threshold(self) -> None:
        schema = self.read("wiki/SCHEMA.md")
        threshold_match = re.search(r"^- Concept page: (.+)$", schema, re.MULTILINE)
        self.assertIsNotNone(threshold_match)
        threshold = threshold_match.group(1)
        self.assertEqual(
            threshold,
            "create when tracking a connection would help future reading, even on first appearance if the thread is live and evidence-linked.",
        )

        for rel in CONTRACT_FILES:
            self.assertIn(
                "future reading",
                self.read(rel),
                f"{rel} should preserve the wiki/SCHEMA.md future-reading threshold",
            )
            self.assertIn(
                "evidence-linked",
                self.read(rel),
                f"{rel} should preserve the wiki/SCHEMA.md evidence-linked guardrail",
            )


if __name__ == "__main__":
    unittest.main()
