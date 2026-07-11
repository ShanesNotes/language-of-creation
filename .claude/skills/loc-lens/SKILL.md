---
name: loc-lens
description: Apply the Symbolic Lens (lens/LENS.md) to a named text or corpus path. Use when the user says "apply the lens", "apply LENS", "read X symbolically", "symbolic read of <text>", "two-track reading", "loc-lens", or asks for a historical + symbolic reading of Scripture or another text under the LENS.md protocol.
argument-hint: <text, chapter range, or external path>
---

# LOC Lens — apply the Symbolic Lens

Run the reading protocol in `lens/LENS.md` on a user-named text. Produce the LENS.md **Output format** exactly (same section names and fields). Do not invent alternate templates.

## Required reads (cold preference)

1. `lens/LENS.md` — full protocol (primitives, operators, discriminators, theorems, reading order, output format, guardrails).
2. The named text only:
   - Scripture: extract from `corpus/scripture/verses.jsonl` (`anchor`, `book_code`, `chapter`, `verse`, `text`). Book codes include `1SA`, `2SA`, `1KI`, `JDG`, etc.
   - External path: read that path only.
3. Prefer **lens-only context**. Do not load `wiki/`, agent journals, captures, or prior symbolic maps for this pass unless the user explicitly authorizes a warm re-read.

**Cold rule:** For worked examples and first-pass applications, read only `lens/LENS.md` and the named source text (or extracted verses). Do not import vocabulary that `LENS.md` lacks.

## Input forms

| Form | Example | How to resolve text |
|---|---|---|
| Book + figure / arc | "David in Kings", "Saul and David" | Map figure to narrative span; extract relevant `book_code` + chapter ranges from `verses.jsonl` |
| Chapter range | "Judges 3–7", "1 Sam 16–17" | Extract that range only |
| External text | path to markdown/PDF excerpt | Read the given path; state genre/scope as found |

For cross-repo use, point the agent to
`/home/ark/language-of-creation/lens/LENS.md` explicitly, then provide the named text
or an absolute source path. The output contract and cold-read guardrails remain the
same outside this repository.

Optional working extract under `lens/examples/` in a gitignored `_work` directory
(deleted before commit). Schema per verse line: `{anchor, book_code, chapter, verse, text}`.

```bash
# Example extraction (adjust book_code / chapters)
mkdir -p lens/examples/_work
python3 - <<'PY'
import json
from pathlib import Path
out = []
with open("corpus/scripture/verses.jsonl") as f:
    for line in f:
        o = json.loads(line)
        if o["book_code"] == "JDG" and 3 <= int(o["chapter"]) <= 7:
            out.append(o)
Path("lens/examples/_work/span.jsonl").write_text(
    "\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n"
)
print(len(out), "verses")
PY
```

## Procedure

Follow `lens/LENS.md` **Reading protocol** in order. Do not begin with a symbol list.

1. Establish the historical/narrative arc first (no symbolic vocabulary).
2. Segment into moves (neutral verb phrases).
3. Assign operators and provisional roles per move.
4. Run all four discriminators (telos, boundedness, trajectory, reference) before any verdict.
5. Philology only when the text itself signals (in-text glosses, name play, repeated formulae).
6. Scale-port test when claiming recurrence across scales.
7. **Mandatory resistance log** — what the lens cannot express, residue, counterevidence, failed ports, falsifiers.
8. **Confidence ledger** claim-by-claim: attested / derived / speculative.

## Output (exact LENS.md shape)

For a standalone artifact, promote LENS template sections to H2. Keep every field; do not omit empty or resistant fields.

```markdown
# <title of reading>

## Historical Arc

**Genre and scope:**

**Actors and stated stakes:**

**Narrative or argumentative sequence:**

**Explicit norms and causes:**

**Ending or unresolved state:**

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| neutral move description | operator; provisional roles and law | telos; boundedness; trajectory; reference | exact textual location |

## Philology notes

- **Term or formula:**
- **Root-family or textual relation:**
- **Grammatical work performed:**
- **Translation gap and verification status:**

## Resistance log

- **Unexpressed detail or register:**
- **Counterevidence or residue:**
- **Failed scale port:**
- **What would falsify or revise the reading:**

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| one checkable claim | attested / derived / speculative | exact witness | exposed reasoning and uncertainty |
```

## Guardrails (from LENS.md — non-optional)

- Two tracks always: historical integrity first; symbolic claims accountable to sequence, law, motives, ending.
- No valence from imagery alone ("snake-mode because serpent" is invalid).
- Roles are functions in a move, not permanent essences of persons or groups.
- Inversion, opposition, numerology, and evidence thresholds as in `lens/LENS.md` Guardrails.
- Keep evidence grades separate (`[OSB]`, `[book]`, etc.) when used; for pure Scripture cold reads, cite anchors (e.g. `1SA.16:13`).
- Resistance log and confidence ledger are mandatory, not optional appendices.

## Worked examples

- `lens/examples/david-samuel-kings.md` — David arc (1 Sam 16 → 1 Kgs 2)
- `lens/examples/judges-3-7.md` — Judges 3–7 (Ehud, Deborah/Jael, Gideon)

Validate examples:

```bash
bash lens/check_lens.sh && bash lens/check_examples.sh
```

## Non-goals

- Do not treat the lens as allegory that erases history.
- Do not import `wiki/` concept pages or old symbolic maps into a cold pass.
- Do not publish long source dumps; cite anchors and short functional phrases.
