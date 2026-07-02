#!/usr/bin/env python3
"""Recover John of Damascus, On Holy Images, from Project Gutenberg text.

The earlier CCEL HTML/PDF path exposes image/page shells without usable body text.
This script uses the public Project Gutenberg #49917 text layer, promotes only the
three On Holy Images apologies, separates the translator preface/source notices to
notes.md, and leaves the appended Assumption sermons unpromoted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
import yaml

TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TARGET_DIR = Path("patristics/john-of-damascus/on-holy-images")
RAW_DIR = Path(".local/patristics_raw/g018/john-of-damascus/on-holy-images")
OFFICIAL_HTML = "https://www.gutenberg.org/cache/epub/49917/pg49917-images.html"
OFFICIAL_EBOOK = "https://www.gutenberg.org/ebooks/49917"
OFFICIAL_TEXT = "https://www.gutenberg.org/ebooks/49917.txt.utf-8"
READER_URL = "https://r.jina.ai/http://https://www.gutenberg.org/cache/epub/49917/pg49917-images.html"
SOURCE_URLS = [
    "https://ccel.org/ccel/damascus/icons/icons.toc.html",
    OFFICIAL_EBOOK,
    OFFICIAL_HTML,
]
DOWNLOAD_URLS = [
    "https://ccel.org/ccel/d/damascus/icons/cache/icons.pdf",
    OFFICIAL_TEXT,
    OFFICIAL_HTML,
]
INLINE_GUTENBERG_LINK_RE = re.compile(r"\[(?:\d+|[A-Za-z][^\]]{0,20})\]\(https://www\.gutenberg\.org/[^)]*\)")
MULTI_BLANK_RE = re.compile(r"\n{3,}")

PARTS = [
    ("Part I: Apologia of St John Damascene Against Those Who Decry Holy Images", "## PART I.", "## PART II."),
    ("Part II: The Same", "## PART II.", "## PART III."),
    ("Part III: The Same", "## PART III.", "## SERMON I."),
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch_reader(raw_path: Path) -> None:
    if raw_path.exists() and raw_path.stat().st_size > 100_000:
        return
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    response = requests.get(READER_URL, timeout=60, headers={"User-Agent": "orthodoxphronema-local-archive/0.1"})
    response.raise_for_status()
    if len(response.text) < 100_000:
        raise RuntimeError(f"reader response too small: {len(response.text)} bytes")
    raw_path.write_text(response.text, encoding="utf-8")


def body_chars(markdown: str) -> int:
    text = re.sub(r"^\s{0,3}#{1,6}\s+.*$", "", markdown, flags=re.M)
    text = re.sub(r"\s+", " ", text).strip()
    return len(text)


def clean_part(raw: str, heading: str) -> str:
    lines = raw.strip().splitlines()
    # Remove source heading lines; replace with a stable corpus heading.
    while lines and not lines[0].strip():
        lines.pop(0)
    if lines and lines[0].startswith("## PART"):
        lines.pop(0)
    while lines and not lines[0].strip():
        lines.pop(0)
    subtitle = ""
    if lines and lines[0].isupper():
        subtitle = lines.pop(0).strip().rstrip(".")
    body = "\n".join(lines).strip()
    body = INLINE_GUTENBERG_LINK_RE.sub("", body)
    body = body.replace("\u00a0", " ")
    body = re.sub(r"[ \t]+\n", "\n", body)
    body = MULTI_BLANK_RE.sub("\n\n", body)
    title = heading if not subtitle else f"{heading}\n\n## {subtitle.title()}"
    return f"# {title}\n\n{body.strip()}\n"


def frontmatter(title: str, sequence: int) -> str:
    data = {
        "title": title,
        "author": "John of Damascus",
        "work": "On Holy Images",
        "source": "Project Gutenberg #49917 / Mary H. Allies translation",
        "source_url": OFFICIAL_HTML,
        "status": "cleaned",
        "cleanup_status": "archive_cleaned",
        "cleaned_at": NOW,
        "no_ingestion_performed": True,
        "sequence": sequence,
    }
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip() + "\n---\n\n"


def raw_entry(path: Path, root: Path) -> dict[str, Any]:
    return {"path": path.relative_to(root).as_posix(), "sha256": sha256(path), "bytes": path.stat().st_size}


def upsert_candidate(root: Path, body_total: int, raw_path: Path) -> None:
    path = root / "patristics" / "candidate_sources.jsonl"
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("candidate_id") == "CAND-0021":
            row.update(
                {
                    "row_type": "candidate_source",
                    "status": "accepted_manifested",
                    "rights_status": "cleared_public_domain",
                    "confidence": "high",
                    "source_url": OFFICIAL_EBOOK,
                    "download_url": OFFICIAL_TEXT,
                    "source_hub": "Project Gutenberg / CCEL provenance",
                    "download_batch_id": "G018-GUTENBERG-RECOVERY",
                    "downloaded_at": NOW,
                    "cleaned_at": NOW,
                    "local_raw_path": raw_path.relative_to(root).as_posix(),
                    "raw_sha256": sha256(raw_path),
                    "raw_bytes": raw_path.stat().st_size,
                    "manifest_path": f"{TARGET_DIR.as_posix()}/manifest.yaml",
                    "cleaned_chapter_count": 3,
                    "cleaned_body_chars": body_total,
                    "repo_status": "prepared_not_ingested",
                    "reason": "G018 recovered from Project Gutenberg #49917 after content QA proved CCEL HTML/PDF local layers exposed heading-only/image-page shells.",
                    "notes": "Prior CCEL PDF/HTML raw files are retained as provenance; promoted body comes from the Project Gutenberg public text layer.",
                    "no_ingestion_performed": True,
                }
            )
        rows.append(row)
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def upsert_download_log(root: Path, raw_path: Path) -> None:
    path = root / "patristics" / "download_log.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()] if path.exists() else []
    rows = [row for row in rows if not (row.get("candidate_ids") == ["CAND-0021"] and row.get("batch_id") == "G018-GUTENBERG-RECOVERY")]
    rows.append(
        {
            "batch_id": "G018-GUTENBERG-RECOVERY",
            "status": "downloaded",
            "downloaded_at": NOW,
            "download_url": OFFICIAL_HTML,
            "transport_url": READER_URL,
            "local_path": raw_path.relative_to(root).as_posix(),
            "sha256": sha256(raw_path),
            "bytes": raw_path.stat().st_size,
            "content_type": "text/markdown; rendered public Project Gutenberg HTML",
            "candidate_ids": ["CAND-0021"],
            "saints": ["John of Damascus"],
            "works": ["On Holy Images"],
            "rights_status": "cleared_public_domain",
            "source_trust_tier": 2,
            "no_ingestion_performed": True,
        }
    )
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Recover John of Damascus On Holy Images from Project Gutenberg #49917")
    parser.add_argument("root", nargs="?", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    target = root / TARGET_DIR
    raw_dir = root / RAW_DIR
    raw_dir.mkdir(parents=True, exist_ok=True)
    raw_path = raw_dir / "gutenberg-49917-reader.md"
    fetch_reader(raw_path)
    text = raw_path.read_text(encoding="utf-8", errors="replace")

    chapters_dir = target / "chapters"
    chapters_dir.mkdir(parents=True, exist_ok=True)
    for old in chapters_dir.glob("*.md"):
        old.unlink()

    cleaned_files: list[dict[str, str]] = []
    body_total = 0
    source_pages: list[dict[str, str]] = []
    for idx, (title, start_marker, end_marker) in enumerate(PARTS, 1):
        start = text.find(start_marker)
        end = text.find(end_marker, start + len(start_marker))
        if start == -1 or end == -1:
            raise RuntimeError(f"could not find segment markers {start_marker!r} -> {end_marker!r}")
        md = clean_part(text[start:end], title)
        chars = body_chars(md)
        if chars < 1_000:
            raise RuntimeError(f"segment too small after cleanup: {title} ({chars} chars)")
        out = chapters_dir / f"chapter_{idx:03d}.md"
        out.write_text(frontmatter(title, idx) + md, encoding="utf-8")
        cleaned_files.append({"path": f"chapters/{out.name}", "sha256": sha256(out)})
        body_total += chars
        source_pages.append({"title": title, "url": f"{OFFICIAL_HTML}#{start_marker.lower().replace('# ', '').replace('.', '').replace(' ', '-')}"})

    preface_start = text.find("## TRANSLATOR’S PREFACE")
    contents_start = text.find("## CONTENTS", preface_start)
    preface = text[preface_start:contents_start].strip() if preface_start != -1 and contents_start != -1 else ""
    notes_path = target / "notes.md"
    notes = [
        "---\n",
        'title: "Notes for On Holy Images"\n',
        'work: "On Holy Images"\n',
        'note_type: "source_and_translator_notes"\n',
        f'generated_at: "{NOW}"\n',
        "---\n\n",
        "# Notes for On Holy Images\n\n",
        "- G018 recovered the promoted body from Project Gutenberg #49917 after content QA proved the prior CCEL HTML/PDF extraction produced heading-only primary files.\n",
        "- Promoted body is limited to the three apologies against those who decry holy images. The appended Assumption sermons remain unpromoted in this work.\n",
        "- Inline Project Gutenberg reference links were removed from body text as source apparatus; the public source remains recorded in the manifest.\n",
        f"- Official source: {OFFICIAL_EBOOK}\n",
        f"- Official HTML source: {OFFICIAL_HTML}\n",
        f"- Reader transport used for local fetch: {READER_URL}\n\n",
    ]
    if preface:
        notes.extend(["## Translator's Preface Separated From Body\n\n", preface, "\n"])
    notes_path.write_text("".join(notes), encoding="utf-8")
    cleaned_files.append({"path": "notes.md", "sha256": sha256(notes_path)})

    raw_files = []
    for rel_path in [
        Path(".local/patristics_raw/ccel/john-damascene-on-holy-images.pdf"),
        Path(".local/patristics_raw/html_g009/john-of-damascus/on-holy-images/raw_manifest.json"),
        RAW_DIR / "on-holy-images-pdftotext-layout.txt",
        RAW_DIR / "gutenberg-49917-reader.md",
    ]:
        path = root / rel_path
        if path.exists():
            raw_files.append(raw_entry(path, root))

    manifest = {
        "saint": "John of Damascus",
        "saint_slug": "john-of-damascus",
        "recognized_by_evidence": [
            {
                "source": "Orthodox Church in America Lives of the Saints",
                "url": "https://www.oca.org/saints/all-lives/2019/12/04",
                "accessed_at": TODAY,
                "evidence": "OCA commemorates Saint John of Damascus on December 4.",
            }
        ],
        "authorship_tier": "tier_a_direct",
        "work_title": "On Holy Images",
        "work_slug": "on-holy-images",
        "genre": "dogmatic_treatise",
        "language_original": "grc",
        "language_text": "en",
        "translator": "Mary H. Allies",
        "edition": "Project Gutenberg #49917; St John Damascene on Holy Images, London: Thomas Baker, 1898",
        "translation_context": "western_public_domain_translation",
        "source_urls": SOURCE_URLS,
        "download_urls": DOWNLOAD_URLS,
        "source_page_count": len(source_pages),
        "source_page_sha256": sha256(raw_path),
        "source_pages": source_pages,
        "accessed_at": TODAY,
        "rights_status": "cleared_public_domain",
        "source_trust_tier": 2,
        "file_layout": "chapters",
        "raw_files": raw_files,
        "cleaned_files": cleaned_files,
        "cleanup_status": "cleaned",
        "cleanup_operations": [
            "project_gutenberg_public_text_recovery",
            "prior_heading_only_ccel_extraction_demoted",
            "gutenberg_boilerplate_removed",
            "translator_preface_separated_to_notes",
            "appended_assumption_sermons_excluded_from_this_work",
            "inline_gutenberg_reference_links_removed",
            "markdown_normalized",
            "manifest_refreshed",
        ],
        "notes_policy": "translator preface, source notices, and Project Gutenberg apparatus separated to notes; saint-authored apology body only in chapter files",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "candidate_id": "CAND-0021",
        "attribution_note": "Direct work of Saint John of Damascus in a public-domain Mary H. Allies translation.",
        "content_qa": {
            "recovered_after_heading_only_prune": True,
            "checked_at": NOW,
            "run_id": "G018",
            "body_chars": body_total,
        },
        "generated_at": NOW,
    }
    (target / "manifest.yaml").write_text(yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")
    upsert_candidate(root, body_total, raw_path)
    upsert_download_log(root, raw_path)
    print(json.dumps({"ok": True, "target": TARGET_DIR.as_posix(), "chapters": 3, "body_chars": body_total, "raw": raw_path.relative_to(root).as_posix(), "no_ingestion_performed": True}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
