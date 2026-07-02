#!/usr/bin/env python3
"""Append G012 candidate-backlog rows without promoting corpus text.

Archive-prep only: this script records future source candidates and optional
access-check evidence. It does not download source bodies, clean text, embed,
graph, import DuckDB, extract R1, register retrieval, or chunk.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

USER_AGENT = "orthodoxphronema-patristics-archive-prep/0.1"
NOW = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%d")

REQUIRED = ["source_trust_tier", "authorship_tier", "rights_status", "source_url", "confidence", "status"]

CCEL = "https://ccel.org/ccel/schaff/{vol}.toc.html"
PDF = "https://ccel.org/ccel/s/schaff/{vol}/cache/{vol}.pdf"


def ccel(vol: str) -> tuple[str, str]:
    return CCEL.format(vol=vol), PDF.format(vol=vol)


def candidate(
    candidate_id: str,
    *,
    lane: str = "patristics",
    status: str = "queued_source_spec",
    rights_status: str = "cleared_public_domain",
    confidence: str = "medium",
    source_trust_tier: int = 2,
    saint: str,
    saint_slug: str,
    work_title: str,
    work_slug: str,
    genre: str,
    authorship_tier: str,
    language_original: str,
    language_text: str = "en",
    source_url: str,
    download_url: str = "",
    source_family: str = "ccel",
    recognition_evidence_url: str = "https://www.oca.org/saints/lives",
    reason: str = "G012 backlog expansion: future source-spec candidate for local archive preparation.",
    next_action: str = "draft_source_spec_and_run_list_proof",
) -> dict[str, Any]:
    return {
        "row_type": "candidate_source",
        "candidate_id": candidate_id,
        "status": status,
        "rights_status": rights_status,
        "confidence": confidence,
        "lane": lane,
        "saint": saint,
        "saint_slug": saint_slug,
        "work_title": work_title,
        "work_slug": work_slug,
        "genre": genre,
        "authorship_tier": authorship_tier,
        "language_original": language_original,
        "language_text": language_text,
        "primary_source_material": status not in {"rejected", "duplicate"},
        "source_url": source_url,
        "download_url": download_url or source_url,
        "source_family": source_family,
        "source_trust_tier": source_trust_tier,
        "recognition_evidence_url": recognition_evidence_url,
        "discovered_at": NOW(),
        "accessed_at": TODAY(),
        "cleanup_status": "not_started",
        "repo_status": "candidate_only_not_downloaded",
        "reason": reason,
        "next_action": next_action,
        "no_ingestion_performed": True,
    }


def rows() -> list[dict[str, Any]]:
    anf01 = ccel("anf01")
    anf02 = ccel("anf02")
    anf05 = ccel("anf05")
    anf06 = ccel("anf06")
    anf07 = ccel("anf07")
    npnf101 = ccel("npnf101")
    npnf102 = ccel("npnf102")
    npnf103 = ccel("npnf103")
    npnf104 = ccel("npnf104")
    npnf105 = ccel("npnf105")
    npnf109 = ccel("npnf109")
    npnf110 = ccel("npnf110")
    npnf111 = ccel("npnf111")
    npnf112 = ccel("npnf112")
    npnf113 = ccel("npnf113")
    npnf114 = ccel("npnf114")
    npnf206 = ccel("npnf206")
    npnf209 = ccel("npnf209")
    npnf210 = ccel("npnf210")
    npnf211 = ccel("npnf211")

    out: list[dict[str, Any]] = []
    def add(cid: str, **kwargs: Any) -> None:
        out.append(candidate(cid, **kwargs))

    # Clear Orthodox/pre-schism patristic candidates, queued for future source specs.
    add("CAND-0083", saint="Justin Martyr", saint_slug="justin-martyr", work_title="First Apology", work_slug="first-apology", genre="apologetic_treatise", authorship_tier="tier_a_direct", language_original="grc", source_url=anf01[0], download_url=anf01[1], confidence="high")
    add("CAND-0084", saint="Justin Martyr", saint_slug="justin-martyr", work_title="Second Apology", work_slug="second-apology", genre="apologetic_treatise", authorship_tier="tier_a_direct", language_original="grc", source_url=anf01[0], download_url=anf01[1], confidence="high")
    add("CAND-0085", saint="Justin Martyr", saint_slug="justin-martyr", work_title="Dialogue with Trypho", work_slug="dialogue-with-trypho", genre="dialogue", authorship_tier="tier_a_direct", language_original="grc", source_url=anf01[0], download_url=anf01[1], confidence="high")
    add("CAND-0086", saint="Irenaeus of Lyons", saint_slug="irenaeus-of-lyons", work_title="Against Heresies", work_slug="against-heresies", genre="dogmatic_treatise", authorship_tier="tier_a_direct", language_original="grc/lat", source_url=anf01[0], download_url=anf01[1], confidence="high")
    add("CAND-0087", saint="Clement of Alexandria", saint_slug="clement-of-alexandria", work_title="Exhortation to the Heathen", work_slug="exhortation-to-the-heathen", genre="apologetic_treatise", authorship_tier="tier_a_direct", language_original="grc", source_url=anf02[0], download_url=anf02[1])
    add("CAND-0088", saint="Clement of Alexandria", saint_slug="clement-of-alexandria", work_title="The Instructor", work_slug="the-instructor", genre="catechetical_text", authorship_tier="tier_a_direct", language_original="grc", source_url=anf02[0], download_url=anf02[1])
    add("CAND-0089", saint="Clement of Alexandria", saint_slug="clement-of-alexandria", work_title="The Stromata", work_slug="stromata", genre="theological_miscellany", authorship_tier="tier_a_direct", language_original="grc", source_url=anf02[0], download_url=anf02[1])
    add("CAND-0090", saint="Theophilus of Antioch", saint_slug="theophilus-of-antioch", work_title="To Autolycus", work_slug="to-autolycus", genre="apologetic_treatise", authorship_tier="tier_a_direct", language_original="grc", source_url=anf02[0], download_url=anf02[1], confidence="high")
    add("CAND-0091", saint="Hippolytus of Rome", saint_slug="hippolytus-of-rome", work_title="Refutation of All Heresies", work_slug="refutation-of-all-heresies", genre="anti_heresy_treatise", authorship_tier="tier_a_direct", language_original="grc", source_url=anf05[0], download_url=anf05[1])
    add("CAND-0092", saint="Hippolytus of Rome", saint_slug="hippolytus-of-rome", work_title="On Christ and Antichrist", work_slug="on-christ-and-antichrist", genre="eschatological_treatise", authorship_tier="tier_a_direct", language_original="grc", source_url=anf05[0], download_url=anf05[1])
    add("CAND-0093", saint="Cyprian of Carthage", saint_slug="cyprian-of-carthage", work_title="Epistles", work_slug="epistles", genre="letter_collection", authorship_tier="tier_a_direct", language_original="lat", source_url=anf05[0], download_url=anf05[1])
    add("CAND-0094", saint="Cyprian of Carthage", saint_slug="cyprian-of-carthage", work_title="Treatises", work_slug="treatises", genre="pastoral_treatise_collection", authorship_tier="tier_a_direct", language_original="lat", source_url=anf05[0], download_url=anf05[1])
    add("CAND-0095", saint="Methodius of Olympus", saint_slug="methodius-of-olympus", work_title="The Banquet of the Ten Virgins", work_slug="banquet-of-the-ten-virgins", genre="dialogue", authorship_tier="tier_a_direct", language_original="grc", source_url=anf06[0], download_url=anf06[1], confidence="high")
    add("CAND-0096", saint="Methodius of Olympus", saint_slug="methodius-of-olympus", work_title="On Free Will", work_slug="on-free-will", genre="dogmatic_treatise", authorship_tier="tier_a_direct", language_original="grc", source_url=anf06[0], download_url=anf06[1])
    add("CAND-0097", saint="Methodius of Olympus", saint_slug="methodius-of-olympus", work_title="From the Discourse on the Resurrection", work_slug="discourse-on-the-resurrection-fragments", genre="dogmatic_fragments", authorship_tier="tier_a_direct", language_original="grc", source_url=anf06[0], download_url=anf06[1])
    add("CAND-0098", saint="Peter of Alexandria", saint_slug="peter-of-alexandria", work_title="Canonical Epistle", work_slug="canonical-epistle", genre="canonical_letter", authorship_tier="tier_a_direct", language_original="grc", source_url=anf06[0], download_url=anf06[1])
    add("CAND-0099", saint="Alexander of Alexandria", saint_slug="alexander-of-alexandria", work_title="Epistles on the Arian Heresy", work_slug="epistles-on-the-arian-heresy", genre="dogmatic_letter", authorship_tier="tier_a_direct", language_original="grc", source_url=anf06[0], download_url=anf06[1])
    add("CAND-0100", saint="Dionysius of Alexandria", saint_slug="dionysius-of-alexandria", work_title="Extant Fragments", work_slug="extant-fragments", genre="patristic_fragments", authorship_tier="tier_a_direct", language_original="grc", source_url=anf06[0], download_url=anf06[1])
    add("CAND-0101", saint="Anatolius of Alexandria", saint_slug="anatolius-of-alexandria", work_title="Paschal Canon", work_slug="paschal-canon", genre="paschal_canon", authorship_tier="tier_a_direct", language_original="grc", source_url=anf06[0], download_url=anf06[1])
    add("CAND-0102", saint="Victorinus of Pettau", saint_slug="victorinus-of-pettau", work_title="Commentary on the Apocalypse", work_slug="commentary-on-the-apocalypse", genre="scripture_commentary", authorship_tier="tier_a_direct", language_original="lat", source_url=anf07[0], download_url=anf07[1])

    # Traditional/uncertain reception candidates deliberately kept pending.
    pending_reason = "G012 backlog expansion: source appears normally accessible, but authorship/reception/scope should be reviewed before any source-spec run."
    add("CAND-0103", saint="Gregory Thaumaturgus", saint_slug="gregory-thaumaturgus", work_title="Dubious and Spurious Writings", work_slug="dubious-and-spurious-writings", genre="patristic_fragments", authorship_tier="tier_b_traditional", language_original="grc", source_url=anf06[0], download_url=anf06[1], status="pending_review", rights_status="public_download_pending_review", reason=pending_reason, next_action="review_attribution_before_source_spec")
    add("CAND-0104", saint="Dionysius of Rome", saint_slug="dionysius-of-rome", work_title="Against the Sabellians", work_slug="against-the-sabellians", genre="dogmatic_fragments", authorship_tier="tier_b_traditional", language_original="grc", source_url=anf07[0], download_url=anf07[1], status="pending_review", rights_status="public_download_pending_review", reason=pending_reason, next_action="verify_source_location_and_reception")

    add("CAND-0105", saint="Ambrose of Milan", saint_slug="ambrose-of-milan", work_title="On the Holy Spirit", work_slug="on-the-holy-spirit", genre="dogmatic_treatise", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf210[0], download_url=npnf210[1], confidence="high")
    add("CAND-0106", saint="Ambrose of Milan", saint_slug="ambrose-of-milan", work_title="On the Duties of the Clergy", work_slug="on-the-duties-of-the-clergy", genre="pastoral_treatise", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf210[0], download_url=npnf210[1])
    add("CAND-0107", saint="Ambrose of Milan", saint_slug="ambrose-of-milan", work_title="On the Mysteries and On the Sacraments", work_slug="on-the-mysteries-and-sacraments", genre="mystagogical_text", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf210[0], download_url=npnf210[1])
    add("CAND-0108", saint="Ambrose of Milan", saint_slug="ambrose-of-milan", work_title="Selected Letters", work_slug="selected-letters", genre="letter_collection", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf210[0], download_url=npnf210[1])

    augustine_reason = "G012 backlog expansion: public-domain Augustine source candidate; queue behind Orthodox/reception-sensitive review before promotion."
    for cid, title, slug, genre, src in [
        ("CAND-0109", "Confessions", "confessions", "autobiographical_confession", npnf101),
        ("CAND-0110", "Letters", "letters", "letter_collection", npnf101),
        ("CAND-0111", "City of God", "city-of-god", "theological_treatise", npnf102),
        ("CAND-0112", "On Christian Doctrine", "on-christian-doctrine", "hermeneutical_treatise", npnf102),
        ("CAND-0113", "On the Trinity", "on-the-trinity", "dogmatic_treatise", npnf103),
        ("CAND-0114", "Moral Treatises", "moral-treatises", "moral_treatise_collection", npnf103),
        ("CAND-0115", "Anti-Donatist Writings", "anti-donatist-writings", "anti_heresy_treatise", npnf104),
        ("CAND-0116", "Anti-Pelagian Writings", "anti-pelagian-writings", "dogmatic_treatise_collection", npnf105),
    ]:
        add(cid, saint="Augustine of Hippo", saint_slug="augustine-of-hippo", work_title=title, work_slug=slug, genre=genre, authorship_tier="tier_a_direct", language_original="lat", source_url=src[0], download_url=src[1], status="pending_review", rights_status="public_download_pending_review", reason=augustine_reason, next_action="review_orthodox_reception_and_scope_before_source_spec")

    add("CAND-0117", saint="John Chrysostom", saint_slug="john-chrysostom", work_title="On the Priesthood", work_slug="on-the-priesthood", genre="pastoral_treatise", authorship_tier="tier_a_direct", language_original="grc", source_url=npnf109[0], download_url=npnf109[1], confidence="high")
    add("CAND-0118", saint="John Chrysostom", saint_slug="john-chrysostom", work_title="Homilies on the Gospel of Saint Matthew", work_slug="homilies-on-matthew", genre="homily_collection", authorship_tier="tier_a_direct", language_original="grc", source_url=npnf110[0], download_url=npnf110[1], confidence="high")
    add("CAND-0119", saint="John Chrysostom", saint_slug="john-chrysostom", work_title="Homilies on Acts and Romans", work_slug="homilies-on-acts-and-romans", genre="homily_collection", authorship_tier="tier_a_direct", language_original="grc", source_url=npnf111[0], download_url=npnf111[1], confidence="high")
    add("CAND-0120", saint="John Chrysostom", saint_slug="john-chrysostom", work_title="Homilies on First and Second Corinthians", work_slug="homilies-on-corinthians", genre="homily_collection", authorship_tier="tier_a_direct", language_original="grc", source_url=npnf112[0], download_url=npnf112[1], confidence="high")
    add("CAND-0121", saint="John Chrysostom", saint_slug="john-chrysostom", work_title="Homilies on Galatians, Ephesians, Philippians, Colossians, Thessalonians, Timothy, Titus, and Philemon", work_slug="homilies-on-pauline-epistles", genre="homily_collection", authorship_tier="tier_a_direct", language_original="grc", source_url=npnf113[0], download_url=npnf113[1], confidence="high")
    add("CAND-0122", saint="John Chrysostom", saint_slug="john-chrysostom", work_title="Homilies on the Gospel of John", work_slug="homilies-on-gospel-of-john", genre="homily_collection", authorship_tier="tier_a_direct", language_original="grc", source_url=npnf114[0], download_url=npnf114[1], confidence="high")

    add("CAND-0123", saint="Jerome", saint_slug="jerome", work_title="Principal Works", work_slug="principal-works", genre="patristic_writings", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf206[0], download_url=npnf206[1], status="pending_review", rights_status="public_download_pending_review", reason=pending_reason, next_action="review_orthodox_reception_and_scope_before_source_spec")
    add("CAND-0124", saint="Hilary of Poitiers", saint_slug="hilary-of-poitiers", work_title="On the Trinity", work_slug="on-the-trinity", genre="dogmatic_treatise", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf209[0], download_url=npnf209[1], confidence="high")
    add("CAND-0125", saint="Hilary of Poitiers", saint_slug="hilary-of-poitiers", work_title="On the Synods", work_slug="on-the-synods", genre="synodal_treatise", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf209[0], download_url=npnf209[1], confidence="high")
    add("CAND-0126", saint="Vincent of Lerins", saint_slug="vincent-of-lerins", work_title="Commonitory", work_slug="commonitory", genre="dogmatic_treatise", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf211[0], download_url=npnf211[1], confidence="high")

    # Scope-control rows: deliberately rejected/duplicate while preserving evidence.
    add("CAND-0127", saint="Sulpitius Severus", saint_slug="sulpitius-severus", work_title="Life of Saint Martin", work_slug="life-of-saint-martin", genre="hagiography", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf211[0], download_url=npnf211[1], status="rejected", rights_status="rejected_biography_or_commentary", confidence="high", reason="G012 scope-control row: hagiography/biography is useful recognition context but not a saint-authored primary corpus target for this archive lane.", next_action="keep_as_recognition_context_not_primary_text")
    add("CAND-0128", lane="received_texts", saint="Received Church text", saint_slug="received-church-text", work_title="Ecclesiastical Canons of the Holy Apostles (ANF alternate source)", work_slug="ecclesiastical-canons-holy-apostles-anf", genre="conciliar_text", authorship_tier="tier_d_conciliar_received", language_original="grc", source_url=anf07[0], download_url=anf07[1], status="duplicate", rights_status="duplicate", confidence="high", reason="G012 duplicate-control row: ANF VII appears to overlap the already manifested Apostolic Canons received-text work; retain as alternate source evidence only.", next_action="compare_against_received_texts/canons/apostolic-canons_before_any_promotion")
    return out


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, data: list[dict[str, Any]]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in data), encoding="utf-8")


def check_url(url: str, cache: dict[str, dict[str, Any]]) -> dict[str, Any]:
    if not url:
        return {"status": "missing"}
    if url in cache:
        return cache[url]
    try:
        resp = requests.head(url, timeout=20, allow_redirects=True, headers={"User-Agent": USER_AGENT})
        if resp.status_code in {405, 403} or resp.status_code >= 500:
            resp = requests.get(url, timeout=20, stream=True, allow_redirects=True, headers={"User-Agent": USER_AGENT})
        result = {
            "status": "ok" if 200 <= resp.status_code < 400 else "failed",
            "code": resp.status_code,
            "final_url": resp.url,
            "content_type": resp.headers.get("content-type", ""),
        }
    except Exception as exc:  # noqa: BLE001 evidence capture
        result = {"status": "failed", "error": str(exc)}
    cache[url] = result
    return result


def audit(rows_: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for row in rows_:
        cid = str(row.get("candidate_id") or "")
        if cid in seen:
            errors.append(f"duplicate candidate_id {cid}")
        seen.add(cid)
        missing = [key for key in REQUIRED if row.get(key) in (None, "")]
        if missing:
            errors.append(f"{cid}: missing {', '.join(missing)}")
        if row.get("no_ingestion_performed") is not True:
            errors.append(f"{cid}: no_ingestion_performed must be true")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Append G012 backlog candidates")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--json-out", default="")
    parser.add_argument("--report", default="")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    new_rows = rows()
    cache: dict[str, dict[str, Any]] = {}
    for row in new_rows:
        row["access_checks"] = {
            "source_url": check_url(str(row.get("source_url") or ""), cache),
            "download_url": check_url(str(row.get("download_url") or ""), cache),
        }
    by_lane = {"patristics": [], "received_texts": []}
    for row in new_rows:
        by_lane[str(row.get("lane") or "patristics")].append(row)

    existing_all: list[dict[str, Any]] = []
    written = {}
    for lane, lane_rows in by_lane.items():
        path = root / lane / "candidate_sources.jsonl"
        existing = load_jsonl(path)
        ids = {row["candidate_id"] for row in lane_rows}
        merged = [row for row in existing if row.get("candidate_id") not in ids] + lane_rows
        existing_all.extend(merged)
        written[f"{lane}/candidate_sources.jsonl"] = len(lane_rows)
        if not args.dry_run:
            write_jsonl(path, merged)
    errors = audit(existing_all)
    status_counts: dict[str, int] = {}
    for row in existing_all:
        status_counts[str(row.get("status") or "unspecified")] = status_counts.get(str(row.get("status") or "unspecified"), 0) + 1
    result = {
        "ok": not errors,
        "dry_run": args.dry_run,
        "generated_at": NOW(),
        "added_or_replaced_rows": len(new_rows),
        "candidate_rows_total_after_merge": len(existing_all),
        "written": written,
        "status_counts": dict(sorted(status_counts.items())),
        "unique_urls_checked": len(cache),
        "url_failures": {url: check for url, check in cache.items() if check.get("status") != "ok"},
        "errors": errors,
        "hard_prohibitions_preserved": True,
    }
    if args.json_out:
        out = root / args.json_out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.report:
        report = [
            "# G012 Candidate Backlog Expansion",
            "",
            f"Generated: {result['generated_at']}",
            "",
            "Archive-prep only: no embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, downstream ingestion, or chunking.",
            "",
            f"- Rows added/replaced: {result['added_or_replaced_rows']}",
            f"- Candidate rows after merge: {result['candidate_rows_total_after_merge']}",
            f"- Unique URLs checked: {result['unique_urls_checked']}",
            f"- URL failures: {len(result['url_failures'])}",
            "",
            "## Status counts",
            "",
            "| Status | Rows |",
            "|---|---:|",
        ]
        for status, count in result["status_counts"].items():
            report.append(f"| `{status}` | {count} |")
        report.extend(["", "## New rows", "", "| Candidate | Lane | Status | Saint/source | Work |", "|---|---|---|---|---|"])
        for row in new_rows:
            report.append(f"| `{row['candidate_id']}` | `{row['lane']}` | `{row['status']}` | {row['saint']} | {row['work_title']} |")
        out = root / args.report
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
