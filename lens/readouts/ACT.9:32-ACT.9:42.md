---
schemaId: loc.lens-readout.v1
pericopeId: ACT.9:32-ACT.9:42
citation: "Acts 9:32–42"
bookCode: ACT
chapterIds: [ACT.9]
historicalArc:
  genre: "Acts narrative: Peter heals paralyzed Aeneas at Lydda and raises dead Tabitha at Joppa, each followed by public turning or belief"
  actors: "Peter, saints at Lydda, Aeneas, dwellers of Lydda and Sharon, Tabitha also called Dorcas, unnamed attendants who wash and lay her, disciples at Joppa, two messengers, widows, saints and widows at Joppa, the Lord (named as the one people turn to or believe on)"
  sequence: "Peter goes through all parts of the country and comes down to the saints who dwell in Lydda; he finds Aeneas, bedridden eight years and paralyzed; Peter says Jesus the Christ heals him and tells him to arise and make his bed; Aeneas arises immediately; all who dwell at Lydda and Sharon see him and turn to the Lord; at Joppa a disciple named Tabitha, which is translated Dorcas, is full of good works and charitable deeds; she becomes sick and dies; they wash her and lay her in an upper room; Lydda is near Joppa, and the disciples, hearing Peter is there, send two men imploring him not to delay; Peter arises and goes with them; they bring him to the upper room; widows stand by him weeping, showing the tunics and garments Dorcas made while she was with them; Peter puts them all out, kneels and prays, turns to the body and says Tabitha, arise; she opens her eyes, sees Peter, and sits up; he gives her his hand and lifts her up, calls the saints and widows, and presents her alive; it becomes known throughout all Joppa, and many believe on the Lord"
  norms: "Peter names Jesus the Christ as the one who heals Aeneas and commands him to arise and make his bed; after Tabitha dies they wash her and lay her in an upper room; the disciples implore Peter not to delay in coming; Peter puts the others out, kneels, and prays before telling the body to arise"
  ending: "The raising becomes known throughout all Joppa, and many believe on the Lord; the span does not show Aeneas or Tabitha afterward, nor where Peter goes next"
moves:
  - id: M1
    description: "Peter finds Aeneas paralyzed, names Jesus the Christ as healer, and commands him to arise and make his bed; Aeneas arises immediately"
    operator: descend-return
    roles:
      formBearer: "Aeneas, bedridden and paralyzed"
      formServer: "Peter, speaking the healing and the command to arise"
      formDissolver: "none named"
      law: "Jesus the Christ named as the one who heals; the command to arise and make the bed"
    discriminators:
      telos: "Aeneas is healed and arises; all who dwell at Lydda and Sharon see him and turn to the Lord"
      boundedness: "Lydda; eight years on a bed; Peter's spoken command to arise and make the bed"
      trajectory: "undecided"
      reference: "participation: Peter names Jesus the Christ as the healer and does not claim the healing as his own"
    witness: "ACT.9:32-ACT.9:35"
  - id: M2
    description: "Tabitha becomes sick and dies; they wash her and lay her in an upper room"
    operator: descend-return
    roles:
      formBearer: "Tabitha, the disciple who dies"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided: the span states the sickness, death, washing, and laying without naming a purpose for the death itself"
      boundedness: "the washed body is laid in an upper room"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.9:36-ACT.9:37"
  - id: M3
    description: "Disciples fetch Peter; he puts the mourners out, prays, and tells the body Tabitha to arise; she sits up; he presents her alive"
    operator: descend-return
    roles:
      formBearer: "Tabitha, the body addressed and presented alive"
      formServer: "Peter, who prays, commands, lifts, and presents her"
      formDissolver: "none named"
      law: "the command Tabitha, arise, spoken after prayer"
    discriminators:
      telos: "she sits up and is presented alive; it becomes known throughout Joppa and many believe on the Lord"
      boundedness: "the upper room; Peter puts them all out while he kneels and prays, then calls the saints and widows back to present her"
      trajectory: "loop"
      reference: "participation: he prays before speaking to the body and then presents her alive rather than taking the life as his own"
    witness: "ACT.9:38-ACT.9:42"
philology:
  - term: "Tabitha, which is translated Dorcas"
    rootFamily: "the narrator supplies an in-span translation pair for one disciple"
    grammaticalWork: "later speech uses Tabitha to the body and Dorcas for the garments the widows show"
    translationGap: "the stored English does not say what either name means"
    status: "attested"
  - term: "Arise / Tabitha, arise"
    rootFamily: "the same imperative is spoken to Aeneas and to Tabitha's body"
    grammaticalWork: "each command is followed by immediate bodily response in the next clause"
    translationGap: "none claimed from this English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Eight years and the Tabitha-Dorcas translation tag remain chronological and lexical labels this reading does not convert into number symbolism or a hidden name-meaning."
  counterevidence: "Aeneas is already bedridden when Peter finds him, so the span never shows him entering paralysis, and the Tabitha command does not name Jesus the Christ as the Aeneas speech does."
  failedScalePort: "Body-healing at Lydda and Joppa does not display the same relation at a cosmic or legal scale inside this span."
  falsify: "Either arising failing after the command, or Peter claiming the healings as his own power, would break the participation-and-return reading."
confidenceLedger:
  - id: c1
    claim: "Peter went through all parts of the country and came down to the saints who dwelt in Lydda."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:32'}]
    inference: null
  - id: c2
    claim: "There he found Aeneas, who had been bedridden eight years and was paralyzed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:33'}]
    inference: null
  - id: c3
    claim: "Peter said, \"Aeneas, Jesus the Christ heals you. Arise and make your bed,\" and Aeneas arose immediately."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:34'}]
    inference: null
  - id: c4
    claim: "All who dwelt at Lydda and Sharon saw him and turned to the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:35'}]
    inference: null
  - id: c5
    claim: "At Joppa a disciple named Tabitha, which is translated Dorcas, was full of good works and charitable deeds which she did."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:36'}]
    inference: null
  - id: c6
    claim: "She became sick and died; when they had washed her, they laid her in an upper room."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:37'}]
    inference: null
  - id: c7
    claim: "Because Lydda was near Joppa, the disciples sent two men to Peter, imploring him not to delay in coming to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:38'}]
    inference: null
  - id: c8
    claim: "Peter went with them to the upper room, and the widows stood by him weeping, showing the tunics and garments Dorcas had made while she was with them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:39'}]
    inference: null
  - id: c9
    claim: "Peter put them all out, knelt down and prayed, and turning to the body said, \"Tabitha, arise.\""
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:40'}]
    inference: null
  - id: c10
    claim: "She opened her eyes, and when she saw Peter she sat up."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:40'}]
    inference: null
  - id: c11
    claim: "He gave her his hand and lifted her up, called the saints and widows, and presented her alive."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:41'}]
    inference: null
  - id: c12
    claim: "It became known throughout all Joppa, and many believed on the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.9:42'}]
    inference: null
  - id: c15
    claim: "Tabitha became sick and died, and Peter presented the same woman alive."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.9:37'}, {grade: OSB, ref: 'ACT.9:41'}]
    inference: "9:37 she became sick and died; 9:41 he presented her alive."
textDefects:
  []
projection:
  status: approved
  note: "Tabitha became sick and died, and Peter presented the same woman alive. Peter went through all parts of the country and came down to the saints who dwelt in Lydda (Acts 9:32). There he found Aeneas, who had been bedridden eight years and was paralyzed (Acts 9:33). Peter said, \"Aeneas, Jesus the Christ heals you. Arise and make your bed,\" and Aeneas arose immediately (Acts 9:34). All who dwelt at Lydda and Sharon saw him and turned to the Lord (Acts 9:35). At Joppa a disciple named Tabitha, which is translated Dorcas, was full of good works and charitable deeds which she did (Acts 9:36)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c15]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c15]
---

# Acts 9:32–42 — Symbolic Lens

**Span:** ACT.9:32–ACT.9:42  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: Peter heals paralyzed Aeneas at Lydda and raises dead Tabitha at Joppa, each followed by public turning or belief

**Actors and stated stakes:** Peter, saints at Lydda, Aeneas, dwellers of Lydda and Sharon, Tabitha also called Dorcas, unnamed attendants who wash and lay her, disciples at Joppa, two messengers, widows, saints and widows at Joppa, the Lord (named as the one people turn to or believe on)

**Narrative or argumentative sequence:**

1. Peter goes through all parts of the country and comes down to the saints who dwell in Lydda.
2. he finds Aeneas, bedridden eight years and paralyzed.
3. Peter says Jesus the Christ heals him and tells him to arise and make his bed.
4. Aeneas arises immediately.
5. all who dwell at Lydda and Sharon see him and turn to the Lord.
6. at Joppa a disciple named Tabitha, which is translated Dorcas, is full of good works and charitable deeds.
7. she becomes sick and dies.
8. they wash her and lay her in an upper room.
9. Lydda is near Joppa, and the disciples, hearing Peter is there, send two men imploring him not to delay.
10. Peter arises and goes with them.
11. they bring him to the upper room.
12. widows stand by him weeping, showing the tunics and garments Dorcas made while she was with them.
13. Peter puts them all out, kneels and prays, turns to the body and says Tabitha, arise.
14. she opens her eyes, sees Peter, and sits up.
15. he gives her his hand and lifts her up, calls the saints and widows, and presents her alive.
16. it becomes known throughout all Joppa, and many believe on the Lord.

**Explicit norms and causes:** Peter names Jesus the Christ as the one who heals Aeneas and commands him to arise and make his bed; after Tabitha dies they wash her and lay her in an upper room; the disciples implore Peter not to delay in coming; Peter puts the others out, kneels, and prays before telling the body to arise

**Ending or unresolved state:** The raising becomes known throughout all Joppa, and many believe on the Lord; the span does not show Aeneas or Tabitha afterward, nor where Peter goes next

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Peter finds Aeneas paralyzed, names Jesus the Christ as healer, and commands him to arise and make his bed; Aeneas arises immediately | descend / return; law = Jesus the Christ named as the one who heals; the command to arise and make the bed | telos: Aeneas is healed and arises; all who dwell at Lydda and Sharon see him and turn to the Lord; boundedness: Lydda; eight years on a bed; Peter's spoken command to arise and make the bed; trajectory: undecided; reference: participation: Peter names Jesus the Christ as the healer and does not claim the healing as his own | ACT.9:32-ACT.9:35 |
| Tabitha becomes sick and dies; they wash her and lay her in an upper room | descend / return; law = none named | telos: undecided: the span states the sickness, death, washing, and laying without naming a purpose for the death itself; boundedness: the washed body is laid in an upper room; trajectory: ray; reference: undecided | ACT.9:36-ACT.9:37 |
| Disciples fetch Peter; he puts the mourners out, prays, and tells the body Tabitha to arise; she sits up; he presents her alive | descend / return; law = the command Tabitha, arise, spoken after prayer | telos: she sits up and is presented alive; it becomes known throughout Joppa and many believe on the Lord; boundedness: the upper room; Peter puts them all out while he kneels and prays, then calls the saints and widows back to present her; trajectory: loop; reference: participation: he prays before speaking to the body and then presents her alive rather than taking the life as his own | ACT.9:38-ACT.9:42 |

## Philology notes

- **Term or formula:** Tabitha, which is translated Dorcas.
- **Root-family or textual relation:** the narrator supplies an in-span translation pair for one disciple.
- **Grammatical work performed:** later speech uses Tabitha to the body and Dorcas for the garments the widows show.
- **Translation gap and verification status:** the stored English does not say what either name means; attested.

- **Term or formula:** Arise / Tabitha, arise.
- **Root-family or textual relation:** the same imperative is spoken to Aeneas and to Tabitha's body.
- **Grammatical work performed:** each command is followed by immediate bodily response in the next clause.
- **Translation gap and verification status:** none claimed from this English; attested.


## Resistance log

- **Unexpressed detail or register:** Eight years and the Tabitha-Dorcas translation tag remain chronological and lexical labels this reading does not convert into number symbolism or a hidden name-meaning.
- **Counterevidence or residue:** Aeneas is already bedridden when Peter finds him, so the span never shows him entering paralysis, and the Tabitha command does not name Jesus the Christ as the Aeneas speech does.
- **Failed scale port:** Body-healing at Lydda and Joppa does not display the same relation at a cosmic or legal scale inside this span.
- **What would falsify or revise the reading:** Either arising failing after the command, or Peter claiming the healings as his own power, would break the participation-and-return reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Peter went through all parts of the country and came down to the saints who dwelt in Lydda. | attested | ACT.9:32 | Direct |
| There he found Aeneas, who had been bedridden eight years and was paralyzed. | attested | ACT.9:33 | Direct |
| Peter said, "Aeneas, Jesus the Christ heals you. Arise and make your bed," and Aeneas arose immediately. | attested | ACT.9:34 | Direct |
| All who dwelt at Lydda and Sharon saw him and turned to the Lord. | attested | ACT.9:35 | Direct |
| At Joppa a disciple named Tabitha, which is translated Dorcas, was full of good works and charitable deeds which she did. | attested | ACT.9:36 | Direct |
| She became sick and died; when they had washed her, they laid her in an upper room. | attested | ACT.9:37 | Direct |
| Because Lydda was near Joppa, the disciples sent two men to Peter, imploring him not to delay in coming to them. | attested | ACT.9:38 | Direct |
| Peter went with them to the upper room, and the widows stood by him weeping, showing the tunics and garments Dorcas had made while she was with them. | attested | ACT.9:39 | Direct |
| Peter put them all out, knelt down and prayed, and turning to the body said, "Tabitha, arise." | attested | ACT.9:40 | Direct |
| She opened her eyes, and when she saw Peter she sat up. | attested | ACT.9:40 | Direct |
| He gave her his hand and lifted her up, called the saints and widows, and presented her alive. | attested | ACT.9:41 | Direct |
| It became known throughout all Joppa, and many believed on the Lord. | attested | ACT.9:42 | Direct |
| Tabitha became sick and died, and Peter presented the same woman alive. | derived | ACT.9:37, ACT.9:41 | 9:37 she became sick and died; 9:41 he presented her alive. |
