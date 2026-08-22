---
schemaId: loc.lens-readout.v1
pericopeId: ACT.25:13-ACT.25:19
citation: "Acts 25:13–19"
bookCode: ACT
chapterIds: [ACT.25]
historicalArc:
  genre: "apostolic narrative; Festus briefs King Agrippa on Paul's case during a courtesy visit"
  actors: "King Agrippa, Bernice, Festus, Paul, Felix, the chief priests and the elders of the Jews, the accusers, a certain Jesus named in Festus's report"
  sequence: "After some days King Agrippa and Bernice come to Caesarea to greet Festus; after they have been there many days Festus lays Paul's case before the king; he says Felix left a certain man a prisoner; in Jerusalem the chief priests and elders of the Jews informed Festus, asking for a judgment against that man; Festus answered that it is not the custom of the Romans to deliver any man to destruction before the accused meets the accusers face to face and has opportunity to answer concerning the charge; when they had come together he sat on the judgment seat the next day without delay and commanded the man to be brought in; the accusers stood up and brought no accusation of such things as Festus supposed; they had some questions against him about their own religion and about a certain Jesus who had died, whom Paul affirmed to be alive"
  norms: "Roman custom not to deliver any man to destruction before the accused meets the accusers face to face and has opportunity to answer; Festus sits on the judgment seat and commands the man brought in"
  ending: "The span closes in Festus's report of the questions about their own religion and about Jesus who had died, whom Paul affirmed to be alive; it does not show Agrippa's reply, Paul's defense, or a verdict"
moves:
  - id: M1
    description: "Festus answers the chief priests and elders' request for judgment by stating the Roman custom against delivering any man to destruction before confrontation and defense"
    operator: bound-contain
    roles:
      formBearer: "Paul"
      formServer: "Festus"
      formDissolver: "none named"
      law: "the custom of the Romans not to deliver any man to destruction before the accused meets the accusers face to face and has opportunity to answer"
    discriminators:
      telos: "keep a man from destruction until he meets his accusers and answers the charge"
      boundedness: "Roman custom; face-to-face meeting and opportunity to answer"
      trajectory: "undecided"
      reference: "participation — Festus keeps the Roman custom distinct from the requested judgment against Paul"
    witness: "ACT.25:15-ACT.25:16"
  - id: M2
    description: "Festus sits on the judgment seat the next day and commands the man to be brought in"
    operator: bound-contain
    roles:
      formBearer: "Paul"
      formServer: "Festus"
      formDissolver: "none named"
      law: "the judgment seat and the command to bring the accused in"
    discriminators:
      telos: "convene the hearing Festus had named as required before any delivery to destruction"
      boundedness: "the judgment seat; the next-day sitting without delay"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.25:17"
  - id: M3
    description: "The accusers stand and bring no accusation of the kind Festus supposed, but questions about their own religion and about Jesus who had died, whom Paul affirmed to be alive"
    operator: invert
    roles:
      formBearer: "Paul"
      formServer: "none named"
      formDissolver: "none named"
      law: "the accusations Festus supposed versus questions about their own religion"
    discriminators:
      telos: "questions against Paul about their own religion and about a certain Jesus"
      boundedness: "their own religion; the standing accusers at the hearing"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.25:18-ACT.25:19"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Bernice comes with Agrippa to greet Festus but never speaks, and the count of some days and many days stays a calendar remainder is recorded."
  counterevidence: "Festus says the leaders asked for a judgment, not that they completed a delivery to destruction, and Agrippa never answers in this span."
  failedScalePort: "The hearing-before-destruction custom does not reappear at the scale of Jesus's death and Paul's affirmation of life, so those remain one reported dispute rather than two scales of one relation."
  falsify: "A shown accusation matching what Festus supposed, or a verdict of destruction delivered in this span, would revise the kept-custom and unexpected-questions reading."
confidenceLedger:
  - id: c1
    claim: "King Agrippa and Bernice came to Caesarea to greet Festus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.25:13'}]
    inference: null
  - id: c2
    claim: "Festus laid Paul's case before the king, saying there is a certain man left a prisoner by Felix."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.25:14'}]
    inference: null
  - id: c3
    claim: "The chief priests and the elders of the Jews informed Festus in Jerusalem, asking for a judgment against Paul."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.25:15'}]
    inference: null
  - id: c4
    claim: "Festus answered that it is not the custom of the Romans to deliver any man to destruction before the accused meets the accusers face to face and has opportunity to answer for himself concerning the charge."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.25:16'}]
    inference: null
  - id: c5
    claim: "The next day Festus sat on the judgment seat and commanded the man to be brought in."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.25:17'}]
    inference: null
  - id: c6
    claim: "When the accusers stood up, they brought no accusation against Paul of such things as Festus supposed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.25:18'}]
    inference: null
  - id: c7
    claim: "They had some questions against him about their own religion and about a certain Jesus, who had died, whom Paul affirmed to be alive."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.25:19'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "King Agrippa and Bernice came to Caesarea to greet Festus (Acts 25:13). Festus laid Paul's case before the king, saying there is a certain man left a prisoner by Felix (Acts 25:14). The chief priests and the elders of the Jews informed Festus in Jerusalem, asking for a judgment against Paul (Acts 25:15). Festus answered that it is not the custom of the Romans to deliver any man to destruction before the accused meets the accusers face to face and has opportunity to answer for himself concerning the charge (Acts 25:16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Acts 25:13–19 — Symbolic Lens

**Span:** ACT.25:13–ACT.25:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic narrative; Festus briefs King Agrippa on Paul's case during a courtesy visit

**Actors and stated stakes:** King Agrippa, Bernice, Festus, Paul, Felix, the chief priests and the elders of the Jews, the accusers, a certain Jesus named in Festus's report

**Narrative or argumentative sequence:**

1. After some days King Agrippa and Bernice come to Caesarea to greet Festus.
2. after they have been there many days Festus lays Paul's case before the king.
3. he says Felix left a certain man a prisoner.
4. in Jerusalem the chief priests and elders of the Jews informed Festus, asking for a judgment against that man.
5. Festus answered that it is not the custom of the Romans to deliver any man to destruction before the accused meets the accusers face to face and has opportunity to answer concerning the charge.
6. when they had come together he sat on the judgment seat the next day without delay and commanded the man to be brought in.
7. the accusers stood up and brought no accusation of such things as Festus supposed.
8. they had some questions against him about their own religion and about a certain Jesus who had died, whom Paul affirmed to be alive.

**Explicit norms and causes:** Roman custom not to deliver any man to destruction before the accused meets the accusers face to face and has opportunity to answer; Festus sits on the judgment seat and commands the man brought in

**Ending or unresolved state:** The span closes in Festus's report of the questions about their own religion and about Jesus who had died, whom Paul affirmed to be alive; it does not show Agrippa's reply, Paul's defense, or a verdict

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Festus answers the chief priests and elders' request for judgment by stating the Roman custom against delivering any man to destruction before confrontation and defense | bound / contain; law = the custom of the Romans not to deliver any man to destruction before the accused meets the accusers face to face and has opportunity to answer | telos: keep a man from destruction until he meets his accusers and answers the charge; boundedness: Roman custom; face-to-face meeting and opportunity to answer; trajectory: undecided; reference: participation — Festus keeps the Roman custom distinct from the requested judgment against Paul | ACT.25:15-ACT.25:16 |
| Festus sits on the judgment seat the next day and commands the man to be brought in | bound / contain; law = the judgment seat and the command to bring the accused in | telos: convene the hearing Festus had named as required before any delivery to destruction; boundedness: the judgment seat; the next-day sitting without delay; trajectory: undecided; reference: undecided | ACT.25:17 |
| The accusers stand and bring no accusation of the kind Festus supposed, but questions about their own religion and about Jesus who had died, whom Paul affirmed to be alive | invert; law = the accusations Festus supposed versus questions about their own religion | telos: questions against Paul about their own religion and about a certain Jesus; boundedness: their own religion; the standing accusers at the hearing; trajectory: undecided; reference: undecided | ACT.25:18-ACT.25:19 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Bernice comes with Agrippa to greet Festus but never speaks, and the count of some days and many days stays a calendar remainder is recorded.
- **Counterevidence or residue:** Festus says the leaders asked for a judgment, not that they completed a delivery to destruction, and Agrippa never answers in this span.
- **Failed scale port:** The hearing-before-destruction custom does not reappear at the scale of Jesus's death and Paul's affirmation of life, so those remain one reported dispute rather than two scales of one relation.
- **What would falsify or revise the reading:** A shown accusation matching what Festus supposed, or a verdict of destruction delivered in this span, would revise the kept-custom and unexpected-questions reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| King Agrippa and Bernice came to Caesarea to greet Festus. | attested | ACT.25:13 | Direct |
| Festus laid Paul's case before the king, saying there is a certain man left a prisoner by Felix. | attested | ACT.25:14 | Direct |
| The chief priests and the elders of the Jews informed Festus in Jerusalem, asking for a judgment against Paul. | attested | ACT.25:15 | Direct |
| Festus answered that it is not the custom of the Romans to deliver any man to destruction before the accused meets the accusers face to face and has opportunity to answer for himself concerning the charge. | attested | ACT.25:16 | Direct |
| The next day Festus sat on the judgment seat and commanded the man to be brought in. | attested | ACT.25:17 | Direct |
| When the accusers stood up, they brought no accusation against Paul of such things as Festus supposed. | attested | ACT.25:18 | Direct |
| They had some questions against him about their own religion and about a certain Jesus, who had died, whom Paul affirmed to be alive. | attested | ACT.25:19 | Direct |
