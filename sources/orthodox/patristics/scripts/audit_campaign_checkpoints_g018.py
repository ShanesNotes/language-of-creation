#!/usr/bin/env python3
"""Audit archive campaign checkpoint bundles for G018.

The audit is archive-prep only. It verifies checkpoint bundle components are
present and internally consistent; it does not re-ingest source bodies, run
embeddings, graph integration, DuckDB import, R1 extraction, production
retrieval registration, or chunking.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from write_campaign_checkpoint import audit_checkpoint_bundle, write_json

NOW = lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def checkpoint_dirs(root: Path, checkpoint_root: Path) -> list[Path]:
    if not checkpoint_root.is_absolute():
        checkpoint_root = root / checkpoint_root
    if not checkpoint_root.exists():
        return []
    return sorted(path for path in checkpoint_root.iterdir() if path.is_dir() and (path / "bundle.json").exists())


def audit_all(root: Path, checkpoint_root: Path) -> dict[str, Any]:
    root = root.resolve()
    dirs = checkpoint_dirs(root, checkpoint_root)
    audits = [audit_checkpoint_bundle(root, path) for path in dirs]
    errors = [f"{audit['bundle_id']}: {error}" for audit in audits for error in audit.get("errors") or []]
    return {
        "ok": not errors and bool(audits),
        "generated_at": NOW(),
        "checkpoint_root": str(checkpoint_root),
        "bundle_count": len(audits),
        "passed_bundle_count": sum(1 for audit in audits if audit.get("ok")),
        "failed_bundle_count": sum(1 for audit in audits if not audit.get("ok")),
        "audits": audits,
        "errors": errors,
        "hard_prohibitions_preserved": all(audit.get("hard_prohibitions_preserved") for audit in audits),
    }


def markdown_report(result: dict[str, Any]) -> str:
    lines = [
        "# G018 Campaign Checkpoint Bundle Audit",
        "",
        f"Generated: {result['generated_at']}",
        "",
        "Archive-prep only: this audit does not perform embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, or chunking.",
        "",
        "## Result",
        "",
        f"- Overall: **{'PASS' if result['ok'] else 'FAIL'}**",
        f"- Bundles audited: `{result['bundle_count']}`",
        f"- Passed bundles: `{result['passed_bundle_count']}`",
        f"- Failed bundles: `{result['failed_bundle_count']}`",
        f"- Hard prohibitions preserved: `{result['hard_prohibitions_preserved']}`",
        "",
        "## Bundles",
        "",
        "| Bundle | Status | Checks | Errors |",
        "|---|---|---:|---:|",
    ]
    for audit in result.get("audits") or []:
        counts = audit.get("counts") or {}
        lines.append(
            f"| `{audit.get('bundle_id')}` | {'PASS' if audit.get('ok') else 'FAIL'} | {counts.get('checks', 0)} | {counts.get('errors', 0)} |"
        )
    if result.get("errors"):
        lines.extend(["", "## Errors", ""])
        for error in result["errors"]:
            lines.append(f"- {error}")
    else:
        lines.extend(["", "## Errors", "", "None."])
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit G018 campaign checkpoint bundles")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--checkpoint-root", default=".omx/ultragoal/checkpoints")
    parser.add_argument("--json-out", default="")
    parser.add_argument("--report", default="")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    result = audit_all(root, Path(args.checkpoint_root))
    if args.json_out:
        write_json(root / args.json_out, result)
    if args.report:
        report_path = root / args.report
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(markdown_report(result), encoding="utf-8")
    print(
        json.dumps(
            {
                "ok": result["ok"],
                "bundle_count": result["bundle_count"],
                "passed_bundle_count": result["passed_bundle_count"],
                "failed_bundle_count": result["failed_bundle_count"],
                "errors": len(result["errors"]),
                "hard_prohibitions_preserved": result["hard_prohibitions_preserved"],
            },
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        )
    )
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
