---
schemaId: loc.lens-readout.v1
pericopeId: ACT.12:12-ACT.12:17
citation: "Acts 12:12–17"
bookCode: ACT
chapterIds: [ACT.12]
historicalArc:
  genre: "narrative episode: arrival at a praying household, contested recognition at a gate, a declared prison-exit, and a departure"
  actors: "he/Peter, Mary the mother of John whose surname was Mark, many gathered together praying, a girl named Rhoda, the Lord, James and the brethren"
  sequence: "when he had considered this, he came to the house of Mary, where many were gathered together praying; Peter knocked at the door of the gate; Rhoda came to answer; she recognized Peter's voice and because of her gladness did not open the gate, but ran in and announced that Peter stood before the gate; they said she was beside herself; she kept insisting that it was so; they said it is his angel; Peter continued knocking; they opened the door, saw him, and were astonished; he motioned them with his hand to keep silent and declared how the Lord had brought him out of the prison; he said, Go, tell these things to James and to the brethren; he departed and went to another place"
  norms: "gladness is named as the cause of not opening the gate; he motions them to keep silent; he says, Go, tell these things to James and to the brethren; he names the Lord as the one who had brought him out of the prison"
  ending: "He declares the prison-exit, sends the report to James and the brethren, and goes to another place. What he had considered is not shown; the prison events are not narrated here; whether he stepped inside beyond the opened door is not shown; the telling to James is not shown."
moves:
  - id: M1
    description: "Rhoda comes to answer Peter's knock, recognizes his voice, does not open the gate from gladness, and runs in announcing that Peter stands before the gate"
    operator: invert
    roles:
      formBearer: "Peter"
      formServer: "Rhoda"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "announced that Peter stood before the gate"
      boundedness: "the door of the gate at the house of Mary"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.12:13-ACT.12:14"
  - id: M2
    description: "the gathered tell Rhoda she is beside herself, she keeps insisting it is so, and they say it is his angel"
    operator: test
    roles:
      formBearer: "Rhoda's announcement that Peter stood before the gate"
      formServer: "Rhoda"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "they said she was beside herself, then that it is his angel; she kept insisting that it was so"
      boundedness: "place: the house where they answer her"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.12:15"
  - id: M3
    description: "Peter continues knocking; they open the door, see him, and are astonished"
    operator: invert
    roles:
      formBearer: "Peter"
      formServer: "those who opened the door"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "when they opened the door and saw him, they were astonished"
      boundedness: "the door"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.12:16"
  - id: M4
    description: "Peter motions them to keep silent, declares how the Lord brought him out of the prison, tells them to go tell James and the brethren, and goes to another place"
    operator: bound-contain
    roles:
      formBearer: "the account of how the Lord had brought him out of the prison"
      formServer: "Peter"
      formDissolver: "none named"
      law: "keep silent; Go, tell these things to James and to the brethren"
    discriminators:
      telos: "Go, tell these things to James and to the brethren"
      boundedness: "command: keep silent; go tell James and the brethren"
      trajectory: "ray"
      reference: "participation"
    witness: "ACT.12:17"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show what he had considered, the prison events themselves, whether Peter stepped inside beyond the opened door, or the telling to James and the brethren."
  counterevidence: "Rhoda withholds the gate from gladness rather than from a stated rule, and the gathered contradict her while they are the ones praying and later astonished, so they are not shown as enemies of Peter."
  failedScalePort: "The Lord's bringing Peter out of the prison and Peter's departing to another place both mention leaving a place, but the span does not show that same relation working at two scales."
  falsify: "A telling in which Rhoda opened the gate at once, or in which they received her announcement without calling it madness or his angel, or in which Peter remained in the house, would revise the withheld-gate, contested-report, and departure sequence."
confidenceLedger:
  - id: c1
    claim: "When he had considered this, he came to the house of Mary, the mother of John whose surname was Mark, where many were gathered together praying."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.12:12'}]
    inference: null
  - id: c2
    claim: "As Peter knocked at the door of the gate, a girl named Rhoda came to answer."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.12:13'}]
    inference: null
  - id: c3
    claim: "When she recognized Peter's voice, because of her gladness she did not open the gate, but ran in and announced that Peter stood before the gate."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.12:14'}]
    inference: null
  - id: c4
    claim: "They said to her, You are beside yourself; she kept insisting that it was so; they said, It is his angel."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.12:15'}]
    inference: null
  - id: c5
    claim: "Peter continued knocking; when they opened the door and saw him, they were astonished."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.12:16'}]
    inference: null
  - id: c6
    claim: "Motioning them with his hand to keep silent, he declared how the Lord had brought him out of the prison, said Go, tell these things to James and to the brethren, and departed and went to another place."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.12:17'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "When he had considered this, he came to the house of Mary, the mother of John whose surname was Mark, where many were gathered together praying (Acts 12:12). As Peter knocked at the door of the gate, a girl named Rhoda came to answer (Acts 12:13). When she recognized Peter's voice, because of her gladness she did not open the gate, but ran in and announced that Peter stood before the gate (Acts 12:14). They said to her, You are beside yourself; she kept insisting that it was so; they said, It is his angel (Acts 12:15)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Acts 12:12–17 — Symbolic Lens

**Span:** ACT.12:12–ACT.12:17  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** narrative episode: arrival at a praying household, contested recognition at a gate, a declared prison-exit, and a departure

**Actors and stated stakes:** he/Peter, Mary the mother of John whose surname was Mark, many gathered together praying, a girl named Rhoda, the Lord, James and the brethren

**Narrative or argumentative sequence:**

1. when he had considered this, he came to the house of Mary, where many were gathered together praying.
2. Peter knocked at the door of the gate.
3. Rhoda came to answer.
4. she recognized Peter's voice and because of her gladness did not open the gate, but ran in and announced that Peter stood before the gate.
5. they said she was beside herself.
6. she kept insisting that it was so.
7. they said it is his angel.
8. Peter continued knocking.
9. they opened the door, saw him, and were astonished.
10. he motioned them with his hand to keep silent and declared how the Lord had brought him out of the prison.
11. he said, Go, tell these things to James and to the brethren.
12. he departed and went to another place.

**Explicit norms and causes:** gladness is named as the cause of not opening the gate; he motions them to keep silent; he says, Go, tell these things to James and to the brethren; he names the Lord as the one who had brought him out of the prison

**Ending or unresolved state:** He declares the prison-exit, sends the report to James and the brethren, and goes to another place. What he had considered is not shown; the prison events are not narrated here; whether he stepped inside beyond the opened door is not shown; the telling to James is not shown.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Rhoda comes to answer Peter's knock, recognizes his voice, does not open the gate from gladness, and runs in announcing that Peter stands before the gate | invert; law = none named | telos: announced that Peter stood before the gate; boundedness: the door of the gate at the house of Mary; trajectory: undecided; reference: participation | ACT.12:13-ACT.12:14 |
| the gathered tell Rhoda she is beside herself, she keeps insisting it is so, and they say it is his angel | test; law = none named | telos: they said she was beside herself, then that it is his angel; she kept insisting that it was so; boundedness: place: the house where they answer her; trajectory: undecided; reference: undecided | ACT.12:15 |
| Peter continues knocking; they open the door, see him, and are astonished | invert; law = none named | telos: when they opened the door and saw him, they were astonished; boundedness: the door; trajectory: undecided; reference: participation | ACT.12:16 |
| Peter motions them to keep silent, declares how the Lord brought him out of the prison, tells them to go tell James and the brethren, and goes to another place | bound / contain; law = keep silent; Go, tell these things to James and to the brethren | telos: Go, tell these things to James and to the brethren; boundedness: command: keep silent; go tell James and the brethren; trajectory: ray; reference: participation | ACT.12:17 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show what he had considered, the prison events themselves, whether Peter stepped inside beyond the opened door, or the telling to James and the brethren.
- **Counterevidence or residue:** Rhoda withholds the gate from gladness rather than from a stated rule, and the gathered contradict her while they are the ones praying and later astonished, so they are not shown as enemies of Peter.
- **Failed scale port:** The Lord's bringing Peter out of the prison and Peter's departing to another place both mention leaving a place, but the span does not show that same relation working at two scales.
- **What would falsify or revise the reading:** A telling in which Rhoda opened the gate at once, or in which they received her announcement without calling it madness or his angel, or in which Peter remained in the house, would revise the withheld-gate, contested-report, and departure sequence.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When he had considered this, he came to the house of Mary, the mother of John whose surname was Mark, where many were gathered together praying. | attested | ACT.12:12 | Direct |
| As Peter knocked at the door of the gate, a girl named Rhoda came to answer. | attested | ACT.12:13 | Direct |
| When she recognized Peter's voice, because of her gladness she did not open the gate, but ran in and announced that Peter stood before the gate. | attested | ACT.12:14 | Direct |
| They said to her, You are beside yourself; she kept insisting that it was so; they said, It is his angel. | attested | ACT.12:15 | Direct |
| Peter continued knocking; when they opened the door and saw him, they were astonished. | attested | ACT.12:16 | Direct |
| Motioning them with his hand to keep silent, he declared how the Lord had brought him out of the prison, said Go, tell these things to James and to the brethren, and departed and went to another place. | attested | ACT.12:17 | Direct |
