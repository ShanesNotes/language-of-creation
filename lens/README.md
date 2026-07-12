# Symbolic Lens

The Symbolic Lens is a protocol for reading a text on two tracks. The first track
establishes its historical or narrative arc on its own terms. The second tests the
same sequence with a two-layer grammar: book-native heaven/earth and space/time
relations, then the form/formlessness roles and operators that describe change.

Five study trackers have been promoted into this protocol: discernment diagnostics,
descent and return, boundary by word, formlessness serving form, and philology as a
pattern detector. Their names are working instruments, not substitutes for textual
evidence. Every claim retains an exact witness and a separate evidence grade; see
[the lens provenance rules](LENS.md#provenance).

## Quickstart

From the repository root, invoke the Claude skill with a named arc, a bounded chapter
range, or an external source path:

```text
/loc-lens David in Kings
/loc-lens Judges 3–7
/loc-lens /absolute/path/to/source.md
```

Natural-language equivalents such as `read X symbolically`, `apply LENS to X`, and
`give me a two-track reading of X` select the same protocol. Scripture requests are
resolved against the local verse corpus; an external request reads only the supplied
file. The full invocation contract is in [the skill file](../.claude/skills/loc-lens/SKILL.md).

## How to read the output

`Historical Arc` is the control track: genre, actors, sequence, stated causes, norms,
and ending without symbolic vocabulary. `Symbolic Readout` is the interpretive track:
each neutral move receives provisional operators and roles, all four discriminator
tests, and an exact witness. The mandatory `Resistance log` records details the lens
cannot express, counterevidence, failed scale ports, and falsifiers. The `Confidence
ledger` rates each claim separately as `attested`, `derived`, or `speculative`.

This three-line excerpt from [the David example](examples/david-samuel-kings.md)
shows the readout shape:

```markdown
| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Lord rejects Saul’s kingship-form and binds David by oil + Spirit | bound / contain; law = Lord’s election; form-bearer = kingship of Israel; David provisionally form-server of that law | telos: install chosen king under Lord; boundedness: Spirit-from-that-day, private anointing among brothers; trajectory: ray into David’s rise, not yet loop; reference: oil mediates office without conflating David with the Lord | 1SA.16:1, 7, 13–14 |
```

## Worked examples

| Reading | Scope | File |
|---|---|---|
| David arc | 1 Samuel 16 through 1 Kings 2 | [David in Samuel–Kings](examples/david-samuel-kings.md) |
| Judges sequence | Judges 3–7 | [Ehud, Deborah/Jael, and Gideon](examples/judges-3-7.md) |
| Benedict at Subiaco | *Dialogues*, Book II, prologue–chapter 8 | [Benedict's withdrawal, communities, and departure](examples/benedict-dialogues-book-ii-0-8.md) |
| Macrina's final testing | *Life of Saint Macrina* §§24–83 | [Macrina's deathbed, funeral, and burial](examples/macrina-24-83.md) |

## Cross-repo usage

When working outside this repository, direct the agent to the protocol by absolute
path, then name the source to read:

```text
Apply /home/ark/language-of-creation/lens/LENS.md to /absolute/path/to/source.md.
Produce the exact two-track output, resistance log, and confidence ledger.
```

This does not require the target text to be copied into this repository. If the
external agent does not have filesystem access to the protocol, provide it through an
approved local mount or checkout rather than relying on a remembered summary.

## Governance

The lens is a promoted reusable artifact, not a frozen ontology. The
[wiki promotion doctrine](../wiki/SCHEMA.md#promotion-doctrine-2026-07-11-post-loc-lens-run)
defines the evidence and resistance gates a tracker must pass. Demotion triggers also
exist: a primary-text counterexample that violates a promoted exclusion returns the
tracker to `stable` while the counterexample is logged.

## Known limits

- The repository validators are structural linters. Passing them does not establish
  that a reading is historically sound or symbolically persuasive.
- Calendar, chronological-number, genealogical-archive, and technical legal registers
  are outside the lens's present expressive scope.
- The Cave of Treasures benchmark is self-scored with exclusions applied, not an
  objective independent score. The predictor/scorer separation and provenance caveats
  are documented in [the adversarial review](reviews/grok-review.md#c6-cot-77-clean-presented-as-objective-measurement).
