#!/usr/bin/env python3
"""Generate agent-native Scripture JSONL from local OSB Markdown mirror."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "sources" / "scripture" / "osb_markdown"
OUT = ROOT / "corpus" / "scripture" / "verses.jsonl"
MANIFEST = ROOT / "corpus" / "manifests" / "scripture_manifest.json"
VERSE_RE = re.compile(r"^\[\[([A-Z0-9]{2,3}\.\d+:[^\]]+)\]\]\s+(.*)$")
FM_RE = re.compile(r"^([A-Za-z_]+):\s*(.*)$")


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end].splitlines()
    meta: dict[str, object] = {}
    for line in raw:
        m = FM_RE.match(line)
        if not m:
            continue
        key, value = m.groups()
        value = value.strip().strip('"')
        if value.lower() in {"true", "false"}:
            meta[key] = value.lower() == "true"
        elif value.isdigit():
            meta[key] = int(value)
        else:
            meta[key] = value
    return meta, text[end + 5 :]


def iter_verses():
    for path in sorted(SRC.glob("**/*.md")):
        text = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        testament = meta.get("testament") or path.parent.name
        book_code = meta.get("book_code") or path.stem.split("_", 1)[-1]
        book_name = meta.get("book_name") or book_code
        canon_position = meta.get("canon_position")
        for line_no, line in enumerate(body.splitlines(), start=1):
            m = VERSE_RE.match(line.strip())
            if not m:
                continue
            anchor, verse_text = m.groups()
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
                "source_file": str(path.relative_to(ROOT)),
                "source_line": line_no,
            }


def main() -> int:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    verses = list(iter_verses())
    anchors = [v["anchor"] for v in verses]
    if len(anchors) != len(set(anchors)):
        dupes = sorted({a for a in anchors if anchors.count(a) > 1})
        raise SystemExit(f"duplicate anchors: {dupes[:20]}")
    with OUT.open("w", encoding="utf-8") as f:
        for v in verses:
            f.write(json.dumps(v, ensure_ascii=False, sort_keys=True) + "\n")
    digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
    books = sorted({v["book_code"] for v in verses})
    manifest = {
        "artifact": "scripture_manifest",
        "source": "sources/scripture/osb_markdown",
        "output": "corpus/scripture/verses.jsonl",
        "verse_count": len(verses),
        "book_count": len(books),
        "books": books,
        "sha256": digest,
    }
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
