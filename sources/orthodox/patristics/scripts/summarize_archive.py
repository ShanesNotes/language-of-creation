#!/usr/bin/env python3
"""Summarize manifest/ledger metrics for patristics archive-prep."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from archive_pipeline.ledgers import corpus_summary, markdown_summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize patristics/received_texts archive metrics")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--json-out", default="")
    parser.add_argument("--report", default="")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    summary = corpus_summary(root)
    if args.json_out:
        out = root / args.json_out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.report:
        out = root / args.report
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(markdown_summary(summary), encoding="utf-8")
    print(json.dumps({"ok": summary["counts"]["missing_cleaned_files"] == 0, "counts": summary["counts"], "breakdowns": summary["breakdowns"]}, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if summary["counts"]["missing_cleaned_files"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
