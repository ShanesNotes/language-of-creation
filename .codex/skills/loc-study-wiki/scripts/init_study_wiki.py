#!/usr/bin/env python3
"""Initialize the LOC Karpathy-style study wiki."""
from __future__ import annotations

from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
WIKI = ROOT / "wiki"
TODAY = date.today().isoformat()

SCHEMA = """# LOC Study Wiki Schema

## Domain

Language of Creation study: Pageau chapter-by-chapter encounter, local Scripture resonance, symbolic worldview-language emergence, and recurrence tracking.

## Directory layout

```text
wiki/
├── SCHEMA.md          # local workshop guidance
├── index.md           # local workshop navigation
├── log.md             # local workshop chronology
├── sources/           # committed council source pages
├── concepts/          # local recurrence workshop
├── entities/          # local workshop
└── questions/         # local workshop
```

## Source policy

- Do not copy full Pageau text, Scripture dumps, or long quotations into this wiki.
- Source-private text remains in `sources/pageau/`, `corpus/pageau/**/text.md`, `sources/scripture/osb_markdown/`, and `corpus/scripture/verses.jsonl`.
- Wiki pages may point to local paths and short non-substitutive observations.
- Old symbolic maps, embeddings, graphs, verse indexes, and old chapter analyses are forbidden.

## Chapter count

Pageau has 84 numbered chapters. The extracted corpus has 85 packages because it includes Introduction as `chapter_number: 0` plus chapters `1..84`.

## Frontmatter

```yaml
---
type: source | concept | entity | question
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources: [source-page-slug]
tags: [loc, pageau]
maturity: emerging | stable | promoted  # concepts only
confidence: low | medium | high
---
```

## Persistence policy

- Commit `wiki/sources/` council synthesis pages. They are chapter gates and non-rebuildable scribe/user/council history.
- Keep concepts, entities, questions, index, log, and SCHEMA local until promoted.

## Page thresholds

- Source page: every council synthesis becomes `sources/council-synthesis-chNNN.md`.
- Concept page: create when tracking a connection would help future reading, even on first appearance if the thread is live and evidence-linked.
- Entity page: create only for recurring named figures/texts/places that matter to interpretation.
- Question page: create when an unresolved question recurs or guides a later reading.

## Concept maturity

- `emerging`: tracked recurrence, not final language.
- `stable`: repeated across chapters and useful in Scripture exploration, with disagreements noted.
- `promoted`: lifted into a committed reusable artifact, protocol, eval, or later schema candidate.

## Required page sections

### Source pages

- Key movement
- Agent perspectives
- Candidate recurring threads
- Scripture curiosities
- Questions carried forward
- Links to agent journals / council synthesis source

### Concept pages

- Working description
- Evidence by chapter/source
- Contradictions / tensions
- Related concepts
- Questions before stabilization

### Question pages

- Question
- Raised by
- Why it matters
- What would reduce uncertainty

## Hard rules

1. Orient first: read `SCHEMA.md`, `index.md`, and recent `log.md`.
2. Search before creating pages.
3. Preserve disagreements; do not flatten council tension.
4. Concept pages are recurrence trackers, not final ontology.
5. Update `index.md` and append to `log.md` whenever the wiki changes.
"""

INDEX = f"""# LOC Study Wiki Index

> Karpathy-style study wiki for Pageau + Scripture learning. Last updated: {TODAY}.
> Read `SCHEMA.md` first.

## Sources

## Concepts

## Entities

## Questions
"""

LOG = f"""# LOC Study Wiki Log

> Append-only record of study wiki actions.

## [{TODAY}] create | Study wiki initialized
- Created Karpathy-style LOC study wiki.
- Domain: Pageau Language of Creation + local Scripture symbolic learning.
"""


def write_if_missing(path: Path, text: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True


def main() -> int:
    created = []
    for dirname in ("sources", "concepts", "entities", "questions"):
        path = WIKI / dirname
        path.mkdir(parents=True, exist_ok=True)
        created.append(path.relative_to(ROOT).as_posix())
    if write_if_missing(WIKI / "sources" / ".gitkeep", ""):
        created.append((WIKI / "sources" / ".gitkeep").relative_to(ROOT).as_posix())
    for rel, text in (("SCHEMA.md", SCHEMA), ("index.md", INDEX), ("log.md", LOG)):
        if write_if_missing(WIKI / rel, text):
            created.append((WIKI / rel).relative_to(ROOT).as_posix())
    print("initialized LOC study wiki")
    for item in created:
        print(f"- {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
