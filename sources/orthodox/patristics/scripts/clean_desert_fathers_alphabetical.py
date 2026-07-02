#!/usr/bin/env python3
"""Clean and promote a normal-access Desert Fathers Alphabetical Collection source.

G014 resolves CAND-0034 without bypassing access controls. The previously
identified Internet Archive controlled-lending item still blocks direct full-text
access in normal unauthenticated requests, so this helper uses a separate public
PDF mirror that is directly downloadable and covered by the user's rights review.
Publisher/editor front matter, glossary, bibliography, and indices are kept out
of body text and documented in notes.

Archive-prep only: no embeddings, graph integration, DuckDB import, R1
extraction, production retrieval registration, or chunking.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
import yaml


USER_AGENT = "orthodoxphronema-patristics-archive-prep/0.1"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
BATCH_ID = "G014-DESERT-FATHERS-ALPHABETICAL"
CANDIDATE_ID = "CAND-0034"
SOURCE_URL = "https://stmichaeltravis.org/wp-content/uploads/2023/02/Sayings-of-the-Desert-Fathers-Alphabetical.pdf"
ARCHIVE_METADATA_URL = "https://archive.org/metadata/sayingsofdesertf0000unse_r4z8"
ARCHIVE_DOWNLOAD_BASE = "https://archive.org/download/sayingsofdesertf0000unse_r4z8/"
RAW_ROOT = ".local/patristics_raw/g014/desert-fathers"
TARGET_DIR = "patristics/desert-fathers/sayings-alphabetical-collection"

LETTER_ORDER = [
    "ALPHA",
    "BETA",
    "GAMMA",
    "DELTA",
    "EPSILON",
    "DZETA",
    "ETA",
    "THETA",
    "IOTA",
    "KAPPA",
    "LAMBDA",
    "MU",
    "NU",
    "XI",
    "OMICRON",
    "PI",
    "RHO",
    "SIGMA",
    "TAU",
    "UPSILON",
    "PHI",
    "CHI",
    "PSI",
    "OMEGA",
]
CHAPTER_MARKERS = {"PROLOGUE", *LETTER_ORDER}
OCR_MARKER_ALIASES = {"CAPPA": "KAPPA", "INU": "NU", "IPI": "PI"}
DISPLAY_TITLES = {"PROLOGUE": "Prologue", **{name: name.title() for name in LETTER_ORDER}}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows),
        encoding="utf-8",
    )


def raw_file_entry(path: Path, root: Path, role: str | None = None) -> dict[str, Any]:
    entry: dict[str, Any] = {"path": rel(path, root), "sha256": sha256(path), "bytes": path.stat().st_size}
    if role:
        entry["role"] = role
    return entry


def normalize_line(line: str) -> str:
    line = unicodedata.normalize("NFKC", line).replace("\xa0", " ")
    line = line.replace("`", "'").replace("’", "'").replace("‘", "'")
    line = line.replace("“", '"').replace("”", '"')
    line = re.sub(r"[ \t\r\f\v]+", " ", line)
    return line.strip()


def download_source(raw_root: Path) -> tuple[Path, Path]:
    pdf_path = raw_root / "stmichaeltravis-sayings-alphabetical.pdf"
    txt_path = raw_root / "stmichaeltravis-sayings-alphabetical.txt"
    raw_root.mkdir(parents=True, exist_ok=True)
    if not pdf_path.exists() or pdf_path.stat().st_size == 0:
        response = requests.get(SOURCE_URL, timeout=60, headers={"User-Agent": USER_AGENT})
        response.raise_for_status()
        if not response.content.startswith(b"%PDF"):
            raise RuntimeError("Direct Desert Fathers source did not return a PDF")
        pdf_path.write_bytes(response.content)
    if not txt_path.exists() or txt_path.stat().st_size == 0:
        subprocess.run(["pdftotext", "-layout", str(pdf_path), str(txt_path)], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return pdf_path, txt_path


def probe_original_archive_blocker(raw_root: Path) -> Path:
    evidence_path = raw_root / "archive-normal-access-probe.json"
    probes: list[dict[str, Any]] = []
    try:
        meta = requests.get(ARCHIVE_METADATA_URL, timeout=30, headers={"User-Agent": USER_AGENT})
        probes.append(
            {
                "url": ARCHIVE_METADATA_URL,
                "status_code": meta.status_code,
                "content_type": meta.headers.get("content-type", ""),
                "bytes": len(meta.content),
                "ok": meta.ok,
            }
        )
    except requests.RequestException as exc:
        probes.append({"url": ARCHIVE_METADATA_URL, "error": repr(exc), "ok": False})
    for filename in [
        "sayingsofdesertf0000unse_r4z8_djvu.txt",
        "sayingsofdesertf0000unse_r4z8.pdf",
        "sayingsofdesertf0000unse_r4z8.epub",
        "sayingsofdesertf0000unse_r4z8_hocr.html",
    ]:
        url = ARCHIVE_DOWNLOAD_BASE + filename
        try:
            response = requests.get(url, timeout=30, headers={"User-Agent": USER_AGENT}, stream=True)
            snippet = next(response.iter_content(160), b"") if response.ok else response.content[:160]
            probes.append(
                {
                    "url": url,
                    "status_code": response.status_code,
                    "content_type": response.headers.get("content-type", ""),
                    "content_length": response.headers.get("content-length", ""),
                    "final_url": response.url,
                    "snippet": snippet.decode("utf-8", errors="replace"),
                    "ok": response.ok,
                }
            )
            response.close()
        except requests.RequestException as exc:
            probes.append({"url": url, "error": repr(exc), "ok": False})
    download_probes = probes[1:]
    successful_full_text = [probe for probe in download_probes if probe.get("ok")]
    if successful_full_text:
        result = "original_archive_full_text_unexpectedly_available"
    elif download_probes and all(probe.get("status_code") in {401, 403} for probe in download_probes):
        result = "original_archive_item_metadata_available_but_full_text_downloads_still_access_blocked"
    else:
        result = "original_archive_blocker_not_confirmed"
    payload = {
        "checked_at": NOW,
        "candidate_id": CANDIDATE_ID,
        "archive_metadata_url": ARCHIVE_METADATA_URL,
        "result": result,
        "probes": probes,
        "no_ingestion_performed": True,
    }
    evidence_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if result == "original_archive_full_text_unexpectedly_available":
        raise RuntimeError("Archive.org full-text source unexpectedly became available; reroute source policy instead of asserting blocker")
    if result == "original_archive_blocker_not_confirmed":
        raise RuntimeError("Archive.org full-text access blocker was not conclusively confirmed")
    return evidence_path


def extract_body(text: str) -> str:
    start = text.find("\f               PROLOGUE")
    if start == -1:
        start = text.find("PROLOGUE\nThis book")
    if start == -1:
        raise RuntimeError("Could not find ancient Prologue/body start in Desert Fathers PDF text")
    end = text.find("\f                            Glossary", start)
    if end == -1:
        end = text.find("\n                            Glossary", start)
    if end == -1:
        raise RuntimeError("Could not find Glossary/body end in Desert Fathers PDF text")
    return text[start:end]


def is_page_noise(line: str) -> bool:
    if not line:
        return False
    if re.fullmatch(r"\[\s*\d+\s*\]", line):
        return True
    if re.fullmatch(r"\[\s*[ivxlcdm]+\s*\]", line, flags=re.I):
        return True
    if re.fullmatch(r"\d+\]\s+The Sayings of the Desert Fathers", line):
        return True
    if re.fullmatch(r"The Sayings of the Desert Fathers\s+\[\s*\d+\s*\]", line):
        return True
    if re.fullmatch(r"[ivxlcdm]+\]\s+Prologue", line, flags=re.I):
        return True
    if re.fullmatch(r"Prologue\s+\[\s*[ivxlcdm]+\s*\]", line, flags=re.I):
        return True
    if re.fullmatch(r"\[?\s*\d+\s*\]?", line) and len(line) <= 7:
        return True
    if re.fullmatch(r"[A-Z][A-Za-z .\'-]{2,45}\s+\[?\s*\d+\s*\]?", line):
        return True
    return False


def cleaned_body_lines(body: str) -> list[str]:
    lines: list[str] = []
    for page in body.split("\f"):
        for raw in page.splitlines():
            line = normalize_line(raw)
            if is_page_noise(line):
                continue
            if line in {"THE SAYINGS of the DESERT FATHERS", "The Sayings of the Desert Fathers"}:
                continue
            lines.append(line)
        lines.append("")
    # Collapse runs of blank lines.
    collapsed: list[str] = []
    for line in lines:
        if not line and (not collapsed or not collapsed[-1]):
            continue
        collapsed.append(line)
    while collapsed and not collapsed[-1]:
        collapsed.pop()
    return collapsed


def chapter_key(line: str) -> str | None:
    marker = re.sub(r"[^A-Z]", "", line.upper())
    marker = OCR_MARKER_ALIASES.get(marker, marker)
    if marker in CHAPTER_MARKERS and len(line) <= len(marker) + 8:
        return marker
    return None


def split_chapters(lines: list[str]) -> dict[str, list[str]]:
    chapters: dict[str, list[str]] = {}
    current: str | None = None
    for line in lines:
        marker = chapter_key(line)
        if marker:
            current = marker
            chapters.setdefault(current, [])
            continue
        if current is None:
            continue
        chapters[current].append(line)
    if "PROLOGUE" not in chapters or "ALPHA" not in chapters or "OMEGA" not in chapters:
        raise RuntimeError(f"Unexpected Desert Fathers chapter markers: {sorted(chapters)}")
    return chapters


def is_heading(line: str) -> bool:
    if not line or len(line) > 90:
        return False
    letters = [ch for ch in line if ch.isalpha()]
    if not letters:
        return False
    upper = sum(1 for ch in letters if ch.upper() == ch)
    return upper / len(letters) > 0.78 and not re.search(r"[.!?;:]$", line)


def starts_new_paragraph(line: str) -> bool:
    return bool(re.match(r"\d+\.\s", line) or re.match(r"[a-z]\.?\s", line))


def is_saying_start(paragraph: str) -> bool:
    return bool(
        re.match(r"\d+\.\s*", paragraph)
        or re.match(r"[a-z]\.\s", paragraph)
        or re.match(r"[IVXLCDM]+[.,]\s", paragraph)
        or is_narrative_saying_start(paragraph)
    )


def is_first_saying_start(paragraph: str) -> bool:
    return bool(
        re.match(r"1\.\s*", paragraph)
        or re.match(r"a\.\s", paragraph)
        or re.match(r"I[.,]\s", paragraph)
        or is_narrative_saying_start(paragraph)
    )


def is_narrative_saying_start(paragraph: str) -> bool:
    return bool(
        re.match(
            r"(They said|It was said|Someone asked|Some (?:Fathers|brothers|old men)|"
            r"A brother (?:asked|came|said)|A certain brother|An? old man|"
            r"The old man|One day|I,\s*It was said)\b",
            paragraph,
        )
    )


def paragraphize(lines: list[str]) -> list[str]:
    paragraphs: list[str] = []
    current = ""

    def flush() -> None:
        nonlocal current
        if current.strip():
            paragraphs.append(current.strip())
        current = ""

    for line in lines:
        if not line:
            flush()
            continue
        if is_heading(line):
            flush()
            paragraphs.append(f"## {line}")
            continue
        if starts_new_paragraph(line):
            flush()
        if current.endswith("-") and line and line[0].islower():
            current = current[:-1] + line
        elif current:
            current += " " + line
        else:
            current = line
    flush()
    # Remove duplicated empty/short artifacts and normalize leftover spaces.
    out: list[str] = []
    for para in paragraphs:
        para = re.sub(r"\s+", " ", para).strip()
        para = re.sub(r"\b[0-9oOlI]{1,3}\s*\]\s*The Sayings of the Desert Fathers\s*", "", para)
        para = re.sub(r"\b[A-Z][A-Za-z ().\'-]{1,80}\s+\[\s*\d{1,3}\s*", "", para)
        para = para.replace(" .", ".").replace(" ,", ",").strip()
        if re.fullmatch(r"[A-Z][a-z]+,?", para):
            continue
        if para and (not out or out[-1] != para):
            out.append(para)
    return out


def split_editorial_headnotes(chapter_key_name: str, paragraphs: list[str]) -> tuple[list[str], list[dict[str, str]]]:
    """Separate edition biographical headnotes from numbered saying body text.

    The Ward edition often places unnumbered biographical/editorial paragraphs
    immediately after an Abba heading and before the numbered sayings. Preserve
    those paragraphs verbatim, but keep them out of the prepared patristic body
    so future ingestion has an explicit role boundary.
    """
    body: list[str] = []
    headnotes: list[dict[str, str]] = []
    current_heading: str | None = None
    pending_headnote: list[str] = []
    seen_saying_under_heading = False

    def flush_pending() -> None:
        nonlocal pending_headnote
        if current_heading and pending_headnote:
            headnotes.append(
                {
                    "chapter_key": chapter_key_name,
                    "chapter_title": DISPLAY_TITLES[chapter_key_name],
                    "heading": current_heading,
                    "text": "\n\n".join(pending_headnote),
                    "role": "editorial_headnote",
                }
            )
            pending_headnote = []

    for paragraph in paragraphs:
        if paragraph.startswith("## "):
            flush_pending()
            current_heading = paragraph.removeprefix("## ").strip()
            seen_saying_under_heading = False
            body.append(paragraph)
            continue
        if current_heading and not seen_saying_under_heading:
            if not is_first_saying_start(paragraph):
                pending_headnote.append(paragraph)
                continue
            flush_pending()
            seen_saying_under_heading = True
        elif current_heading and is_saying_start(paragraph):
            flush_pending()
        body.append(paragraph)
    flush_pending()
    return body, headnotes


def markdown_frontmatter(title: str, sequence: int | None = None) -> str:
    data: dict[str, Any] = {
        "title": title,
        "author": "Desert Fathers",
        "work": "Sayings of the Desert Fathers, Alphabetical Collection",
        "source": "Direct public PDF mirror; Benedicta Ward translation; user-rights-approved",
        "source_url": SOURCE_URL,
        "status": "cleaned",
        "cleanup_status": "archive_cleaned",
        "cleaned_at": NOW,
        "no_ingestion_performed": True,
    }
    if sequence is not None:
        data["sequence"] = sequence
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip() + "\n---\n\n"


def write_chapters(target: Path, chapters: dict[str, list[str]]) -> tuple[list[dict[str, str]], list[dict[str, Any]], list[dict[str, str]]]:
    chapter_dir = target / "chapters"
    chapter_dir.mkdir(parents=True, exist_ok=True)
    order = ["PROLOGUE", *LETTER_ORDER]
    cleaned_files: list[dict[str, str]] = []
    fragment_rows: list[dict[str, Any]] = []
    headnote_rows: list[dict[str, str]] = []
    for sequence, key in enumerate(order, 1):
        if key not in chapters:
            continue
        title = DISPLAY_TITLES[key]
        paragraphs = paragraphize(chapters[key])
        paragraphs, chapter_headnotes = split_editorial_headnotes(key, paragraphs)
        headnote_rows.extend(chapter_headnotes)
        parts = [
            markdown_frontmatter(title, sequence),
            f"# {title}\n\n",
            (
                "_Cleaned from the directly downloadable PDF text layer. Publisher front matter, "
                "foreword, glossary, bibliography, indices, and separated biographical/editorial headnotes "
                "are documented outside the body chapters, not promoted here._\n\n"
            ),
        ]
        for paragraph in paragraphs:
            if paragraph.startswith("## "):
                parts.append(paragraph + "\n\n")
            else:
                parts.append(paragraph + "\n\n")
        path = chapter_dir / f"chapter_{sequence:03d}_{key.lower()}.md"
        path.write_text("".join(parts).rstrip() + "\n", encoding="utf-8")
        cleaned_files.append({"path": rel(path, target), "sha256": sha256(path), "role": "patristic_body"})
        fragment_rows.append(
            {
                "chapter_key": key,
                "title": title,
                "paragraphs": len(paragraphs),
                "body_chars": sum(len(p) for p in paragraphs),
                "separated_editorial_headnotes": len(chapter_headnotes),
                "no_ingestion_performed": True,
            }
        )
    return cleaned_files, fragment_rows, headnote_rows


def write_notes(target: Path) -> dict[str, str]:
    path = target / "notes.md"
    path.write_text(
        "".join(
            [
                markdown_frontmatter("Notes for Sayings of the Desert Fathers, Alphabetical Collection"),
                "# Notes for Sayings of the Desert Fathers, Alphabetical Collection\n\n",
                "- G014 rechecked the original Archive.org candidate: metadata is public, but direct unauthenticated full-text/PDF/EPUB/OCR downloads still return access-control errors, so that item was not used as source text.\n",
                "- The promoted text comes from a separate normal-access PDF mirror that returned HTTP 200 without login or access-control bypass.\n",
                "- Rights status is `user_rights_approved` under the user's explicit Desert Fathers review.\n",
                "- Publisher/editor front matter, preface, foreword, glossary, bibliography, chronological table, and indices were excluded from body chapters. Edition biographical/editorial headnotes before numbered sayings were preserved separately in `editorial_headnotes.md`.\n",
                "- Page headers, page numbers, and PDF layout artifacts were removed; wording was not paraphrased.\n",
                "- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.\n",
            ]
        ),
        encoding="utf-8",
    )
    return {"path": "notes.md", "sha256": sha256(path), "role": "source_boundary_notes"}


def write_editorial_headnotes(target: Path, headnote_rows: list[dict[str, str]]) -> dict[str, str]:
    path = target / "editorial_headnotes.md"
    parts = [
        markdown_frontmatter("Separated Editorial Headnotes for Sayings of the Desert Fathers"),
        "# Separated Editorial Headnotes for Sayings of the Desert Fathers\n\n",
        (
            "_These edition headnotes/preambles appeared before numbered sayings in the source. "
            "They are preserved verbatim for source context but are explicitly not part of the "
            "prepared patristic body chapters._\n\n"
        ),
    ]
    for row in headnote_rows:
        parts.append(f"## {row['chapter_title']} — {row['heading']}\n\n")
        parts.append(row["text"].rstrip() + "\n\n")
    if not headnote_rows:
        parts.append("_No separated headnotes were detected._\n")
    path.write_text("".join(parts).rstrip() + "\n", encoding="utf-8")
    return {"path": "editorial_headnotes.md", "sha256": sha256(path), "role": "editorial_headnotes"}


def replace_dir(final_dir: Path, tmp_dir: Path) -> None:
    backup = final_dir.with_name(final_dir.name + ".__backup__")
    if backup.exists():
        shutil.rmtree(backup)
    if final_dir.exists():
        final_dir.rename(backup)
    tmp_dir.rename(final_dir)
    if backup.exists():
        shutil.rmtree(backup)


def write_manifest(root: Path, target: Path, raw_files: list[Path], cleaned_files: list[dict[str, str]], chapter_rows: list[dict[str, Any]]) -> None:
    def source_role(path: Path) -> str:
        if path.name == "stmichaeltravis-sayings-alphabetical.pdf":
            return "promoted_source_pdf"
        if path.name == "stmichaeltravis-sayings-alphabetical.txt":
            return "promoted_source_text_layer"
        if path.name == "archive-normal-access-probe.json":
            return "excluded_archive_access_probe"
        if path.name == "desert-fathers-alphabetical-cleaning-manifest.jsonl":
            return "cleaning_manifest"
        return "source_cache"

    manifest = {
        "saint": "Desert Fathers",
        "saint_slug": "desert-fathers",
        "recognized_by_evidence": [
            {
                "source": "Source title page",
                "url": SOURCE_URL,
                "accessed_at": TODAY,
                "evidence": "The source identifies the work as The Sayings of the Desert Fathers: The Alphabetical Collection.",
            },
            {
                "source": "Received collection lane",
                "url": "patristics/local_archive_blockers.md",
                "accessed_at": TODAY,
                "evidence": "The archive treats the Alphabetical Collection as a tier_c received Desert Fathers collection.",
            },
        ],
        "authorship_tier": "tier_c_received_collection",
        "work_title": "Sayings of the Desert Fathers, Alphabetical Collection",
        "work_slug": "sayings-alphabetical-collection",
        "genre": "sayings_collection",
        "language_original": "grc",
        "language_text": "en",
        "translator": "Benedicta Ward, SLG",
        "edition": "Cistercian Publications text, direct public PDF mirror, user-rights-approved",
        "translation_context": "user_rights_approved_modern_translation",
        "source_urls": [SOURCE_URL, ARCHIVE_METADATA_URL],
        "download_urls": [SOURCE_URL],
        "source_chapter_count": len(chapter_rows),
        "separated_editorial_headnote_count": sum(int(row.get("separated_editorial_headnotes", 0)) for row in chapter_rows),
        "source_page_sha256": sha256(raw_files[0]) if raw_files else "",
        "accessed_at": TODAY,
        "rights_status": "user_rights_approved",
        "source_trust_tier": 4,
        "file_layout": "chapters",
        "raw_files": [raw_file_entry(path, root, source_role(path)) for path in raw_files],
        "cleaned_files": cleaned_files,
        "cleanup_status": "cleaned",
        "cleanup_operations": [
            "original_archive_controlled_item_rechecked_without_bypass",
            "normal_access_public_pdf_downloaded",
            "pdftotext_layout_extracted",
            "publisher_frontmatter_foreword_glossary_bibliography_indices_separated",
            "biographical_editorial_headnotes_separated_from_body_chapters",
            "ancient_prologue_and_alphabetical_sayings_retained",
            "page_headers_and_page_numbers_removed",
            "markdown_normalized",
        ],
        "notes_policy": "Front matter, foreword, glossary, bibliography, and indices documented in notes.md; edition headnotes/preambles preserved in editorial_headnotes.md; numbered sayings promoted in body chapters",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "future_ingestion_policy": "Use chapter Markdown as prepared body only; do not ingest editorial_headnotes.md unless a future policy explicitly includes edition context.",
        "candidate_id": CANDIDATE_ID,
        "generated_at": NOW,
    }
    (target / "manifest.yaml").write_text(
        yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100),
        encoding="utf-8",
    )


def write_raw_manifest(raw_root: Path, chapter_rows: list[dict[str, Any]]) -> Path:
    path = raw_root / "desert-fathers-alphabetical-cleaning-manifest.jsonl"
    write_jsonl(path, chapter_rows)
    return path


def update_candidate_sources(root: Path, pdf_path: Path, manifest_path: Path) -> None:
    path = root / "patristics/candidate_sources.jsonl"
    rows = read_jsonl(path)
    for row in rows:
        if row.get("candidate_id") != CANDIDATE_ID:
            continue
        row.update(
            {
                "status": "accepted_manifested",
                "cleanup_status": "cleaned",
                "cleaned_at": NOW,
                "repo_status": "prepared_not_ingested",
                "download_url": SOURCE_URL,
                "download_status": "downloaded",
                "downloaded_at": NOW,
                "source_url": SOURCE_URL,
                "local_raw_path": rel(pdf_path, root),
                "source_roles": {
                    rel(pdf_path, root): "promoted_source_pdf",
                    f"{RAW_ROOT}/archive-normal-access-probe.json": "excluded_archive_access_probe",
                },
                "raw_bytes": pdf_path.stat().st_size,
                "raw_sha256": sha256(pdf_path),
                "manifest_path": rel(manifest_path, root),
                "manifest_paths": [rel(manifest_path, root)],
                "rights_status": "user_rights_approved",
                "source_trust_tier": 4,
                "confidence": "medium",
                "reason": (
                    "G014 found and downloaded a separate normal-access public PDF mirror under the user's "
                    "Desert Fathers rights approval; the original Archive.org candidate remains access-blocked "
                    "for unauthenticated full-text downloads."
                ),
                "next_action": "spotproof_desert_fathers_pdf_against_cleaned_markdown_before_any_ingestion",
                "future_ingestion_policy": "Use manifest cleaned_files with role=patristic_body only; editorial_headnotes.md is preserved context, not prepared body.",
                "no_ingestion_performed": True,
            }
        )
        row.pop("cleanup_blocker", None)
    write_jsonl(path, rows)


def append_download_log(root: Path, pdf_path: Path) -> None:
    path = root / "patristics/download_log.jsonl"
    rows = read_jsonl(path)
    local_path = rel(pdf_path, root)
    entry = {
        "batch_id": BATCH_ID,
        "downloaded_at": NOW,
        "download_url": SOURCE_URL,
        "local_path": local_path,
        "bytes": pdf_path.stat().st_size,
        "sha256": sha256(pdf_path),
        "content_type": "application/pdf",
        "status": "downloaded",
        "candidate_ids": [CANDIDATE_ID],
        "saints": ["Desert Fathers"],
        "works": ["Sayings of the Desert Fathers, Alphabetical Collection"],
        "rights_status": "user_rights_approved",
        "source_trust_tier": 4,
        "source_role": "promoted_source_pdf",
        "no_ingestion_performed": True,
    }
    for row in rows:
        if row.get("batch_id") == BATCH_ID and row.get("local_path") == local_path:
            row.update(entry)
            break
    else:
        rows.append(entry)
    write_jsonl(path, rows)


def update_blockers(root: Path) -> None:
    path = root / "patristics/local_archive_blockers.md"
    path.write_text(
        "".join(
            [
                "---\n",
                "title: Local Archive Cleaning Blockers\n",
                f"generated_at: {NOW}\n",
                "no_ingestion_performed: true\n",
                "---\n\n",
                "# Local Archive Cleaning Blockers\n\n",
                "All previously recorded local archive cleaning blockers from G010–G014 are resolved or promoted where current source quality and rights/locality passed.\n\n",
                "| Candidate | Saint / Lane | Work | Blocker | Next action |\n",
                "|---|---|---|---|---|\n",
                "| _none_ | — | — | — | — |\n",
            ]
        ),
        encoding="utf-8",
    )


def append_progress(root: Path, chapter_rows: list[dict[str, Any]], manifest_path: Path) -> None:
    progress = root / "patristics/progress.md"
    total_chars = sum(int(row["body_chars"]) for row in chapter_rows)
    total_headnotes = sum(int(row.get("separated_editorial_headnotes", 0)) for row in chapter_rows)
    section = [
        f"\n## Checkpoint G014 Desert Fathers normal-access source — {NOW}\n\n",
        "- Rechecked the original Archive.org Alphabetical Collection item; metadata is public, but normal unauthenticated full-text/PDF/EPUB/OCR downloads remain access-blocked, so it was not used as source text.\n",
        "- Found and downloaded a separate normal-access public PDF mirror for the Ward `Sayings of the Desert Fathers: The Alphabetical Collection` under the user's Desert Fathers rights approval.\n",
        f"- Promoted {len(chapter_rows)} chapters (prologue plus alphabetic sections) with {total_chars} cleaned body characters; separated {total_headnotes} edition headnotes/preambles into `editorial_headnotes.md` outside the body chapters.\n",
        f"- Manifest: `{rel(manifest_path, root)}`.\n",
        "- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.\n\n",
        "| Chapter | Paragraphs | Body chars | Separated headnotes |\n",
        "|---|---:|---:|---:|\n",
    ]
    for row in chapter_rows:
        section.append(f"| {row['title']} | {row['paragraphs']} | {row['body_chars']} | {row.get('separated_editorial_headnotes', 0)} |\n")
    existing = progress.read_text(encoding="utf-8") if progress.exists() else ""
    pattern = re.compile(r"\n## Checkpoint G014 Desert Fathers normal-access source .*?(?=\n## Checkpoint G\d{3} |\Z)", re.S)
    rendered = "".join(section)
    progress.write_text(pattern.sub(rendered, existing) if pattern.search(existing) else existing + rendered, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Clean and promote Desert Fathers Alphabetical Collection")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    raw_root = root / RAW_ROOT
    pdf_path, txt_path = download_source(raw_root)
    access_evidence = probe_original_archive_blocker(raw_root)

    raw_text = txt_path.read_text(encoding="utf-8", errors="replace")
    body = extract_body(raw_text)
    lines = cleaned_body_lines(body)
    chapters = split_chapters(lines)

    target = root / TARGET_DIR
    tmp_target = target.with_name(target.name + ".__tmp__")
    if tmp_target.exists():
        shutil.rmtree(tmp_target)
    cleaned_files, chapter_rows, headnote_rows = write_chapters(tmp_target, chapters)
    notes_entry = write_notes(tmp_target)
    cleaned_files.append(notes_entry)
    headnotes_entry = write_editorial_headnotes(tmp_target, headnote_rows)
    cleaned_files.append(headnotes_entry)
    raw_manifest = write_raw_manifest(raw_root, chapter_rows)
    raw_files = [pdf_path, txt_path, raw_manifest, access_evidence]
    write_manifest(root, tmp_target, raw_files, cleaned_files, chapter_rows)
    replace_dir(target, tmp_target)

    update_candidate_sources(root, pdf_path, target / "manifest.yaml")
    append_download_log(root, pdf_path)
    update_blockers(root)
    append_progress(root, chapter_rows, target / "manifest.yaml")

    result = {
        "batch_id": BATCH_ID,
        "candidate_id": CANDIDATE_ID,
        "promoted": True,
        "manifest_path": rel(target / "manifest.yaml", root),
        "chapters": len(chapter_rows),
        "body_chars": sum(int(row["body_chars"]) for row in chapter_rows),
        "separated_editorial_headnotes": len(headnote_rows),
        "raw_pdf": rel(pdf_path, root),
        "archive_probe": rel(access_evidence, root),
        "no_ingestion_performed": True,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
