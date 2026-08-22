---
schemaId: loc.lens-readout.v1
pericopeId: ACT.4:1-ACT.4:10
citation: "Acts 4:1–10"
bookCode: ACT
chapterIds: [ACT.4]
historicalArc:
  genre: "Narrative episode: public teaching interrupted, overnight custody, and a next-day council hearing."
  actors: "unnamed speakers, the people, priests, the captain of the temple, the Sadducees, hearers who believed, rulers, elders, scribes, Annas the high priest, Caiaphas, John, Alexander, the family of the high priest, Peter, the Holy Spirit, a helpless man now whole, Jesus Christ of Nazareth, God"
  sequence: "As they spoke to the people, the priests, the captain of the temple, and the Sadducees came upon them; those authorities were greatly disturbed that they taught the people and preached in Jesus the resurrection from the dead; they laid hands on them and put them in custody until the next day, because it was already evening; however, many who heard the word believed, and the number of the men came to about five thousand; on the next day their rulers, elders, and scribes, with Annas the high priest, Caiaphas, John, Alexander, and as many as were of the high priest's family, gathered at Jerusalem; they set the speakers in the midst and asked by what power or by what name they had done this; Peter, filled with the Holy Spirit, addressed the rulers of the people and elders of Israel; he asked if they were being judged that day for a good deed done to a helpless man, by what means the man had been made well; he declared that by the name of Jesus Christ of Nazareth, whom they crucified and whom God raised from the dead, this man stands before them whole."
  norms: "The authorities' stated cause is disturbance at teaching the people and preaching in Jesus the resurrection from the dead; custody is held until the next day because it is already evening; the hearing requires an account of power or name; Peter names the means as the name of Jesus Christ of Nazareth, whom they crucified and whom God raised from the dead."
  ending: "The span closes on Peter's declaration that the man stands whole by Jesus Christ of Nazareth; it does not show the council's reply, a verdict, or any release."
moves:
  - id: M1
    description: "Temple authorities seize the speakers and put them in custody until the next day"
    operator: bound-contain
    roles:
      formBearer: "the speakers placed in custody"
      formServer: "none named"
      formDissolver: "none named"
      law: "custody until the next day, because it was already evening"
    discriminators:
      telos: "stop and hold those who taught the people and preached in Jesus the resurrection from the dead"
      boundedness: "custody until the next day, timed because it was already evening, by priests, the captain of the temple, and the Sadducees; at the close they remain set in the council's midst"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.4:1-ACT.4:3"
  - id: M2
    description: "The gathered rulers set the speakers in the midst and ask by what power or name they have done this"
    operator: test
    roles:
      formBearer: "the speakers and the unnamed deed called this"
      formServer: "none named"
      formDissolver: "none named"
      law: "by what power or by what name"
    discriminators:
      telos: "compel an account of the power or name by which the deed was done"
      boundedness: "next-day gathering at Jerusalem of rulers, elders, scribes, and the high-priestly family; the speakers are set in the midst"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.4:5-ACT.4:7"
  - id: M3
    description: "Peter, filled with the Holy Spirit, recasts the hearing as judgment of a good deed and names Jesus Christ of Nazareth as the means by which the man stands whole"
    operator: invert
    roles:
      formBearer: "the helpless man now standing whole"
      formServer: "Peter, filled with the Holy Spirit"
      formDissolver: "none named"
      law: "the name of Jesus Christ of Nazareth, whom you crucified, whom God raised from the dead"
    discriminators:
      telos: "let it be known that the man has been made well by the name of Jesus Christ of Nazareth"
      boundedness: "the same day's hearing, addressed to rulers and elders and to all the people of Israel, with Peter speaking filled with the Holy Spirit"
      trajectory: "undecided"
      reference: "participation: this man stands whole by Him while remaining the man before them"
    witness: "ACT.4:8-ACT.4:10"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the speakers before Peter and does not narrate the original healing it later cites as already done."
  counterevidence: "Overnight custody holds the speakers, yet many who heard the word believed, and the arresters' disturbance at resurrection preaching is not the question later asked about power or name."
  failedScalePort: "The span does not show the man's being made well and God's raising of Jesus as the same relation independently at two scales; Peter states a causal means instead."
  falsify: "A continuation that denied the man's presence, named another power as the means, or released the speakers before this hearing would revise the arrest-to-answer sequence."
confidenceLedger:
  - id: c1
    claim: "As they spoke to the people, the priests, the captain of the temple, and the Sadducees came upon them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:1'}]
    inference: null
  - id: c2
    claim: "Those authorities were greatly disturbed that they taught the people and preached in Jesus the resurrection from the dead."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:2'}]
    inference: null
  - id: c3
    claim: "They laid hands on them and put them in custody until the next day, for it was already evening."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:3'}]
    inference: null
  - id: c4
    claim: "Many of those who heard the word believed, and the number of the men came to be about five thousand."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:4'}]
    inference: null
  - id: c5
    claim: "On the next day their rulers, elders, and scribes, with Annas the high priest, Caiaphas, John, Alexander, and the high priest's family, were gathered together at Jerusalem."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:5'}, {grade: OSB, ref: 'ACT.4:6'}]
    inference: null
  - id: c6
    claim: "They set them in the midst and asked by what power or by what name they had done this."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:7'}]
    inference: null
  - id: c7
    claim: "Peter, filled with the Holy Spirit, addressed the rulers of the people and elders of Israel."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:8'}]
    inference: null
  - id: c8
    claim: "Peter treats the day's judgment as concerning a good deed done to a helpless man and the means by which he has been made well."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:9'}]
    inference: null
  - id: c9
    claim: "By the name of Jesus Christ of Nazareth, whom they crucified, whom God raised from the dead, this man stands before them whole."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.4:10'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "As they spoke to the people, the priests, the captain of the temple, and the Sadducees came upon them (Acts 4:1). Those authorities were greatly disturbed that they taught the people and preached in Jesus the resurrection from the dead (Acts 4:2). They laid hands on them and put them in custody until the next day, for it was already evening (Acts 4:3). Many of those who heard the word believed, and the number of the men came to be about five thousand (Acts 4:4). They set them in the midst and asked by what power or by what name they had done this (Acts 4:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Acts 4:1–10 — Symbolic Lens

**Span:** ACT.4:1–ACT.4:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative episode: public teaching interrupted, overnight custody, and a next-day council hearing.

**Actors and stated stakes:** unnamed speakers, the people, priests, the captain of the temple, the Sadducees, hearers who believed, rulers, elders, scribes, Annas the high priest, Caiaphas, John, Alexander, the family of the high priest, Peter, the Holy Spirit, a helpless man now whole, Jesus Christ of Nazareth, God

**Narrative or argumentative sequence:**

1. As they spoke to the people, the priests, the captain of the temple, and the Sadducees came upon them.
2. those authorities were greatly disturbed that they taught the people and preached in Jesus the resurrection from the dead.
3. they laid hands on them and put them in custody until the next day, because it was already evening.
4. however, many who heard the word believed, and the number of the men came to about five thousand.
5. on the next day their rulers, elders, and scribes, with Annas the high priest, Caiaphas, John, Alexander, and as many as were of the high priest's family, gathered at Jerusalem.
6. they set the speakers in the midst and asked by what power or by what name they had done this.
7. Peter, filled with the Holy Spirit, addressed the rulers of the people and elders of Israel.
8. he asked if they were being judged that day for a good deed done to a helpless man, by what means the man had been made well.
9. he declared that by the name of Jesus Christ of Nazareth, whom they crucified and whom God raised from the dead, this man stands before them whole.

**Explicit norms and causes:** The authorities' stated cause is disturbance at teaching the people and preaching in Jesus the resurrection from the dead; custody is held until the next day because it is already evening; the hearing requires an account of power or name; Peter names the means as the name of Jesus Christ of Nazareth, whom they crucified and whom God raised from the dead.

**Ending or unresolved state:** The span closes on Peter's declaration that the man stands whole by Jesus Christ of Nazareth; it does not show the council's reply, a verdict, or any release.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Temple authorities seize the speakers and put them in custody until the next day | bound / contain; law = custody until the next day, because it was already evening | telos: stop and hold those who taught the people and preached in Jesus the resurrection from the dead; boundedness: custody until the next day, timed because it was already evening, by priests, the captain of the temple, and the Sadducees; at the close they remain set in the council's midst; trajectory: ray; reference: undecided | ACT.4:1-ACT.4:3 |
| The gathered rulers set the speakers in the midst and ask by what power or name they have done this | test; law = by what power or by what name | telos: compel an account of the power or name by which the deed was done; boundedness: next-day gathering at Jerusalem of rulers, elders, scribes, and the high-priestly family; the speakers are set in the midst; trajectory: undecided; reference: undecided | ACT.4:5-ACT.4:7 |
| Peter, filled with the Holy Spirit, recasts the hearing as judgment of a good deed and names Jesus Christ of Nazareth as the means by which the man stands whole | invert; law = the name of Jesus Christ of Nazareth, whom you crucified, whom God raised from the dead | telos: let it be known that the man has been made well by the name of Jesus Christ of Nazareth; boundedness: the same day's hearing, addressed to rulers and elders and to all the people of Israel, with Peter speaking filled with the Holy Spirit; trajectory: undecided; reference: participation: this man stands whole by Him while remaining the man before them | ACT.4:8-ACT.4:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name the speakers before Peter and does not narrate the original healing it later cites as already done.
- **Counterevidence or residue:** Overnight custody holds the speakers, yet many who heard the word believed, and the arresters' disturbance at resurrection preaching is not the question later asked about power or name.
- **Failed scale port:** The span does not show the man's being made well and God's raising of Jesus as the same relation independently at two scales; Peter states a causal means instead.
- **What would falsify or revise the reading:** A continuation that denied the man's presence, named another power as the means, or released the speakers before this hearing would revise the arrest-to-answer sequence.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| As they spoke to the people, the priests, the captain of the temple, and the Sadducees came upon them. | attested | ACT.4:1 | Direct |
| Those authorities were greatly disturbed that they taught the people and preached in Jesus the resurrection from the dead. | attested | ACT.4:2 | Direct |
| They laid hands on them and put them in custody until the next day, for it was already evening. | attested | ACT.4:3 | Direct |
| Many of those who heard the word believed, and the number of the men came to be about five thousand. | attested | ACT.4:4 | Direct |
| On the next day their rulers, elders, and scribes, with Annas the high priest, Caiaphas, John, Alexander, and the high priest's family, were gathered together at Jerusalem. | attested | ACT.4:5, ACT.4:6 | Direct |
| They set them in the midst and asked by what power or by what name they had done this. | attested | ACT.4:7 | Direct |
| Peter, filled with the Holy Spirit, addressed the rulers of the people and elders of Israel. | attested | ACT.4:8 | Direct |
| Peter treats the day's judgment as concerning a good deed done to a helpless man and the means by which he has been made well. | attested | ACT.4:9 | Direct |
| By the name of Jesus Christ of Nazareth, whom they crucified, whom God raised from the dead, this man stands before them whole. | attested | ACT.4:10 | Direct |
