---
schemaId: loc.lens-readout.v1
pericopeId: ACT.12:1-ACT.12:11
citation: Acts 12:1–11
bookCode: ACT
chapterIds: [ACT.12]
historicalArc:
  genre: Acts narrative; Herod's violence and Peter's night delivery
  actors: Herod the king; James the brother of John; the Jews; Peter; four squads of soldiers; the church at prayer; an angel of the Lord
  sequence: "Herod stretched out his hand against some from the church and killed James with the sword; seeing it pleased the Jews, he seized Peter during the Days of Unleavened Bread, put him in prison, and delivered him to four squads, intending to bring him before the people after Passover; the church offered constant prayer; the night before Herod would bring him out, Peter slept bound with two chains between two soldiers, guards at the door; an angel stood by him, a light shone, he struck Peter, chains fell off; gird, sandals, garment, follow; Peter thought it a vision; they passed the first and second guard posts; the iron gate to the city opened of its own accord; they went out one street and the angel departed; Peter, come to himself, said the Lord sent His angel and delivered him from the hand of Herod and from the expectation of the Jewish people"
  norms: the church prays; Peter obeys the angel's dressing and following commands
  ending: Peter knows the delivery; he is in the street; Herod's next move is not told
moves:
  - id: M1
    description: Herod kills James, seizes Peter in Unleavened Bread, and keeps him in prison under four squads until after Passover
    operator: bound-contain
    roles:
      formBearer: Peter
      formServer: none named
      formDissolver: Herod
      law: kept in prison until after Passover
    discriminators:
      telos: hold Peter for a public bringing-out
      boundedness: the prison; two chains; guards at the door; Days of Unleavened Bread
      trajectory: ray into custody; the close of this move is still inside
      reference: Peter is not fused with James who was killed
    witness: ACT.12:1-6
  - id: M2
    description: an angel strikes Peter, chains fall, the iron gate opens, they go out, the angel departs; Peter knows he is delivered from Herod's hand
    operator: descend-return
    roles:
      formBearer: Peter
      formServer: the angel of the Lord
      formDissolver: none named
      law: Arise quickly; follow me
    discriminators:
      telos: bring the same Peter out of the prison alive
      boundedness: first and second posts; the iron gate to the city
      trajectory: loop — out of the prison to the street as the same man
      reference: he thought it a vision until he came to himself; the event is not left as a dream
    witness: ACT.12:7-11
philology:
  []
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: How James's death sat in the church's prayer is not told. The calendar of Unleavened Bread and Passover is kept as feast-time, not converted into an exodus-port.
  counterevidence: The prison holds him through the night and does not hold him through the span's close. The angel's going-out commands are obeyed, not a violated boundary.
  failedScalePort: Chains and gates are not cosmic bonds by image. Light in the prison is not a creation-port.
  falsify: A close that left Peter in the chains, or that made the opening a dream he never left, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Herod killed James the brother of John with the sword, and because it pleased the Jews he seized Peter during the Days of Unleavened Bread.
    rating: attested
    evidence: [{grade: OSB, ref: ACT.12:1}, {grade: OSB, ref: ACT.12:2}, {grade: OSB, ref: ACT.12:3}]
    inference: null
  - id: c2
    claim: He put Peter in prison under four squads of soldiers, intending to bring him before the people after Passover; constant prayer was offered to God for him by the church.
    rating: attested
    evidence: [{grade: OSB, ref: ACT.12:4}, {grade: OSB, ref: ACT.12:5}]
    inference: null
  - id: c3
    claim: That night Peter was sleeping, bound with two chains between two soldiers, and the guards before the door were keeping the prison.
    rating: attested
    evidence: [{grade: OSB, ref: ACT.12:6}]
    inference: null
  - id: c4
    claim: An angel of the Lord stood by him, a light shone in the prison, his chains fell off, and the iron gate that leads to the city opened of its own accord; they went out, and the angel departed.
    rating: attested
    evidence: [{grade: OSB, ref: ACT.12:7}, {grade: OSB, ref: ACT.12:8}, {grade: OSB, ref: ACT.12:10}]
    inference: null
  - id: c5
    claim: Peter, come to himself, said the Lord had sent His angel and delivered him from the hand of Herod and from all the expectation of the Jewish people.
    rating: attested
    evidence: [{grade: OSB, ref: ACT.12:11}]
    inference: null
  - id: c6
    claim: The same Peter who sleeps bound in the prison is led out the iron gate and knows himself delivered; the lower custody does not hold through the close.
    rating: derived
    evidence: [{grade: OSB, ref: ACT.12:6}, {grade: OSB, ref: ACT.12:10}, {grade: OSB, ref: ACT.12:11}]
    inference: "12:6 locates him bound in the prison; 12:10–11 have him out the gate, come to himself, delivered from Herod's hand."
  - id: c7
    claim: The prison contains Peter through the span's close.
    rating: speculative
    evidence: [{grade: OSB, ref: ACT.12:5}, {grade: OSB, ref: ACT.12:11}]
    inference: He is delivered out; containing through the close is not shown; capped out.
textDefects:
  []
projection:
  status: approved
  note: "The same Peter who sleeps bound in the prison is led out the iron gate and knows himself delivered; the lower custody does not hold through the close. Herod killed James with the sword and seized Peter during the Days of Unleavened Bread (Acts 12:1–3). Peter was kept in prison under four squads; the church prayed (Acts 12:4–5). Bound with two chains between soldiers, he slept; an angel stood by him, the chains fell, and the iron gate opened of its own accord (Acts 12:6–10). Come to himself, Peter said the Lord had sent His angel and delivered him from Herod's hand (Acts 12:11)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c6]
---

# Acts 12:1–11 — Symbolic Lens

**Span:** ACT.12:1–ACT.12:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative; Herod's violence and Peter's night delivery

**Actors and stated stakes:** Herod the king; James the brother of John; the Jews; Peter; four squads of soldiers; the church at prayer; an angel of the Lord

**Narrative or argumentative sequence:**

1. Herod stretched out his hand against some from the church and killed James with the sword.
2. seeing it pleased the Jews, he seized Peter during the Days of Unleavened Bread, put him in prison, and delivered him to four squads, intending to bring him before the people after Passover.
3. the church offered constant prayer.
4. the night before Herod would bring him out, Peter slept bound with two chains between two soldiers, guards at the door.
5. an angel stood by him, a light shone, he struck Peter, chains fell off.
6. gird, sandals, garment, follow; Peter thought it a vision.
7. they passed the first and second guard posts; the iron gate to the city opened of its own accord.
8. they went out one street and the angel departed.
9. Peter, come to himself, said the Lord sent His angel and delivered him from the hand of Herod and from the expectation of the Jewish people.

**Explicit norms and causes:** the church prays; Peter obeys the angel's dressing and following commands

**Ending or unresolved state:** Peter knows the delivery; he is in the street; Herod's next move is not told

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Herod kills James, seizes Peter in Unleavened Bread, and keeps him in prison under four squads until after Passover | bound / contain; law = kept in prison until after Passover | telos: hold Peter for a public bringing-out; boundedness: the prison; two chains; guards at the door; Days of Unleavened Bread; trajectory: ray into custody; the close of this move is still inside; reference: Peter is not fused with James who was killed | ACT.12:1-6 |
| an angel strikes Peter, chains fall, the iron gate opens, they go out, the angel departs; Peter knows he is delivered from Herod's hand | descend / return; law = Arise quickly; follow me | telos: bring the same Peter out of the prison alive; boundedness: first and second posts; the iron gate to the city; trajectory: loop — out of the prison to the street as the same man; reference: he thought it a vision until he came to himself; the event is not left as a dream | ACT.12:7-11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** How James's death sat in the church's prayer is not told. The calendar of Unleavened Bread and Passover is kept as feast-time, not converted into an exodus-port.
- **Counterevidence or residue:** The prison holds him through the night and does not hold him through the span's close. The angel's going-out commands are obeyed, not a violated boundary.
- **Failed scale port:** Chains and gates are not cosmic bonds by image. Light in the prison is not a creation-port.
- **What would falsify or revise the reading:** A close that left Peter in the chains, or that made the opening a dream he never left, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Herod killed James the brother of John with the sword, and because it pleased the Jews he seized Peter during the Days of Unleavened Bread. | attested | ACT.12:1, ACT.12:2, ACT.12:3 | Direct |
| He put Peter in prison under four squads of soldiers, intending to bring him before the people after Passover; constant prayer was offered to God for him by the church. | attested | ACT.12:4, ACT.12:5 | Direct |
| That night Peter was sleeping, bound with two chains between two soldiers, and the guards before the door were keeping the prison. | attested | ACT.12:6 | Direct |
| An angel of the Lord stood by him, a light shone in the prison, his chains fell off, and the iron gate that leads to the city opened of its own accord; they went out, and the angel departed. | attested | ACT.12:7, ACT.12:8, ACT.12:10 | Direct |
| Peter, come to himself, said the Lord had sent His angel and delivered him from the hand of Herod and from all the expectation of the Jewish people. | attested | ACT.12:11 | Direct |
| The same Peter who sleeps bound in the prison is led out the iron gate and knows himself delivered; the lower custody does not hold through the close. | derived | ACT.12:6, ACT.12:10, ACT.12:11 | 12:6 locates him bound in the prison; 12:10–11 have him out the gate, come to himself, delivered from Herod's hand. |
| The prison contains Peter through the span's close. | speculative | ACT.12:5, ACT.12:11 | He is delivered out; containing through the close is not shown; capped out. |
