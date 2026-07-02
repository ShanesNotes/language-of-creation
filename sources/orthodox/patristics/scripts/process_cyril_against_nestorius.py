#!/usr/bin/env python3
"""Promote Cyril of Alexandria's Five Tomes Against Nestorius from public HTML.

Archive-prep only: downloads normal public Tertullian.org HTML into .local/,
separates Pusey's introduction, editorial synopses, and footnotes from the
patristic body, writes cleaned Markdown plus manifest, and updates local ledgers.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
import shutil
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import lxml.html
import requests
import yaml

USER_AGENT = "orthodoxphronema-patristics-archive-prep/0.1"
BASE_URL = "https://www.tertullian.org/fathers/"
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

WORK = {
    "candidate_id": "CAND-0044",
    "saint": "Cyril of Alexandria",
    "saint_slug": "cyril-of-alexandria",
    "work_title": "Five Tomes Against Nestorius",
    "work_slug": "five-tomes-against-nestorius",
    "target_dir": "patristics/cyril-of-alexandria/five-tomes-against-nestorius",
    "authorship_tier": "tier_a_direct",
    "genre": "dogmatic_treatise",
    "language_original": "grc",
    "language_text": "en",
    "translator": "P. E. Pusey",
    "edition": "A Library of Fathers of the Holy Catholic Church, vol. 47 (Oxford, 1881), transcribed at Tertullian.org",
    "translation_context": "western_public_domain_translation",
    "source_trust_tier": 2,
    "source_urls": [
        "https://www.tertullian.org/fathers/cyril_against_nestorius_00_intro.htm",
        "https://www.tertullian.org/fathers/cyril_against_nestorius_01_book1.htm",
        "https://www.tertullian.org/fathers/cyril_against_nestorius_02_book2.htm",
        "https://www.tertullian.org/fathers/cyril_against_nestorius_03_book3.htm",
        "https://www.tertullian.org/fathers/cyril_against_nestorius_04_book4.htm",
        "https://www.tertullian.org/fathers/cyril_against_nestorius_05_book5.htm",
    ],
    "recognized_by_evidence": [
        {
            "source": "Orthodox Church in America Lives of the Saints",
            "url": "https://www.oca.org/saints/lives/0202/01/18/100220-saint-cyril-archbishop-of-alexandria",
            "accessed_at": TODAY,
            "evidence": "OCA commemorates Saint Cyril, Archbishop of Alexandria, with Saints Athanasius and Cyril on January 18.",
        },
        {
            "source": "Orthodox Church in America Lives of the Saints",
            "url": "https://www.oca.org/saints/lives/0200/06/09/101595-saint-cyril-archbishop-of-alexandria",
            "accessed_at": TODAY,
            "evidence": "OCA commemorates Saint Cyril, Archbishop of Alexandria, on June 9 and identifies him as a champion of Orthodoxy and great teacher of the Church.",
        },
    ],
}

PAGES = [
    ("Introduction by P. E. and E. B. Pusey", "cyril_against_nestorius_00_intro.htm", False),
    ("Book I", "cyril_against_nestorius_01_book1.htm", True),
    ("Book II", "cyril_against_nestorius_02_book2.htm", True),
    ("Book III", "cyril_against_nestorius_03_book3.htm", True),
    ("Book IV", "cyril_against_nestorius_04_book4.htm", True),
    ("Book V", "cyril_against_nestorius_05_book5.htm", True),
]


class NoAliasDumper(yaml.SafeDumper):
    """Keep generated manifests explicit instead of using YAML anchors."""

    def ignore_aliases(self, data):
        return True


def dump_yaml(data: dict[str, Any]) -> str:
    return yaml.dump(data, Dumper=NoAliasDumper, allow_unicode=True, sort_keys=False, width=100)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_dir(paths: list[Path]) -> str:
    h = hashlib.sha256()
    for path in sorted(paths):
        h.update(path.name.encode("utf-8"))
        h.update(b"\0")
        h.update(path.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def remove_preserve_tail(el) -> None:
    parent = el.getparent()
    if parent is None:
        return
    tail = el.tail or ""
    previous = el.getprevious()
    if previous is not None:
        previous.tail = (previous.tail or "") + tail
    else:
        parent.text = (parent.text or "") + tail
    parent.remove(el)


def fetch(url: str, raw_path: Path) -> str:
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    if raw_path.exists() and raw_path.stat().st_size > 0:
        return raw_path.read_text(encoding="utf-8", errors="replace")
    response = requests.get(url, timeout=45, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    raw_path.write_text(response.text, encoding="utf-8")
    time.sleep(0.2)
    return response.text


def clean_text(el) -> str:
    node = copy.deepcopy(el)
    for xpath in [
        ".//script",
        ".//style",
        './/a[starts-with(@href, "#")]',
        ".//sup",
        ".//img",
        ".//table",
    ]:
        for inner in list(node.xpath(xpath)):
            remove_preserve_tail(inner)
    text = unicodedata.normalize("NFC", node.text_content())
    text = text.replace("\xa0", " ")
    text = re.sub(r"\|\s*\d+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s+([,.;:?!])", r"\1", text)
    return text


def title_from_html(html: str, default_title: str) -> str:
    doc = lxml.html.fromstring(html)
    titles = [clean_text(el) for el in doc.xpath("//title")]
    return titles[0] if titles and titles[0] else default_title


def extract_book(html: str, book_title: str) -> dict[str, Any]:
    doc = lxml.html.fromstring(html)
    body_nodes = doc.xpath("//body")
    if not body_nodes:
        raise RuntimeError(f"no body found for {book_title}")
    body = body_nodes[0]
    synopsis: list[str] = []
    footnotes: list[str] = []
    source_header = ""
    body_lines: list[str] = [f"# {book_title}"]
    started = False
    in_footnotes = False

    for child in body:
        if not isinstance(child.tag, str):
            continue
        tag = child.tag.lower()
        text = clean_text(child)
        if not text:
            continue
        css_class = child.get("class", "")
        if "This text was transcribed by Roger Pearse" in text:
            break
        if tag == "p" and child.get("align") == "center" and "Cyril of Alexandria" in text:
            source_header = text
            continue
        if "footnotes and marginalia" in text.lower():
            in_footnotes = True
            continue
        if in_footnotes:
            if tag == "p" and "Early Church Fathers - Additional Texts" in text:
                break
            if tag in {"p", "blockquote"}:
                footnotes.append(text)
            continue
        if not started:
            if tag == "blockquote":
                synopsis.append(text)
                continue
            if tag == "p" and child.get("align") == "center":
                continue
            if tag == "h3" and child.get("align") == "center":
                continue
            if tag == "hr":
                continue
            if tag in {"p", "blockquote"} and "editorial" not in css_class:
                started = True
            else:
                continue

        if tag in {"p", "blockquote"}:
            if tag == "blockquote":
                wrapped = "\n".join(f"> {line}" for line in text.splitlines() if line.strip())
                body_lines.append(wrapped)
            else:
                body_lines.append(text)

    if len(body_lines) <= 1:
        raise RuntimeError(f"no promoted body text found for {book_title}")
    return {
        "source_header": source_header,
        "synopsis": synopsis,
        "footnotes": footnotes,
        "markdown": "\n\n".join(body_lines).strip() + "\n",
    }


def frontmatter(book_title: str, sequence: int, source_url: str, cleaned_at: str) -> str:
    data = {
        "title": book_title,
        "author": WORK["saint"],
        "work": WORK["work_title"],
        "source": WORK["edition"],
        "source_url": source_url,
        "status": "cleaned",
        "cleanup_status": "archive_cleaned",
        "cleaned_at": cleaned_at,
        "no_ingestion_performed": True,
        "sequence": sequence,
    }
    return "---\n" + dump_yaml(data).strip() + "\n---\n\n"


def replace_directory(tmp_dir: Path, final_dir: Path) -> None:
    backup = final_dir.with_name(final_dir.name + ".__backup__")
    if backup.exists():
        shutil.rmtree(backup)
    if final_dir.exists():
        final_dir.rename(backup)
    tmp_dir.rename(final_dir)
    if backup.exists():
        shutil.rmtree(backup)


def existing_manifest(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return data if isinstance(data, dict) else {}


def stable_timestamp(current: dict[str, Any], source_signature: str) -> str:
    if current.get("source_page_sha256") == source_signature and current.get("generated_at"):
        return str(current["generated_at"])
    return NOW


def update_candidate_sources(path: Path, manifest_path: str) -> None:
    rows: list[dict[str, Any]] = []
    updated = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("candidate_id") == WORK["candidate_id"]:
            updated = True
            row["status"] = "accepted_manifested"
            row["rights_status"] = "cleared_public_domain"
            row["manifest_path"] = manifest_path
            row["cleanup_status"] = "cleaned"
            row["repo_status"] = "prepared_not_ingested"
            row["no_ingestion_performed"] = True
            row["accepted_at"] = row.get("accepted_at") or NOW
            row["download_url"] = WORK["source_urls"][1]
            row["recognition_evidence_url"] = WORK["recognized_by_evidence"][0]["url"]
            row["next_action"] = "later_quality_review_or_original_language_lookup"
            suffix = "Downloaded and extracted to cleaned Markdown in G015."
            reason = row.get("reason", "").strip()
            row["reason"] = reason if suffix in reason else (reason + " " + suffix).strip()
        rows.append(row)
    if not updated:
        raise RuntimeError(f"candidate row not found: {WORK['candidate_id']}")
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def append_download_log(root: Path, raw_manifest: Path, raw_bytes: int, downloaded_at: str) -> None:
    path = root / "patristics" / "download_log.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()] if path.exists() else []
    rows = [
        row
        for row in rows
        if not (
            row.get("candidate_ids") == [WORK["candidate_id"]]
            and str(row.get("batch_id", "")).startswith("G015-CYRIL-NESTORIUS")
        )
    ]
    rows.append(
        {
            "batch_id": "G015-CYRIL-NESTORIUS",
            "downloaded_at": downloaded_at,
            "status": "downloaded",
            "download_url": WORK["source_urls"][1],
            "local_path": raw_manifest.relative_to(root).as_posix(),
            "sha256": sha256(raw_manifest),
            "bytes": raw_bytes,
            "content_type": "text/html; aggregated raw page set",
            "candidate_ids": [WORK["candidate_id"]],
            "saints": [WORK["saint"]],
            "works": [WORK["work_title"]],
            "rights_status": "cleared_public_domain",
            "source_trust_tier": WORK["source_trust_tier"],
            "no_ingestion_performed": True,
        }
    )
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def upsert_progress(root: Path, chapter_count: int, body_chars: int, footnote_count: int, generated_at: str) -> None:
    path = root / "patristics" / "progress.md"
    current = path.read_text(encoding="utf-8") if path.exists() else "# Patristics Archive Progress\n"
    heading = "## Checkpoint G015 Cyril Against Nestorius"
    section = f"""{heading} — {generated_at}

- Resolved `CAND-0044`, the last actionable `candidate_public_download` row in `patristics/candidate_sources.jsonl`.
- Downloaded the complete normal-access Tertullian.org page set for Cyril of Alexandria's *Five Tomes Against Nestorius* under `.local/patristics_raw/g015/cyril-of-alexandria/five-tomes-against-nestorius/`.
- Promoted {chapter_count} book chapters to `patristics/cyril-of-alexandria/five-tomes-against-nestorius/` with {body_chars} cleaned body characters.
- Separated the Pusey introduction, per-book editorial synopses, and {footnote_count} source footnote/marginalia entries into `notes.md` instead of the patristic body.
- `CAND-0044` is now `accepted_manifested`; the remaining non-accepted candidate rows are duplicates, rejected biographies/commentary, or the old failed Isaac mirror already superseded by the promoted Isaac source.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

"""
    pattern = re.compile(rf"\n?{re.escape(heading)}.*?(?=\n## |\Z)", re.S)
    if pattern.search(current):
        current = pattern.sub("\n" + section.rstrip() + "\n", current)
    else:
        if not current.endswith("\n"):
            current += "\n"
        current += "\n" + section
    path.write_text(current, encoding="utf-8")


def write_work(root: Path) -> dict[str, Any]:
    raw_dir = root / ".local" / "patristics_raw" / "g015" / WORK["saint_slug"] / WORK["work_slug"]
    target = root / WORK["target_dir"]
    chapters = target / "chapters"
    tmp_chapters = target / "chapters.__tmp__"
    if tmp_chapters.exists():
        shutil.rmtree(tmp_chapters)
    target.mkdir(parents=True, exist_ok=True)
    tmp_chapters.mkdir(parents=True, exist_ok=True)

    page_records: list[dict[str, Any]] = []
    raw_paths: list[Path] = []
    for title, filename, promote in PAGES:
        url = urljoin(BASE_URL, filename)
        raw_path = raw_dir / filename
        html = fetch(url, raw_path)
        raw_paths.append(raw_path)
        page_records.append(
            {
                "title": title,
                "filename": filename,
                "promote": promote,
                "url": url,
                "raw_path": raw_path,
                "html": html,
                "source_title": title_from_html(html, title),
            }
        )

    source_signature = sha256_dir(raw_paths)
    existing = existing_manifest(target / "manifest.yaml")
    stamp = stable_timestamp(existing, source_signature)

    downloaded_pages: list[dict[str, Any]] = [
        {
            "title": str(record["source_title"]),
            "url": str(record["url"]),
            "local_path": Path(record["raw_path"]).relative_to(root).as_posix(),
            "promoted_to_body": bool(record["promote"]),
        }
        for record in page_records
    ]
    promoted_pages: list[dict[str, Any]] = []
    notes_blocks: list[str] = [
        "---\n",
        f"title: Notes for {WORK['work_title']}\n",
        f"author: {WORK['saint']}\n",
        f"work: {WORK['work_title']}\n",
        f"source: {WORK['edition']}\n",
        f"source_url: {WORK['source_urls'][1]}\n",
        "status: cleaned\n",
        "cleanup_status: archive_cleaned\n",
        f"cleaned_at: '{stamp}'\n",
        "no_ingestion_performed: true\n",
        "---\n\n",
        f"# Notes for {WORK['work_title']}\n\n",
        "- The source page set includes P. E. and E. B. Pusey's introduction; it was downloaded as raw provenance but not promoted as Cyril's body text.\n",
        "- Each book's editorial synopsis and source footnotes/marginalia were separated here; only the five-book translated body was promoted to chapter files.\n",
        "- Quoted Nestorius passages inside Cyril's argument remain in the body as blockquotes because they are part of the treatise's argument flow.\n",
        "- Page markers and navigation chrome were removed. No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.\n\n",
    ]

    cleaned_files: list[Path] = []
    total_body_chars = 0
    total_footnotes = 0
    for record in page_records:
        title = str(record["title"])
        url = str(record["url"])
        html = str(record["html"])
        if not bool(record["promote"]):
            continue
        extracted = extract_book(html, title)
        chapter_number = len(promoted_pages) + 1
        out = tmp_chapters / f"chapter_{chapter_number:03d}.md"
        out.write_text(frontmatter(title, chapter_number, url, stamp) + extracted["markdown"], encoding="utf-8")
        cleaned_files.append(out)
        body_chars = len(re.sub(r"---.*?---", "", out.read_text(encoding="utf-8"), count=1, flags=re.S))
        total_body_chars += body_chars
        total_footnotes += len(extracted["footnotes"])
        promoted_pages.append(
            {
                "title": title,
                "url": url,
                "chapter": f"chapters/{out.name}",
                "body_chars": body_chars,
                "synopsis_count": len(extracted["synopsis"]),
                "footnote_count": len(extracted["footnotes"]),
            }
        )
        notes_blocks.append(f"## {title}: source header and editorial synopsis\n\n")
        if extracted["source_header"]:
            notes_blocks.append(f"- Source header: {extracted['source_header']}\n")
        for synopsis in extracted["synopsis"]:
            notes_blocks.append(f"- Editorial synopsis separated from body: {synopsis}\n")
        notes_blocks.append("\n")
        if extracted["footnotes"]:
            notes_blocks.append(f"## {title}: separated source footnotes and marginalia\n\n")
            for note in extracted["footnotes"]:
                notes_blocks.append(f"- {note}\n")
            notes_blocks.append("\n")

    raw_manifest = raw_dir / "raw_manifest.json"
    raw_manifest.write_text(
        json.dumps(
            {
                "work_title": WORK["work_title"],
                "source_pages": downloaded_pages,
                "promoted_pages": promoted_pages,
                "raw_files": [path.name for path in raw_paths],
                "sha256_dir": sha256_dir(raw_paths),
                "source_sha256": source_signature,
                "fetched_at": stamp,
                "no_ingestion_performed": True,
            },
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    raw_paths.append(raw_manifest)

    notes_path = target / "notes.md"
    tmp_notes = target / "notes.md.__tmp__"
    tmp_notes.write_text("".join(notes_blocks), encoding="utf-8")
    cleaned_files.append(tmp_notes)

    raw_entries = [
        {
            "path": path.relative_to(root).as_posix(),
            "sha256": sha256(path),
            "bytes": path.stat().st_size,
            "role": "source_cache" if path != raw_manifest else "raw_page_set_manifest",
        }
        for path in raw_paths
    ]
    cleaned_entries = [
        {
            "path": f"chapters/{path.name}" if path.parent == tmp_chapters else "notes.md",
            "sha256": sha256(path),
            "role": "patristic_body" if path.parent == tmp_chapters else "source_boundary_notes",
        }
        for path in cleaned_files
    ]

    manifest = {
        **{key: WORK[key] for key in [
            "saint",
            "saint_slug",
            "recognized_by_evidence",
            "authorship_tier",
            "work_title",
            "work_slug",
            "genre",
            "language_original",
            "language_text",
            "translator",
            "edition",
            "translation_context",
            "source_urls",
        ]},
        "download_urls": WORK["source_urls"],
        "source_page_count": len(downloaded_pages),
        "promoted_source_page_count": len(promoted_pages),
        "source_page_sha256": source_signature,
        "source_pages": downloaded_pages,
        "accessed_at": TODAY,
        "rights_status": "cleared_public_domain",
        "source_trust_tier": WORK["source_trust_tier"],
        "file_layout": "chapters",
        "raw_files": raw_entries,
        "cleaned_files": cleaned_entries,
        "cleanup_status": "cleaned",
        "cleanup_operations": [
            "tertullian_public_html_page_set_downloaded",
            "navigation_chrome_removed",
            "pusey_introduction_not_promoted",
            "editorial_synopses_separated",
            "source_footnotes_separated",
            "page_markers_removed",
            "markdown_normalized",
            "manifest_added",
        ],
        "notes_policy": "Pusey introduction, editorial synopses, and source footnotes/marginalia separated from the patristic body",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "candidate_id": WORK["candidate_id"],
        "future_ingestion_policy": "Use only the cleaned five book chapter files as the prepared body; keep introduction and footnotes as source-boundary notes.",
        "generated_at": stamp,
    }

    tmp_manifest = target / "manifest.yaml.__tmp__"
    tmp_manifest.write_text(dump_yaml(manifest), encoding="utf-8")
    replace_directory(tmp_chapters, chapters)
    tmp_notes.replace(notes_path)
    tmp_manifest.replace(target / "manifest.yaml")

    manifest_rel = (target / "manifest.yaml").relative_to(root).as_posix()
    update_candidate_sources(root / "patristics" / "candidate_sources.jsonl", manifest_rel)
    append_download_log(root, raw_manifest, sum(path.stat().st_size for path in raw_paths), stamp)
    upsert_progress(root, len(promoted_pages), total_body_chars, total_footnotes, stamp)

    return {
        "generated_at": stamp,
        "target": WORK["target_dir"],
        "chapters": len(promoted_pages),
        "body_chars": total_body_chars,
        "footnotes_separated": total_footnotes,
        "raw_manifest": raw_manifest.relative_to(root).as_posix(),
    }


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Process Cyril of Alexandria, Five Tomes Against Nestorius")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    args = parser.parse_args()
    result = write_work(Path(args.root).resolve())
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
