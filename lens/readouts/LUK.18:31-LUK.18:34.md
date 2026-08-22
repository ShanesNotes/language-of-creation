---
schemaId: loc.lens-readout.v1
pericopeId: LUK.18:31-LUK.18:34
citation: "Luke 18:31–34"
bookCode: LUK
chapterIds: [LUK.18]
historicalArc:
  genre: "Gospel private speech: a forecast of Jerusalem events spoken to the twelve, then their failure to understand"
  actors: "He, the twelve, the Son of Man, the prophets, the Gentiles, they who scourge and kill"
  sequence: "He took the twelve aside; He said they are going up to Jerusalem; all things written by the prophets concerning the Son of Man will be accomplished; He will be delivered to the Gentiles and mocked, insulted, and spit upon; they will scourge Him and kill Him; the third day He will rise again; they understood none of these things; the saying was hidden from them; they did not know the things which were spoken"
  norms: "all things written by the prophets concerning the Son of Man will be accomplished; Jerusalem is the named destination of the going-up"
  ending: "The twelve understand none of the saying, which is hidden from them; the going-up, delivery, mockery, killing, and rising are not shown as occurring"
moves:
  - id: M1
    description: "takes the twelve aside and says they are going up to Jerusalem, and that all things written by the prophets concerning the Son of Man will be accomplished"
    operator: bound-contain
    roles:
      formBearer: "the Son of Man"
      formServer: "He (the speaker who takes the twelve aside)"
      formDissolver: "none named"
      law: "all things that are written by the prophets concerning the Son of Man will be accomplished"
    discriminators:
      telos: "all things that are written by the prophets concerning the Son of Man will be accomplished"
      boundedness: "place (Jerusalem; the twelve taken aside)"
      trajectory: "ray"
      reference: "participation"
    witness: "LUK.18:31"
  - id: M2
    description: "forecasts that He will be delivered to the Gentiles, mocked, insulted, spit upon, scourged, and killed, and that the third day He will rise again"
    operator: descend-return
    roles:
      formBearer: "the Son of Man / He"
      formServer: "none named"
      formDissolver: "the Gentiles, and they who scourge and kill (forecast only)"
      law: "the third day He will rise again"
    discriminators:
      telos: "the third day He will rise again"
      boundedness: "time (the third day)"
      trajectory: "loop"
      reference: "participation"
    witness: "LUK.18:32-LUK.18:33"
  - id: M3
    description: "the saying is hidden from the twelve, who understand none of the things spoken"
    operator: bound-contain
    roles:
      formBearer: "the saying"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided"
      boundedness: "undecided"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.18:34"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows the journey, delivery, killing, or rising as events that happen, names no agent who hides the saying, and bound-contain on that hiddenness only records withheld knowledge, not a shown vessel that preserves a form."
  counterevidence: "He took the twelve aside as a limited audience, yet they understood none of these things and did not know the things which were spoken."
  failedScalePort: "Writings of the prophets and the bodily forecast of delivery, death, and rising stand in one speech, but the span does not show that fulfillment-relation enacted at a second scale."
  falsify: "A named purpose or agent for the hiding, or understanding by the twelve inside this span, would revise the hiddenness move; omitting the third-day rising would turn the passion forecast from a loop into a ray."
confidenceLedger:
  - id: c1
    claim: "He took the twelve aside and said that they are going up to Jerusalem, and that all things written by the prophets concerning the Son of Man will be accomplished."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.18:31'}]
    inference: null
  - id: c2
    claim: "He will be delivered to the Gentiles and will be mocked and insulted and spit upon."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.18:32'}]
    inference: null
  - id: c3
    claim: "They will scourge Him and kill Him, and the third day He will rise again."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.18:33'}]
    inference: null
  - id: c4
    claim: "They understood none of these things; this saying was hidden from them, and they did not know the things which were spoken."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.18:34'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "He took the twelve aside and said that they are going up to Jerusalem, and that all things written by the prophets concerning the Son of Man will be accomplished (Luke 18:31). He will be delivered to the Gentiles and will be mocked and insulted and spit upon (Luke 18:32). They will scourge Him and kill Him, and the third day He will rise again (Luke 18:33). They understood none of these things; this saying was hidden from them, and they did not know the things which were spoken (Luke 18:34)."
  claimIds: [c1, c2, c3, c4]
  threadIds: []
  threadClaims: {}
---

# Luke 18:31–34 — Symbolic Lens

**Span:** LUK.18:31–LUK.18:34  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel private speech: a forecast of Jerusalem events spoken to the twelve, then their failure to understand

**Actors and stated stakes:** He, the twelve, the Son of Man, the prophets, the Gentiles, they who scourge and kill

**Narrative or argumentative sequence:**

1. He took the twelve aside.
2. He said they are going up to Jerusalem.
3. all things written by the prophets concerning the Son of Man will be accomplished.
4. He will be delivered to the Gentiles and mocked, insulted, and spit upon.
5. they will scourge Him and kill Him.
6. the third day He will rise again.
7. they understood none of these things.
8. the saying was hidden from them.
9. they did not know the things which were spoken.

**Explicit norms and causes:** all things written by the prophets concerning the Son of Man will be accomplished; Jerusalem is the named destination of the going-up

**Ending or unresolved state:** The twelve understand none of the saying, which is hidden from them; the going-up, delivery, mockery, killing, and rising are not shown as occurring

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| takes the twelve aside and says they are going up to Jerusalem, and that all things written by the prophets concerning the Son of Man will be accomplished | bound / contain; law = all things that are written by the prophets concerning the Son of Man will be accomplished | telos: all things that are written by the prophets concerning the Son of Man will be accomplished; boundedness: place (Jerusalem; the twelve taken aside); trajectory: ray; reference: participation | LUK.18:31 |
| forecasts that He will be delivered to the Gentiles, mocked, insulted, spit upon, scourged, and killed, and that the third day He will rise again | descend / return; law = the third day He will rise again | telos: the third day He will rise again; boundedness: time (the third day); trajectory: loop; reference: participation | LUK.18:32-LUK.18:33 |
| the saying is hidden from the twelve, who understand none of the things spoken | bound / contain; law = none named | telos: undecided; boundedness: undecided; trajectory: undecided; reference: undecided | LUK.18:34 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows the journey, delivery, killing, or rising as events that happen, names no agent who hides the saying, and bound-contain on that hiddenness only records withheld knowledge, not a shown vessel that preserves a form.
- **Counterevidence or residue:** He took the twelve aside as a limited audience, yet they understood none of these things and did not know the things which were spoken.
- **Failed scale port:** Writings of the prophets and the bodily forecast of delivery, death, and rising stand in one speech, but the span does not show that fulfillment-relation enacted at a second scale.
- **What would falsify or revise the reading:** A named purpose or agent for the hiding, or understanding by the twelve inside this span, would revise the hiddenness move; omitting the third-day rising would turn the passion forecast from a loop into a ray.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He took the twelve aside and said that they are going up to Jerusalem, and that all things written by the prophets concerning the Son of Man will be accomplished. | attested | LUK.18:31 | Direct |
| He will be delivered to the Gentiles and will be mocked and insulted and spit upon. | attested | LUK.18:32 | Direct |
| They will scourge Him and kill Him, and the third day He will rise again. | attested | LUK.18:33 | Direct |
| They understood none of these things; this saying was hidden from them, and they did not know the things which were spoken. | attested | LUK.18:34 | Direct |
