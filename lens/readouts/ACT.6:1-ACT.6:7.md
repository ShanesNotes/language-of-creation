---
schemaId: loc.lens-readout.v1
pericopeId: ACT.6:1-ACT.6:7
citation: "Acts 6:1–7"
bookCode: ACT
chapterIds: [ACT.6]
historicalArc:
  genre: "Narrative report of a complaint over neglected widows, the appointment of seven men, and growth in Jerusalem."
  actors: "Hellenists, Hebrews, Hellenist widows, the twelve, the multitude of the disciples, Stephen, Philip, Prochorus, Nicanor, Timon, Parmenas, Nicolas a proselyte from Antioch, the apostles, priests"
  sequence: "While the number of disciples was multiplying, Hellenists complained against the Hebrews because their widows were neglected in the daily distribution; the twelve summoned the multitude of the disciples and said it was not desirable that they leave the word of God and serve tables; they told the brethren to seek seven men of good reputation, full of the Holy Spirit and wisdom, whom they may appoint over this business, while the twelve would give themselves continually to prayer and to the ministry of the word; the saying pleased the whole multitude, who chose seven named men and set them before the apostles; the apostles prayed and laid hands on them; then the word of God spread, the number of the disciples multiplied greatly in Jerusalem, and great many of the priests were obedient to the faith."
  norms: "Hellenist widows are named as neglected in the daily distribution; the twelve say it is not desirable to leave the word of God and serve tables; the seven must be of good reputation, full of the Holy Spirit and wisdom, and appointed over this business; the twelve will remain at prayer and the ministry of the word; the multitude chooses, and the apostles pray and lay hands on the seven."
  ending: "The word of God spreads, disciples multiply greatly in Jerusalem, and great many of the priests are obedient to the faith; the span does not show the widows receiving the daily distribution or the seven carrying out the table-business."
moves:
  - id: M1
    description: "Hellenists complain against the Hebrews that their widows are neglected in the daily distribution"
    operator: test
    roles:
      formBearer: "the disciples' daily distribution"
      formServer: "none named"
      formDissolver: "none named"
      law: "the daily distribution is not to neglect the Hellenists' widows"
    discriminators:
      telos: "the complaint names neglected Hellenist widows in the daily distribution as the stake"
      boundedness: "the daily distribution among the multiplying disciples"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.6:1"
  - id: M2
    description: "The twelve summon the multitude, refuse to leave the word of God to serve tables, and direct the brethren to seek seven qualified men to appoint over this business while they remain at prayer and the ministry of the word"
    operator: bound-contain
    roles:
      formBearer: "the twelve's ministry of the word"
      formServer: "the seven men to be appointed over this business"
      formDissolver: "none named"
      law: "it is not desirable that the twelve leave the word of God and serve tables; the seven must be of good reputation, full of the Holy Spirit and wisdom"
    discriminators:
      telos: "keep the twelve at prayer and the word while qualified men are appointed over the table-business"
      boundedness: "appointment over this business; the twelve's continual prayer and ministry of the word; the named qualifications"
      trajectory: "undecided"
      reference: "participation: table-service is distinguished from the ministry of the word without collapsing either into the other"
    witness: "ACT.6:2-ACT.6:4"
  - id: M3
    description: "The multitude chooses seven named men, sets them before the apostles, and the apostles pray and lay hands on them"
    operator: bound-contain
    roles:
      formBearer: "the seven appointed over this business"
      formServer: "the multitude and the apostles"
      formDissolver: "none named"
      law: "the apostles' saying, enacted by choice, prayer, and laying on of hands"
    discriminators:
      telos: "install the chosen seven over the business through prayer and laying on of hands"
      boundedness: "the named seven; apostolic prayer and laying on of hands; this business"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.6:5-ACT.6:6"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span lists seven names and calls Nicolas a proselyte from Antioch, but it never shows the widows receiving the daily distribution or the seven serving tables."
  counterevidence: "The closing spread of the word, multiplication of disciples, and priestly obedience does not name the appointment as its cause."
  failedScalePort: "The Hellenist-Hebrew complaint and the priests' obedience do not display the same relation at a second scale inside this span."
  falsify: "A continuation in which the twelve left the word to serve tables, the widows remained neglected, or the seven displaced prayer and the ministry of the word would revise the containing-office reading."
confidenceLedger:
  - id: c1
    claim: "A complaint arose against the Hebrews by the Hellenists because their widows were neglected in the daily distribution."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.6:1'}]
    inference: null
  - id: c2
    claim: "The twelve summoned the multitude of the disciples and said it is not desirable that they leave the word of God and serve tables."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.6:2'}]
    inference: null
  - id: c3
    claim: "The twelve told the brethren to seek seven men of good reputation, full of the Holy Spirit and wisdom, whom they may appoint over this business."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.6:3'}]
    inference: null
  - id: c4
    claim: "The twelve said they will give themselves continually to prayer and to the ministry of the word."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.6:4'}]
    inference: null
  - id: c5
    claim: "The saying pleased the whole multitude, who chose Stephen, a man full of faith and the Holy Spirit, and Philip, Prochorus, Nicanor, Timon, Parmenas, and Nicolas, a proselyte from Antioch."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.6:5'}]
    inference: null
  - id: c6
    claim: "They set the seven before the apostles, and when the apostles had prayed, they laid hands on them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.6:6'}]
    inference: null
  - id: c7
    claim: "The word of God spread, the number of the disciples multiplied greatly in Jerusalem, and great many of the priests were obedient to the faith."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.6:7'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "A complaint arose against the Hebrews by the Hellenists because their widows were neglected in the daily distribution (Acts 6:1). The twelve summoned the multitude of the disciples and said it is not desirable that they leave the word of God and serve tables (Acts 6:2). The twelve told the brethren to seek seven men of good reputation, full of the Holy Spirit and wisdom, whom they may appoint over this business (Acts 6:3). The twelve said they will give themselves continually to prayer and to the ministry of the word (Acts 6:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Acts 6:1–7 — Symbolic Lens

**Span:** ACT.6:1–ACT.6:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative report of a complaint over neglected widows, the appointment of seven men, and growth in Jerusalem.

**Actors and stated stakes:** Hellenists, Hebrews, Hellenist widows, the twelve, the multitude of the disciples, Stephen, Philip, Prochorus, Nicanor, Timon, Parmenas, Nicolas a proselyte from Antioch, the apostles, priests

**Narrative or argumentative sequence:**

1. While the number of disciples was multiplying, Hellenists complained against the Hebrews because their widows were neglected in the daily distribution.
2. the twelve summoned the multitude of the disciples and said it was not desirable that they leave the word of God and serve tables.
3. they told the brethren to seek seven men of good reputation, full of the Holy Spirit and wisdom, whom they may appoint over this business, while the twelve would give themselves continually to prayer and to the ministry of the word.
4. the saying pleased the whole multitude, who chose seven named men and set them before the apostles.
5. the apostles prayed and laid hands on them.
6. then the word of God spread, the number of the disciples multiplied greatly in Jerusalem, and great many of the priests were obedient to the faith.

**Explicit norms and causes:** Hellenist widows are named as neglected in the daily distribution; the twelve say it is not desirable to leave the word of God and serve tables; the seven must be of good reputation, full of the Holy Spirit and wisdom, and appointed over this business; the twelve will remain at prayer and the ministry of the word; the multitude chooses, and the apostles pray and lay hands on the seven.

**Ending or unresolved state:** The word of God spreads, disciples multiply greatly in Jerusalem, and great many of the priests are obedient to the faith; the span does not show the widows receiving the daily distribution or the seven carrying out the table-business.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Hellenists complain against the Hebrews that their widows are neglected in the daily distribution | test; law = the daily distribution is not to neglect the Hellenists' widows | telos: the complaint names neglected Hellenist widows in the daily distribution as the stake; boundedness: the daily distribution among the multiplying disciples; trajectory: undecided; reference: undecided | ACT.6:1 |
| The twelve summon the multitude, refuse to leave the word of God to serve tables, and direct the brethren to seek seven qualified men to appoint over this business while they remain at prayer and the ministry of the word | bound / contain; law = it is not desirable that the twelve leave the word of God and serve tables; the seven must be of good reputation, full of the Holy Spirit and wisdom | telos: keep the twelve at prayer and the word while qualified men are appointed over the table-business; boundedness: appointment over this business; the twelve's continual prayer and ministry of the word; the named qualifications; trajectory: undecided; reference: participation: table-service is distinguished from the ministry of the word without collapsing either into the other | ACT.6:2-ACT.6:4 |
| The multitude chooses seven named men, sets them before the apostles, and the apostles pray and lay hands on them | bound / contain; law = the apostles' saying, enacted by choice, prayer, and laying on of hands | telos: install the chosen seven over the business through prayer and laying on of hands; boundedness: the named seven; apostolic prayer and laying on of hands; this business; trajectory: undecided; reference: undecided | ACT.6:5-ACT.6:6 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span lists seven names and calls Nicolas a proselyte from Antioch, but it never shows the widows receiving the daily distribution or the seven serving tables.
- **Counterevidence or residue:** The closing spread of the word, multiplication of disciples, and priestly obedience does not name the appointment as its cause.
- **Failed scale port:** The Hellenist-Hebrew complaint and the priests' obedience do not display the same relation at a second scale inside this span.
- **What would falsify or revise the reading:** A continuation in which the twelve left the word to serve tables, the widows remained neglected, or the seven displaced prayer and the ministry of the word would revise the containing-office reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| A complaint arose against the Hebrews by the Hellenists because their widows were neglected in the daily distribution. | attested | ACT.6:1 | Direct |
| The twelve summoned the multitude of the disciples and said it is not desirable that they leave the word of God and serve tables. | attested | ACT.6:2 | Direct |
| The twelve told the brethren to seek seven men of good reputation, full of the Holy Spirit and wisdom, whom they may appoint over this business. | attested | ACT.6:3 | Direct |
| The twelve said they will give themselves continually to prayer and to the ministry of the word. | attested | ACT.6:4 | Direct |
| The saying pleased the whole multitude, who chose Stephen, a man full of faith and the Holy Spirit, and Philip, Prochorus, Nicanor, Timon, Parmenas, and Nicolas, a proselyte from Antioch. | attested | ACT.6:5 | Direct |
| They set the seven before the apostles, and when the apostles had prayed, they laid hands on them. | attested | ACT.6:6 | Direct |
| The word of God spread, the number of the disciples multiplied greatly in Jerusalem, and great many of the priests were obedient to the faith. | attested | ACT.6:7 | Direct |
