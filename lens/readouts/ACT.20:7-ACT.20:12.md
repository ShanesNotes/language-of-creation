---
schemaId: loc.lens-readout.v1
pericopeId: ACT.20:7-ACT.20:12
citation: "Acts 20:7–12"
bookCode: ACT
chapterIds: [ACT.20]
historicalArc:
  genre: "narrative episode: a first-day gathering of disciples, a midnight speech, a young man's fall from a third-story window, and his being brought in alive"
  actors: "disciples, Paul, Eutychus, those who take him up dead and later bring him in alive"
  sequence: "On the first day of the week the disciples come together to break bread; Paul, ready to depart the next day, speaks and continues his message until midnight; many lamps are in the upper room where they are gathered; Eutychus sits in a window, sinks into a deep sleep, is overcome by sleep, and as Paul continues speaking falls down from the third story and is taken up dead; Paul goes down, falls on him, embraces him, and says not to trouble themselves, for his life is in him; Paul comes up, breaks bread and eats, talks a long while even till daybreak, and departs; they bring the young man in alive and are not little comforted"
  norms: "The disciples came together to break bread; Paul was ready to depart the next day; sleep overcame Eutychus as Paul continued speaking; Paul told them not to trouble themselves, for his life is in him"
  ending: "Paul departs at daybreak after breaking bread, eating, and talking; they bring the young man in alive and are not little comforted; the span does not show Eutychus speaking or any scene after they bring him in"
moves:
  - id: M1
    description: "Disciples gather to break bread while Paul speaks until midnight in the upper room"
    operator: bound-contain
    roles:
      formBearer: "the gathered disciples"
      formServer: "Paul"
      formDissolver: "none named"
      law: "the disciples came together to break bread"
    discriminators:
      telos: "they came together to break bread; Paul, ready to depart the next day, speaks to them"
      boundedness: "the upper room; the first day of the week; the message continued until midnight"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.20:7-ACT.20:8"
  - id: M2
    description: "Eutychus sinks into sleep at the window, falls from the third story, and is taken up dead"
    operator: descend-return
    roles:
      formBearer: "Eutychus"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "he fell down from the third story and was taken up dead"
      boundedness: "a window on the third story during Paul's continued speaking"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.20:9"
  - id: M3
    description: "Paul goes down, falls on Eutychus, embraces him, and says his life is in him"
    operator: bound-contain
    roles:
      formBearer: "Eutychus"
      formServer: "Paul"
      formDissolver: "none named"
      law: "his life is in him"
    discriminators:
      telos: "Do not trouble yourselves, for his life is in him"
      boundedness: "Paul's embrace; life said to be in him"
      trajectory: "undecided"
      reference: "participation"
    witness: "ACT.20:10"
  - id: M4
    description: "Paul comes up, breaks bread, talks till daybreak, and departs; they bring the young man in alive"
    operator: descend-return
    roles:
      formBearer: "Eutychus"
      formServer: "Paul; those who bring him in"
      formDissolver: "none named"
      law: "they brought the young man in alive"
    discriminators:
      telos: "they brought the young man in alive and were not little comforted"
      boundedness: "he had come up; talked even till daybreak; they brought the young man in"
      trajectory: "loop"
      reference: "participation"
    witness: "ACT.20:11-ACT.20:12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The many lamps, the first day of the week, midnight, and daybreak are named clock-and-setting facts the operators do not convert."
  counterevidence: "They take Eutychus up dead in the same span that Paul says his life is in him and they later bring him in alive."
  failedScalePort: "Treating his life is in him and they brought the young man in as one relation at two scales overreads a shared English preposition."
  falsify: "If the young man remained dead after the embrace, or if Paul never came up, the return reading would fail."
confidenceLedger:
  - id: c1
    claim: "On the first day of the week the disciples came together to break bread, and Paul continued his message until midnight."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.20:7'}]
    inference: null
  - id: c2
    claim: "There were many lamps in the upper room where they were gathered together."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.20:8'}]
    inference: null
  - id: c3
    claim: "Eutychus sat in a window, was overcome by sleep, fell down from the third story, and was taken up dead."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.20:9'}]
    inference: null
  - id: c4
    claim: "Paul went down, fell on him, and embracing him said not to trouble themselves, for his life is in him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.20:10'}]
    inference: null
  - id: c5
    claim: "When Paul had come up, he had broken bread and eaten, talked a long while even till daybreak, and departed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.20:11'}]
    inference: null
  - id: c6
    claim: "They brought the young man in alive, and they were not little comforted."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.20:12'}]
    inference: null
  - id: c9
    claim: "Eutychus fell from the third story and was taken up dead, and they brought the same young man in alive."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.20:9'}, {grade: OSB, ref: 'ACT.20:12'}]
    inference: "20:9 names the fall and being taken up dead; 20:12 they brought the young man in alive."
textDefects:
  []
projection:
  status: approved
  note: "Eutychus fell from the third story and was taken up dead, and they brought the same young man in alive. On the first day of the week the disciples came together to break bread, and Paul continued his message until midnight (Acts 20:7). There were many lamps in the upper room where they were gathered together (Acts 20:8). Eutychus sat in a window, was overcome by sleep, fell down from the third story, and was taken up dead (Acts 20:9). Paul went down, fell on him, and embracing him said not to trouble themselves, for his life is in him (Acts 20:10)."
  claimIds: [c1, c2, c3, c4, c5, c6, c9]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c9]
---

# Acts 20:7–12 — Symbolic Lens

**Span:** ACT.20:7–ACT.20:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** narrative episode: a first-day gathering of disciples, a midnight speech, a young man's fall from a third-story window, and his being brought in alive

**Actors and stated stakes:** disciples, Paul, Eutychus, those who take him up dead and later bring him in alive

**Narrative or argumentative sequence:**

1. On the first day of the week the disciples come together to break bread.
2. Paul, ready to depart the next day, speaks and continues his message until midnight.
3. many lamps are in the upper room where they are gathered.
4. Eutychus sits in a window, sinks into a deep sleep, is overcome by sleep, and as Paul continues speaking falls down from the third story and is taken up dead.
5. Paul goes down, falls on him, embraces him, and says not to trouble themselves, for his life is in him.
6. Paul comes up, breaks bread and eats, talks a long while even till daybreak, and departs.
7. they bring the young man in alive and are not little comforted.

**Explicit norms and causes:** The disciples came together to break bread; Paul was ready to depart the next day; sleep overcame Eutychus as Paul continued speaking; Paul told them not to trouble themselves, for his life is in him

**Ending or unresolved state:** Paul departs at daybreak after breaking bread, eating, and talking; they bring the young man in alive and are not little comforted; the span does not show Eutychus speaking or any scene after they bring him in

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Disciples gather to break bread while Paul speaks until midnight in the upper room | bound / contain; law = the disciples came together to break bread | telos: they came together to break bread; Paul, ready to depart the next day, speaks to them; boundedness: the upper room; the first day of the week; the message continued until midnight; trajectory: undecided; reference: participation | ACT.20:7-ACT.20:8 |
| Eutychus sinks into sleep at the window, falls from the third story, and is taken up dead | descend / return; law = none named | telos: he fell down from the third story and was taken up dead; boundedness: a window on the third story during Paul's continued speaking; trajectory: ray; reference: undecided | ACT.20:9 |
| Paul goes down, falls on Eutychus, embraces him, and says his life is in him | bound / contain; law = his life is in him | telos: Do not trouble yourselves, for his life is in him; boundedness: Paul's embrace; life said to be in him; trajectory: undecided; reference: participation | ACT.20:10 |
| Paul comes up, breaks bread, talks till daybreak, and departs; they bring the young man in alive | descend / return; law = they brought the young man in alive | telos: they brought the young man in alive and were not little comforted; boundedness: he had come up; talked even till daybreak; they brought the young man in; trajectory: loop; reference: participation | ACT.20:11-ACT.20:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The many lamps, the first day of the week, midnight, and daybreak are named clock-and-setting facts the operators do not convert.
- **Counterevidence or residue:** They take Eutychus up dead in the same span that Paul says his life is in him and they later bring him in alive.
- **Failed scale port:** Treating his life is in him and they brought the young man in as one relation at two scales overreads a shared English preposition.
- **What would falsify or revise the reading:** If the young man remained dead after the embrace, or if Paul never came up, the return reading would fail.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| On the first day of the week the disciples came together to break bread, and Paul continued his message until midnight. | attested | ACT.20:7 | Direct |
| There were many lamps in the upper room where they were gathered together. | attested | ACT.20:8 | Direct |
| Eutychus sat in a window, was overcome by sleep, fell down from the third story, and was taken up dead. | attested | ACT.20:9 | Direct |
| Paul went down, fell on him, and embracing him said not to trouble themselves, for his life is in him. | attested | ACT.20:10 | Direct |
| When Paul had come up, he had broken bread and eaten, talked a long while even till daybreak, and departed. | attested | ACT.20:11 | Direct |
| They brought the young man in alive, and they were not little comforted. | attested | ACT.20:12 | Direct |
| Eutychus fell from the third story and was taken up dead, and they brought the same young man in alive. | derived | ACT.20:9, ACT.20:12 | 20:9 names the fall and being taken up dead; 20:12 they brought the young man in alive. |
