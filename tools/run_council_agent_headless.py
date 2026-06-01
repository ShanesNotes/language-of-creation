#!/usr/bin/env python3
"""Run one LOC council first-pass agent headlessly for a chapter.

This is a recovery/resume helper for partial council chapters: it builds the
standard equal prompts, skips already-valid journals by default, runs only the
requested agent CLI, and validates only that agent's first-pass journal. Full
council synthesis remains the normal separate gate.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_AGENTS = ("codex", "claude", "grok")
LAUNCH_SCRIPT = Path(".codex/skills/loc-council-study-launch/scripts/build_study_invocations.py")
SYNTHESIS_SCRIPT = Path(".codex/skills/loc-council-synthesis/scripts/build_council_synthesis.py")
DEFAULT_LAUNCH_ROOT = Path(".omx/artifacts/loc-council-study-launch")
DEFAULT_LOG_ROOT = Path(".omx/artifacts/loc-council-agent-headless")


@dataclass(frozen=True)
class CommandResult:
    returncode: int
    stdout: str = ""
    stderr: str = ""


def slug(chapter: int) -> str:
    return f"ch{chapter:03d}"


def confined_omx_path(raw: str | Path, name: str) -> Path:
    path = Path(raw)
    if path.is_absolute() or ".." in path.parts or not path.parts or path.parts[0] != ".omx":
        raise SystemExit(f"{name} must be a relative path under .omx/: {path}")
    return path


def run(argv: Sequence[str], *, cwd: Path = ROOT) -> CommandResult:
    proc = subprocess.run(list(argv), cwd=cwd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return CommandResult(proc.returncode, proc.stdout, proc.stderr)


def load_json_result(result: CommandResult) -> dict[str, object]:
    if not result.stdout.strip():
        return {}
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        return {
            "artifact": "command_json_parse_error",
            "status": "failed",
            "errors": [str(exc)],
            "stdout_bytes": len(result.stdout.encode("utf-8")),
            "stderr_bytes": len(result.stderr.encode("utf-8")),
        }
    return payload if isinstance(payload, dict) else {"artifact": "command_json_parse_error", "status": "failed"}


def output_sizes(result: CommandResult) -> dict[str, int]:
    return {
        "stdout_bytes": len(result.stdout.encode("utf-8")),
        "stderr_bytes": len(result.stderr.encode("utf-8")),
    }


def journal_path(agent: str, chapter: int) -> Path:
    return ROOT / "agent_wikis" / agent / f"{slug(chapter)}-first-pass.md"


def build_prompts(chapter: int, *, allow_pending_reader: bool, launch_root: Path) -> dict[str, object]:
    argv = [
        "python3",
        str(LAUNCH_SCRIPT),
        "--chapter",
        str(chapter),
        "--agents",
        ",".join(DEFAULT_AGENTS),
        "--output-root",
        launch_root.as_posix(),
    ]
    if allow_pending_reader:
        argv.append("--allow-pending-reader")
    result = run(argv)
    payload = load_json_result(result)
    payload.setdefault("returncode", result.returncode)
    if result.returncode != 0 and payload.get("status") not in {"blocked", "failed"}:
        payload["status"] = "failed"
        payload.setdefault("errors", []).append("launch command failed")  # type: ignore[union-attr]
        payload.update(output_sizes(result))
    return payload


def single_agent_gate(agent: str, chapter: int) -> dict[str, object]:
    result = run([
        "python3",
        str(SYNTHESIS_SCRIPT),
        "--chapter",
        str(chapter),
        "--agents",
        agent,
        "--check-only",
        "--json",
    ])
    payload = load_json_result(result)
    payload.setdefault("returncode", result.returncode)
    if result.returncode != 0 and payload.get("status") not in {"failed", "blocked"}:
        payload["status"] = "failed"
        payload.setdefault("errors", []).append("journal gate command failed")  # type: ignore[union-attr]
        payload.update(output_sizes(result))
    return payload


def command_for_agent(agent: str, prompt_path: Path) -> list[str]:
    if agent == "codex":
        prompt = prompt_path.read_text(encoding="utf-8")
        return ["codex", "exec", "-C", str(ROOT), "--dangerously-bypass-approvals-and-sandbox", prompt]
    if agent == "claude":
        prompt = prompt_path.read_text(encoding="utf-8")
        return [
            "claude",
            "-p",
            "--permission-mode",
            "bypassPermissions",
            "--dangerously-skip-permissions",
            "--effort",
            "xhigh",
            "--output-format",
            "text",
            prompt,
        ]
    if agent == "grok":
        return [
            "grok",
            "--cwd",
            str(ROOT),
            "--permission-mode",
            "bypassPermissions",
            "--disable-web-search",
            "--prompt-file",
            prompt_path.as_posix(),
            "--output-format",
            "plain",
        ]
    raise SystemExit(f"unsupported agent: {agent}")


def run_agent(agent: str, chapter: int, *, allow_pending_reader: bool, force: bool, dry_run: bool, launch_root: Path, log_root: Path) -> dict[str, object]:
    agent = agent.strip().lower()
    if agent not in DEFAULT_AGENTS:
        raise SystemExit(f"agent must be one of {', '.join(DEFAULT_AGENTS)}")
    existing_gate = single_agent_gate(agent, chapter)
    if not force and existing_gate.get("status") == "passed":
        return {
            "artifact": "loc_council_agent_headless_run",
            "status": "skipped",
            "reason": "journal_already_valid",
            "agent": agent,
            "chapter": chapter,
            "chapter_slug": slug(chapter),
            "journal_path": journal_path(agent, chapter).relative_to(ROOT).as_posix(),
            "journal_gate": existing_gate,
        }

    launch = build_prompts(chapter, allow_pending_reader=allow_pending_reader, launch_root=launch_root)
    if launch.get("status") not in {"ready", "ready_with_warnings"}:
        return {
            "artifact": "loc_council_agent_headless_run",
            "status": "blocked",
            "reason": "launch_readiness_failed",
            "agent": agent,
            "chapter": chapter,
            "chapter_slug": slug(chapter),
            "launch": launch,
        }

    prompt_rel = launch_root / slug(chapter) / f"prompt-{agent}.md"
    prompt_path = ROOT / prompt_rel
    if not prompt_path.exists():
        return {
            "artifact": "loc_council_agent_headless_run",
            "status": "blocked",
            "reason": "missing_prompt",
            "agent": agent,
            "chapter": chapter,
            "prompt_path": prompt_rel.as_posix(),
        }
    argv = command_for_agent(agent, prompt_path)
    safe_argv = [*argv]
    if agent in {"codex", "claude"}:
        safe_argv[-1] = f"<prompt bytes={len(argv[-1].encode('utf-8'))}>"

    log_dir = ROOT / log_root / slug(chapter)
    log_path = log_dir / f"{agent}.log"
    if dry_run:
        return {
            "artifact": "loc_council_agent_headless_run",
            "status": "dry_run",
            "agent": agent,
            "chapter": chapter,
            "chapter_slug": slug(chapter),
            "prompt_path": prompt_rel.as_posix(),
            "journal_path": journal_path(agent, chapter).relative_to(ROOT).as_posix(),
            "log_path": log_path.relative_to(ROOT).as_posix(),
            "command": safe_argv,
            "existing_gate": existing_gate,
        }

    log_dir.mkdir(parents=True, exist_ok=True)
    with log_path.open("w", encoding="utf-8") as log_file:
        proc = subprocess.run(argv, cwd=ROOT, text=True, stdout=log_file, stderr=subprocess.STDOUT, check=False)
    final_gate = single_agent_gate(agent, chapter)
    status = "passed" if proc.returncode == 0 and final_gate.get("status") == "passed" else "failed"
    return {
        "artifact": "loc_council_agent_headless_run",
        "status": status,
        "agent": agent,
        "chapter": chapter,
        "chapter_slug": slug(chapter),
        "prompt_path": prompt_rel.as_posix(),
        "journal_path": journal_path(agent, chapter).relative_to(ROOT).as_posix(),
        "log_path": log_path.relative_to(ROOT).as_posix(),
        "returncode": proc.returncode,
        "journal_gate": final_gate,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chapter", type=int, required=True)
    parser.add_argument("--agent", required=True, choices=DEFAULT_AGENTS)
    parser.add_argument("--allow-pending-reader", action="store_true")
    parser.add_argument("--force", action="store_true", help="Run even if this agent's journal already validates.")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--launch-root", default=DEFAULT_LAUNCH_ROOT.as_posix())
    parser.add_argument("--log-root", default=DEFAULT_LOG_ROOT.as_posix())
    args = parser.parse_args(argv)

    payload = run_agent(
        args.agent,
        args.chapter,
        allow_pending_reader=bool(args.allow_pending_reader),
        force=bool(args.force),
        dry_run=bool(args.dry_run),
        launch_root=confined_omx_path(args.launch_root, "launch-root"),
        log_root=confined_omx_path(args.log_root, "log-root"),
    )
    print(json.dumps(payload, indent=2))
    return 0 if payload.get("status") in {"passed", "skipped", "dry_run"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
