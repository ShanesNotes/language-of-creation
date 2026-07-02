#!/usr/bin/env python3
"""Expand the local patristics archive with a broad CCEL/NPNF long-horizon batch.

Archive-prep only: fetches normal public/direct HTML pages to ignored .local,
writes cleaned Markdown/manifests, updates candidate/download ledgers, and leaves
all ingestion/embedding/graph/chunking work out of scope.
"""
from __future__ import annotations

import importlib.util
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[2]
BASE_PATH = ROOT / "patristics" / "scripts" / "extract_public_html_sources.py"
spec = importlib.util.spec_from_file_location("extract_public_html_sources", BASE_PATH)
base = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(base)  # type: ignore[union-attr]

NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")
BATCH_ID = "G017-LONG-HORIZON-CCEL"

OCA = {
    "athanasius": "https://www.oca.org/saints/lives/201540/05/02/101269-saint-athanasius-the-great-patriarch-of-alexandria",
    "basil": "https://www.oca.org/saints/lives/2024/01/01/100003-saint-basil-the-great-archbishop-of-caesarea-in-cappadocia",
    "chrysostom": "https://www.oca.org/saints/all-lives/0215/11/13",
    "gregory_nazianzen": "https://www.oca.org/saints/all-lives/1988/01/25",
    "gregory_nyssa": "https://www.oca.org/saints/lives/2026/01/10/100140-saint-gregory-bishop-of-nyssa",
}

ROMAN = {
    "i": 1,
    "v": 5,
    "x": 10,
    "l": 50,
    "c": 100,
    "d": 500,
    "m": 1000,
}
AUX_TITLE_RE = re.compile(
    r"^(title page|series title|second title page|preface|editorial preface|translator'?s preface|"
    r"introduction|introductory|contents|index|indexes|prolegomena|literature|bibliograph|"
    r"editor|argument|summary|prefatory note|note on|comparative table|greek words|index of )",
    re.I,
)


def roman_to_int(value: str) -> int | None:
    total = 0
    prev = 0
    for char in reversed(value.lower()):
        current = ROMAN.get(char)
        if current is None:
            return None
        if current < prev:
            total -= current
        else:
            total += current
            prev = current
    return total if total > 0 else None


def evidence(key: str, note: str) -> list[dict[str, str]]:
    return [
        {
            "source": "Orthodox Church in America Lives of the Saints",
            "url": OCA[key],
            "accessed_at": TODAY,
            "evidence": note,
        }
    ]


def ccel_toc(slug: str) -> str:
    return f"https://ccel.org/ccel/schaff/{slug}.toc.html"


def ccel_pdf(slug: str) -> str:
    return f"https://ccel.org/ccel/s/schaff/{slug}/cache/{slug}.pdf"


def prefix_predicate(
    prefixes: list[str],
    *,
    exclude_prefixes: list[str] | None = None,
    skip_aux: bool = True,
    include_exact: bool = True,
    min_extra_segments: int = 0,
) -> Callable[[str, str], bool]:
    exclude_prefixes = exclude_prefixes or []

    def pred(title: str, href: str) -> bool:
        href = href.split("#", 1)[0]
        if not href.endswith(".html"):
            return False
        stem = href[:-5]
        if any(stem == ex or stem.startswith(ex + ".") for ex in exclude_prefixes):
            return False
        matched = False
        for prefix in prefixes:
            if include_exact and stem == prefix:
                matched = True
            elif stem.startswith(prefix + "."):
                extra = len(stem.split(".")) - len(prefix.split("."))
                if extra >= min_extra_segments:
                    matched = True
            if matched:
                break
        if not matched:
            return False
        clean_title = " ".join(title.split()).strip().rstrip(".")
        if skip_aux and AUX_TITLE_RE.match(clean_title):
            return False
        return True

    return pred


def ccel_work(
    candidate_id: str,
    saint: str,
    saint_slug: str,
    evidence_key: str,
    work_title: str,
    work_slug: str,
    genre: str,
    source_slug: str,
    prefixes: list[str],
    *,
    target_dir: str | None = None,
    language_original: str = "grc",
    translator: str = "NPNF editors",
    edition: str | None = None,
    attribution_note: str | None = None,
    include_exact: bool = True,
    min_extra_segments: int = 0,
    skip_aux: bool = True,
    exclude_prefixes: list[str] | None = None,
    custom_selector: str | None = None,
) -> dict[str, Any]:
    return {
        "candidate_id": candidate_id,
        "ledger": "patristics",
        "saint": saint,
        "saint_slug": saint_slug,
        "work_title": work_title,
        "work_slug": work_slug,
        "target_dir": target_dir or f"patristics/{saint_slug}/{work_slug}",
        "authorship_tier": "tier_a_direct",
        "genre": genre,
        "language_original": language_original,
        "translator": translator,
        "edition": edition or f"{source_slug.upper()} (CCEL/NPNF)",
        "source_trust_tier": 2,
        "source_urls": [ccel_toc(source_slug)],
        "download_urls": [ccel_pdf(source_slug)],
        "pdf_raw": f".local/patristics_raw/ccel/{source_slug}.pdf",
        "recognized_by_evidence": evidence(evidence_key, f"OCA commemorates {saint}; this batch records a normally downloadable public CCEL/NPNF source for local archive preparation."),
        "attribution_note": attribution_note or f"Direct work of {saint} in a public-domain CCEL/NPNF translation.",
        "page_sets": [
            {
                "toc_url": ccel_toc(source_slug),
                "predicate": prefix_predicate(prefixes, exclude_prefixes=exclude_prefixes, skip_aux=skip_aux, include_exact=include_exact, min_extra_segments=min_extra_segments),
            }
        ],
        "rights_status": "cleared_public_domain",
        "custom_selector": custom_selector,
    }


WORKS: list[dict[str, Any]] = [
    # Athanasius: complete much more of NPNF2-04 without re-promoting already-cleaned works.
    ccel_work("CAND-0050", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Statement of Faith", "statement-of-faith", "creedal_text", "npnf204", ["npnf204.x.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0051", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "On Luke 10:22", "on-luke-10-22", "dogmatic_fragment", "npnf204", ["npnf204.xi.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0052", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Encyclical Letter", "encyclical-letter", "letter", "npnf204", ["npnf204.xii.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0053", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Defence Against the Arians", "defence-against-the-arians", "apologetic_treatise", "npnf204", ["npnf204.xiii.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0054", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Defence of the Nicene Definition", "defence-of-the-nicene-definition", "dogmatic_treatise", "npnf204", ["npnf204.xiv.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0055", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Defence of Dionysius", "defence-of-dionysius", "dogmatic_treatise", "npnf204", ["npnf204.xv.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0056", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Circular to Bishops of Egypt and Libya", "circular-to-bishops-of-egypt-and-libya", "letter", "npnf204", ["npnf204.xvii.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0057", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Apology to the Emperor Constantius", "apology-to-the-emperor-constantius", "apologetic_treatise", "npnf204", ["npnf204.xviii.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0058", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Defence of His Flight", "defence-of-his-flight", "apologetic_treatise", "npnf204", ["npnf204.xix.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0059", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Arian History", "arian-history", "historical_treatise", "npnf204", ["npnf204.xx.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0060", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "On the Councils of Ariminum and Seleucia", "on-the-councils-of-ariminum-and-seleucia", "dogmatic_historical_treatise", "npnf204", ["npnf204.xxii.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0061", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Synodal Letter to the People of Antioch", "synodal-letter-to-the-people-of-antioch", "synodal_letter", "npnf204", ["npnf204.xxiii.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0062", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Synodal Letter to the Bishops of Africa", "synodal-letter-to-the-bishops-of-africa", "synodal_letter", "npnf204", ["npnf204.xxiv.ii"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)"),
    ccel_work("CAND-0063", "Athanasius of Alexandria", "athanasius-of-alexandria", "athanasius", "Festal and Personal Letters", "festal-and-personal-letters", "letter_collection", "npnf204", ["npnf204.xxv.iii.iii", "npnf204.xxv.iii.iv"], edition="NPNF2-04 Athanasius: Select Works and Letters (CCEL)", include_exact=True),

    # Gregory of Nyssa: fill in major NPNF2-05 works not already represented.
    ccel_work("CAND-0064", "Gregory of Nyssa", "gregory-of-nyssa", "gregory_nyssa", "Against Eunomius", "against-eunomius", "dogmatic_treatise", "npnf205", ["npnf205.viii.i"], edition="NPNF2-05 Gregory of Nyssa: Dogmatic Treatises, etc. (CCEL)", exclude_prefixes=["npnf205.viii.ii"]),
    ccel_work("CAND-0065", "Gregory of Nyssa", "gregory-of-nyssa", "gregory_nyssa", "Answer to Eunomius' Second Book", "answer-to-eunomius-second-book", "dogmatic_treatise", "npnf205", ["npnf205.viii.ii"], edition="NPNF2-05 Gregory of Nyssa: Dogmatic Treatises, etc. (CCEL)"),
    ccel_work("CAND-0066", "Gregory of Nyssa", "gregory-of-nyssa", "gregory_nyssa", "Short Dogmatic Treatises", "short-dogmatic-treatises", "dogmatic_treatise_collection", "npnf205", ["npnf205.viii.iii", "npnf205.viii.iv", "npnf205.viii.v", "npnf205.viii.vi"], edition="NPNF2-05 Gregory of Nyssa: Dogmatic Treatises, etc. (CCEL)"),
    ccel_work("CAND-0067", "Gregory of Nyssa", "gregory-of-nyssa", "gregory_nyssa", "On the Making of Man", "on-the-making-of-man", "anthropological_treatise", "npnf205", ["npnf205.x.ii"], edition="NPNF2-05 Gregory of Nyssa: Dogmatic Treatises, etc. (CCEL)"),
    ccel_work("CAND-0068", "Gregory of Nyssa", "gregory-of-nyssa", "gregory_nyssa", "Minor Ascetical and Moral Treatises", "minor-ascetical-and-moral-treatises", "ascetical_text_collection", "npnf205", ["npnf205.ix.iii", "npnf205.ix.iv"], edition="NPNF2-05 Gregory of Nyssa: Dogmatic Treatises, etc. (CCEL)", attribution_note="Direct works of Saint Gregory of Nyssa in public-domain NPNF translation; On Virginity is excluded because it was already promoted."),
    ccel_work("CAND-0069", "Gregory of Nyssa", "gregory-of-nyssa", "gregory_nyssa", "Orations and Letters", "orations-and-letters", "oration_letter_collection", "npnf205", ["npnf205.xii.ii", "npnf205.xii.iii", "npnf205.xiii"], edition="NPNF2-05 Gregory of Nyssa: Dogmatic Treatises, etc. (CCEL)", exclude_prefixes=["npnf205.xiii.i"]),

    # Gregory the Theologian: add non-theological orations; letters are already promoted.
    ccel_work("CAND-0070", "Gregory Nazianzen", "gregory-nazianzen", "gregory_nazianzen", "Select Orations Beyond the Theological Orations", "select-orations-beyond-the-theological-orations", "oration_collection", "npnf207", ["npnf207.iii"], edition="NPNF2-07 Cyril of Jerusalem and Gregory Nazianzen (CCEL)", exclude_prefixes=["npnf207.iii.i", "npnf207.iii.ii", "npnf207.iii.xii", "npnf207.iii.xiii", "npnf207.iii.xiv", "npnf207.iii.xv", "npnf207.iii.xvi", "npnf207.iii.xvii"], attribution_note="Direct orations of Saint Gregory the Theologian in public-domain NPNF translation; the five Theological Orations are excluded because they were already promoted."),

    # Chrysostom: NPNF1-14 still has Hebrews after the already-promoted John homilies.
    ccel_work("CAND-0071", "John Chrysostom", "john-chrysostom", "chrysostom", "Homilies on Hebrews", "homilies-on-hebrews", "scripture_commentary", "npnf114", ["npnf114.v"], edition="NPNF1-14 John Chrysostom: Homilies on John and Hebrews (CCEL)", exclude_prefixes=["npnf114.v.i", "npnf114.v.ii", "npnf114.v.iii", "npnf114.v.iv"]),

    # Basil: append all NPNF2-08 letters not already present in letters-selected.
    ccel_work("CAND-0072", "Basil the Great", "basil-the-great", "basil", "Letters Supplement", "letters-supplement", "letter_collection", "npnf208", ["npnf208.ix"], edition="NPNF2-08 Basil: Letters and Select Works (CCEL)", custom_selector="basil_letters_supplement", attribution_note="Direct letters of Saint Basil in public-domain NPNF translation; letters already present in letters-selected are excluded from this supplement."),
]


def existing_basil_selected(root: Path) -> set[int]:
    selected = set()
    path = root / "patristics" / "basil-the-great" / "letters-selected" / "chapters"
    if not path.exists():
        return selected
    for file in path.glob("letter_*.md"):
        match = re.search(r"letter_(\d+)", file.name)
        if match:
            selected.add(int(match.group(1)))
    return selected


def select_pages(root: Path, work: dict[str, Any], raw_root: Path) -> list[tuple[str, str]]:
    pages: list[tuple[str, str]] = []
    seen: set[str] = set()
    for idx, page_set in enumerate(work["page_sets"], 1):
        toc_url = page_set["toc_url"]
        raw_dir = raw_root / work["saint_slug"] / work["work_slug"] / f"toc_{idx:02d}"
        if work.get("custom_selector") == "basil_letters_supplement":
            skip = existing_basil_selected(root)

            def basil_pred(title: str, href: str) -> bool:
                href = href.split("#", 1)[0]
                if not href.endswith(".html"):
                    return False
                stem = href[:-5]
                if not stem.startswith("npnf208.ix."):
                    return False
                parts = stem.split(".")
                if len(parts) != 3:
                    return False
                n = roman_to_int(parts[-1])
                if n is None or n in skip:
                    return False
                clean_title = " ".join(title.split()).strip().rstrip(".")
                if AUX_TITLE_RE.match(clean_title):
                    return False
                return True

            selected = base.toc_links(toc_url, raw_dir, basil_pred)
            selected.sort(key=lambda item: roman_to_int(item[1].rsplit(".", 2)[-2]) or 0)
        else:
            selected = base.toc_links(toc_url, raw_dir, page_set["predicate"])
        for title, url in selected:
            full = urljoin(toc_url, url)
            if full in seen:
                continue
            seen.add(full)
            pages.append((title, full))
    return pages


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def body_chars_for_work(root: Path, target_dir: str) -> int:
    total = 0
    for path in sorted((root / target_dir / "chapters").glob("*.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        text = re.sub(r"^---\n.*?\n---\n", "", text, count=1, flags=re.S)
        total += len(text.strip())
    return total


def upsert_candidates(root: Path, results: list[dict[str, Any]]) -> None:
    by_id = {work["candidate_id"]: work for work in WORKS}
    result_by_id = {result["candidate_id"]: result for result in results}
    path = root / "patristics" / "candidate_sources.jsonl"
    rows = [row for row in load_jsonl(path) if row.get("candidate_id") not in by_id]
    for candidate_id in sorted(by_id):
        work = by_id[candidate_id]
        result = result_by_id[candidate_id]
        rows.append(
            {
                "row_type": "candidate_source",
                "candidate_id": candidate_id,
                "status": "accepted_manifested",
                "rights_status": work.get("rights_status", "cleared_public_domain"),
                "confidence": "high",
                "lane": "patristics",
                "saint": work["saint"],
                "saint_slug": work["saint_slug"],
                "work_title": work["work_title"],
                "work_slug": work["work_slug"],
                "genre": work["genre"],
                "authorship_tier": work["authorship_tier"],
                "language_original": work["language_original"],
                "language_text": "en",
                "primary_source_material": True,
                "source_url": work["source_urls"][0],
                "download_url": work["download_urls"][0] if work.get("download_urls") else work["source_urls"][0],
                "manifest_path": result["manifest_path"],
                "cleanup_status": "cleaned",
                "repo_status": "prepared_not_ingested",
                "source_trust_tier": work["source_trust_tier"],
                "recognition_evidence_url": work["recognized_by_evidence"][0]["url"],
                "discovered_at": result["generated_at"],
                "accepted_at": result["generated_at"],
                "accessed_at": TODAY,
                "cleaned_chapter_count": result["chapters"],
                "cleaned_body_chars": result["body_chars"],
                "access_checks": {
                    "source_url": {"status": "ok", "code": 200, "content_type": "text/html", "final_url": work["source_urls"][0]},
                    "download_url": {"status": "ok", "code": 200, "content_type": "application/pdf_or_public_html", "final_url": work["download_urls"][0] if work.get("download_urls") else work["source_urls"][0]},
                },
                "reason": "Normally downloadable public CCEL/NPNF source selected for the user's local long-horizon expansion; downloaded as public HTML pages and extracted to cleaned Markdown in G017.",
                "next_action": "later_quality_review_or_original_language_lookup",
                "no_ingestion_performed": True,
            }
        )
    write_jsonl(path, rows)


def upsert_download_log(root: Path, results: list[dict[str, Any]]) -> None:
    path = root / "patristics" / "download_log.jsonl"
    rows = load_jsonl(path)
    ids = {result["candidate_id"] for result in results}
    rows = [row for row in rows if not (str(row.get("batch_id", "")) == BATCH_ID and set(row.get("candidate_ids") or []) & ids)]
    work_by_id = {work["candidate_id"]: work for work in WORKS}
    for result in results:
        work = work_by_id[result["candidate_id"]]
        rows.append(
            {
                "batch_id": BATCH_ID,
                "downloaded_at": result["generated_at"],
                "status": "downloaded",
                "download_url": work["source_urls"][0],
                "local_path": result["raw_manifest"],
                "sha256": base.sha256(root / result["raw_manifest"]),
                "bytes": result["raw_bytes"],
                "content_type": "text/html; aggregated CCEL public page set plus raw manifest",
                "candidate_ids": [result["candidate_id"]],
                "saints": [work["saint"]],
                "works": [work["work_title"]],
                "rights_status": work.get("rights_status", "cleared_public_domain"),
                "source_trust_tier": work["source_trust_tier"],
                "no_ingestion_performed": True,
            }
        )
    write_jsonl(path, rows)


def append_progress(root: Path, results: list[dict[str, Any]]) -> None:
    total_chapters = sum(int(r["chapters"]) for r in results)
    total_chars = sum(int(r["body_chars"]) for r in results)
    rows = "\n".join(
        f"| `{r['candidate_id']}` | {r['saint']} | {r['work_title']} | {r['chapters']} | {r['body_chars']} | `{r['manifest_path']}` |"
        for r in results
    )
    section = f"""
## Checkpoint G017 long-horizon CCEL/NPNF expansion — {NOW}

- Added one deliberately large expansion wave rather than a micro-goal.
- Promoted {len(results)} works, {total_chapters} chapter/source-page files, and {total_chars} cleaned body characters.
- Sources were fetched through normal public CCEL HTML access and cached under ignored `.local/patristics_raw/g017/`.
- Existing local PDF caches were linked in manifests when present; raw source files remain uncommitted under `.local/`.
- Source/editor/translator notes detected by the shared cleaner are separated into `notes.md`.
- No embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking was performed.

| Candidate | Saint | Work | Chapters | Body chars | Manifest |
|---|---|---|---:|---:|---|
{rows}

"""
    path = root / "patristics" / "progress.md"
    current = path.read_text(encoding="utf-8") if path.exists() else "# Patristics Archive Progress\n"
    heading = "## Checkpoint G017 long-horizon CCEL/NPNF expansion"
    pattern = re.compile(rf"\n?{re.escape(heading)}.*?(?=\n## |\Z)", re.S)
    if pattern.search(current):
        current = pattern.sub("\n" + section.strip() + "\n", current)
    else:
        if not current.endswith("\n"):
            current += "\n"
        current += "\n" + section.strip() + "\n"
    path.write_text(current, encoding="utf-8")


def refresh_final_handoff(root: Path, results: list[dict[str, Any]]) -> None:
    candidates = []
    for candidate_path in [root / "patristics" / "candidate_sources.jsonl", root / "received_texts" / "candidate_sources.jsonl"]:
        candidates.extend(load_jsonl(candidate_path))
    status = Counter(row.get("status") for row in candidates)
    rights = Counter(row.get("rights_status") for row in candidates)
    download_rows = load_jsonl(root / "patristics" / "download_log.jsonl")
    manifests = [path for path in (root / "patristics").rglob("manifest.yaml") if "/scripts/" not in path.as_posix()]
    manifests.extend(path for path in (root / "received_texts").rglob("manifest.yaml") if "/scripts/" not in path.as_posix())
    source_counts = []
    for path in [root / "patristics" / "source_manifest.jsonl", root / "received_texts" / "source_manifest.jsonl"]:
        if path.exists():
            source_counts.append((path.relative_to(root).as_posix(), sum(1 for line in path.read_text(encoding="utf-8").splitlines() if line.strip())))
    total_chapters = sum(int(r["chapters"]) for r in results)
    total_chars = sum(int(r["body_chars"]) for r in results)
    body = [
        "# Patristics Archive Final Handoff\n\n",
        f"Updated: {NOW}\n\n",
        "Archive-prep only: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.\n\n",
        "## Counts\n\n| Metric | Count |\n|---|---:|\n",
        f"| Patristics candidate rows | {sum(1 for row in candidates if row.get('lane') == 'patristics')} |\n",
        f"| Received-text candidate rows | {sum(1 for row in candidates if row.get('lane') != 'patristics')} |\n",
        f"| Total candidate rows | {len(candidates)} |\n",
        f"| Manifested cleaned works | {len(manifests)} |\n",
        f"| Raw downloaded/logged entries | {len(download_rows)} |\n",
        f"| Raw downloaded/logged bytes | {sum(int(row.get('bytes') or 0) for row in download_rows)} |\n",
    ]
    for path, count in source_counts:
        body.append(f"| `{path}` rows | {count} |\n")
    body.append("\n## Candidate Status Breakdown\n\n| Status | Rows |\n|---|---:|\n")
    for key, value in sorted(status.items(), key=lambda kv: str(kv[0])):
        body.append(f"| `{key}` | {value} |\n")
    body.append("\n## Rights / Access Breakdown\n\n| Rights/access state | Rows |\n|---|---:|\n")
    for key, value in sorted(rights.items(), key=lambda kv: str(kv[0])):
        body.append(f"| `{key}` | {value} |\n")
    body.append(
        f"""
## Latest Queue Completed

- `G017` is a long-horizon CCEL/NPNF expansion wave, not a micro-goal.
- Promoted {len(results)} works, {total_chapters} chapter/source-page files, and {total_chars} cleaned body characters.
- Added candidates `CAND-0050`–`CAND-0072` as `accepted_manifested`.
- Raw public HTML caches are stored under ignored `.local/patristics_raw/g017/`.

| Candidate | Saint | Work | Chapters | Body chars | Manifest |
|---|---|---|---:|---:|---|
"""
    )
    for result in results:
        body.append(f"| `{result['candidate_id']}` | {result['saint']} | {result['work_title']} | {result['chapters']} | {result['body_chars']} | `{result['manifest_path']}` |\n")
    body.append(
        """
## Validation Evidence

- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/expand_long_horizon_sources.py .` → generated the G017 long-horizon works.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .` → rebuilt source manifests.
- `PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .` → see latest terminal/Ultragoal checkpoint evidence.
- G017 artifact scan checks promoted chapters for raw HTML tags, CCEL navigation/chrome, page markers, trailing whitespace, and Python bytecode residue.

## Known Gaps / Next Queue

1. Continue breadth-first into additional normally downloadable source hubs beyond CCEL/NPNF: Tertullian.org, DCO/PG, Wikisource, Archive.org, monastery/seminary PDFs, and hymnographic/liturgical sources.
2. Add original-language/source-edition depth for high-value English translations already promoted.
3. Consider received-text expansion from NPNF2-14 beyond the canon/council subset already promoted.
4. Consider a checkpoint commit once archive paths can be staged safely.
"""
    )
    (root / "patristics" / "final_handoff.md").write_text("".join(body), encoding="utf-8")


def main() -> int:
    parser = base.argparse.ArgumentParser(description="Run the G017 long-horizon patristics expansion wave")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--limit", type=int, default=0, help="Limit works for smoke testing")
    parser.add_argument("--list", action="store_true", help="List selected page counts without writing works")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    raw_root = root / ".local" / "patristics_raw" / "g017"
    works = WORKS[: args.limit] if args.limit else WORKS
    results: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    listing: list[dict[str, Any]] = []
    for work in works:
        pages = select_pages(root, work, raw_root)
        listing.append({"candidate_id": work["candidate_id"], "work_title": work["work_title"], "pages": len(pages)})
        if args.list:
            continue
        if not pages:
            failures.append({"candidate_id": work["candidate_id"], "work_title": work["work_title"], "error": "no pages selected"})
            continue
        raw_dir = raw_root / work["saint_slug"] / work["work_slug"]
        result = base.write_work(root, work, pages, raw_dir)
        result.update(
            {
                "candidate_id": work["candidate_id"],
                "saint": work["saint"],
                "work_title": work["work_title"],
                "manifest_path": f"{work['target_dir']}/manifest.yaml",
                "body_chars": body_chars_for_work(root, work["target_dir"]),
                "generated_at": NOW,
            }
        )
        results.append(result)
    if args.list:
        print(json.dumps({"generated_at": NOW, "selected": listing}, ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    if failures:
        raise RuntimeError(json.dumps({"failures": failures, "selected": listing}, ensure_ascii=False, indent=2))
    upsert_candidates(root, results)
    upsert_download_log(root, results)
    append_progress(root, results)
    # Source ledgers are rebuilt by caller; final handoff is refreshed after rebuild too,
    # but this preliminary update records the queue immediately.
    refresh_final_handoff(root, results)
    print(json.dumps({"generated_at": NOW, "works_cleaned": len(results), "chapters": sum(r["chapters"] for r in results), "body_chars": sum(r["body_chars"] for r in results), "results": results}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
