---
schemaId: loc.lens-readout.v1
pericopeId: ACT.21:26-ACT.21:32
citation: "Acts 21:26–32"
bookCode: ACT
chapterIds: [ACT.21]
historicalArc:
  genre: "Acts narrative: Paul enters the temple under days of purification; a crowd seizes him and a garrison halt stops the beating"
  actors: "Paul, the men purified with him, Jews from Asia, the crowd and people of the city, Trophimus the Ephesian, the commander of the garrison, soldiers, centurions"
  sequence: "Paul takes the men, is purified with them the next day, and enters the temple to announce the expiration of the days of purification, when an offering should be made for each of them; when the seven days are almost ended, Jews from Asia see him in the temple, stir up the whole crowd, and lay hands on him; they cry, Men of Israel, help, calling him the man who teaches all men everywhere against the people, the law, and this place, and who also brought Greeks into the temple and has defiled this holy place; they had previously seen Trophimus the Ephesian with him in the city, whom they supposed Paul had brought into the temple; all the city is disturbed, the people run together, seize Paul, and drag him out of the temple, and immediately the doors are shut; as they seek to kill him, news comes to the commander of the garrison that all Jerusalem is in an uproar; he immediately takes soldiers and centurions and runs down to them, and when they see the commander and the soldiers they stop beating Paul"
  norms: "Days of purification with an offering to be made for each of the men; the temple is called a holy place; the cry names teaching against the people, the law, and this place, and bringing Greeks into the temple, as defilement; the commander of the garrison is told of an uproar in Jerusalem"
  ending: "They stop beating Paul when they see the commander and the soldiers; the span does not show an arrest finished, a hearing, or whether the attempt to kill him resumes; the temple doors have been shut and Paul is not shown going back in"
moves:
  - id: M1
    description: "take the men, be purified with them, and enter the temple to announce the expiration of the days of purification"
    operator: bound-contain
    roles:
      formBearer: "Paul and the men"
      formServer: "none named"
      formDissolver: "none named"
      law: "the days of purification, at which time an offering should be made for each of them"
    discriminators:
      telos: "announce the expiration of the days of purification so that an offering should be made for each of them"
      boundedness: "the temple; the days of purification; an offering for each"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.21:26"
  - id: M2
    description: "stir the crowd, lay hands on Paul, and charge him with teaching against the people, the law, and this place and with defiling the holy place by bringing Greeks"
    operator: invert
    roles:
      formBearer: "the people, the law, and this place"
      formServer: "none named"
      formDissolver: "Paul, as the Jews from Asia charge him"
      law: "this holy place; the people, the law, and this place"
    discriminators:
      telos: "they cry Men of Israel, help, against the man they say teaches against the people, the law, and this place and has defiled this holy place"
      boundedness: "the temple as holy place; the teaching is charged as all men everywhere"
      trajectory: "ray"
      reference: "conflation"
    witness: "ACT.21:27-ACT.21:29"
  - id: M3
    description: "seize Paul, drag him out of the temple, and shut the doors"
    operator: bound-contain
    roles:
      formBearer: "the temple"
      formServer: "none named"
      formDissolver: "none named"
      law: "this holy place"
    discriminators:
      telos: "they seize Paul and drag him out of the temple, and immediately the doors are shut"
      boundedness: "the temple; the doors shut"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.21:30"
  - id: M4
    description: "seek to kill Paul until the commander runs down with soldiers and the beating stops"
    operator: bound-contain
    roles:
      formBearer: "Paul"
      formServer: "none named"
      formDissolver: "those seeking to kill him and beating him"
      law: "the commander of the garrison"
    discriminators:
      telos: "when they saw the commander and the soldiers, they stopped beating Paul"
      boundedness: "the commander of the garrison with soldiers and centurions"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.21:31-ACT.21:32"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names days of purification and an offering for each but never states the legal contents, animal, or priestly rule of that rite."
  counterevidence: "The narrator says they supposed Paul had brought Trophimus into the temple after seeing him in the city, which blocks treating the defilement charge as a narrated fact."
  failedScalePort: "Temple-door shutting and the garrison halt of beating do not display one containing relation at two distinct scales inside this span."
  falsify: "A statement that Paul did bring Greeks into the temple, or that he reentered after the doors were shut, would revise the inversion-and-expulsion reading."
confidenceLedger:
  - id: c1
    claim: "Paul took the men, was purified with them, and entered the temple to announce the expiration of the days of purification, at which time an offering should be made for each of them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:26'}]
    inference: null
  - id: c2
    claim: "When the seven days were almost ended, the Jews from Asia, seeing him in the temple, stirred up the whole crowd and laid hands on him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:27'}]
    inference: null
  - id: c3
    claim: "They cried that this is the man who teaches all men everywhere against the people, the law, and this place, and that he also brought Greeks into the temple and has defiled this holy place."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:28'}]
    inference: null
  - id: c4
    claim: "They had previously seen Trophimus the Ephesian with him in the city, whom they supposed that Paul had brought into the temple."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:29'}]
    inference: null
  - id: c5
    claim: "All the city was disturbed; the people ran together, seized Paul, and dragged him out of the temple; and immediately the doors were shut."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:30'}]
    inference: null
  - id: c6
    claim: "As they were seeking to kill him, news came to the commander of the garrison that all Jerusalem was in an uproar."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:31'}]
    inference: null
  - id: c7
    claim: "He immediately took soldiers and centurions and ran down to them; when they saw the commander and the soldiers, they stopped beating Paul."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:32'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Paul took the men, was purified with them, and entered the temple to announce the expiration of the days of purification, at which time an offering should be made for each of them (Acts 21:26). When the seven days were almost ended, the Jews from Asia, seeing him in the temple, stirred up the whole crowd and laid hands on him (Acts 21:27). They cried that this is the man who teaches all men everywhere against the people, the law, and this place, and that he also brought Greeks into the temple and has defiled this holy place (Acts 21:28)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Acts 21:26–32 — Symbolic Lens

**Span:** ACT.21:26–ACT.21:32  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: Paul enters the temple under days of purification; a crowd seizes him and a garrison halt stops the beating

**Actors and stated stakes:** Paul, the men purified with him, Jews from Asia, the crowd and people of the city, Trophimus the Ephesian, the commander of the garrison, soldiers, centurions

**Narrative or argumentative sequence:**

1. Paul takes the men, is purified with them the next day, and enters the temple to announce the expiration of the days of purification, when an offering should be made for each of them.
2. when the seven days are almost ended, Jews from Asia see him in the temple, stir up the whole crowd, and lay hands on him.
3. they cry, Men of Israel, help, calling him the man who teaches all men everywhere against the people, the law, and this place, and who also brought Greeks into the temple and has defiled this holy place.
4. they had previously seen Trophimus the Ephesian with him in the city, whom they supposed Paul had brought into the temple.
5. all the city is disturbed, the people run together, seize Paul, and drag him out of the temple, and immediately the doors are shut.
6. as they seek to kill him, news comes to the commander of the garrison that all Jerusalem is in an uproar.
7. he immediately takes soldiers and centurions and runs down to them, and when they see the commander and the soldiers they stop beating Paul.

**Explicit norms and causes:** Days of purification with an offering to be made for each of the men; the temple is called a holy place; the cry names teaching against the people, the law, and this place, and bringing Greeks into the temple, as defilement; the commander of the garrison is told of an uproar in Jerusalem

**Ending or unresolved state:** They stop beating Paul when they see the commander and the soldiers; the span does not show an arrest finished, a hearing, or whether the attempt to kill him resumes; the temple doors have been shut and Paul is not shown going back in

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| take the men, be purified with them, and enter the temple to announce the expiration of the days of purification | bound / contain; law = the days of purification, at which time an offering should be made for each of them | telos: announce the expiration of the days of purification so that an offering should be made for each of them; boundedness: the temple; the days of purification; an offering for each; trajectory: undecided; reference: participation | ACT.21:26 |
| stir the crowd, lay hands on Paul, and charge him with teaching against the people, the law, and this place and with defiling the holy place by bringing Greeks | invert; law = this holy place; the people, the law, and this place | telos: they cry Men of Israel, help, against the man they say teaches against the people, the law, and this place and has defiled this holy place; boundedness: the temple as holy place; the teaching is charged as all men everywhere; trajectory: ray; reference: conflation | ACT.21:27-ACT.21:29 |
| seize Paul, drag him out of the temple, and shut the doors | bound / contain; law = this holy place | telos: they seize Paul and drag him out of the temple, and immediately the doors are shut; boundedness: the temple; the doors shut; trajectory: ray; reference: undecided | ACT.21:30 |
| seek to kill Paul until the commander runs down with soldiers and the beating stops | bound / contain; law = the commander of the garrison | telos: when they saw the commander and the soldiers, they stopped beating Paul; boundedness: the commander of the garrison with soldiers and centurions; trajectory: undecided; reference: undecided | ACT.21:31-ACT.21:32 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names days of purification and an offering for each but never states the legal contents, animal, or priestly rule of that rite.
- **Counterevidence or residue:** The narrator says they supposed Paul had brought Trophimus into the temple after seeing him in the city, which blocks treating the defilement charge as a narrated fact.
- **Failed scale port:** Temple-door shutting and the garrison halt of beating do not display one containing relation at two distinct scales inside this span.
- **What would falsify or revise the reading:** A statement that Paul did bring Greeks into the temple, or that he reentered after the doors were shut, would revise the inversion-and-expulsion reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul took the men, was purified with them, and entered the temple to announce the expiration of the days of purification, at which time an offering should be made for each of them. | attested | ACT.21:26 | Direct |
| When the seven days were almost ended, the Jews from Asia, seeing him in the temple, stirred up the whole crowd and laid hands on him. | attested | ACT.21:27 | Direct |
| They cried that this is the man who teaches all men everywhere against the people, the law, and this place, and that he also brought Greeks into the temple and has defiled this holy place. | attested | ACT.21:28 | Direct |
| They had previously seen Trophimus the Ephesian with him in the city, whom they supposed that Paul had brought into the temple. | attested | ACT.21:29 | Direct |
| All the city was disturbed; the people ran together, seized Paul, and dragged him out of the temple; and immediately the doors were shut. | attested | ACT.21:30 | Direct |
| As they were seeking to kill him, news came to the commander of the garrison that all Jerusalem was in an uproar. | attested | ACT.21:31 | Direct |
| He immediately took soldiers and centurions and ran down to them; when they saw the commander and the soldiers, they stopped beating Paul. | attested | ACT.21:32 | Direct |
