#!/usr/bin/env python3
"""Backfill original-language/source-edition provenance anchors.

This is archive-prep only: it fetches small public landing/metadata pages into
.local/, records checksums, and updates existing manifests with source_depth
metadata. It does not clean source text, chunk, ingest, embed, graph, or register
retrieval.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
import yaml

USER_AGENT = "orthodoxphronema-patristics-source-depth/0.1"
NOW = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%d")

ANCHORS: list[dict[str, str]] = [
    {
        "anchor_id": "G010-SD-ATHANASIUS-INCARNATION-DCO-MGR",
        "manifest_path": "patristics/athanasius-of-alexandria/on-the-incarnation/manifest.yaml",
        "work_title": "On the Incarnation",
        "source_title": "Athanasius, De incarnatione verbi (Migne Greek source edition)",
        "source_family": "documenta_catholica_omnia",
        "source_url": "https://www.documentacatholicaomnia.eu/04z/z_0295-0373__Athanasius__De_incarnatione_verbi__MGR.pdf.html",
        "language": "grc",
        "source_kind": "original_language_source_edition_anchor",
    },
    {
        "anchor_id": "G010-SD-BASIL-SPIRITU-DCO-MGR",
        "manifest_path": "patristics/basil-the-great/de-spiritu-sancto/manifest.yaml",
        "work_title": "De Spiritu Sancto",
        "source_title": "Basilius Magnus, Liber de Spiritu Sancto (Migne Greek source edition)",
        "source_family": "documenta_catholica_omnia",
        "source_url": "https://www.documentacatholicaomnia.eu/04z/z_0330-0379__Basilius_Magnus__Liber_de_Spiritu_Sancto__MGR.pdf.html",
        "language": "grc",
        "source_kind": "original_language_source_edition_anchor",
    },
    {
        "anchor_id": "G010-SD-DAMASCENE-ORTHODOX-FAITH-DCO-GM",
        "manifest_path": "patristics/john-of-damascus/exposition-of-the-orthodox-faith/manifest.yaml",
        "work_title": "An Exact Exposition of the Orthodox Faith",
        "source_title": "Iohannes Damascenus, Expositio Accurata Fidei Orthodoxae (MPG 94 0789-1227)",
        "source_family": "documenta_catholica_omnia",
        "source_url": "https://www.documentacatholicaomnia.eu/04z/z_0675-0749__Iohannes_Damascenus__Expositio_Accurata_Fidei_Orthodoxae_%28MPG_94_0789_1227%29__GM.pdf.html",
        "language": "grc/lat",
        "source_kind": "source_edition_anchor",
    },
    {
        "anchor_id": "G010-SD-CLEMENT-CORINTHIANS-DCO-GR",
        "manifest_path": "patristics/clement-of-rome/first-epistle-to-the-corinthians/manifest.yaml",
        "work_title": "First Epistle to the Corinthians",
        "source_title": "Clemens Romanus, Epistola ad Corinthios I (Greek)",
        "source_family": "documenta_catholica_omnia",
        "source_url": "https://www.documentacatholicaomnia.eu/04z/z_0088-0097__SS_Clemens_I__Epistola_ad_Corinthios_I__GR.pdf.html",
        "language": "grc",
        "source_kind": "original_language_source_edition_anchor",
    },
    {
        "anchor_id": "G010-SD-IGNATIUS-EPISTLES-DCO-GM",
        "manifest_path": "patristics/ignatius-of-antioch/epistles/manifest.yaml",
        "work_title": "Epistles of Ignatius",
        "source_title": "Ignatius Antiochensis, Epistolae Genuinae (MPG 005 0625-0728)",
        "source_family": "documenta_catholica_omnia",
        "source_url": "https://www.documentacatholicaomnia.eu/04z/z_0030-0100__Ignatius_Antiochensis__Epistolae_Genuinae_%28MPG_005_0625_0728%29__GM.pdf.html",
        "language": "grc/lat",
        "source_kind": "source_edition_anchor",
    },
    {
        "anchor_id": "G010-SD-POLYCARP-PHILIPPIANS-DCO-GM",
        "manifest_path": "patristics/polycarp-of-smyrna/epistle-to-the-philippians/manifest.yaml",
        "work_title": "Epistle to the Philippians",
        "source_title": "Policarpus Smyrnaeus, Epistola ad Philippenses (MPG 005 0995-1016)",
        "source_family": "documenta_catholica_omnia",
        "source_url": "https://www.documentacatholicaomnia.eu/04z/z_0069-0155__Policarpus_Smyrnaeus__Epistola_ad_Philippenses_%28MPG_005_0995_1016%29__GM.pdf.html",
        "language": "grc/lat",
        "source_kind": "source_edition_anchor",
    },
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_yaml(path: Path) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError(f"{path}: manifest is not a mapping")
    return data


def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def raw_path_for(anchor: dict[str, str]) -> Path:
    slug = anchor["anchor_id"].lower().replace("_", "-")
    return Path(".local/patristics_raw/g010/source-depth") / f"{slug}.html"


def fetch(url: str, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.stat().st_size > 0:
        return
    response = requests.get(url, timeout=45, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    path.write_bytes(response.content)
    time.sleep(0.15)


def upsert_by_key(items: list[dict[str, Any]], item: dict[str, Any], key: str) -> list[dict[str, Any]]:
    out = [existing for existing in items if existing.get(key) != item.get(key)]
    out.append(item)
    return out


def apply_anchor(root: Path, anchor: dict[str, str], *, dry_run: bool = False) -> dict[str, Any]:
    manifest_path = root / anchor["manifest_path"]
    if not manifest_path.exists():
        raise FileNotFoundError(anchor["manifest_path"])
    raw_rel = raw_path_for(anchor)
    raw_abs = root / raw_rel
    if not dry_run:
        fetch(anchor["source_url"], raw_abs)
    exists = raw_abs.exists()
    raw_sha = sha256(raw_abs) if exists else ""
    raw_bytes = raw_abs.stat().st_size if exists else 0
    existing_anchor: dict[str, Any] = {}
    if manifest_path.exists():
        current = load_yaml(manifest_path)
        existing_anchors = ((current.get("source_depth") or {}).get("source_edition_anchors") or [])
        if isinstance(existing_anchors, list):
            for item in existing_anchors:
                if isinstance(item, dict) and item.get("anchor_id") == anchor["anchor_id"]:
                    existing_anchor = item
                    break
    stamp = str(existing_anchor.get("added_at") or NOW())
    accessed_at = str(existing_anchor.get("accessed_at") or TODAY())
    entry = {
        "anchor_id": anchor["anchor_id"],
        "type": anchor["source_kind"],
        "source_family": anchor["source_family"],
        "source_title": anchor["source_title"],
        "language": anchor["language"],
        "source_url": anchor["source_url"],
        "local_raw_path": raw_rel.as_posix(),
        "sha256": raw_sha,
        "bytes": raw_bytes,
        "accessed_at": accessed_at,
        "added_at": stamp,
        "notes": "Public DCO landing/metadata page for the source-edition PDF; raw source text or scan remains local-only/not committed.",
        "no_ingestion_performed": True,
    }
    if not dry_run:
        data = load_yaml(manifest_path)
        source_depth = data.setdefault("source_depth", {})
        anchors = source_depth.setdefault("source_edition_anchors", [])
        if not isinstance(anchors, list):
            raise ValueError(f"{anchor['manifest_path']}: source_depth.source_edition_anchors is not a list")
        source_depth["source_edition_anchors"] = upsert_by_key(anchors, entry, "anchor_id")
        raw_entry = {"path": raw_rel.as_posix(), "sha256": raw_sha, "bytes": raw_bytes}
        raw_files = data.setdefault("raw_files", [])
        if not isinstance(raw_files, list):
            raise ValueError(f"{anchor['manifest_path']}: raw_files is not a list")
        data["raw_files"] = upsert_by_key(raw_files, raw_entry, "path")
        manifest_path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")
    return {
        **entry,
        "manifest_path": anchor["manifest_path"],
        "work_title": anchor["work_title"],
        "raw_exists": exists,
    }


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> int:
    parser = argparse.ArgumentParser(description="Backfill source-depth anchors for existing archive works")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--json-out", default="")
    parser.add_argument("--report", default="")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    results = [apply_anchor(root, anchor, dry_run=args.dry_run) for anchor in ANCHORS]
    ledger_path = root / "patristics" / "source_depth_anchors.jsonl"
    if not args.dry_run:
        existing = load_jsonl(ledger_path)
        by_id = {row.get("anchor_id"): row for row in existing if row.get("anchor_id")}
        for row in results:
            by_id[row["anchor_id"]] = row
        write_jsonl(ledger_path, [by_id[k] for k in sorted(by_id)])
    output = {
        "ok": all(row["raw_exists"] for row in results) or args.dry_run,
        "dry_run": args.dry_run,
        "generated_at": NOW(),
        "anchor_count": len(results),
        "ledger_path": "patristics/source_depth_anchors.jsonl",
        "results": results,
        "hard_prohibitions_preserved": True,
    }
    if args.json_out:
        out = root / args.json_out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.report:
        report = root / args.report
        lines = ["# G010 Source-depth Anchor Backfill", "", "Archive-prep only; no ingestion/chunking/downstream wiring.", "", "| Anchor | Manifest | Language | Bytes |", "|---|---|---:|---:|"]
        for row in results:
            lines.append(f"| `{row['anchor_id']}` | `{row['manifest_path']}` | {row['language']} | {row['bytes']} |")
        lines.append("")
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if output["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
