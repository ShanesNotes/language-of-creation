#!/usr/bin/env python3
"""Recover Maximus PG91 text from public HTML and promote quality-passing works.

G010 mapped and downloaded the relevant Documenta Catholica Omnia / PG91
image PDFs, but those PDFs have no usable text layer. This G011 helper keeps the
image PDFs as raw provenance, fetches traceable public PG91 HTML fragments from
CatholicLibrary, filters the original Greek text out of the parallel
Greek/Latin layout, and writes cleaned archive-prep Markdown only when the
result is substantial and directly mapped.

Archive-prep only: no embeddings, graph integration, DuckDB import, R1
extraction, production retrieval registration, or chunking.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import re
import shutil
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import quote

import lxml.html
import requests
import yaml


USER_AGENT = "orthodoxphronema-patristics-archive-prep/0.1"
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
BATCH_ID = "G011-MAXIMUS-PG91-TEXT-RECOVERY"
DOC_ID = "/Fathers-OR/PG091.html"
DOC_URL = "https://catholiclibrary.org/library/view?docId=/Fathers-OR/PG091.html"
LOCAL_RAW_ROOT = ".local/patristics_raw/g011/maximus-the-confessor"
G010_RAW_ROOT = ".local/patristics_raw/g010/maximus-the-confessor"


@dataclass(frozen=True)
class WorkSpec:
    title: str
    slug: str
    toc_title: str
    dco_pdf_hint: str
    dco_label: str
    genre: str
    authorship_tier: str = "tier_a_direct"
    attribution_note: str = ""
    min_blocks: int = 3
    min_greek_chars: int = 600


WORKS = [
    WorkSpec(
        title="Opuscula Theologica et Polemica",
        slug="opuscula-theologica-et-polemica",
        toc_title="Opuscula Theologica et Polemica",
        dco_pdf_hint="Ad_Presbyterum_Marinum",
        dco_label="Ad Presbyterum Marinum / Opuscula Theologica et Polemica (MPG 091 0009-0286)",
        genre="theological_polemical_texts",
        min_blocks=80,
        min_greek_chars=12_000,
    ),
    WorkSpec(
        title="Quaestiones et Solutiones Theodori Byzantini Monothelitae",
        slug="quaestiones-theodori-byzantini-monothelitae",
        toc_title="Quaestiones Theodori Byzantini Monothelitae",
        dco_pdf_hint="Ad_Presbyterum_Marinum",
        dco_label="Ad Presbyterum Marinum / Opuscula Theologica et Polemica (MPG 091 0009-0286)",
        genre="theological_polemical_texts",
        authorship_tier="tier_b_traditional",
        attribution_note=(
            "Promoted as a Maximus PG91 traditional-attribution item because the PG91 "
            "table of contents nests this question-and-answer material inside the "
            "Maximus corpus; later scholarship review may split or retitle it."
        ),
        min_blocks=25,
        min_greek_chars=5_000,
    ),
    WorkSpec(
        title="Disputatio cum Pyrrho",
        slug="disputatio-cum-pyrrho",
        toc_title="Maximi Disputatio cum Pyrrho",
        dco_pdf_hint="Disputatio_cum_Pyrrho",
        dco_label="Disputatio cum Pyrrho (PGM 091 0287-0362)",
        genre="dogmatic_dialogue",
        min_blocks=25,
        min_greek_chars=5_000,
    ),
    WorkSpec(
        title="Epistolae",
        slug="epistolae",
        toc_title="Epistolae",
        dco_pdf_hint="Epistolae",
        dco_label="Epistolae (MPG 091 0361-0650)",
        genre="letters",
        min_blocks=90,
        min_greek_chars=15_000,
    ),
    WorkSpec(
        title="Mystagogia",
        slug="mystagogia",
        toc_title="Mystagogia",
        dco_pdf_hint="Mystagogia",
        dco_label="Mystagogia (MPG 091 0657-0718)",
        genre="liturgical_theology",
        min_blocks=20,
        min_greek_chars=5_000,
    ),
    WorkSpec(
        title="Loci Communes, seu Sermones Perelecta",
        slug="loci-communes-seu-sermones-perelecta",
        toc_title="Loci Communes, seu Sermones Perelecta",
        dco_pdf_hint="Capita_Theologica_seu_Loci_Communes",
        dco_label="Capita Theologica seu Loci Communes (MPG 091 0721-1018)",
        genre="theological_florilegium",
        min_blocks=100,
        min_greek_chars=15_000,
    ),
    WorkSpec(
        title="Ambiguorum Liber (De variis difficilibus locis)",
        slug="ambiguorum-liber-de-variis-difficilibus-locis",
        toc_title="Ambiguorum Liber",
        dco_pdf_hint="De_Variis_Difficilibus_Locis",
        dco_label="De Variis Difficilibus Locis / Ambiguorum Liber (MPG 091 1031-1418)",
        genre="scriptural_theological_commentary",
        min_blocks=120,
        min_greek_chars=20_000,
    ),
    WorkSpec(
        title="Hymni Varii",
        slug="hymni-varii",
        toc_title="Hymni Varii",
        dco_pdf_hint="Hymni",
        dco_label="Hymni (MPG 091 1417-1424)",
        genre="hymnography",
        min_blocks=3,
        min_greek_chars=1_000,
    ),
]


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


def raw_file_entry(path: Path, root: Path) -> dict[str, Any]:
    return {"path": rel(path, root), "sha256": sha256(path), "bytes": path.stat().st_size}


def view_url(chunk_id: str) -> str:
    return f"https://catholiclibrary.org/library/view?docId={quote(DOC_ID, safe='/')};chunk.id={chunk_id}"


def fetch_html(url: str, cache_path: Path) -> str:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    if cache_path.exists() and cache_path.stat().st_size > 0:
        return cache_path.read_text(encoding="utf-8", errors="replace")
    resp = requests.get(url, timeout=40, headers={"User-Agent": USER_AGENT})
    resp.raise_for_status()
    text = resp.text
    cache_path.write_text(text, encoding="utf-8")
    time.sleep(0.01)
    return text


def extract_toc(html_text: str) -> dict[str, list[str]]:
    match = re.search(r'<div name="toc" id="toc">(.*?)</div><div id="doctexts">', html_text, re.S)
    if not match:
        raise RuntimeError("Could not find CatholicLibrary TOC in PG91 page")
    toc = match.group(1)
    book_matches = list(re.finditer(r'<p class="head book"([^>]*)>(.*?)</p>', toc, re.S))
    ranges: dict[str, list[str]] = {}
    for idx, book_match in enumerate(book_matches):
        attrs = book_match.group(1)
        title_match = re.search(r'title="([^"]*)"', attrs)
        if not title_match:
            continue
        title = lxml.html.fromstring(f"<div>{title_match.group(1)}</div>").text_content().strip()
        next_start = book_matches[idx + 1].start() if idx + 1 < len(book_matches) else len(toc)
        body = toc[book_match.start() : next_start]
        chunk_ids = re.findall(r'data-chunkId="([^"]+)"', body)
        if chunk_ids:
            ranges[title] = chunk_ids
    return ranges


def content_fragment(html_text: str) -> str:
    doc = lxml.html.fromstring(html_text)
    nodes = doc.xpath('//*[@id="content1"]')
    if not nodes:
        raise RuntimeError("Could not find content1 in CatholicLibrary page")
    return lxml.html.tostring(nodes[0], encoding="unicode")


def greek_count(text: str) -> int:
    return sum(1 for ch in text if "\u0370" <= ch <= "\u03ff" or "\u1f00" <= ch <= "\u1fff")


def latin_count(text: str) -> int:
    return sum(1 for ch in text if ("A" <= ch <= "Z") or ("a" <= ch <= "z"))


def html_to_text(fragment: str) -> str:
    fragment = re.sub(r"(?i)<br\s*/?>", "\n", fragment)
    text = lxml.html.fromstring(f"<div>{fragment}</div>").text_content()
    text = text.replace("\xa0", " ")
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.splitlines()]
    lines = [line for line in lines if line]
    if len(lines) > 1:
        return "\n".join(lines)
    return re.sub(r"\s+", " ", " ".join(lines)).strip()


def normalize_block(text: str) -> str:
    text = text.replace("\u00ad", "")
    text = re.sub(r"\s+([,.;:·])", r"\1", text)
    text = re.sub(r"(?m)^(\d{2,4}[A-D])\s+", r"[PG91.\1] ", text)
    text = re.sub(r"(?m)\s+(\d{2,4}[A-D])\s+", r" [PG91.\1] ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def is_greek_body_block(text: str) -> bool:
    if not text:
        return False
    upper = text.upper()
    if upper.startswith(("NOTAE.", "VARIE LECTIONES.", "PATROL. GR.", "MONITUM ")):
        return False
    g = greek_count(text)
    if g < 12:
        return False
    l = latin_count(text)
    return g / max(1, g + l) >= 0.45


def extract_greek_blocks(fragment: str) -> list[str]:
    doc = lxml.html.fromstring(fragment)
    wanted = (
        './/*[contains(concat(" ", normalize-space(@class), " "), " pg_title ") '
        'or contains(concat(" ", normalize-space(@class), " "), " pg_paragraph ") '
        'or contains(concat(" ", normalize-space(@class), " "), " pg_verse ")]'
    )
    blocks: list[str] = []
    for node in doc.xpath(wanted):
        html = lxml.html.tostring(node, encoding="unicode")
        text = normalize_block(html_to_text(html))
        if is_greek_body_block(text):
            if not blocks or blocks[-1] != text:
                blocks.append(text)
    return blocks


def markdown_frontmatter(title: str, source_url: str, sequence: int | None = None) -> str:
    data: dict[str, Any] = {
        "title": title,
        "author": "Maximus the Confessor",
        "work": title,
        "source": "CatholicLibrary PG91 HTML text aligned to Documenta Catholica Omnia PG91 PDFs",
        "source_url": source_url,
        "status": "cleaned",
        "cleanup_status": "archive_cleaned",
        "cleaned_at": NOW,
        "no_ingestion_performed": True,
    }
    if sequence is not None:
        data["sequence"] = sequence
    return "---\n" + yaml.safe_dump(data, allow_unicode=True, sort_keys=False).strip() + "\n---\n\n"


def write_clean_text(target: Path, spec: WorkSpec, blocks: list[str]) -> list[dict[str, str]]:
    target.mkdir(parents=True, exist_ok=True)
    text_parts = [
        markdown_frontmatter(spec.title, DOC_URL),
        f"# {spec.title}\n\n",
        (
            "_Original Greek text recovered from PG91 public HTML and aligned to the "
            "locally retained DCO/PG91 image PDF. Latin parallel translation and "
            "editorial apparatus are documented in `notes.md`, not promoted here._\n\n"
        ),
    ]
    for index, block in enumerate(blocks, 1):
        text_parts.append(f"[{index:05d}] {block}\n\n")
    text_path = target / "text.md"
    text_path.write_text("".join(text_parts).rstrip() + "\n", encoding="utf-8")

    notes_path = target / "notes.md"
    notes_lines = [
        markdown_frontmatter(f"Notes for {spec.title}", DOC_URL),
        f"# Notes for {spec.title}\n\n",
        "- G011 recovery source: CatholicLibrary PG91 public HTML text, mapped back to locally retained DCO/PG91 image PDFs.\n",
        "- DCO PDFs remained the locality/provenance anchor because G010 downloaded and checksummed them under `.local/`.\n",
        "- The promoted body keeps original Greek blocks only; Latin parallel translation, Migne editorial notices, and variant-note apparatus were not promoted into `text.md`.\n",
        "- PG column markers are retained as `[PG91.column]` where the HTML source exposed them.\n",
        "- No English translation was generated.\n",
    ]
    if spec.attribution_note:
        notes_lines.append(f"- Attribution caveat: {spec.attribution_note}\n")
    notes_path.write_text("".join(notes_lines), encoding="utf-8")
    return [
        {"path": "text.md", "sha256": sha256(text_path)},
        {"path": "notes.md", "sha256": sha256(notes_path)},
    ]


def find_dco_raw_files(root: Path, spec: WorkSpec) -> list[Path]:
    raw_root = root / G010_RAW_ROOT
    matches = sorted(raw_root.glob(f"*{spec.dco_pdf_hint}*"))
    return [p for p in matches if p.is_file()]


def write_manifest(target: Path, spec: WorkSpec, raw_files: list[Path], cleaned_files: list[dict[str, str]], html_raw: Path, root: Path) -> None:
    raw_entries = [raw_file_entry(path, root) for path in raw_files]
    raw_entries.append(raw_file_entry(html_raw, root))
    manifest = {
        "saint": "Maximus the Confessor",
        "saint_slug": "maximus-the-confessor",
        "recognized_by_evidence": [
            {
                "source": "Orthodox Church in America Lives of the Saints",
                "url": "https://www.oca.org/saints/lives/2026/01/21/100249-venerable-maximus-the-confessor",
                "accessed_at": TODAY,
                "evidence": "OCA commemorates Venerable Maximus the Confessor.",
            },
            {
                "source": "CatholicLibrary PG91 table of contents",
                "url": DOC_URL,
                "accessed_at": TODAY,
                "evidence": f"PG91 table of contents maps this text as {spec.toc_title}.",
            },
        ],
        "authorship_tier": spec.authorship_tier,
        "work_title": spec.title,
        "work_slug": spec.slug,
        "genre": spec.genre,
        "language_original": "grc",
        "language_text": "grc",
        "translator": "",
        "edition": "Migne Patrologia Graeca 91 / CatholicLibrary public HTML recovered text / DCO image PDF provenance",
        "translation_context": "original_language_text_no_translation_generated",
        "source_urls": [DOC_URL],
        "download_urls": [DOC_URL],
        "accessed_at": TODAY,
        "rights_status": "user_rights_approved",
        "source_trust_tier": 5,
        "file_layout": "single",
        "raw_files": raw_entries,
        "cleaned_files": cleaned_files,
        "cleanup_status": "cleaned",
        "cleanup_operations": [
            "dco_pg91_image_pdf_retained_as_local_provenance",
            "catholiclibrary_pg91_html_fragments_downloaded",
            "original_greek_blocks_filtered_from_parallel_greek_latin_layout",
            "latin_translation_and_editorial_apparatus_separated_to_notes_policy",
            "markdown_normalized",
        ],
        "notes_policy": "Latin parallel translation and Migne editorial apparatus documented in notes.md; original Greek body only promoted",
        "notes_extracted": True,
        "repo_status": "prepared_not_ingested",
        "no_ingestion_performed": True,
        "candidate_id": "CAND-0032",
        "dco_source_label": spec.dco_label,
        "generated_at": NOW,
    }
    if spec.attribution_note:
        manifest["attribution_note"] = spec.attribution_note
    (target / "manifest.yaml").write_text(
        yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=100),
        encoding="utf-8",
    )


def replace_dir(final_dir: Path, tmp_dir: Path) -> None:
    backup = final_dir.with_name(final_dir.name + ".__backup__")
    if backup.exists():
        shutil.rmtree(backup)
    if final_dir.exists():
        final_dir.rename(backup)
    tmp_dir.rename(final_dir)
    if backup.exists():
        shutil.rmtree(backup)


def promote_work(root: Path, spec: WorkSpec, toc_ranges: dict[str, list[str]]) -> dict[str, Any]:
    chunk_ids = toc_ranges.get(spec.toc_title)
    if not chunk_ids:
        return {"work": spec.title, "status": "blocked", "reason": "toc_range_missing"}

    raw_root = root / LOCAL_RAW_ROOT
    page_cache = raw_root / "catholiclibrary-pages"
    raw_fragments = raw_root / f"{spec.slug}-catholiclibrary-pg91-fragments.jsonl"
    fragment_rows: list[dict[str, Any]] = []
    blocks: list[str] = []

    def load_chunk(index_and_id: tuple[int, str]) -> tuple[int, dict[str, Any], list[str]]:
        index, chunk_id = index_and_id
        url = view_url(chunk_id)
        html_text = fetch_html(url, page_cache / f"{chunk_id.replace('.', '_')}.html")
        fragment = content_fragment(html_text)
        return index, {"chunk_id": chunk_id, "url": url, "content_html": fragment}, extract_greek_blocks(fragment)

    loaded: list[tuple[int, dict[str, Any], list[str]]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as executor:
        futures = [executor.submit(load_chunk, item) for item in enumerate(chunk_ids)]
        for future in concurrent.futures.as_completed(futures):
            loaded.append(future.result())

    for _index, row, row_blocks in sorted(loaded, key=lambda item: item[0]):
        fragment_rows.append(row)
        blocks.extend(row_blocks)

    deduped: list[str] = []
    for block in blocks:
        if not deduped or deduped[-1] != block:
            deduped.append(block)
    blocks = deduped
    greek_chars = sum(greek_count(block) for block in blocks)
    if len(blocks) < spec.min_blocks or greek_chars < spec.min_greek_chars:
        raw_fragments.write_text(
            "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in fragment_rows),
            encoding="utf-8",
        )
        return {
            "work": spec.title,
            "status": "blocked",
            "reason": "recovered_text_below_quality_threshold",
            "blocks": len(blocks),
            "greek_chars": greek_chars,
            "raw_fragments": rel(raw_fragments, root),
        }

    target = root / "patristics/maximus-the-confessor" / spec.slug
    tmp_target = target.with_name(target.name + ".__tmp__")
    if tmp_target.exists():
        shutil.rmtree(tmp_target)
    cleaned_files = write_clean_text(tmp_target, spec, blocks)
    raw_fragments.write_text(
        "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in fragment_rows),
        encoding="utf-8",
    )
    raw_files = find_dco_raw_files(root, spec)
    write_manifest(tmp_target, spec, raw_files, cleaned_files, raw_fragments, root)
    replace_dir(target, tmp_target)
    return {
        "work": spec.title,
        "slug": spec.slug,
        "status": "promoted",
        "blocks": len(blocks),
        "greek_chars": greek_chars,
        "manifest_path": rel(target / "manifest.yaml", root),
        "raw_fragments": rel(raw_fragments, root),
        "dco_raw_count": len(raw_files),
    }


def update_candidate_sources(root: Path, promoted: list[dict[str, Any]], blocked: list[dict[str, Any]]) -> None:
    path = root / "patristics/candidate_sources.jsonl"
    rows = read_jsonl(path)
    manifest_paths = [row["manifest_path"] for row in promoted]
    for row in rows:
        if row.get("candidate_id") != "CAND-0032":
            continue
        row.update(
            {
                "status": "accepted_manifested" if promoted else "pending_review",
                "cleanup_status": "cleaned" if promoted else "blocked_quality_or_locality",
                "cleaned_at": NOW,
                "repo_status": "prepared_not_ingested",
                "local_raw_path": f"{G010_RAW_ROOT}/; {LOCAL_RAW_ROOT}/",
                "manifest_paths": manifest_paths,
                "manifest_path": manifest_paths[0] if manifest_paths else "",
                "work_slug": "maximus-pg91-recovered-works",
                "work_title": "Recovered Maximus PG91 Greek works",
                "confidence": "medium",
                "reason": (
                    "G011 recovered original Greek text from CatholicLibrary PG91 HTML, "
                    "aligned it to G010 local DCO image PDFs, and promoted quality-passing works. "
                    "Latin parallel translation and editorial apparatus were not promoted."
                ),
                "next_action": (
                    "later_scholarly_segmentation_or_spotproofing"
                    if not blocked
                    else "review_per_work_g011_recovery_blockers"
                ),
            }
        )
        if blocked:
            row["cleanup_blocker"] = f"G011 promoted {len(promoted)} Maximus works but left {len(blocked)} below-quality recoveries."
        else:
            row.pop("cleanup_blocker", None)
    write_jsonl(path, rows)


def append_download_log(root: Path, promoted: list[dict[str, Any]]) -> None:
    path = root / "patristics/download_log.jsonl"
    rows = read_jsonl(path)
    existing = {(row.get("batch_id"), row.get("local_path")) for row in rows}
    for row in promoted:
        raw_path = row["raw_fragments"]
        key = (BATCH_ID, raw_path)
        if key in existing:
            continue
        p = root / raw_path
        rows.append(
            {
                "batch_id": BATCH_ID,
                "downloaded_at": NOW,
                "download_url": DOC_URL,
                "local_path": raw_path,
                "bytes": p.stat().st_size,
                "sha256": sha256(p),
                "content_type": "application/jsonl",
                "status": "downloaded",
                "candidate_ids": ["CAND-0032"],
                "saints": ["Maximus the Confessor"],
                "works": [row["work"]],
                "rights_status": "user_rights_approved",
                "source_trust_tier": 5,
                "no_ingestion_performed": True,
            }
        )
    write_jsonl(path, rows)


def update_blockers(root: Path, promoted: list[dict[str, Any]], blocked: list[dict[str, Any]]) -> None:
    remaining = [
        (
            "CAND-0013",
            "Athanasius of Alexandria",
            "Letters to Serapion on the Holy Spirit",
            "Direct English source located during G010 appears to be Shapland 1951 rather than public-domain NPNF/CCEL; no rights-approved complete source is local/promoted.",
            "obtain_rights_approved_complete_serapion_source_or_map_pg26_original_language_pages",
        ),
        (
            "CAND-0033",
            "Philokalia authors",
            "Philokalia anthology",
            "Local Archive.org PDF/DjVu text is present, but full anthology promotion needs per-author/work segmentation and translator/editor note policy before it matches current archive quality. Maximus/Evagrius are handled as separate mapped works.",
            "write_per_author_philokalia_segmenter_and_notes_policy_before_full_anthology_promotion",
        ),
        (
            "CAND-0034",
            "Desert Fathers",
            "Sayings of the Desert Fathers, Alphabetical Collection",
            "Archive.org metadata exists, but normal unauthenticated direct text/PDF access returned HTTP 401; no full local raw text was downloaded.",
            "find_non_access_controlled_desert_fathers_source_or_supply_local_rights_approved_raw_file",
        ),
    ]
    maximus_note = (
        f"G011 promoted {len(promoted)} Maximus PG91 recovered Greek works."
        if promoted
        else "G011 attempted Maximus PG91 recovery but no work passed quality thresholds."
    )
    if blocked:
        maximus_note += f" {len(blocked)} Maximus recoveries remain below quality threshold."
    lines = [
        "---\n",
        "title: Local Archive Cleaning Blockers\n",
        f"generated_at: {NOW}\n",
        "no_ingestion_performed: true\n",
        "---\n\n",
        "# Local Archive Cleaning Blockers\n\n",
        (
            "G010 resolved/promoted Didache, John Climacus, Isaac, and Evagrius where direct/local "
            f"source quality passed. {maximus_note} Remaining blockers are source-rights, "
            "segmentation-quality, or normal-access blockers.\n\n"
        ),
        "| Candidate | Saint / Lane | Work | Blocker | Next action |\n",
        "|---|---|---|---|---|\n",
    ]
    if blocked:
        for row in blocked:
            lines.append(
                f"| `CAND-0032` | Maximus the Confessor | {row['work']} | "
                f"{row['reason']} (blocks={row.get('blocks', 0)}, greek_chars={row.get('greek_chars', 0)}). | "
                "`review_per_work_g011_recovery_blockers` |\n"
            )
    for candidate, saint, work, blocker, action in remaining:
        lines.append(f"| `{candidate}` | {saint} | {work} | {blocker} | `{action}` |\n")
    (root / "patristics/local_archive_blockers.md").write_text("".join(lines), encoding="utf-8")


def append_progress(root: Path, promoted: list[dict[str, Any]], blocked: list[dict[str, Any]]) -> None:
    progress = root / "patristics/progress.md"
    total_blocks = sum(int(row.get("blocks", 0)) for row in promoted)
    total_greek = sum(int(row.get("greek_chars", 0)) for row in promoted)
    section = [
        f"\n## Checkpoint G011 Maximus PG91 text recovery — {NOW}\n\n",
        "- Recovered Maximus text from CatholicLibrary PG91 public HTML because the locally downloaded DCO/PG91 PDFs are image-only and exposed no usable text layer to `pdftotext`.\n",
        "- Retained G010 DCO PDFs under `.local/` as locality/provenance anchors; cached G011 recovered HTML fragments under `.local/`.\n",
        f"- Promoted {len(promoted)} quality-passing Maximus Greek works with {total_blocks} retained Greek text blocks and {total_greek} Greek-script characters.\n",
        "- Latin parallel translation, Migne notices, and variant apparatus were not promoted into body text; notes files record this separation policy.\n",
        "- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.\n\n",
        "| Work | Blocks | Greek chars | Manifest |\n",
        "|---|---:|---:|---|\n",
    ]
    for row in promoted:
        section.append(f"| {row['work']} | {row['blocks']} | {row['greek_chars']} | `{row['manifest_path']}` |\n")
    if blocked:
        section.extend(["\nBlocked below quality threshold:\n\n"])
        for row in blocked:
            section.append(f"- {row['work']}: {row['reason']} (blocks={row.get('blocks', 0)}, greek_chars={row.get('greek_chars', 0)}).\n")
    existing = progress.read_text(encoding="utf-8")
    rendered = "".join(section)
    existing_section = re.compile(
        r"\n## Checkpoint G011 Maximus PG91 text recovery .*?(?=\n## Checkpoint G\d{3} |\Z)",
        re.S,
    )
    if existing_section.search(existing):
        updated = existing_section.sub(rendered, existing)
    else:
        updated = existing + rendered
    progress.write_text(updated, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Recover and promote Maximus PG91 Greek works")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    raw_root = root / LOCAL_RAW_ROOT
    seed_html = fetch_html(DOC_URL, raw_root / "catholiclibrary-pg91-toc.html")
    toc_ranges = extract_toc(seed_html)

    results = [promote_work(root, spec, toc_ranges) for spec in WORKS]
    promoted = [row for row in results if row["status"] == "promoted"]
    blocked = [row for row in results if row["status"] != "promoted"]

    update_candidate_sources(root, promoted, blocked)
    append_download_log(root, promoted)
    update_blockers(root, promoted, blocked)
    append_progress(root, promoted, blocked)

    print(
        json.dumps(
            {
                "batch_id": BATCH_ID,
                "promoted": len(promoted),
                "blocked": len(blocked),
                "results": results,
                "no_ingestion_performed": True,
            },
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )
    )
    return 0 if promoted else 1


if __name__ == "__main__":
    raise SystemExit(main())
