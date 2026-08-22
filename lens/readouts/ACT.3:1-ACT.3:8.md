---
schemaId: loc.lens-readout.v1
pericopeId: ACT.3:1-ACT.3:8
citation: "Acts 3:1–8"
bookCode: ACT
chapterIds: [ACT.3]
historicalArc:
  genre: "Acts narrative episode: Peter and John going up to temple prayer meet a lame beggar who then walks into the temple with them"
  actors: "Peter, John, a man lame from his mother's womb, those who carried and laid him daily at the gate, those who entered the temple, Jesus Christ of Nazareth (named), God (praised)"
  sequence: "Peter and John go up together to the temple at the ninth hour, the hour of prayer; a man lame from his mother's womb is carried and laid daily at the temple gate called Beautiful to ask alms from those who enter; seeing Peter and John about to go into the temple, he asks for alms; Peter, with John, fixes his eyes on him and says, Look at us; the man gives them his attention, expecting to receive something; Peter says he does not have silver and gold but gives what he has: in the name of Jesus Christ of Nazareth, rise up and walk; Peter takes him by the right hand and lifts him up, and immediately his feet and ankle bones receive strength; leaping up, he stands, walks, and enters the temple with them, walking, leaping, and praising God"
  norms: "The ninth hour is named as the hour of prayer; the man is laid daily at the gate to ask alms from those who entered the temple; Peter commands him to rise and walk in the name of Jesus Christ of Nazareth; the man praises God"
  ending: "The man is inside the temple with Peter and John, walking, leaping, and praising God; the span does not show anyone else's response or any further speech"
moves:
  - id: M1
    description: "Peter, with John, tells the lame man to look at them, then withholds silver and gold and commands him, in the name of Jesus Christ of Nazareth, to rise up and walk"
    operator: invert
    roles:
      formBearer: "the lame man, whose rising and walking is commanded"
      formServer: "Peter, giving what he has in the named Jesus"
      formDissolver: "none named"
      law: "the name of Jesus Christ of Nazareth"
    discriminators:
      telos: "Peter gives what he has so the man will rise up and walk rather than receive silver or gold"
      boundedness: "the command is spoken in the name of Jesus Christ of Nazareth at the temple gate as they are about to enter"
      trajectory: "undecided"
      reference: "participation: Peter gives in the name of Jesus Christ of Nazareth, not as a self-grounding source of silver"
    witness: "ACT.3:4-ACT.3:6"
  - id: M2
    description: "Peter takes the man by the right hand and lifts him up; his feet and ankle bones receive strength, and he leaps, stands, walks, and enters the temple with them, praising God"
    operator: descend-return
    roles:
      formBearer: "the man's feet and ankle bones"
      formServer: "Peter, who lifts him by the right hand"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "his feet and ankle bones receive strength so he can stand, walk, enter the temple, and praise God"
      boundedness: "the right-hand lift and the immediate strengthening; he then walks inside the temple with Peter and John"
      trajectory: "loop"
      reference: "participation: the man praises God, keeping the source of the strengthening distinct from Peter"
    witness: "ACT.3:7-ACT.3:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The ninth hour as the hour of prayer is left as a calendar time-mark and is not converted into an operator."
  counterevidence: "The man was already lame from his mother's womb and was being laid daily for alms, so the lifting can be a one-way strengthening rather than a return from a descent entered in this hour."
  failedScalePort: "The restored ankles and the temple entry are parts of one healing sequence and are not displaying the same relation independently at another scale."
  falsify: "A claim that the Beautiful gate was containing the man would be revised if the close still had him laid there rather than entering the temple walking."
confidenceLedger:
  - id: c1
    claim: "Peter and John went up together to the temple at the hour of prayer, the ninth hour."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:1'}]
    inference: null
  - id: c2
    claim: "A man lame from his mother's womb was carried and laid daily at the temple gate called Beautiful to ask alms from those who entered."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:2'}]
    inference: null
  - id: c3
    claim: "Seeing Peter and John about to go into the temple, he asked for alms."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:3'}]
    inference: null
  - id: c4
    claim: "Peter, with John, fixed his eyes on him and said, Look at us."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:4'}]
    inference: null
  - id: c5
    claim: "He gave them his attention, expecting to receive something from them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:5'}]
    inference: null
  - id: c6
    claim: "Peter said he did not have silver and gold but would give what he had: in the name of Jesus Christ of Nazareth, rise up and walk."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:6'}]
    inference: null
  - id: c7
    claim: "Peter took him by the right hand and lifted him up, and immediately his feet and ankle bones received strength."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:7'}]
    inference: null
  - id: c8
    claim: "He leaped up, stood, walked, and entered the temple with them, walking, leaping, and praising God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:8'}]
    inference: null
textDefects:
  - ref: ACT.3:8
    kind: mash
    note: "hyphen glues them to walking at a clause boundary"
projection:
  status: approved
  note: "Peter and John went up together to the temple at the hour of prayer, the ninth hour (Acts 3:1). A man lame from his mother's womb was carried and laid daily at the temple gate called Beautiful to ask alms from those who entered (Acts 3:2). Seeing Peter and John about to go into the temple, he asked for alms (Acts 3:3). Peter, with John, fixed his eyes on him and said, Look at us (Acts 3:4). He gave them his attention, expecting to receive something from them (Acts 3:5). Peter took him by the right hand and lifted him up, and immediately his feet and ankle bones received strength (Acts 3:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Acts 3:1–8 — Symbolic Lens

**Span:** ACT.3:1–ACT.3:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative episode: Peter and John going up to temple prayer meet a lame beggar who then walks into the temple with them

**Actors and stated stakes:** Peter, John, a man lame from his mother's womb, those who carried and laid him daily at the gate, those who entered the temple, Jesus Christ of Nazareth (named), God (praised)

**Narrative or argumentative sequence:**

1. Peter and John go up together to the temple at the ninth hour, the hour of prayer.
2. a man lame from his mother's womb is carried and laid daily at the temple gate called Beautiful to ask alms from those who enter.
3. seeing Peter and John about to go into the temple, he asks for alms.
4. Peter, with John, fixes his eyes on him and says, Look at us.
5. the man gives them his attention, expecting to receive something.
6. Peter says he does not have silver and gold but gives what he has: in the name of Jesus Christ of Nazareth, rise up and walk.
7. Peter takes him by the right hand and lifts him up, and immediately his feet and ankle bones receive strength.
8. leaping up, he stands, walks, and enters the temple with them, walking, leaping, and praising God.

**Explicit norms and causes:** The ninth hour is named as the hour of prayer; the man is laid daily at the gate to ask alms from those who entered the temple; Peter commands him to rise and walk in the name of Jesus Christ of Nazareth; the man praises God

**Ending or unresolved state:** The man is inside the temple with Peter and John, walking, leaping, and praising God; the span does not show anyone else's response or any further speech

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Peter, with John, tells the lame man to look at them, then withholds silver and gold and commands him, in the name of Jesus Christ of Nazareth, to rise up and walk | invert; law = the name of Jesus Christ of Nazareth | telos: Peter gives what he has so the man will rise up and walk rather than receive silver or gold; boundedness: the command is spoken in the name of Jesus Christ of Nazareth at the temple gate as they are about to enter; trajectory: undecided; reference: participation: Peter gives in the name of Jesus Christ of Nazareth, not as a self-grounding source of silver | ACT.3:4-ACT.3:6 |
| Peter takes the man by the right hand and lifts him up; his feet and ankle bones receive strength, and he leaps, stands, walks, and enters the temple with them, praising God | descend / return; law = none named | telos: his feet and ankle bones receive strength so he can stand, walk, enter the temple, and praise God; boundedness: the right-hand lift and the immediate strengthening; he then walks inside the temple with Peter and John; trajectory: loop; reference: participation: the man praises God, keeping the source of the strengthening distinct from Peter | ACT.3:7-ACT.3:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The ninth hour as the hour of prayer is left as a calendar time-mark and is not converted into an operator.
- **Counterevidence or residue:** The man was already lame from his mother's womb and was being laid daily for alms, so the lifting can be a one-way strengthening rather than a return from a descent entered in this hour.
- **Failed scale port:** The restored ankles and the temple entry are parts of one healing sequence and are not displaying the same relation independently at another scale.
- **What would falsify or revise the reading:** A claim that the Beautiful gate was containing the man would be revised if the close still had him laid there rather than entering the temple walking.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Peter and John went up together to the temple at the hour of prayer, the ninth hour. | attested | ACT.3:1 | Direct |
| A man lame from his mother's womb was carried and laid daily at the temple gate called Beautiful to ask alms from those who entered. | attested | ACT.3:2 | Direct |
| Seeing Peter and John about to go into the temple, he asked for alms. | attested | ACT.3:3 | Direct |
| Peter, with John, fixed his eyes on him and said, Look at us. | attested | ACT.3:4 | Direct |
| He gave them his attention, expecting to receive something from them. | attested | ACT.3:5 | Direct |
| Peter said he did not have silver and gold but would give what he had: in the name of Jesus Christ of Nazareth, rise up and walk. | attested | ACT.3:6 | Direct |
| Peter took him by the right hand and lifted him up, and immediately his feet and ankle bones received strength. | attested | ACT.3:7 | Direct |
| He leaped up, stood, walked, and entered the temple with them, walking, leaping, and praising God. | attested | ACT.3:8 | Direct |
