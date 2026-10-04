#!/usr/bin/env python3
"""Build a LOC council synthesis scaffold from independent agent journals."""
from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path
import re
import sys
from typing import Any

DEFAULT_AGENTS = ("codex", "claude", "grok")
REQUIRED_FRONTMATTER = {
    "artifact": "loc_agent_chapter_journal",
    "status": "provisional_first_pass",
    "visibility": "independent_before_council",
}


def find_repo_root(start: Path) -> Path:
    current = start.resolve()
    for path in (current, *current.parents):
        if (path / "AGENTS.md").exists() and (path / "GLOSSARY.md").exists():
            return path
    raise SystemExit("could not find repository root from script path")


def slug(chapter: int) -> str:
    return f"ch{chapter:03d}"


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    result: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        result[key.strip()] = value.strip().strip('"')
    return result


def heading_excerpt(text: str, heading: str, max_chars: int = 700) -> str:
    pattern = re.compile(rf"^## {re.escape(heading)}\s*$", re.MULTILINE)
    match = pattern.search(text)
    if not match:
        return ""
    start = match.end()
    next_match = re.search(r"^## ", text[start:], re.MULTILINE)
    end = start + next_match.start() if next_match else len(text)
    section = text[start:end].strip()
    section = re.sub(r"\n{3,}", "\n\n", section)
    return section[:max_chars].rstrip()


def load_journal(root: Path, agent: str, chapter: int) -> dict[str, Any]:
    chapter_slug = slug(chapter)
    rel = Path("agent_wikis") / agent / f"{chapter_slug}-first-pass.md"
    path = root / rel
    record: dict[str, Any] = {
        "agent": agent,
        "path": rel.as_posix(),
        "exists": path.exists(),
        "errors": [],
    }
    if not path.exists():
        record["errors"].append("missing journal")
        return record
    text = path.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    record["frontmatter"] = fm
    for key, expected in REQUIRED_FRONTMATTER.items():
        if fm.get(key) != expected:
            record["errors"].append(f"frontmatter {key!r} expected {expected!r}, got {fm.get(key)!r}")
    if fm.get("agent_id") != agent:
        record["errors"].append(f"frontmatter agent_id expected {agent!r}, got {fm.get('agent_id')!r}")
    if str(fm.get("chapter")) != str(chapter):
        record["errors"].append(f"frontmatter chapter expected {chapter!r}, got {fm.get('chapter')!r}")
    if fm.get("chapter_slug") != chapter_slug:
        record["errors"].append(f"frontmatter chapter_slug expected {chapter_slug!r}, got {fm.get('chapter_slug')!r}")
    record["excerpts"] = {
        "what_chapter_seemed_to_be_doing": heading_excerpt(text, "What the chapter seemed to be doing"),
        "attention_shifts": heading_excerpt(text, "Attention shifts"),
        "live_intuitions": heading_excerpt(text, "Live intuitions"),
        "scripture_curiosities": heading_excerpt(text, "Scripture curiosities"),
        "questions_for_user": heading_excerpt(text, "Questions for the user"),
        "questions_for_council": heading_excerpt(text, "Questions for council"),
        "what_to_watch_next": heading_excerpt(text, "What to watch in the next chapter"),
    }
    return record


def build_markdown(chapter: int, journals: list[dict[str, Any]], allow_missing: bool) -> str:
    chapter_slug = slug(chapter)
    today = date.today().isoformat()
    found = [j for j in journals if j["exists"]]
    sources = "\n".join(f"  - {j['path']}" for j in found) or "  - []"
    source_list = "\n".join(f"- {j['agent'].title()}: `{j['path']}`" for j in journals)
    status = "partial_provisional_council_synthesis" if allow_missing and len(found) != len(journals) else "provisional_council_synthesis"
    per_agent = []
    for journal in found:
        excerpts = journal.get("excerpts", {})
        per_agent.append(
            f"### {journal['agent'].title()}\n\n"
            f"**What the chapter seemed to be doing**\n\n{excerpts.get('what_chapter_seemed_to_be_doing') or '- [scribe fill after reading journal]'}\n\n"
            f"**Live intuitions**\n\n{excerpts.get('live_intuitions') or '- [scribe fill after reading journal]'}\n\n"
            f"**Questions**\n\n{excerpts.get('questions_for_user') or excerpts.get('questions_for_council') or '- [scribe fill after reading journal]'}\n"
        )
    missing = [j for j in journals if not j["exists"]]
    missing_block = "\n".join(f"- Missing: `{j['path']}`" for j in missing) if missing else "- None"
    return f"""---
type: source
created: {today}
updated: {today}
sources: []
tags: [loc, pageau, council, chapter-{chapter}]
confidence: medium
---

# Council Synthesis — Chapter {chapter}

**Kind:** council-synthesis
**Chapter:** {chapter}
**Chapter slug:** `{chapter_slug}`
**Raw agent journals:** {', '.join(f'`{j["path"]}`' for j in found) if found else 'none'}

Status: {status}

## Source journals

{source_list}

Missing journals:

{missing_block}

## Key movement

- [User-designated scribe: summarize the chapter's movement across the council without replacing Pageau's text, and check against over-favoring your own first-pass journal.]

## Agent perspectives

{chr(10).join(per_agent) if per_agent else '- No source journals found.'}

## Convergences

- [Scribe: compare recurring perceptions across agents.]

## Productive disagreements

- [Scribe: preserve meaningful differences; do not flatten into consensus too early.]

## Blind spots and asymmetries

- [Scribe: name what only one agent noticed, or what all agents missed.]

## Live intuitions worth preserving

- [Scribe: keep as intuitions, not conclusions.]

## Candidate recurring threads

- [Scribe: name evidence-linked threads worth watching; link existing `[[concepts]]` when present, and create/update concept trackers when they help future reading.]

## Scripture curiosities to revisit

Record exact local references and branch reasons; distinguish first-pass curiosity from deeper follow-up study.

- [Scribe: collect exact local references, branch triggers, what sharpened, and follow-up branches worth revisiting.]

## Questions for user dialogue

- [Scribe: choose the highest-leverage questions for the user walkthrough.]

## What to watch in Chapter {chapter + 1}

- [Scribe: carry forward attention, not fixed vocabulary.]

## Artifact consequences

- Scribe-owned loose capture updates needed:
- Protocol/wiki updates needed:
- Do not crystallize yet:
"""


def update_study_wiki_navigation(root: Path, chapter: int, output_rel: Path, journals: list[dict[str, Any]]) -> None:
    """Keep the Karpathy-style study wiki index/log minimally current."""
    wiki = root / "wiki"
    index = wiki / "index.md"
    log = wiki / "log.md"
    today = date.today().isoformat()
    source_slug = output_rel.with_suffix("").name
    entry = f"- [[{source_slug}]] — Council synthesis for Pageau Chapter {chapter}.\n"
    if index.exists():
        text = index.read_text(encoding="utf-8")
        text = re.sub(r"Last updated: \\d{4}-\\d{2}-\\d{2}", f"Last updated: {today}", text)
        if entry not in text:
            if "## Sources\n" in text:
                text = text.replace("## Sources\n", f"## Sources\n\n{entry}", 1)
            else:
                text += f"\n## Sources\n\n{entry}"
        index.write_text(text, encoding="utf-8")
    if log.exists():
        found = ", ".join(j["agent"] for j in journals if j["exists"]) or "none"
        log.write_text(
            log.read_text(encoding="utf-8")
            + f"\n## [{today}] ingest | council synthesis chapter {chapter}\n"
            + f"- Created/updated: `{output_rel.as_posix()}`\n"
            + f"- Source agents: {found}\n",
            encoding="utf-8",
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chapter", type=int, required=True)
    parser.add_argument("--agents", default=",".join(DEFAULT_AGENTS), help="Comma-separated agent IDs")
    parser.add_argument("--allow-missing", action="store_true")
    parser.add_argument("--check-only", action="store_true")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args(argv)

    root = find_repo_root(Path(__file__))
    agents = tuple(agent.strip() for agent in args.agents.split(",") if agent.strip())
    journals = [load_journal(root, agent, args.chapter) for agent in agents]
    missing = [j for j in journals if not j["exists"]]
    invalid = [j for j in journals if j["exists"] and j["errors"]]
    can_synthesize = (not missing or args.allow_missing) and not invalid
    output_rel = Path("wiki") / "sources" / f"council-synthesis-{slug(args.chapter)}.md"
    output_path = root / output_rel

    result: dict[str, Any] = {
        "artifact": "loc_council_synthesis_check",
        "chapter": args.chapter,
        "chapter_slug": slug(args.chapter),
        "agents": list(agents),
        "status": "passed" if can_synthesize else "failed",
        "missing": [j["path"] for j in missing],
        "invalid": [{"path": j["path"], "errors": j["errors"]} for j in invalid],
        "output": output_rel.as_posix(),
        "allow_missing": args.allow_missing,
    }

    if args.write:
        if not can_synthesize:
            result["status"] = "failed"
            result["errors"] = ["cannot write synthesis until required journals exist and validate, unless --allow-missing covers missing journals"]
        else:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(build_markdown(args.chapter, journals, args.allow_missing), encoding="utf-8")
            update_study_wiki_navigation(root, args.chapter, output_rel, journals)
            result["artifact"] = "loc_council_synthesis_written"
            result["status"] = "written"

    if args.json_output or args.check_only or args.write:
        print(json.dumps(result, indent=2))
    else:
        print(build_markdown(args.chapter, journals, args.allow_missing))
    return 0 if result["status"] in {"passed", "written"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
