#!/usr/bin/env python3
"""Generate equal per-agent LOC chapter-study invocation prompts."""
from __future__ import annotations

import argparse
import json
import subprocess
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

DEFAULT_AGENTS = ("codex", "claude", "grok")


@dataclass(frozen=True)
class Invocation:
    agent: str
    prompt_path: str
    journal_path: str
    existing_journal: bool


def find_repo_root(start: Path) -> Path:
    current = start.resolve()
    for path in (current, *current.parents):
        if (path / "AGENTS.md").exists() and (path / "GLOSSARY.md").exists():
            return path
    raise SystemExit(f"could not find repository root from {start}")


def slug(chapter: int) -> str:
    return f"ch{chapter:03d}"


def run_json(root: Path, args: list[str]) -> tuple[int, dict[str, object] | None, str]:
    proc = subprocess.run(args, cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    try:
        payload = json.loads(proc.stdout) if proc.stdout.strip() else None
    except json.JSONDecodeError:
        payload = None
    return proc.returncode, payload, proc.stderr.strip()


def validate_launch_readiness(root: Path, chapter: int, *, allow_pending_reader: bool) -> list[str]:
    errors: list[str] = []
    phase1_code, phase1, phase1_err = run_json(root, ["python3", "tools/validate_phase1.py"])
    if phase1_code != 0 or not phase1 or phase1.get("status") != "passed":
        errors.append(f"phase1 validation failed: {phase1_err or phase1}")

    reader = root / "corpus" / "pageau" / "chapters" / slug(chapter) / "reader.md"
    if not reader.exists():
        errors.append(f"missing reader: {reader.relative_to(root).as_posix()}")
    reader_args = [
        "python3",
        "tools/prepare_pageau_readers.py",
        "--validate-readers",
        "--chapter",
        str(chapter),
        "--require-complete",
    ]
    reader_code, reader_payload, reader_err = run_json(root, reader_args)
    if reader_code != 0:
        message = f"reader strict readiness failed: {reader_err or reader_payload}"
        if allow_pending_reader:
            errors.append(f"warning_allowed_pending_reader: {message}")
        else:
            errors.append(message)
    return errors


def peer_lines(agent: str, agents: Iterable[str], chapter_slug: str) -> str:
    peers = [other for other in agents if other != agent]
    return "\n".join(f"- `agent_wikis/{peer}/{chapter_slug}-first-pass.md`" for peer in peers)


HARNESS_STUDY_SKILLS = (
    "loc-agent-study-journal",
    "loc-chapter-study-session",
    "loc-council-synthesis",
    "wiki",
)


def _harness_skill_lines(agent: str, root: Path) -> str:
    """Discover harness-specific skill overrides for an agent."""
    if agent == "codex":
        return ""
    harness_dir = root / f".{agent}" / "skills"
    if not harness_dir.is_dir():
        return ""
    found = []
    for skill_name in HARNESS_STUDY_SKILLS:
        skill_path = harness_dir / skill_name / "SKILL.md"
        if skill_path.exists():
            found.append(f".{agent}/skills/{skill_name}/SKILL.md")
    if not found:
        return ""
    lines = "\n".join(f"- `{path}`" for path in found)
    return f"""
### {agent}-specific harness skills

These override or supplement the shared `.codex/` skills for your runtime:

{lines}

Read these after the shared skills above; where they conflict, follow the harness-specific version.
"""


def build_prompt(agent: str, agents: list[str], chapter: int, root: Path) -> str:
    chapter_slug = slug(chapter)
    journal_path = f"agent_wikis/{agent}/{chapter_slug}-first-pass.md"
    reader_path = f"corpus/pageau/chapters/{chapter_slug}/reader.md"
    harness_section = _harness_skill_lines(agent, root)
    return f"""In `/home/ark/language-of-creation`, run the LOC chapter study session as `agent_id={agent}` for Pageau Chapter {chapter}.

Use the same study contract as the other council agents. The only agent-specific values in this invocation are:

```yaml
chapter: {chapter}
chapter_slug: {chapter_slug}
agent_id: {agent}
primary_source: {reader_path}
journal_output: {journal_path}
```

## Required orientation

Read shared orientation before chapter encounter:

1. `AGENTS.md`
2. `GLOSSARY.md`
3. `docs/pageau-study-protocol.provisional.yaml`
4. `.codex/skills/loc-chapter-study-session/SKILL.md`
5. `.codex/skills/loc-agent-study-journal/SKILL.md`
6. `wiki/SCHEMA.md`, `wiki/index.md`, and recent `wiki/log.md` when present
7. Your own agent directory README if present: `agent_wikis/{agent}/README.md`
{harness_section}
## Source encounter

- Read `corpus/pageau/chapters/{chapter_slug}/manifest.json`.
- Read `{reader_path}` as the primary source-private chapter encounter surface.
- If `reader.md` is unavailable, fall back to `text.md` plus direct inspection of `pages/*.png` as needed.
- Keep Pageau's chapter progression central.
- Branch into local Scripture only when curiosity fires; use actual local text and record exact references plus branch reason.

## Independence rule

Before writing `{journal_path}`, do **not** read or list these peer same-chapter journals:

{peer_lines(agent, agents, chapter_slug)}

Do not write `captures/pageau/loose/{chapter_slug}.json`. Do not create `wiki/concepts/` pages during first pass.

## Output

Write `{journal_path}` using `.codex/skills/loc-agent-study-journal/references/agent-journal-template.md`.

End with:

- journal path written;
- confirmation no peer same-chapter journals were read before writing;
- highest-value live intuition, marked as intuition;
- questions for user dialogue;
- questions/prompts for council;
- what to watch in the next chapter.

Keep output non-substitutive: no long Pageau/Scripture quotations, no source dumps, no fixed symbolic vocabulary from first impressions.
"""


def write_invocations(root: Path, chapter: int, agents: list[str], output_root: Path) -> list[Invocation]:
    chapter_slug = slug(chapter)
    out_dir = root / output_root / chapter_slug
    out_dir.mkdir(parents=True, exist_ok=True)
    invocations: list[Invocation] = []
    combined: list[str] = [f"# LOC Council Study Launch — Chapter {chapter}\n"]
    for agent in agents:
        prompt = build_prompt(agent, agents, chapter, root)
        prompt_path = out_dir / f"prompt-{agent}.md"
        prompt_path.write_text(prompt, encoding="utf-8")
        journal_path = root / "agent_wikis" / agent / f"{chapter_slug}-first-pass.md"
        invocation = Invocation(
            agent=agent,
            prompt_path=prompt_path.relative_to(root).as_posix(),
            journal_path=journal_path.relative_to(root).as_posix(),
            existing_journal=journal_path.exists(),
        )
        invocations.append(invocation)
        combined.append(f"## {agent}\n\nSee `{invocation.prompt_path}`.\n")
    (out_dir / "all-prompts.md").write_text("\n".join(combined), encoding="utf-8")
    return invocations


def parse_agents(raw: str) -> list[str]:
    agents = [agent.strip().lower() for agent in raw.split(",") if agent.strip()]
    if not agents:
        raise SystemExit("at least one agent is required")
    if len(set(agents)) != len(agents):
        raise SystemExit(f"duplicate agents: {agents}")
    return agents


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapter", type=int, required=True)
    parser.add_argument("--agents", default=",".join(DEFAULT_AGENTS))
    parser.add_argument("--allow-pending-reader", action="store_true")
    parser.add_argument("--output-root", default=".omx/artifacts/loc-council-study-launch")
    args = parser.parse_args(argv)

    root = find_repo_root(Path(__file__))
    agents = parse_agents(args.agents)
    readiness = validate_launch_readiness(root, args.chapter, allow_pending_reader=args.allow_pending_reader)
    blocking = [error for error in readiness if not error.startswith("warning_allowed_pending_reader:")]
    if blocking:
        payload = {
            "artifact": "loc_council_study_launch",
            "status": "blocked",
            "chapter": args.chapter,
            "chapter_slug": slug(args.chapter),
            "agents": agents,
            "errors": readiness,
        }
        print(json.dumps(payload, indent=2))
        return 1

    invocations = write_invocations(root, args.chapter, agents, Path(args.output_root))
    payload = {
        "artifact": "loc_council_study_launch",
        "status": "ready_with_warnings" if readiness else "ready",
        "chapter": args.chapter,
        "chapter_slug": slug(args.chapter),
        "agents": agents,
        "warnings": readiness,
        "invocations": [asdict(invocation) for invocation in invocations],
    }
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
