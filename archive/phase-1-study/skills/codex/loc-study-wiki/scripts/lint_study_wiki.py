#!/usr/bin/env python3
"""Lightweight lint for the LOC study wiki."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
WIKI = ROOT / "wiki"
REQUIRED = ["SCHEMA.md", "index.md", "log.md", "sources", "concepts", "entities", "questions"]
SKILL_CONTRACT_FILES = [
    ".codex/skills/loc-study-wiki/SKILL.md",
    ".codex/skills/loc-council-synthesis/SKILL.md",
    ".codex/skills/loc-study-wiki/references/study-wiki-schema-summary.md",
    ".codex/skills/loc-study-wiki/scripts/init_study_wiki.py",
    ".codex/skills/loc-council-synthesis/references/council-synthesis-template.md",
]
STALE_THRESHOLD_PHRASES = [
    "second independent" + " chapter/source",
    "2+ independent" + " chapter/source",
    "repeated enough" + " to track",
    "first sighting" + " stays",
]


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    out: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def concept_threshold(schema_text: str) -> str | None:
    match = re.search(r"^- Concept page: (.+)$", schema_text, re.MULTILINE)
    return match.group(1) if match else None


def main() -> int:
    issues: list[str] = []
    if not WIKI.exists():
        issues.append("wiki/ missing; run init_study_wiki.py")
    else:
        for rel in REQUIRED:
            if not (WIKI / rel).exists():
                issues.append(f"missing {rel}")
        pages = [p for sub in ("sources", "concepts", "entities", "questions") for p in (WIKI / sub).glob("*.md")]
        for page in pages:
            fm = frontmatter(page)
            if not fm:
                issues.append(f"missing frontmatter: {page.relative_to(ROOT)}")
                continue
            if "type" not in fm:
                issues.append(f"missing type: {page.relative_to(ROOT)}")
            if page.parent.name == "concepts" and fm.get("maturity") not in {"emerging", "stable", "promoted"}:
                issues.append(f"concept missing valid maturity: {page.relative_to(ROOT)}")
            text = page.read_text(encoding="utf-8")
            if len(re.findall(r"\[\[[^\]]+\]\]", text)) == 0 and page.parent.name != "sources":
                issues.append(f"no wikilinks: {page.relative_to(ROOT)}")
        schema_path = WIKI / "SCHEMA.md"
        if schema_path.exists():
            threshold = concept_threshold(schema_path.read_text(encoding="utf-8"))
            if not threshold:
                issues.append("wiki/SCHEMA.md missing concept page threshold")
            else:
                for rel in SKILL_CONTRACT_FILES:
                    path = ROOT / rel
                    if not path.exists():
                        issues.append(f"missing skill contract file: {rel}")
                        continue
                    text = path.read_text(encoding="utf-8")
                    for phrase in STALE_THRESHOLD_PHRASES:
                        if phrase in text:
                            issues.append(f"stale concept threshold in {rel}: {phrase!r}")
                    if rel.endswith("init_study_wiki.py") and f"- Concept page: {threshold}" not in text:
                        issues.append(f"initializer schema drift from wiki/SCHEMA.md: {rel}")
                    if "future reading" not in text or "evidence-linked" not in text:
                        issues.append(f"skill contract missing current concept guardrails: {rel}")
    if issues:
        print("LOC study wiki lint failed")
        for issue in issues:
            print(f"- {issue}")
        return 1
    print("LOC study wiki lint passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
