#!/usr/bin/env python3
"""Run spec-driven patristics/received_texts source campaigns.

Archive-prep only: raw source fetches remain under ignored .local/ and this
script does not embed, graph, import, extract R1, register retrieval, or chunk.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from archive_pipeline.campaigns import list_campaign, run_campaign
from archive_pipeline.common import rel
from archive_pipeline.specs import iter_campaign_paths, load_campaign, validate_campaign


def main() -> int:
    parser = argparse.ArgumentParser(description="Run source-spec-driven archive campaigns")
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    parser.add_argument("--spec", action="append", default=[], help="source spec path, relative to root or absolute; may repeat")
    parser.add_argument("--campaign-id", default="", help="only run/list a campaign id")
    parser.add_argument("--list", action="store_true", help="list selected pages without writing corpus outputs")
    parser.add_argument("--validate-only", action="store_true", help="validate source specs without selecting pages or writing outputs")
    parser.add_argument("--limit", type=int, default=0, help="limit works per campaign")
    parser.add_argument("--json-out", default="", help="optional JSON result path relative to root")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    paths = iter_campaign_paths(root, args.spec)
    campaigns = []
    errors: list[str] = []
    for path in paths:
        try:
            campaign = load_campaign(path)
            if args.campaign_id and campaign.get("campaign_id") != args.campaign_id:
                continue
            campaigns.append(campaign)
        except Exception as exc:
            errors.append(str(exc))
    if errors:
        print(json.dumps({"ok": False, "errors": errors}, ensure_ascii=False, indent=2, sort_keys=True))
        return 1
    if not campaigns:
        print(json.dumps({"ok": False, "errors": ["no source specs matched"]}, indent=2, sort_keys=True))
        return 1

    if args.validate_only:
        result = {"ok": True, "validated_specs": [rel(Path(str(c.get("_path", ""))), root) for c in campaigns], "campaigns": len(campaigns)}
    elif args.list:
        result = {"ok": True, "campaigns": [list_campaign(root, c) for c in campaigns], "hard_prohibitions_preserved": True}
    else:
        result = {"ok": True, "campaigns": [run_campaign(root, c, limit=args.limit) for c in campaigns], "hard_prohibitions_preserved": True}

    if args.json_out:
        out = root / args.json_out
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
