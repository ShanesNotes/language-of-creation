#!/usr/bin/env python3
"""Append G005 candidate-backlog rows without promoting corpus text.

Archive-prep only: this records candidate/source evidence for later review. It
does not download, clean, ingest, embed, graph, import DuckDB, extract R1,
register retrieval, chunk, promote canon, or create a split repository.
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


def ccel(vol: str) -> tuple[str, str]:
    return f"https://ccel.org/ccel/schaff/{vol}.toc.html", f"https://ccel.org/ccel/s/schaff/{vol}/cache/{vol}.pdf"


def cand(candidate_id: str, **kw: Any) -> dict[str, Any]:
    row = {
        "row_type": "candidate_source",
        "candidate_id": candidate_id,
        "status": kw.pop("status", "queued_source_spec"),
        "rights_status": kw.pop("rights_status", "cleared_public_domain"),
        "confidence": kw.pop("confidence", "medium"),
        "lane": kw.pop("lane", "patristics"),
        "primary_source_material": True,
        "source_trust_tier": kw.pop("source_trust_tier", 2),
        "source_family": kw.pop("source_family", "candidate_backlog_g005"),
        "recognition_evidence_url": kw.pop("recognition_evidence_url", "https://www.oca.org/saints/lives"),
        "discovered_at": NOW(),
        "accessed_at": TODAY(),
        "cleanup_status": "not_started",
        "repo_status": "candidate_only_not_downloaded",
        "reason": kw.pop("reason", "G005 candidate replenishment: high-quality source candidate for later archive preparation."),
        "next_action": kw.pop("next_action", "review_and_draft_source_spec_or_source_depth_anchor"),
        "no_ingestion_performed": True,
    }
    row.update(kw)
    row.setdefault("download_url", row.get("source_url", ""))
    if row["status"] in {"duplicate", "rejected"}:
        row["primary_source_material"] = False
    return row


def rows() -> list[dict[str, Any]]:
    anf01, anf02, anf07 = ccel("anf01"), ccel("anf02"), ccel("anf07")
    npnf209, npnf210, npnf212, npnf213, npnf214 = ccel("npnf209"), ccel("npnf210"), ccel("npnf212"), ccel("npnf213"), ccel("npnf214")
    catholic_pg91 = "https://catholiclibrary.org/library/view?docId=/Fathers-OR/PG091.html"
    dco_evagrius = "https://www.documentacatholicaomnia.eu/04z/z_0345-0399__Evagrius_Ponticus__De_oratione__MGR.pdf.html"
    rows_: list[dict[str, Any]] = []
    add = rows_.append

    # Local/source-depth priority corpora: candidate rows for future anchor and
    # segmentation work, not duplicate text promotion.
    source_depth = {
        "status": "queued_source_depth_anchor",
        "rights_status": "user_rights_approved",
        "source_trust_tier": 2,
        "source_family": "local_source_depth",
        "next_action": "add_or_verify_source_depth_anchor_without_ingesting_source_body",
    }
    for cid, saint, slug, title, work_slug, source_url, local_raw in [
        ("CAND-0129", "Maximus the Confessor", "maximus-the-confessor", "Ambigua / Difficult Passages source-depth alignment", "ambigua-source-depth", catholic_pg91, ".local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_De_Variis_Difficilibus_Locis_(MPG_091_1031_1418),_GM.pdf"),
        ("CAND-0130", "Maximus the Confessor", "maximus-the-confessor", "Mystagogia source-depth alignment", "mystagogia-source-depth", catholic_pg91, ".local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Mystagogia_(MPG_091_0657_0718),_GM.pdf"),
        ("CAND-0131", "Maximus the Confessor", "maximus-the-confessor", "Disputation with Pyrrhus source-depth alignment", "disputation-with-pyrrhus-source-depth", catholic_pg91, ".local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Disputatio_cum_Pyrrho_(PGM_091_0287_0362),_GM.pdf"),
        ("CAND-0132", "Maximus the Confessor", "maximus-the-confessor", "Epistles source-depth alignment", "epistles-source-depth", catholic_pg91, ".local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Epistolae_(MPG_091_0361_0650),_GM.pdf"),
        ("CAND-0133", "Evagrius Ponticus", "evagrius-ponticus", "De oratione original-language alignment", "de-oratione-source-depth", dco_evagrius, ".local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_oratione,_MGR.pdf"),
        ("CAND-0134", "Evagrius Ponticus", "evagrius-ponticus", "De octo spiritibus malitiae source-depth alignment", "de-octo-spiritibus-source-depth", dco_evagrius, ".local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_octo_spiritibus_malitiae,_MGR.pdf"),
        ("CAND-0135", "Evagrius Ponticus", "evagrius-ponticus", "Rerum monachalium rationes source-depth alignment", "rerum-monachalium-source-depth", dco_evagrius, ".local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_Rerum_monachalium_rationes,_MGR.pdf"),
        ("CAND-0136", "Isaac the Syrian", "isaac-the-syrian", "Mystic Treatises source-depth and caveat review", "mystic-treatises-source-depth", "https://archive.org/details/IsaacOfNinevehMysticTreatises", ".local/patristics_raw/g010/isaac-the-syrian/isaac-of-nineveh-mystic-treatises.pdf"),
        ("CAND-0137", "John Climacus", "john-climacus", "Ladder of Divine Ascent source-depth and step-boundary review", "ladder-source-depth", "https://orthodox-europe.org/wp-content/uploads/2020/03/Ladder-of-Divine-Ascent-English.pdf", ".local/patristics_raw/g010/john-climacus/ladder-of-divine-ascent-english.pdf"),
        ("CAND-0138", "Desert Fathers", "desert-fathers", "Alphabetical Sayings Ldysinger source alignment", "alphabetical-sayings-ldysinger-source-alignment", "http://www.ldysinger.com/@texts/0400_apophth/greek_alph/01_Introd_alpha-gamma.htm", ".local/patristics_raw/g014/desert-fathers/ldysinger-00a_start.htm"),
        ("CAND-0139", "Philokalia authors", "philokalia-authors", "Philokalia anthology volume-level source map", "philokalia-volume-source-map", "https://jbt.name/library/orthodoxy/philokalia.pdf.html", ".local/patristics_raw/g010/philokalia/philokalia-complete-text.pdf"),
        ("CAND-0140", "Received Church text", "received-church-text", "Didache Hoole translation alternate source", "didache-hoole-alternate-source", "https://www.earlychristianwritings.com/text/didache-hoole.html", ".local/patristics_raw/g010/didache/didache-hoole-translation.html"),
    ]:
        add(
            cand(
                cid,
                lane="received_texts" if saint == "Received Church text" else "patristics",
                saint=saint,
                saint_slug=slug,
                work_title=title,
                work_slug=work_slug,
                genre="source_depth_anchor",
                authorship_tier="tier_a_direct" if saint != "Received Church text" else "tier_c_received_collection",
                language_original="grc",
                source_url=source_url,
                download_url=source_url,
                local_raw_path=local_raw,
                **source_depth,
            )
        )

    # Additional public-domain source-spec candidates.
    for cid, title, slug, genre in [
        ("CAND-0141", "Exposition of the Christian Faith", "exposition-of-the-christian-faith", "dogmatic_treatise"),
        ("CAND-0142", "On Repentance", "on-repentance", "pastoral_treatise"),
        ("CAND-0143", "On Virgins", "on-virgins", "ascetical_treatise"),
        ("CAND-0144", "On Widows", "on-widows", "ascetical_treatise"),
        ("CAND-0145", "On Naboth", "on-naboth", "moral_treatise"),
        ("CAND-0146", "On the Decease of Satyrus", "on-the-decease-of-satyrus", "funeral_oration"),
        ("CAND-0147", "On the Belief in the Resurrection", "on-the-belief-in-the-resurrection", "dogmatic_treatise"),
    ]:
        add(cand(cid, source_family="public_domain_source_spec_g005", saint="Ambrose of Milan", saint_slug="ambrose-of-milan", work_title=title, work_slug=slug, genre=genre, authorship_tier="tier_a_direct", language_original="lat", source_url=npnf210[0], download_url=npnf210[1], confidence="medium"))
    add(cand("CAND-0148", source_family="public_domain_source_spec_g005", saint="Hilary of Poitiers", saint_slug="hilary-of-poitiers", work_title="Homilies on the Psalms", work_slug="homilies-on-the-psalms", genre="scripture_commentary", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf209[0], download_url=npnf209[1], confidence="medium"))
    add(cand("CAND-0149", source_family="public_domain_source_spec_g005", saint="Leo the Great", saint_slug="leo-the-great", work_title="Letters beyond the Tome", work_slug="letters-beyond-the-tome", genre="letter_collection", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf212[0], download_url=npnf212[1], confidence="medium"))
    add(cand("CAND-0150", source_family="public_domain_source_spec_g005", saint="Gregory Dialogus", saint_slug="gregory-dialogus", work_title="Selected Epistles", work_slug="selected-epistles", genre="letter_collection", authorship_tier="tier_a_direct", language_original="lat", source_url=npnf212[0], download_url=npnf212[1], confidence="medium"))
    add(cand("CAND-0151", source_family="public_domain_source_spec_g005", saint="Ephrem the Syrian", saint_slug="ephrem-the-syrian", work_title="Nisibene Hymns source-family review", work_slug="nisibene-hymns-source-review", genre="hymnography", authorship_tier="tier_a_direct", language_original="syr", source_url=npnf213[0], download_url=npnf213[1], confidence="medium"))
    add(cand("CAND-0152", source_family="public_domain_source_spec_g005", saint="Aphrahat the Persian Sage", saint_slug="aphrahat-the-persian-sage", work_title="Select Demonstrations", work_slug="select-demonstrations", genre="ascetical_homily_collection", authorship_tier="tier_b_traditional", language_original="syr", source_url=npnf213[0], download_url=npnf213[1], status="pending_review", rights_status="public_download_pending_review", reason="G005 Syriac candidate: verify Orthodox reception and source boundaries before source-spec promotion.", next_action="verify_orthodox_reception_and_exact_sections"))
    add(cand("CAND-0153", source_family="public_domain_source_spec_g005", saint="Macarius of Egypt", saint_slug="macarius-of-egypt", work_title="Fifty Spiritual Homilies", work_slug="fifty-spiritual-homilies", genre="ascetical_homily_collection", authorship_tier="tier_b_traditional", language_original="grc/syr", source_url="https://en.wikisource.org/wiki/Fifty_spiritual_homilies_of_St._Macarius_the_Egyptian", download_url="https://en.wikisource.org/wiki/Fifty_spiritual_homilies_of_St._Macarius_the_Egyptian", status="pending_review", rights_status="public_download_pending_review", reason="G005 ascetical candidate: verify attribution/corpus boundaries before source-spec promotion.", next_action="verify_attribution_and_source_selector"))

    received = {"lane": "received_texts", "source_family": "received_texts_backlog_g005", "saint": "Received Church text", "saint_slug": "received-church-text", "language_original": "grc", "recognition_evidence_url": "received_texts/README.md"}
    for cid, title, slug, genre, src in [
        ("CAND-0154", "Shepherd of Hermas", "shepherd-of-hermas", "apostolic_fathers", anf02),
        ("CAND-0155", "Martyrdom of Polycarp", "martyrdom-of-polycarp", "martyr_act", anf01),
        ("CAND-0156", "Epistle to Diognetus", "epistle-to-diognetus", "apostolic_fathers", anf01),
        ("CAND-0157", "Fragments of Papias", "fragments-of-papias", "apostolic_fathers_fragments", anf01),
        ("CAND-0158", "Apostolic Constitutions", "apostolic-constitutions", "canonical_liturgical_collection", anf07),
        ("CAND-0159", "Council of Nicaea source-depth packet", "council-nicaea-source-depth", "conciliar_text", npnf214),
        ("CAND-0160", "Council of Laodicea Canons", "council-laodicea-canons", "canonical_text", npnf214),
        ("CAND-0161", "Council of Gangra Canons", "council-gangra-canons", "canonical_text", npnf214),
        ("CAND-0162", "Council of Antioch Canons", "council-antioch-canons", "canonical_text", npnf214),
        ("CAND-0163", "Council of Sardica Canons", "council-sardica-canons", "canonical_text", npnf214),
        ("CAND-0164", "Council of Carthage Canons", "council-carthage-canons", "canonical_text", npnf214),
        ("CAND-0165", "Quinisext / Trullo Canons source lookup", "quinisext-trullo-canons-source-lookup", "canonical_text", npnf214),
    ]:
        authorship_tier = "tier_d_conciliar_received" if genre in {"conciliar_text", "canonical_text", "canonical_liturgical_collection"} else "tier_c_received_collection"
        add(cand(cid, authorship_tier=authorship_tier, work_title=title, work_slug=slug, genre=genre, source_url=src[0], download_url=src[1], confidence="medium", **received))

    # Hymnographic/liturgical/canonical source-lookup candidates. These are
    # discovery rows, not approval to ingest from the discovery page.
    lookup = {
        "status": "pending_review",
        "rights_status": "public_download_pending_review",
        "source_trust_tier": 1,
        "source_family": "source_lookup_g005",
        "confidence": "medium",
        "reason": "G005 source-lookup candidate: identify exact public/source-review text before any source-spec run.",
        "next_action": "locate_exact_public_text_and_verify_rights_scope",
    }
    for cid, saint, slug, title, work_slug, genre, url in [
        ("CAND-0166", "Received Church text", "received-church-text", "Synodikon of Orthodoxy", "synodikon-of-orthodoxy", "synodical_text", "https://roea.orthodoxws.com/files/Liturgical%20Services/The-Synodikon-of-Orthodoxy-I.pdf"),
        ("CAND-0167", "Romanos the Melodist", "romanos-the-melodist", "Selected Kontakia", "selected-kontakia", "hymnography", "https://www.oca.org/saints/lives/2024/10/01/102843-venerable-romanos-the-melodist-sweet-singer"),
        ("CAND-0168", "Andrew of Crete", "andrew-of-crete", "Great Canon source candidate", "great-canon-source-candidate", "hymnography", "https://www.oca.org/PDF/Music/Lent/LT-GreatCanon-Znamenny-Arkhangelsky%28inGm%29-tt.pdf"),
        ("CAND-0169", "John of Damascus", "john-of-damascus", "Paschal Canon source candidate", "paschal-canon-source-candidate", "hymnography", "https://www.oca.org/saints/lives/2019/12/04/103465-venerable-john-of-damascus"),
        ("CAND-0170", "Received Church text", "received-church-text", "Octoechos source candidate", "octoechos-source-candidate", "liturgical_text", "https://www.oca.org/liturgics/service-texts"),
        ("CAND-0171", "Received Church text", "received-church-text", "Lenten Triodion source candidate", "lenten-triodion-source-candidate", "liturgical_text", "https://www.oca.org/liturgics/service-texts"),
        ("CAND-0172", "Received Church text", "received-church-text", "Pentecostarion source candidate", "pentecostarion-source-candidate", "liturgical_text", "https://www.oca.org/liturgics/service-texts"),
        ("CAND-0173", "Received Church text", "received-church-text", "Horologion prayer-rule source candidate", "horologion-prayer-rule-source-candidate", "prayer_rule", "https://www.oca.org/liturgics/service-texts"),
        ("CAND-0174", "Received Church text", "received-church-text", "Euchologion / Book of Needs source candidate", "euchologion-book-of-needs-source-candidate", "liturgical_text", "https://www.oca.org/liturgics/service-texts"),
        ("CAND-0175", "Received Church text", "received-church-text", "Typikon source candidate", "typikon-source-candidate", "liturgical_text", "https://www.oca.org/liturgics/service-texts"),
    ]:
        add(cand(cid, lane="received_texts" if saint == "Received Church text" else "patristics", saint=saint, saint_slug=slug, work_title=title, work_slug=work_slug, genre=genre, authorship_tier="tier_d_conciliar_received" if saint == "Received Church text" else "tier_a_direct", language_original="grc", source_url=url, download_url=url, **lookup))
    return rows_


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()] if path.exists() else []


def write_jsonl(path: Path, data: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in data), encoding="utf-8")


def check_url(url: str, cache: dict[str, dict[str, Any]]) -> dict[str, Any]:
    if not url or url.startswith("received_texts/"):
        return {"status": "local_reference"}
    if url in cache:
        return cache[url]
    try:
        response = requests.head(url, timeout=15, allow_redirects=True, headers={"User-Agent": USER_AGENT})
        if response.status_code in {403, 405} or response.status_code >= 500:
            response = requests.get(url, timeout=15, stream=True, allow_redirects=True, headers={"User-Agent": USER_AGENT})
        result = {"status": "ok" if 200 <= response.status_code < 400 else "failed", "code": response.status_code, "final_url": response.url, "content_type": response.headers.get("content-type", "")}
    except Exception as exc:  # noqa: BLE001
        result = {"status": "failed", "error": str(exc)}
    cache[url] = result
    return result


def audit(all_rows: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for row in all_rows:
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


def write_report(path: Path, result: dict[str, Any], new_rows: list[dict[str, Any]]) -> None:
    lines = [
        "# G005 Candidate Backlog Replenishment",
        "",
        f"Generated: {result['generated_at']}",
        "",
        "Archive-prep only: no downloads, text ingestion, embeddings, graph integration, DuckDB import, R1 extraction, retrieval wiring, chunking, canon promotion, or split-repo creation.",
        "",
        f"- Rows added/replaced: {result['added_or_replaced_rows']}",
        f"- Candidate rows after merge: {result['candidate_rows_total_after_merge']}",
        f"- Unique URLs checked: {result['unique_urls_checked']}",
        f"- URL failures retained for review: {len(result['url_failures'])}",
        "",
        "## Source clusters",
        "",
    ]
    for cluster, count in sorted(result["cluster_counts"].items()):
        lines.append(f"- `{cluster}`: {count}")
    lines += ["", "## New rows", "", "| Candidate | Lane | Status | Source family | Work |", "|---|---|---|---|---|"]
    for row in new_rows:
        lines.append(f"| `{row['candidate_id']}` | `{row['lane']}` | `{row['status']}` | `{row['source_family']}` | {row['saint']} — {row['work_title']} |")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Append G005 candidate-backlog rows")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--skip-url-checks", action="store_true")
    parser.add_argument("--json-out", default=".omx/ultragoal/g005-candidate-replenishment.json")
    parser.add_argument("--report", default="patristics/CANDIDATE_REPLENISHMENT_G005.md")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    new_rows = rows()
    cache: dict[str, dict[str, Any]] = {}
    if not args.skip_url_checks:
        for row in new_rows:
            row["access_checks"] = {
                "source_url": check_url(str(row.get("source_url") or ""), cache),
                "download_url": check_url(str(row.get("download_url") or ""), cache),
            }
    by_lane: dict[str, list[dict[str, Any]]] = {"patristics": [], "received_texts": []}
    for row in new_rows:
        by_lane.setdefault(str(row.get("lane") or "patristics"), []).append(row)
    all_after: list[dict[str, Any]] = []
    written: dict[str, int] = {}
    for lane, lane_rows in by_lane.items():
        path = root / lane / "candidate_sources.jsonl"
        existing = load_jsonl(path)
        ids = {row["candidate_id"] for row in lane_rows}
        merged = [row for row in existing if row.get("candidate_id") not in ids] + lane_rows
        all_after.extend(merged)
        written[f"{lane}/candidate_sources.jsonl"] = len(lane_rows)
        if not args.dry_run:
            write_jsonl(path, merged)
    status_counts: dict[str, int] = {}
    cluster_counts: dict[str, int] = {}
    for row in new_rows:
        cluster_counts[str(row.get("source_family"))] = cluster_counts.get(str(row.get("source_family")), 0) + 1
    for row in all_after:
        status_counts[str(row.get("status"))] = status_counts.get(str(row.get("status")), 0) + 1
    errors = audit(all_after)
    result = {
        "ok": not errors,
        "dry_run": args.dry_run,
        "generated_at": NOW(),
        "added_or_replaced_rows": len(new_rows),
        "candidate_rows_total_after_merge": len(all_after),
        "written": written,
        "status_counts": dict(sorted(status_counts.items())),
        "cluster_counts": dict(sorted(cluster_counts.items())),
        "unique_urls_checked": len(cache),
        "url_failures": {url: check for url, check in cache.items() if check.get("status") != "ok"},
        "errors": errors,
        "hard_prohibitions_preserved": True,
    }
    out = root / args.json_out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_report(root / args.report, result, new_rows)
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
