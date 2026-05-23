"""Neutral Scripture extraction behind the Phase 1 CLI wrapper."""
from __future__ import annotations

import json
import re
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from loc_core.manifests import ScriptureManifest, sha256_file, write_json
from loc_core.paths import PROJECT_ROOT, relative_to_root, resolve_inside_root

SCRIPTURE_SOURCE = "sources/scripture/osb_markdown"
SCRIPTURE_OUTPUT = "corpus/scripture/verses.jsonl"
SCRIPTURE_MANIFEST = "corpus/manifests/scripture_manifest.json"

VERSE_RE = re.compile(r"^\[\[([A-Z0-9]{2,3}\.\d+:[^\]]+)\]\]\s+(.*)$")
FM_RE = re.compile(r"^([A-Za-z_]+):\s*(.*)$")


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Parse the minimal OSB Markdown frontmatter format used by Phase 1."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end].splitlines()
    meta: dict[str, Any] = {}
    for line in raw:
        match = FM_RE.match(line)
        if not match:
            continue
        key, value = match.groups()
        value = value.strip().strip('"')
        if value.lower() in {"true", "false"}:
            meta[key] = value.lower() == "true"
        elif value.isdigit():
            meta[key] = int(value)
        else:
            meta[key] = value
    return meta, text[end + 5 :]


def iter_verses(
    root: Path = PROJECT_ROOT,
    source: str | Path = SCRIPTURE_SOURCE,
) -> Iterator[dict[str, Any]]:
    """Yield neutral verse records from the local OSB Markdown mirror."""
    root = Path(root).resolve()
    source_dir = resolve_inside_root(root, source)
    for path in sorted(source_dir.glob("**/*.md")):
        text = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        testament = meta.get("testament") or path.parent.name
        book_code = meta.get("book_code") or path.stem.split("_", 1)[-1]
        book_name = meta.get("book_name") or book_code
        canon_position = meta.get("canon_position")
        for line_no, line in enumerate(body.splitlines(), start=1):
            match = VERSE_RE.match(line.strip())
            if not match:
                continue
            anchor, verse_text = match.groups()
            book, rest = anchor.split(".", 1)
            chapter, verse = rest.split(":", 1)
            yield {
                "anchor": anchor,
                "book_code": book,
                "book_name": book_name,
                "testament": testament,
                "canon_position": canon_position,
                "chapter": int(chapter),
                "verse": verse,
                "text": verse_text,
                "source_file": relative_to_root(path, root),
                "source_line": line_no,
            }


def extract_scripture(
    root: Path = PROJECT_ROOT,
    *,
    source: str | Path = SCRIPTURE_SOURCE,
    output: str | Path = SCRIPTURE_OUTPUT,
    manifest_path: str | Path = SCRIPTURE_MANIFEST,
) -> ScriptureManifest:
    """Write the neutral Scripture JSONL artifact and manifest."""
    root = Path(root).resolve()
    output_path = resolve_inside_root(root, output)
    manifest_file = resolve_inside_root(root, manifest_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    verses = list(iter_verses(root, source))
    anchors = [verse["anchor"] for verse in verses]
    if len(anchors) != len(set(anchors)):
        dupes = sorted({anchor for anchor in anchors if anchors.count(anchor) > 1})
        raise ValueError(f"duplicate anchors: {dupes[:20]}")

    with output_path.open("w", encoding="utf-8") as f:
        for verse in verses:
            f.write(json.dumps(verse, ensure_ascii=False, sort_keys=True) + "\n")

    books = sorted({str(verse["book_code"]) for verse in verses})
    manifest: ScriptureManifest = {
        "artifact": "scripture_manifest",
        "source": Path(source).as_posix(),
        "output": Path(output).as_posix(),
        "verse_count": len(verses),
        "book_count": len(books),
        "books": books,
        "sha256": sha256_file(output_path),
    }
    write_json(manifest_file, manifest)
    return manifest


def main() -> int:
    """CLI entrypoint for ``tools/extract_scripture.py``."""
    try:
        manifest = extract_scripture(PROJECT_ROOT)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    print(json.dumps(manifest, indent=2))
    return 0
