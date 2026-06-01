#!/usr/bin/env python3
"""Run or inspect the LOC council chapter-study orchestrator."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from loc_core.council_orchestrator import (
    DEFAULT_AGENTS,
    DEFAULT_END_CHAPTER,
    CouncilOrchestrator,
    OrchestratorConfig,
    OrchestratorError,
    RunOptions,
    parse_agents,
)


def add_common(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--end",
        type=int,
        default=DEFAULT_END_CHAPTER,
        help=f"Inclusive ending chapter (default: {DEFAULT_END_CHAPTER}).",
    )
    parser.add_argument("--agents", default=",".join(DEFAULT_AGENTS), help="Comma-separated agent ids.")
    parser.add_argument("--config", help="Optional local JSON config for panes, spawn commands, scribe, and hooks.")
    parser.add_argument("--json", action="store_true", dest="json_output", help="Print JSON only.")


def add_run_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--start", default="auto", help="auto or an explicit chapter number.")
    parser.add_argument(
        "--end",
        type=int,
        default=DEFAULT_END_CHAPTER,
        help=f"Inclusive ending chapter (default: {DEFAULT_END_CHAPTER}).",
    )
    parser.add_argument("--agents", default=",".join(DEFAULT_AGENTS), help="Comma-separated agent ids.")
    parser.add_argument("--config", help="Optional local JSON config for panes, spawn commands, scribe, and hooks.")
    parser.add_argument("--dry-run", action="store_true", help="Generate launch intent/prompts without tmux input or final synthesis writes.")
    parser.add_argument("--spawn-missing", action="store_true", help="Spawn missing agent panes using configured spawn_argv.")
    parser.add_argument("--no-spawn", action="store_true", help="Alias for attach-only mode; this is the default.")
    parser.add_argument("--compact-between-chapters", action="store_true", help="Send configured compaction hooks only after validated synthesis.")
    parser.add_argument("--poll-seconds", type=float, default=5.0, help="Seconds between gate polls when timeout is nonzero.")
    parser.add_argument("--timeout-minutes", type=float, default=0.0, help="Minutes to poll journal/synthesis gates. Default 0 checks once and returns waiting state.")
    parser.add_argument("--allow-pending-reader", action="store_true", help="Allow launch prompts when reader visual transcripts are still pending.")
    parser.add_argument("--no-auto-commit", action="store_true", help="Skip auto-committing the synthesis and journals after a chapter's gate passes.")
    parser.add_argument("--json", action="store_true", dest="json_output", help="Print JSON only.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command")
    status = subparsers.add_parser("status", help="Inspect chapter gates and next chapter.")
    add_common(status)
    run = subparsers.add_parser("run", help="Run the chapter loop.")
    add_run_args(run)
    # Default command remains runnable without an explicit subcommand, matching
    # the planned smoke shape: tools/run_council_loop.py --start 31 --end 31.
    add_run_args(parser)
    return parser


def human_summary(payload: dict) -> str:
    if payload.get("artifact") == "loc_council_orchestrator_status":
        return "\n".join(
            [
                f"status: {payload.get('status')}",
                f"completed_through: {payload.get('completed_through')}",
                f"next_chapter: {payload.get('next_chapter')}",
                f"state_path: {payload.get('state_path')}",
            ]
        )
    lines = [f"status: {payload.get('status')}", f"range: {payload.get('start')}..{payload.get('end')}", f"dry_run: {payload.get('dry_run')}"]
    for result in payload.get("results", []):
        lines.append(f"- ch{int(result.get('chapter', 0)):03d}: {result.get('status')} ({result.get('phase', result.get('reason', ''))})")
        if result.get("scribe_prompt"):
            lines.append(f"  scribe_prompt: {result['scribe_prompt']}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        config = OrchestratorConfig.from_file(args.config)
        orchestrator = CouncilOrchestrator(Path.cwd(), config)
        agents = parse_agents(args.agents)
        if args.command == "status":
            payload = orchestrator.status(end=args.end, agents=agents)
        else:
            payload = orchestrator.run(
                RunOptions(
                    start=str(args.start),
                    end=int(args.end),
                    agents=agents,
                    dry_run=bool(args.dry_run),
                    spawn_missing=bool(args.spawn_missing and not args.no_spawn),
                    compact_between_chapters=bool(args.compact_between_chapters),
                    poll_seconds=float(args.poll_seconds),
                    timeout_minutes=float(args.timeout_minutes),
                    allow_pending_reader=bool(args.allow_pending_reader),
                    auto_commit=not bool(args.no_auto_commit),
                )
            )
    except OrchestratorError as exc:
        payload = {"artifact": "loc_council_orchestrator_error", "status": "blocked", "error": str(exc)}
        print(json.dumps(payload, indent=2) if getattr(args, "json_output", False) else f"blocked: {exc}")
        return 1

    if args.json_output:
        print(json.dumps(payload, indent=2))
    else:
        print(human_summary(payload))
    return 1 if payload.get("status") == "blocked" else 0


if __name__ == "__main__":
    raise SystemExit(main())
