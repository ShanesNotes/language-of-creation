---
schemaId: loc.lens-readout.v1
pericopeId: LUK.21:12-LUK.21:19
citation: Luke 21:12–19
bookCode: LUK
chapterIds: [LUK.21]
historicalArc:
  genre: synoptic discourse; persecution before other things, testimony, patience
  actors: you (disciples); synagogues, prisons, kings and rulers; parents, brothers, relatives, friends; adversaries
  sequence: "before all these things they will lay hands on you, persecute you, deliver you to synagogues and prisons, bring you before kings and rulers for My name's sake; it will turn out as an occasion for testimony; do not meditate beforehand what you will answer; I will give you a mouth and wisdom the adversaries cannot contradict; you will be betrayed even by parents and friends, and some put to death; you will be hated by all for My name's sake; not a hair of your head shall be lost; by your patience possess your souls"
  norms: "do not premeditate the answer; patience; My name's sake"
  ending: hair not lost and possessing souls sit beside some put to death; both remain
moves:
  - id: M1
    description: "they will lay hands, persecute, deliver to synagogues and prisons, bring before kings for My name's sake; it will turn out for testimony"
    operator: transgress
    roles:
      formBearer: you who will be delivered up
      formServer: none named
      formDissolver: those who lay hands and persecute
      law: "You will be brought before kings and rulers for My name's sake"
    discriminators:
      telos: turn the arrest into testimony
      boundedness: synagogues, prisons, kings
      trajectory: ray of coming persecution, not enacted here
      reference: testimony is given in that occasion, not by becoming the persecutors
    witness: LUK.21:12-13
  - id: M2
    description: do not meditate beforehand what you will answer; I will give a mouth and wisdom adversaries cannot contradict or resist
    operator: test
    roles:
      formBearer: you who must answer
      formServer: Jesus who will give mouth and wisdom
      formDissolver: none named
      law: settle it in your hearts not to meditate beforehand on what you will answer
    discriminators:
      telos: disclose the answer as given, not premeditated
      boundedness: mouth and wisdom; adversaries
      trajectory: undecided — the giving is promised
      reference: the mouth is given; they are not self-sourced
    witness: LUK.21:14-15
  - id: M3
    description: betrayed by family, some put to death, hated by all; not a hair lost; by patience possess your souls
    operator: invert
    roles:
      formBearer: you who will be hated
      formServer: none named
      formDissolver: none named
      law: But not a hair of your head shall be lost. By your patience possess your souls
    discriminators:
      telos: rank hair-kept and soul-possession beside death and hate
      boundedness: hair of your head; souls; patience
      trajectory: undecided — some put to death and no hair lost stand together
      reference: souls possessed by patience, not a denial that some are put to death
    witness: LUK.21:16-19
philology:
  - term: ahair
    rootFamily: "LUK.21:18 stored English"
    grammaticalWork: states no hair lost; missing space is a stored split
    translationGap: stored ahair
    status: logged as split
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: No named king is faced. Before all these things points outside this span to prior discourse.
  counterevidence: "Some put to death (21:16) and not a hair lost (21:18) both stand. The unit does not erase either."
  failedScalePort: Hair is not a cosmic inventory-thread. Prisons are not a underworld-port.
  falsify: A saying that they should script the answer in advance, or that none would be put to death, would revise the reading.
confidenceLedger:
  - id: c1
    claim: "Before all these things, they will lay their hands on you and persecute you, delivering you up to the synagogues and prisons. You will be brought before kings and rulers for My name's sake. But it will turn out for you as an occasion for testimony."
    rating: attested
    evidence: [{grade: OSB, ref: LUK.21:12}, {grade: OSB, ref: LUK.21:13}]
    inference: null
  - id: c2
    claim: Settle it in your hearts not to meditate beforehand on what you will answer; I will give you a mouth and wisdom which all your adversaries will not be able to contradict or resist.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.21:14}, {grade: OSB, ref: LUK.21:15}]
    inference: null
  - id: c3
    claim: "You will be betrayed even by parents and brothers, relatives and friends; and they will put some of you to death. You will be hated by all for My name's sake."
    rating: attested
    evidence: [{grade: OSB, ref: LUK.21:16}, {grade: OSB, ref: LUK.21:17}]
    inference: null
  - id: c4
    claim: But not a hair of your head shall be lost. By your patience possess your souls.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.21:18}, {grade: OSB, ref: LUK.21:19}]
    inference: null
  - id: c5
    claim: Arrest is ranked as testimony; death of some is not erased by the hair-kept saying.
    rating: derived
    evidence: [{grade: OSB, ref: LUK.21:13}, {grade: OSB, ref: LUK.21:16}, {grade: OSB, ref: LUK.21:18}]
    inference: 13 names testimony; 16 names some put to death; 18 names no hair lost — all remain in-span.
  - id: c6
    claim: Hair kept is a vessel containing the person through the close.
    rating: speculative
    evidence: [{grade: OSB, ref: LUK.21:18}]
    inference: A body-detail proverb, not a named place holding a form; capped out.
textDefects:
  - ref: LUK.21:18
    kind: split
    note: stored ahair
projection:
  status: approved
  note: "Arrest is ranked as testimony; death of some is not erased by the hair-kept saying. They will lay hands on you, deliver you to synagogues and prisons, and bring you before kings for His name's sake; it will turn out as testimony (Luke 21:12–13). Do not meditate beforehand what to answer; He will give a mouth and wisdom adversaries cannot contradict (Luke 21:14–15). Some will be put to death, and you will be hated; not a hair of your head shall be lost; by patience possess your souls (Luke 21:16–19)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: []
  threadClaims: {}
---

# Luke 21:12–19 — Symbolic Lens

**Span:** LUK.21:12–LUK.21:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** synoptic discourse; persecution before other things, testimony, patience

**Actors and stated stakes:** you (disciples); synagogues, prisons, kings and rulers; parents, brothers, relatives, friends; adversaries

**Narrative or argumentative sequence:**

1. before all these things they will lay hands on you, persecute you, deliver you to synagogues and prisons, bring you before kings and rulers for My name's sake.
2. it will turn out as an occasion for testimony.
3. do not meditate beforehand what you will answer.
4. I will give you a mouth and wisdom the adversaries cannot contradict.
5. you will be betrayed even by parents and friends, and some put to death.
6. you will be hated by all for My name's sake.
7. not a hair of your head shall be lost.
8. by your patience possess your souls.

**Explicit norms and causes:** do not premeditate the answer; patience; My name's sake

**Ending or unresolved state:** hair not lost and possessing souls sit beside some put to death; both remain

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| they will lay hands, persecute, deliver to synagogues and prisons, bring before kings for My name's sake; it will turn out for testimony | transgress; law = You will be brought before kings and rulers for My name's sake | telos: turn the arrest into testimony; boundedness: synagogues, prisons, kings; trajectory: ray of coming persecution, not enacted here; reference: testimony is given in that occasion, not by becoming the persecutors | LUK.21:12-13 |
| do not meditate beforehand what you will answer; I will give a mouth and wisdom adversaries cannot contradict or resist | test; law = settle it in your hearts not to meditate beforehand on what you will answer | telos: disclose the answer as given, not premeditated; boundedness: mouth and wisdom; adversaries; trajectory: undecided — the giving is promised; reference: the mouth is given; they are not self-sourced | LUK.21:14-15 |
| betrayed by family, some put to death, hated by all; not a hair lost; by patience possess your souls | invert; law = But not a hair of your head shall be lost. By your patience possess your souls | telos: rank hair-kept and soul-possession beside death and hate; boundedness: hair of your head; souls; patience; trajectory: undecided — some put to death and no hair lost stand together; reference: souls possessed by patience, not a denial that some are put to death | LUK.21:16-19 |

## Philology notes

- **Term or formula:** ahair.
- **Root-family or textual relation:** LUK.21:18 stored English.
- **Grammatical work performed:** states no hair lost; missing space is a stored split.
- **Translation gap and verification status:** stored ahair; logged as split.

## Resistance log

- **Unexpressed detail or register:** No named king is faced. Before all these things points outside this span to prior discourse.
- **Counterevidence or residue:** Some put to death (21:16) and not a hair lost (21:18) both stand. The unit does not erase either.
- **Failed scale port:** Hair is not a cosmic inventory-thread. Prisons are not a underworld-port.
- **What would falsify or revise the reading:** A saying that they should script the answer in advance, or that none would be put to death, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Before all these things, they will lay their hands on you and persecute you, delivering you up to the synagogues and prisons. You will be brought before kings and rulers for My name's sake. But it will turn out for you as an occasion for testimony. | attested | LUK.21:12, LUK.21:13 | Direct |
| Settle it in your hearts not to meditate beforehand on what you will answer; I will give you a mouth and wisdom which all your adversaries will not be able to contradict or resist. | attested | LUK.21:14, LUK.21:15 | Direct |
| You will be betrayed even by parents and brothers, relatives and friends; and they will put some of you to death. You will be hated by all for My name's sake. | attested | LUK.21:16, LUK.21:17 | Direct |
| But not a hair of your head shall be lost. By your patience possess your souls. | attested | LUK.21:18, LUK.21:19 | Direct |
| Arrest is ranked as testimony; death of some is not erased by the hair-kept saying. | derived | LUK.21:13, LUK.21:16, LUK.21:18 | 13 names testimony; 16 names some put to death; 18 names no hair lost — all remain in-span. |
| Hair kept is a vessel containing the person through the close. | speculative | LUK.21:18 | A body-detail proverb, not a named place holding a form; capped out. |
