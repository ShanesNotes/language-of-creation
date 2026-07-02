#!/usr/bin/env python3
"""Recover Athanasius' Letters to Serapion from PG26 original Greek HTML.

G013 resolves the CAND-0013 blocker by proving the local NPNF2-04 PDF does not
contain the four dogmatic Letters to Serapion, then using normal public access
to CatholicLibrary's synchronized page to recover the original Greek side of the
PG26 text. The modern English synchronization layer is retained only in ignored
raw provenance and is not promoted.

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
import time
import unicodedata
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import lxml.html
import requests
import yaml


USER_AGENT = "orthodoxphronema-patristics-archive-prep/0.1"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
BATCH_ID = "G013-SERAPION-PG26-RECOVERY"
CANDIDATE_ID = "CAND-0013"
DOC_ID = "/Synchronized-EN/npnf.Athanasius.EpistlestoSerapion.en.html"
SEED_URL = (
    "https://catholiclibrary.org/library/view?chunk.id=00000003"
    "&docId=%2FSynchronized-EN%2Fnpnf.Athanasius.EpistlestoSerapion.en.html"
)
RAW_ROOT = ".local/patristics_raw/g013/athanasius-serapion"
NPNF_RAW = ".local/patristics_raw/ccel/npnf204.pdf"
TARGET_DIR = "patristics/athanasius-of-alexandria/letters-to-serapion-on-the-holy-spirit"


@dataclass(frozen=True)
class EpistleSpec:
    number: int
    title: str
    slug: str
    start_chunk: str
    label: str


EPISTLES = [
    EpistleSpec(
        number=1,
        title="Epistle I: To Serapion Concerning the Holy Spirit",
        slug="epistle-i-to-serapion-concerning-the-holy-spirit",
        start_chunk="00000003",
        label="Ep. I",
    ),
    EpistleSpec(
        number=2,
        title="Epistle II: Against Those Saying the Son Is a Creature",
        slug="epistle-ii-against-those-saying-the-son-is-a-creature",
        start_chunk="00000071",
        label="Ep. II",
    ),
    EpistleSpec(
        number=3,
        title="Epistle III: Concerning the Holy Spirit",
        slug="epistle-iii-concerning-the-holy-spirit",
        start_chunk="00000089",
        label="Ep. III",
    ),
    EpistleSpec(
        number=4,
        title="Epistle IV: Likewise Concerning the Holy Spirit",
        slug="epistle-iv-likewise-concerning-the-holy-spirit",
        start_chunk="00000103",
        label="Ep. IV",
    ),
]


@dataclass
class ChunkRecord:
    chunk_id: str
    url: str
    toc_label: str
    epistle_number: int
    section_number: int | None
    greek_text: str
    english_chars: int
    greek_chars: int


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


def greek_count(text: str) -> int:
    return sum(1 for ch in text if "\u0370" <= ch <= "\u03ff" or "\u1f00" <= ch <= "\u1fff")


def latin_count(text: str) -> int:
    return sum(1 for ch in text if ("A" <= ch <= "Z") or ("a" <= ch <= "z"))


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("∆", "Δ").replace("Ω", "Ω")
    text = text.replace("\u00ad", "")
    text = text.replace("\xa0", " ")
    text = text.replace("“", "«").replace("”", "»")
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    text = re.sub(r"\s+([,.;:··])", r"\1", text)
    text = re.sub(r"([«])\s+", r"\1", text)
    text = re.sub(r"\s+([»])", r"\1", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def html_node_text(node: lxml.html.HtmlElement) -> str:
    html = lxml.html.tostring(node, encoding="unicode")
    html = re.sub(r"(?i)<br\s*/?>", "\n", html)
    text = lxml.html.fromstring(f"<div>{html}</div>").text_content()
    lines = [normalize_text(line) for line in text.splitlines()]
    lines = [line for line in lines if line]
    return normalize_text("\n".join(lines) if len(lines) > 1 else " ".join(lines))


def fetch_html(url: str, cache_path: Path) -> str:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    if cache_path.exists() and cache_path.stat().st_size > 0:
        return cache_path.read_text(encoding="utf-8", errors="replace")
    response = requests.get(url, timeout=45, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    cache_path.write_bytes(response.content)
    time.sleep(0.05)
    return response.content.decode("utf-8", errors="replace")


def extract_toc(seed_html: str) -> list[dict[str, str]]:
    doc = lxml.html.fromstring(seed_html)
    toc_nodes = doc.xpath('//*[@id="toc"]')
    if not toc_nodes:
        raise RuntimeError("Could not find CatholicLibrary TOC in Serapion seed page")
    toc: list[dict[str, str]] = []
    for link in toc_nodes[0].xpath('.//a[@href]'):
        href = link.get("href") or ""
        match = re.search(r"chunk\.id=([^&;]+)", href)
        if not match:
            continue
        toc.append(
            {
                "chunk_id": match.group(1),
                "url": urljoin("https://catholiclibrary.org", href),
                "label": " ".join(link.text_content().split()),
            }
        )
    if not toc:
        raise RuntimeError("Serapion TOC did not expose chunk links")
    return toc


def parse_section_number(label: str) -> int | None:
    match = re.match(r"\s*(\d+)\.", label)
    if match:
        return int(match.group(1))
    # Title chunks for epistles II-IV also contain section 1 in the body.
    if label.lower().startswith(("epistle two", "letter iii", "epistle four")):
        return 1
    return None


def group_toc_by_epistle(toc: list[dict[str, str]]) -> dict[int, list[dict[str, str]]]:
    starts = {spec.start_chunk: spec.number for spec in EPISTLES}
    grouped: dict[int, list[dict[str, str]]] = {spec.number: [] for spec in EPISTLES}
    current: int | None = None
    for row in toc:
        if row["chunk_id"] in starts:
            current = starts[row["chunk_id"]]
        if current is not None:
            grouped[current].append(row)
    missing = [spec.start_chunk for spec in EPISTLES if not grouped[spec.number]]
    if missing:
        raise RuntimeError(f"Missing Serapion epistle starts: {missing}")
    return grouped


def extract_chunk_record(root: Path, raw_root: Path, row: dict[str, str], epistle_number: int) -> ChunkRecord:
    chunk_id = row["chunk_id"]
    html_text = fetch_html(row["url"], raw_root / "catholiclibrary-pages" / f"{chunk_id}.html")
    doc = lxml.html.fromstring(html_text)
    greek_nodes = doc.xpath('//*[@id="content2"]')
    english_nodes = doc.xpath('//*[@id="content1"]')
    if not greek_nodes:
        raise RuntimeError(f"No original-language content2 found for chunk {chunk_id}")
    greek_text = html_node_text(greek_nodes[0])
    if greek_count(greek_text) < 20:
        raise RuntimeError(f"Chunk {chunk_id} has too little Greek text after extraction")
    english_chars = latin_count(english_nodes[0].text_content()) if english_nodes else 0
    return ChunkRecord(
        chunk_id=chunk_id,
        url=row["url"],
        toc_label=row["label"],
        epistle_number=epistle_number,
        section_number=parse_section_number(row["label"]),
        greek_text=greek_text,
        english_chars=english_chars,
        greek_chars=greek_count(greek_text),
    )


def write_npnf_evidence(root: Path, raw_root: Path) -> Path:
    evidence_path = raw_root / "npnf204-serapion-evidence.txt"
    pdf = root / NPNF_RAW
    lines = [
        "G013 NPNF2-04 locality/source-mapping evidence\n",
        "==============================================\n\n",
        f"PDF checked: {NPNF_RAW}\n",
    ]
    if not pdf.exists():
        lines.append("Result: local NPNF2-04 PDF was not present during G013 evidence extraction.\n")
        evidence_path.write_text("".join(lines), encoding="utf-8")
        raise RuntimeError("Cannot promote Serapion without local NPNF2-04 source-boundary evidence PDF")

    txt_path = raw_root / "npnf204-pdftotext.txt"
    try:
        if not txt_path.exists() or txt_path.stat().st_size == 0:
            subprocess.run(["pdftotext", "-layout", str(pdf), str(txt_path)], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        text = txt_path.read_text(encoding="utf-8", errors="replace")
    except (FileNotFoundError, subprocess.CalledProcessError) as exc:
        lines.append(f"Result: pdftotext unavailable or failed: {exc}\n")
        evidence_path.write_text("".join(lines), encoding="utf-8")
        raise RuntimeError(f"Cannot promote Serapion without pdftotext NPNF2-04 source-boundary evidence: {exc}") from exc

    required_evidence = [
        "Ad Serapionem Orationes IV",
        "Migne",
        "most important work omitted in",
        "the present volume",
    ]
    if not all(needle.lower() in text.lower() for needle in required_evidence):
        lines.append("Result: required omission evidence was not found in the NPNF2-04 text layer.\n")
        evidence_path.write_text("".join(lines), encoding="utf-8")
        raise RuntimeError("Cannot promote Serapion: NPNF2-04 omission evidence was not found")

    needles = ["Ad Serapionem Orationes IV", "not within the scope", "Serapion"]
    snippets: list[str] = []
    raw_lines = text.splitlines()
    for index, line in enumerate(raw_lines):
        if any(needle.lower() in line.lower() for needle in needles):
            start = max(0, index - 3)
            end = min(len(raw_lines), index + 4)
            snippet = "\n".join(f"{lineno + 1}: {raw_lines[lineno]}" for lineno in range(start, end))
            if snippet not in snippets:
                snippets.append(snippet)
    lines.extend(
        [
            f"pdftotext_file: {rel(txt_path, root)}\n",
            "Result: NPNF2-04 contains Serapion references and a separate 'To Serapion, concerning death of Arius' item, "
            "but its appendix listing states 'Ad Serapionem Orationes IV. (Migne xxvi. 529-676)' is not within the volume scope.\n\n",
            "Relevant snippets:\n\n",
        ]
    )
    for snippet in snippets[:12]:
        lines.append(snippet + "\n\n")
    evidence_path.write_text("".join(lines).rstrip() + "\n", encoding="utf-8")
    return evidence_path


def markdown_frontmatter(title: str, sequence: int | None = None) -> str:
    data: dict[str, Any] = {
        "title": title,
        "author": "Athanasius of Alexandria",
        "work": "Letters to Serapion on the Holy Spirit",
        "source": "CatholicLibrary synchronized PG26 HTML; original Greek side only",
        "source_url": SEED_URL,
        "status": "cleaned",
        "cleanup_status": "archive_cleaned",
        "cleaned_at": NOW,
        "no_ingestion_performed": True,
    }
    if sequence is not None:
        data["sequence"] = sequence
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip() + "\n---\n\n"


def write_chapters(target: Path, grouped_records: dict[int, list[ChunkRecord]]) -> list[dict[str, str]]:
    chapters = target / "chapters"
    chapters.mkdir(parents=True, exist_ok=True)
    cleaned: list[dict[str, str]] = []
    spec_by_number = {spec.number: spec for spec in EPISTLES}
    for epistle_number, records in sorted(grouped_records.items()):
        spec = spec_by_number[epistle_number]
        parts = [
            markdown_frontmatter(spec.title, spec.number),
            f"# {spec.title}\n\n",
            (
                "_Original Greek text recovered from the PG26 side of CatholicLibrary's synchronized "
                "public HTML. The modern English synchronization layer is retained only in raw provenance "
                "and is not promoted here._\n\n"
            ),
        ]
        for record in records:
            label = f"{spec.label}.heading" if record.section_number is None else f"{spec.label}.{record.section_number}"
            parts.append(f"[{label}; chunk {record.chunk_id}] {record.greek_text}\n\n")
        path = chapters / f"chapter_{epistle_number:03d}.md"
        path.write_text("".join(parts).rstrip() + "\n", encoding="utf-8")
        cleaned.append({"path": rel(path, target), "sha256": sha256(path), "role": "patristic_body"})

    notes = target / "notes.md"
    notes.write_text(
        "".join(
            [
                markdown_frontmatter("Notes for Letters to Serapion on the Holy Spirit"),
                "# Notes for Letters to Serapion on the Holy Spirit\n\n",
                "- G013 confirmed that the local CCEL/NPNF2-04 PDF does not contain the four `Ad Serapionem Orationes IV` texts; it lists them as Migne PG26 material outside the volume scope.\n",
                "- G013 therefore used CatholicLibrary's normal public synchronized HTML for the work and promoted only the original Greek `content2` layer.\n",
                "- The synchronized English layer appears to be a modern translation and was not promoted. It remains only inside ignored `.local/` raw provenance files.\n",
                "- Greek compatibility glyphs such as ohm-sign omega and increment-sign delta were Unicode-normalized to canonical Greek characters.\n",
                "- No English translation was generated. No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.\n",
            ]
        ),
        encoding="utf-8",
    )
    cleaned.append({"path": "notes.md", "sha256": sha256(notes), "role": "source_boundary_notes"})
    return cleaned


def replace_dir(final_dir: Path, tmp_dir: Path) -> None:
    backup = final_dir.with_name(final_dir.name + ".__backup__")
    if backup.exists():
        shutil.rmtree(backup)
    if final_dir.exists():
        final_dir.rename(backup)
    tmp_dir.rename(final_dir)
    if backup.exists():
        shutil.rmtree(backup)


def write_raw_fragments(root: Path, raw_root: Path, records: list[ChunkRecord]) -> Path:
    path = raw_root / "serapion-catholiclibrary-pg26-fragments.jsonl"
    rows = [
        {
            "chunk_id": record.chunk_id,
            "url": record.url,
            "toc_label": record.toc_label,
            "epistle_number": record.epistle_number,
            "section_number": record.section_number,
            "greek_text": record.greek_text,
            "greek_chars": record.greek_chars,
            "english_sync_chars_in_raw_page": record.english_chars,
            "promoted_layer": "content2_original_greek",
            "english_sync_layer_promoted": False,
            "no_ingestion_performed": True,
        }
        for record in records
    ]
    write_jsonl(path, rows)
    return path


def write_manifest(root: Path, target: Path, raw_files: list[Path], cleaned_files: list[dict[str, str]], records: list[ChunkRecord]) -> None:
    def source_role(path: Path) -> str:
        if path.name == "serapion-catholiclibrary-pg26-fragments.jsonl":
            return "promoted_source_original_greek_fragments"
        if path.name == "npnf204.pdf":
            return "excluded_source_evidence_not_serapion_letters"
        if path.name == "npnf204-serapion-evidence.txt":
            return "excluded_source_mapping_evidence"
        return "source_cache"

    manifest = {
        "saint": "Athanasius of Alexandria",
        "saint_slug": "athanasius-of-alexandria",
        "recognized_by_evidence": [
            {
                "source": "Orthodox Church in America Lives of the Saints",
                "url": "https://www.oca.org/saints/lives/201540/05/02/101269-saint-athanasius-the-great-patriarch-of-alexandria",
                "accessed_at": TODAY,
                "evidence": "OCA commemorates Saint Athanasius the Great, Patriarch of Alexandria.",
            },
            {
                "source": "CatholicLibrary synchronized PG26 page",
                "url": SEED_URL,
                "accessed_at": TODAY,
                "evidence": "The synchronized page exposes the four Letters to Serapion with an original Greek content layer.",
            },
        ],
        "authorship_tier": "tier_a_direct",
        "work_title": "Letters to Serapion on the Holy Spirit",
        "work_slug": "letters-to-serapion-on-the-holy-spirit",
        "genre": "dogmatic_letters",
        "language_original": "grc",
        "language_text": "grc",
        "translator": "",
        "edition": "Migne Patrologia Graeca 26 / CatholicLibrary synchronized public HTML recovered Greek text",
        "translation_context": "original_language_text_no_translation_generated",
        "source_urls": [SEED_URL],
        "download_urls": sorted({record.url for record in records}),
        "source_chunk_count": len(records),
        "source_page_sha256": sha256(next((path for path in raw_files if path.name.endswith("fragments.jsonl")), raw_files[0])) if raw_files else "",
        "accessed_at": TODAY,
        "rights_status": "cleared_public_domain",
        "source_trust_tier": 5,
        "file_layout": "chapters",
        "raw_files": [raw_file_entry(path, root, source_role(path)) for path in raw_files],
        "cleaned_files": [dict(item, role=item.get("role", "patristic_body")) for item in cleaned_files],
        "cleanup_status": "cleaned",
        "cleanup_operations": [
            "local_npnf204_pdf_checked_and_confirmed_not_source_for_four_serapion_letters",
            "catholiclibrary_synchronized_pg26_html_downloaded_by_normal_public_access",
            "modern_english_sync_layer_not_promoted_due_rights_uncertainty",
            "original_greek_content2_layer_filtered_and_promoted",
            "unicode_nfkc_greek_compatibility_glyph_normalization",
            "markdown_normalized",
        ],
        "notes_policy": "Modern English synchronization layer and source-mapping notes documented in notes.md; original Greek body only promoted",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "future_ingestion_policy": "Use only cleaned chapter files as the prepared Greek body; treat NPNF2-04 raw PDF as excluded source-mapping evidence for this work.",
        "candidate_id": CANDIDATE_ID,
        "generated_at": NOW,
    }
    (target / "manifest.yaml").write_text(
        yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100),
        encoding="utf-8",
    )


def update_candidate_sources(root: Path, raw_fragments: Path, manifest_path: Path, records: list[ChunkRecord]) -> None:
    path = root / "patristics/candidate_sources.jsonl"
    rows = read_jsonl(path)
    raw_entry = raw_file_entry(raw_fragments, root)
    manifest_rel = rel(manifest_path, root)
    for row in rows:
        if row.get("candidate_id") != CANDIDATE_ID:
            continue
        row.update(
            {
                "status": "accepted_manifested",
                "cleanup_status": "cleaned",
                "cleaned_at": NOW,
                "repo_status": "prepared_not_ingested",
                "language_text": "grc",
                "translator": "",
                "edition": "Migne Patrologia Graeca 26 / CatholicLibrary synchronized public HTML recovered Greek text",
                "translation_context": "original_language_text_no_translation_generated",
                "source_url": SEED_URL,
                "download_url": SEED_URL,
                "download_status": "downloaded",
                "downloaded_at": NOW,
                "local_raw_path": f"{NPNF_RAW}; {rel(raw_fragments, root)}",
                "source_roles": {
                    NPNF_RAW: "excluded_source_evidence_not_serapion_letters",
                    rel(raw_fragments, root): "promoted_source_original_greek_fragments",
                },
                "raw_bytes": raw_entry["bytes"],
                "raw_sha256": raw_entry["sha256"],
                "manifest_path": manifest_rel,
                "manifest_paths": [manifest_rel],
                "work_slug": "letters-to-serapion-on-the-holy-spirit",
                "work_title": "Letters to Serapion on the Holy Spirit",
                "rights_status": "cleared_public_domain",
                "source_trust_tier": 5,
                "confidence": "medium",
                "reason": (
                    "G013 confirmed the local NPNF2-04 PDF excludes Ad Serapionem Orationes IV, then "
                    "downloaded CatholicLibrary synchronized PG26 pages by normal public access and promoted only "
                    f"the original Greek layer ({len(records)} source chunks)."
                ),
                "next_action": "spotproof_pg26_serapion_against_source_before_any_ingestion",
                "future_ingestion_policy": "Use manifest cleaned_files with role=patristic_body only; NPNF2-04 is excluded source-mapping evidence for this work.",
                "no_ingestion_performed": True,
            }
        )
        row.pop("cleanup_blocker", None)
    write_jsonl(path, rows)


def append_download_log(root: Path, raw_fragments: Path, records: list[ChunkRecord]) -> None:
    path = root / "patristics/download_log.jsonl"
    rows = read_jsonl(path)
    for row in rows:
        if row.get("local_path") != NPNF_RAW:
            continue
        candidate_ids = [cid for cid in row.get("candidate_ids", []) if cid != CANDIDATE_ID]
        works = [work for work in row.get("works", []) if work != "Letters to Serapion on the Holy Spirit"]
        if candidate_ids != row.get("candidate_ids") or works != row.get("works"):
            row["candidate_ids"] = candidate_ids
            row["works"] = works
            row.setdefault("excluded_candidate_ids", [])
            if CANDIDATE_ID not in row["excluded_candidate_ids"]:
                row["excluded_candidate_ids"].append(CANDIDATE_ID)
            row.setdefault("excluded_works", [])
            if not any(item.get("work") == "Letters to Serapion on the Holy Spirit" for item in row["excluded_works"]):
                row["excluded_works"].append(
                    {
                        "work": "Letters to Serapion on the Holy Spirit",
                        "candidate_id": CANDIDATE_ID,
                        "reason": "G013 confirmed NPNF2-04 lists Ad Serapionem Orationes IV as PG26 material outside the NPNF volume scope.",
                        "evidence_path": f"{RAW_ROOT}/npnf204-serapion-evidence.txt",
                    }
                )
            row["source_role_note"] = "NPNF2-04 remains raw evidence/source for other Athanasius works, but is excluded source evidence for CAND-0013."

    local_path = rel(raw_fragments, root)
    entry = {
        "batch_id": BATCH_ID,
        "downloaded_at": NOW,
        "download_url": SEED_URL,
        "local_path": local_path,
        "bytes": raw_fragments.stat().st_size,
        "sha256": sha256(raw_fragments),
        "content_type": "application/jsonl",
        "status": "downloaded",
        "candidate_ids": [CANDIDATE_ID],
        "saints": ["Athanasius of Alexandria"],
        "works": ["Letters to Serapion on the Holy Spirit"],
        "rights_status": "cleared_public_domain",
        "source_trust_tier": 5,
        "source_chunk_count": len(records),
        "source_role": "promoted_source_original_greek_fragments",
        "promoted_layer": "content2_original_greek",
        "english_sync_layer_promoted": False,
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
    candidate_rows = read_jsonl(root / "patristics/candidate_sources.jsonl")
    desert_fathers_resolved = any(
        row.get("candidate_id") == "CAND-0034"
        and row.get("status") == "accepted_manifested"
        and row.get("cleanup_status") == "cleaned"
        for row in candidate_rows
    )
    if desert_fathers_resolved:
        lines = [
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
        path.write_text("".join(lines), encoding="utf-8")
        return
    lines = [
        "---\n",
        "title: Local Archive Cleaning Blockers\n",
        f"generated_at: {NOW}\n",
        "no_ingestion_performed: true\n",
        "---\n\n",
        "# Local Archive Cleaning Blockers\n\n",
        (
            "G010 resolved/promoted Didache, John Climacus, Isaac, and Evagrius where direct/local source quality passed. "
            "G011 promoted 8 Maximus PG91 recovered Greek works. G012 segmented and promoted quality-passing Philokalia local texts. "
            "G013 resolved Athanasius Letters to Serapion by promoting the PG26 original Greek layer and leaving the modern English sync layer unpromoted. "
            "Remaining blockers are normal-access/locality blockers.\n\n"
        ),
        "| Candidate | Saint / Lane | Work | Blocker | Next action |\n",
        "|---|---|---|---|---|\n",
        "| `CAND-0034` | Desert Fathers | Sayings of the Desert Fathers, Alphabetical Collection | Archive.org metadata exists, but normal unauthenticated direct text/PDF access returned HTTP 401; no full local raw text was downloaded. | `find_non_access_controlled_desert_fathers_source_or_supply_local_rights_approved_raw_file` |\n",
    ]
    path.write_text("".join(lines), encoding="utf-8")


def append_progress(root: Path, records: list[ChunkRecord], manifest_path: Path) -> None:
    progress = root / "patristics/progress.md"
    grouped_counts: dict[int, tuple[int, int]] = {}
    for record in records:
        chunks, chars = grouped_counts.get(record.epistle_number, (0, 0))
        grouped_counts[record.epistle_number] = (chunks + 1, chars + record.greek_chars)
    total_greek = sum(record.greek_chars for record in records)
    section = [
        f"\n## Checkpoint G013 Athanasius Serapion source mapping — {NOW}\n\n",
        "- Confirmed the local CCEL/NPNF2-04 PDF is not the source for the four `Ad Serapionem Orationes IV`; the PDF maps that work to Migne PG26 outside the NPNF volume scope.\n",
        "- Downloaded CatholicLibrary synchronized public HTML by normal access and extracted only the original Greek `content2` layer.\n",
        "- Promoted Athanasius, `Letters to Serapion on the Holy Spirit`, as a 4-epistle Greek chapters layout. The synchronized modern English layer was not promoted.\n",
        f"- Retained {len(records)} source chunks and {total_greek} Greek-script characters in cleaned Markdown.\n",
        f"- Manifest: `{rel(manifest_path, root)}`.\n",
        "- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.\n\n",
        "| Epistle | Source chunks | Greek chars |\n",
        "|---|---:|---:|\n",
    ]
    spec_by_number = {spec.number: spec for spec in EPISTLES}
    for epistle_number, (chunks, chars) in sorted(grouped_counts.items()):
        section.append(f"| {spec_by_number[epistle_number].title} | {chunks} | {chars} |\n")
    existing = progress.read_text(encoding="utf-8") if progress.exists() else ""
    pattern = re.compile(r"\n## Checkpoint G013 Athanasius Serapion source mapping .*?(?=\n## Checkpoint G\d{3} |\Z)", re.S)
    rendered = "".join(section)
    if pattern.search(existing):
        updated = pattern.sub(rendered, existing)
    else:
        updated = existing + rendered
    progress.write_text(updated, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Recover and promote Athanasius Serapion PG26 original Greek")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    raw_root = root / RAW_ROOT
    raw_root.mkdir(parents=True, exist_ok=True)

    seed_html = fetch_html(SEED_URL, raw_root / "catholiclibrary-serapion-seed-00000003.html")
    toc = extract_toc(seed_html)
    grouped_toc = group_toc_by_epistle(toc)

    grouped_records: dict[int, list[ChunkRecord]] = {}
    all_records: list[ChunkRecord] = []
    for epistle_number, rows in sorted(grouped_toc.items()):
        records = [extract_chunk_record(root, raw_root, row, epistle_number) for row in rows]
        grouped_records[epistle_number] = records
        all_records.extend(records)

    total_greek = sum(record.greek_chars for record in all_records)
    if len(all_records) < 50 or total_greek < 40_000:
        raise RuntimeError(f"Recovered Serapion text below quality threshold: chunks={len(all_records)}, greek_chars={total_greek}")

    raw_fragments = write_raw_fragments(root, raw_root, all_records)
    npnf_evidence = write_npnf_evidence(root, raw_root)

    target = root / TARGET_DIR
    tmp_target = target.with_name(target.name + ".__tmp__")
    if tmp_target.exists():
        shutil.rmtree(tmp_target)
    cleaned_files = write_chapters(tmp_target, grouped_records)
    raw_files = [raw_fragments, raw_root / "catholiclibrary-serapion-seed-00000003.html", npnf_evidence]
    npnf_pdf = root / NPNF_RAW
    if npnf_pdf.exists():
        raw_files.insert(0, npnf_pdf)
    write_manifest(root, tmp_target, raw_files, cleaned_files, all_records)
    replace_dir(target, tmp_target)

    update_candidate_sources(root, raw_fragments, target / "manifest.yaml", all_records)
    append_download_log(root, raw_fragments, all_records)
    update_blockers(root)
    append_progress(root, all_records, target / "manifest.yaml")

    result = {
        "batch_id": BATCH_ID,
        "candidate_id": CANDIDATE_ID,
        "promoted": True,
        "manifest_path": rel(target / "manifest.yaml", root),
        "source_chunks": len(all_records),
        "greek_chars": total_greek,
        "epistles": {
            str(number): {
                "chunks": len(records),
                "greek_chars": sum(record.greek_chars for record in records),
            }
            for number, records in sorted(grouped_records.items())
        },
        "raw_fragments": rel(raw_fragments, root),
        "no_ingestion_performed": True,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
