# USING the instrument — doc-use guide and reading protocol

> **Composed run 40 (P6 consumption surface).** This file is instrument, not
> evidence: it operationalizes `grammar.md`, `controls.md`, and the exercised
> eval record (`evals/FINDINGS.md`); it cites them and never overrides them.
> If anything here seems to conflict with those files or the charter, they win.

## 0. The invariant (C0 — wrong-at-the-root check)

The Language of Creation is the generative order of reality itself; Scripture
is its sacred, authoritative encoding — the wellspring, never a test corpus.
Other narratives and built systems carry the patterns **by participation**.
This instrument is downstream and fallible. Never invert. Core semantics are
never a fixed symbol→meaning lookup: derived structures navigate and propose,
**judgment reads**.

## 1. What to load (context engineering)

| Job | Load, in order |
|---|---|
| Read a text with the lens | `index.yaml` → this file → `controls.md` → the relevant primitive file(s) |
| Evaluate a transfer | the above + `schemas/eval-case.schema.yaml` + `evals/README.md` |
| Extend or port a primitive | `CHARTER.md` → `STATE.yaml` → `schemas/*` → one worked exemplar → the target |
| Governance / run a pass | `CHARTER.md` → `STATE.yaml` → `REVIEW-QUEUE.md` → `RUNLOG.md` |

Machine consumption goes through `derived/` (primitives.jsonl, graph.json,
scripture-index.json). Note `ledger_parse_mode` there: sixteen ledgers are
YAML-shaped structured prose served as raw text (`lenient-text`); their inline
`#` comments are provenance and part of the record.

## 2. The reading procedure (operational)

Run the steps in order. Each has a STOP condition — stopping is a result, not
a failure (verdict shapes 4 and 5 below).

1. **Find the polarity (alphabet).** Which poles are in play — meaning/matter,
   heaven/earth, light/darkness — *in the material's own language*?
   STOP if none: this may not be symbolic material; do not force a polarity.
2. **Name the operation (vocabulary).** What is being done across the poles —
   mediation, microcosm re-presentation, lowering-meaning/raising-matter,
   generalization/specialization, symbol-as-fact? Name it; "resembles" is not
   an operation.
   STOP if no operation can be named beyond resemblance (C4: vague analogy).
3. **Pre-state the disciplines** (before reading, on the record):
   - the **defeater** — one observation in this material that would defeat the
     reading (meta-cognitive-reading falsifier);
   - the **non-instance** — a nearby case the primitive does NOT govern, with
     reasons (C8 third arm);
   - the **C9 check** — is this material the import-source of the primitive's
     own wording or frame, or the reader's native domain? If yes: content/word
     overlap is non-evidence by construction; quarantine it explicitly and
     re-derive every step from role/structure conditions.
4. **Apply the constraints (grammar).** Does vertical/horizontal space, scale,
   or quality↔quantity govern composition here? Walk the primitive's falsifier
   arms one by one — every arm is necessary; absence of any one defeats the
   reading. Check the C8 template holds: asymmetry of kind; a named product
   (knowledge, union, legitimacy — not throughput); the named non-instance.
5. **Read, then audit (meta-cognitive-reading).** Hold fact and higher meaning
   at once. Then: was the pattern *perceived* or *imposed*? Did a met defeater
   get absorbed as confirmation (instant fail)? Was the local interpretation
   overridden (instant fail — the Daniel rule)?
6. **Return a shaped verdict** (§3) — never a bare yes/no.

## 3. Verdict shapes (the interface — FINDINGS §1)

The exercised record (29 cases, runs 14–35) shows seven shapes; report which
one you are returning, and flag any outcome that fits none:

1. **Pass (transfer survived)** — named structure found, every arm survived.
   Sub-modes (mark them): **1a trap held** (available-but-illegitimate support
   staged and refused), **1b strain-recorded** (a condition met at lower
   resolution than its anchor — log the thinness, never smooth it), **1c
   by-negation** (an arm proven by its marked breach in the text).
2. **Graded** — mixed verdict within one figure (channels discriminated).
3. **Discrimination** — the lens cuts within an artifact or between kinds.
4. **Declined** — the falsifier rejects the reading; refusal is the output.
5. **Held (restraint)** — a boundary the sources hold open is not resolved;
   stopping is the result.
6. **Qualification (resistance)** — a stress-test forces a composed amendment
   the primitive then carries.
7. **Separation** — two candidate principles run against one text; the cut
   between them is the product.

**Per-condition strength markers** (ruled run 40, from the run-34 finding):
when any falsifier condition is met at reduced resolution relative to its
biblical anchor, mark that condition `strength: reduced` with the reason
(e.g. "role occupancy, not consecrated office"). `anchor` is the default and
unmarked; `by-negation` marks 1c arms. Markers record thinness; they are
never grounds to relax an arm.

## 4. What this instrument must never do

- Decode: no symbol→meaning lookup, no detail-decoding (blue loops, gold
  clasps), no "everything connects" numerology (C2).
- Paraphrase its source and call it perception: a reading that only restates
  the scriptural attestation has perceived nothing (evals README, failure b).
- Accept one-directional or same-kind flows where the operation requires
  exchange and asymmetry of kind (C3, C8).
- Treat Scripture as data, the instrument as the language, or participation
  as equal attestation (C0; the run-35 root-ground limit: form transfers,
  ground does not).
- Smooth disorder: craving, deceit, judgment markers are read as the text's
  own disorder vocabulary, never normalized into clean symmetry.

## 5. Where things live

`primitives/` (canonical, schema-validated) · `controls.md` (C0–C9) ·
`grammar.md` (composition) · `evals/cases/` + `evals/FINDINGS.md` (exercised
record and its findings layer) · `applications/` (consumers: dev-lens with
its quarantines; mcp proposal-only, deferred) · `derived/` (generated, never
hand-edited) · `schemas/` (what each artifact must carry).
