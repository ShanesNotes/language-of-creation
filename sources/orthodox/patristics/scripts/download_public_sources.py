#!/usr/bin/env python3
"""Download public/direct patristics source files from candidate_sources.jsonl.

This is archive-prep only: raw files go under .local/ and are not committed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

PUBLIC_STATUSES = {"candidate_public_download", "accepted_manifested"}
PUBLIC_RIGHTS = {"cleared_public_domain", "cleared_open_license"}
USER_AGENT = "orthodoxphronema-patristics-archive-prep/0.1"


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "source"


def filename_for(url: str, rows: list[dict]) -> Path:
    parsed = urlparse(url)
    path = parsed.path
    # Known CCEL volume pattern: /ccel/s/schaff/npnf204/cache/npnf204.pdf
    parts = [p for p in path.split("/") if p]
    if "schaff" in parts and parts[-1].endswith(".pdf"):
        return Path("ccel") / parts[-1]
    if "dionysius" in parts and parts[-1].endswith(".pdf"):
        return Path("ccel") / "dionysius-works.pdf"
    if "damascus" in parts and parts[-1].endswith(".pdf"):
        return Path("ccel") / "john-damascene-on-holy-images.pdf"
    stem = slugify(rows[0].get("work_slug") or rows[0].get("work_title") or Path(path).stem)
    suffix = Path(path).suffix or ".bin"
    host = slugify(parsed.netloc.replace("www.", ""))
    return Path(host) / f"{stem}{suffix}"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            if not line.strip():
                continue
            rows.append(json.loads(line))
    return rows


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def download(url: str, dest: Path) -> tuple[str, int, str]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        return sha256(dest), dest.stat().st_size, "already_present"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=120) as resp:
        content_type = resp.headers.get("content-type", "")
        with tempfile.NamedTemporaryFile(delete=False, dir=dest.parent) as tmp:
            tmp_path = Path(tmp.name)
            while True:
                chunk = resp.read(1024 * 1024)
                if not chunk:
                    break
                tmp.write(chunk)
    tmp_path.replace(dest)
    return sha256(dest), dest.stat().st_size, content_type


def main() -> int:
    parser = argparse.ArgumentParser(description="Download public/direct candidate source files")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--include-logged", action="store_true", help="include URLs already present in download_log.jsonl")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    candidate_path = root / "patristics" / "candidate_sources.jsonl"
    download_log_path = root / "patristics" / "download_log.jsonl"
    raw_root = root / ".local" / "patristics_raw"
    rows = load_jsonl(candidate_path)

    log_rows = load_jsonl(download_log_path)
    already_logged = {r.get("download_url") for r in log_rows if r.get("download_url") and r.get("status") in {"downloaded", "already_present"}}

    by_url: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        url = row.get("download_url") or ""
        if not url:
            continue
        if row.get("status") not in PUBLIC_STATUSES:
            continue
        if row.get("rights_status") not in PUBLIC_RIGHTS:
            continue
        if not args.include_logged and url in already_logged:
            continue
        checks = row.get("access_checks", {}).get("download_url", {})
        if checks and checks.get("status") not in {"ok", "not_applicable"}:
            continue
        by_url[url].append(row)

    selected = list(by_url.items())[: args.limit]
    batch_id = "DL-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    new_logs = []

    for url, linked_rows in selected:
        rel_dest = filename_for(url, linked_rows)
        dest = raw_root / rel_dest
        if args.dry_run:
            print(json.dumps({"download_url": url, "dest": str(dest), "candidate_ids": [r.get("candidate_id") for r in linked_rows]}))
            continue
        try:
            digest, size, content_type_or_status = download(url, dest)
            status = "already_present" if content_type_or_status == "already_present" else "downloaded"
            log = {
                "batch_id": batch_id,
                "downloaded_at": now(),
                "status": status,
                "download_url": url,
                "local_path": dest.relative_to(root).as_posix(),
                "sha256": digest,
                "bytes": size,
                "content_type": "" if status == "already_present" else content_type_or_status,
                "candidate_ids": [r.get("candidate_id") for r in linked_rows],
                "saints": sorted({r.get("saint", "") for r in linked_rows}),
                "works": sorted({r.get("work_title", "") for r in linked_rows}),
                "rights_status": "cleared_public_domain",
                "source_trust_tier": min(int(r.get("source_trust_tier", 9) or 9) for r in linked_rows),
                "no_ingestion_performed": True,
            }
            new_logs.append(log)
            for row in linked_rows:
                row["download_batch_id"] = batch_id
                row["download_status"] = status
                row["local_raw_path"] = log["local_path"]
                row["raw_sha256"] = digest
                row["raw_bytes"] = size
                row["downloaded_at"] = log["downloaded_at"]
        except Exception as exc:  # keep going; record failed candidate rows.
            err = {"status": "failed", "download_url": url, "error_type": type(exc).__name__, "error": str(exc)[:500], "candidate_ids": [r.get("candidate_id") for r in linked_rows], "downloaded_at": now(), "no_ingestion_performed": True}
            new_logs.append(err)
            for row in linked_rows:
                row["download_status"] = "failed_download"
                row["download_error"] = err["error"]

    if not args.dry_run:
        write_jsonl(candidate_path, rows)
        # Preserve previous logs, but do not duplicate successful URLs from earlier runs unless status changed.
        merged = [r for r in log_rows if r.get("download_url") not in {n.get("download_url") for n in new_logs}]
        merged.extend(new_logs)
        write_jsonl(download_log_path, merged)
        print(json.dumps({"batch_id": batch_id, "attempted": len(selected), "log_rows_written": len(merged), "new_logs": new_logs}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
