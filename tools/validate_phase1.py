#!/usr/bin/env python3
"""Validate Phase 1 clean-room corpus invariants."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def json_load(path: str):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def count_lines(path: str) -> int:
    return sum(1 for _ in (ROOT / path).open(encoding="utf-8"))


def git_ignored(path: str) -> bool:
    return subprocess.run(["git", "check-ignore", "-q", path], cwd=ROOT).returncode == 0


def main() -> int:
    scripture = json_load("corpus/manifests/scripture_manifest.json")
    pageau = json_load("corpus/manifests/pageau_manifest.json")
    errors: list[str] = []

    if scripture.get("book_count") != 76:
        errors.append(f"expected 76 scripture books, got {scripture.get('book_count')}")
    if scripture.get("verse_count") != count_lines("corpus/scripture/verses.jsonl"):
        errors.append("scripture verse_count does not match JSONL line count")
    if pageau.get("package_count") != 85:
        errors.append(f"expected 85 Pageau packages, got {pageau.get('package_count')}")
    chapter_dirs = sorted((ROOT / "corpus/pageau/chapters").glob("*/manifest.json"))
    if len(chapter_dirs) != 85:
        errors.append(f"expected 85 Pageau chapter manifests, got {len(chapter_dirs)}")
    image_count = len(list((ROOT / "corpus/pageau/chapters").glob("**/pages/*.png")))
    expected_images = sum(c["page_count"] for c in pageau.get("chapters", []))
    if image_count != expected_images:
        errors.append(f"expected {expected_images} page images, got {image_count}")

    ignored_required = [
        "sources/pageau/language-of-creation.pdf",
        "sources/scripture/osb_markdown/OT/01_GEN.md",
        "corpus/scripture/verses.jsonl",
        "corpus/pageau/chapters/ch001/text.md",
        "corpus/pageau/chapters/ch001/pages/page-9.png",
    ]
    for path in ignored_required:
        if not git_ignored(path):
            errors.append(f"source-private path not gitignored: {path}")

    forbidden_old_artifact_names = [
        "pageau_symbolic_map.json",
        "pageau_verse_index.json",
        "chapters.jsonl",
        "phronema_graph.duckdb",
    ]
    for rel in subprocess.check_output(["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT, text=True).splitlines():
        if Path(rel).name in forbidden_old_artifact_names:
            errors.append(f"forbidden old generated artifact is trackable: {rel}")

    result = {
        "artifact": "phase1_validation",
        "status": "failed" if errors else "passed",
        "scripture_books": scripture.get("book_count"),
        "scripture_verses": scripture.get("verse_count"),
        "pageau_packages": pageau.get("package_count"),
        "pageau_page_images": image_count,
        "errors": errors,
    }
    print(json.dumps(result, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
