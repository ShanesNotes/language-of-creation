---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.7:1-2CO.7:10
citation: "2 Corinthians 7:1–10"
bookCode: 2CO
chapterIds: [2CO.7]
historicalArc:
  genre: "Pauline epistle: a holiness appeal, a plea for open hearts, then a report of Macedonia distress, Titus’s coming, and sorrow after a letter"
  actors: "Paul (I/we), the Corinthian addressees (beloved/you), God, Titus"
  sequence: "Paul exhorts the beloved, who have promises, to cleanse themselves from all filthiness of the flesh and spirit, perfecting holiness in the fear of God; he tells them to open their hearts to him and his companions, who have wronged, corrupted, and cheated no one; he says this is not to condemn, because they are in their hearts to die together and to live together; he names great boldness of speech and boasting on their behalf, being filled with comfort and exceedingly joyful in all their tribulation; when they came to Macedonia their bodies had no rest, they were troubled on every side, with conflicts outside and fears inside; God, who comforts the downcast, comforted them by the coming of Titus; Titus also brought the consolation with which he was comforted in them, telling of their earnest desire, mourning, and zeal for Paul, so that Paul rejoiced even more; Paul made them sorry with his letter and does not regret it, though he did regret it, perceiving that the same epistle made them sorry only for a while; he now rejoices not that they were made sorry but that the sorrow led to repentance, they being made sorry in a godly manner so they might suffer loss from him in nothing; godly sorrow produces repentance leading to salvation, not to be regretted, but the sorrow of the world produces death"
  norms: "Cleanse from all filthiness of the flesh and spirit; perfect holiness in the fear of God; wrong, corrupt, and cheat no one; do not say this to condemn; be made sorry in a godly manner; godly sorrow produces repentance leading to salvation, not to be regretted; the sorrow of the world produces death"
  ending: "The span closes by contrasting godly sorrow, which produces repentance leading to salvation not to be regretted, with the sorrow of the world, which produces death. It does not quote the promises or the prior letter, and it does not show later fruit of that salvation."
moves:
  - id: M1
    description: "Enter unrest in Macedonia with no bodily rest, conflicts outside and fears inside, then receive comfort from God by Titus’s coming and by the addressees’ desire, mourning, and zeal"
    operator: descend-return
    roles:
      formBearer: "Paul and companions (downcast bodies)"
      formServer: "God, who comforts the downcast, by the coming of Titus"
      formDissolver: "none named"
      law: "God, who comforts the downcast"
    discriminators:
      telos: "God comforts the downcast; consolation and increased joy"
      boundedness: "Macedonia as the place of unrest; Titus’s coming as the means of comfort"
      trajectory: "loop"
      reference: "participation"
    witness: "2CO.7:5-2CO.7:7"
  - id: M2
    description: "Make the addressees sorry with a letter for a while, so that godly sorrow leads to repentance rather than loss or death"
    operator: test
    roles:
      formBearer: "the Corinthian addressees"
      formServer: "Paul, by the letter that made them sorry"
      formDissolver: "none named"
      law: "godly sorrow produces repentance leading to salvation; the sorrow of the world produces death"
    discriminators:
      telos: "sorrow led to repentance, that they might suffer loss from us in nothing; repentance leading to salvation"
      boundedness: "the sorrow lasts only for a while and is in a godly manner; the letter is the instrument"
      trajectory: "loop"
      reference: "participation"
    witness: "2CO.7:8-2CO.7:10"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not quote the promises named in 7:1 or the wording of the prior letter, and it does not name the Macedonia conflicts or the inner fears."
  counterevidence: "Paul both regretted and does not regret the letter, so the sorrow is not valued one way until he names repentance as its fruit, and he already claims comfort and joy in tribulation before he narrates Titus’s arrival."
  failedScalePort: "Cleansing of flesh and spirit, bodily unrest in Macedonia, and communal sorrow after a letter do not show one relation at two scales."
  falsify: "A report that the letter’s sorrow remained without repentance, or that godly sorrow produced death, would revise the test reading of verses 8 through 10."
confidenceLedger:
  - id: c1
    claim: "Paul, addressing the beloved as having these promises, calls them to cleanse themselves from all filthiness of the flesh and spirit, perfecting holiness in the fear of God."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:1'}]
    inference: null
  - id: c2
    claim: "Paul tells them to open their hearts to him and his companions, who have wronged no one, corrupted no one, and cheated no one."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:2'}]
    inference: null
  - id: c3
    claim: "Paul says he does not say this to condemn, for they are in their hearts to die together and to live together."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:3'}]
    inference: null
  - id: c4
    claim: "Paul names great boldness of speech toward them and great boasting on their behalf, and says he is filled with comfort and exceedingly joyful in all their tribulation."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:4'}]
    inference: null
  - id: c5
    claim: "When they came to Macedonia, their bodies had no rest; they were troubled on every side, with conflicts outside and fears inside."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:5'}]
    inference: null
  - id: c6
    claim: "God, who comforts the downcast, comforted them by the coming of Titus."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:6'}]
    inference: null
  - id: c7
    claim: "Titus told of their earnest desire, mourning, and zeal for Paul, and by the consolation with which he was comforted in them Paul rejoiced even more."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:7'}]
    inference: null
  - id: c8
    claim: "Paul made them sorry with his letter and does not regret it, though he did regret it; the same epistle made them sorry only for a while."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:8'}]
    inference: null
  - id: c9
    claim: "Paul rejoices not that they were made sorry, but that their sorrow led to repentance; they were made sorry in a godly manner, that they might suffer loss from him in nothing."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:9'}]
    inference: null
  - id: c10
    claim: "Godly sorrow produces repentance leading to salvation, not to be regretted; the sorrow of the world produces death."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:10'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Paul, addressing the beloved as having these promises, calls them to cleanse themselves from all filthiness of the flesh and spirit, perfecting holiness in the fear of God (2 Corinthians 7:1). Paul tells them to open their hearts to him and his companions, who have wronged no one, corrupted no one, and cheated no one (2 Corinthians 7:2). Paul says he does not say this to condemn, for they are in their hearts to die together and to live together (2 Corinthians 7:3). God, who comforts the downcast, comforted them by the coming of Titus (2 Corinthians 7:6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 7:1–10 — Symbolic Lens

**Span:** 2CO.7:1–2CO.7:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline epistle: a holiness appeal, a plea for open hearts, then a report of Macedonia distress, Titus’s coming, and sorrow after a letter

**Actors and stated stakes:** Paul (I/we), the Corinthian addressees (beloved/you), God, Titus

**Narrative or argumentative sequence:**

1. Paul exhorts the beloved, who have promises, to cleanse themselves from all filthiness of the flesh and spirit, perfecting holiness in the fear of God.
2. he tells them to open their hearts to him and his companions, who have wronged, corrupted, and cheated no one.
3. he says this is not to condemn, because they are in their hearts to die together and to live together.
4. he names great boldness of speech and boasting on their behalf, being filled with comfort and exceedingly joyful in all their tribulation.
5. when they came to Macedonia their bodies had no rest, they were troubled on every side, with conflicts outside and fears inside.
6. God, who comforts the downcast, comforted them by the coming of Titus.
7. Titus also brought the consolation with which he was comforted in them, telling of their earnest desire, mourning, and zeal for Paul, so that Paul rejoiced even more.
8. Paul made them sorry with his letter and does not regret it, though he did regret it, perceiving that the same epistle made them sorry only for a while.
9. he now rejoices not that they were made sorry but that the sorrow led to repentance, they being made sorry in a godly manner so they might suffer loss from him in nothing.
10. godly sorrow produces repentance leading to salvation, not to be regretted, but the sorrow of the world produces death.

**Explicit norms and causes:** Cleanse from all filthiness of the flesh and spirit; perfect holiness in the fear of God; wrong, corrupt, and cheat no one; do not say this to condemn; be made sorry in a godly manner; godly sorrow produces repentance leading to salvation, not to be regretted; the sorrow of the world produces death

**Ending or unresolved state:** The span closes by contrasting godly sorrow, which produces repentance leading to salvation not to be regretted, with the sorrow of the world, which produces death. It does not quote the promises or the prior letter, and it does not show later fruit of that salvation.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Enter unrest in Macedonia with no bodily rest, conflicts outside and fears inside, then receive comfort from God by Titus’s coming and by the addressees’ desire, mourning, and zeal | descend / return; law = God, who comforts the downcast | telos: God comforts the downcast; consolation and increased joy; boundedness: Macedonia as the place of unrest; Titus’s coming as the means of comfort; trajectory: loop; reference: participation | 2CO.7:5-2CO.7:7 |
| Make the addressees sorry with a letter for a while, so that godly sorrow leads to repentance rather than loss or death | test; law = godly sorrow produces repentance leading to salvation; the sorrow of the world produces death | telos: sorrow led to repentance, that they might suffer loss from us in nothing; repentance leading to salvation; boundedness: the sorrow lasts only for a while and is in a godly manner; the letter is the instrument; trajectory: loop; reference: participation | 2CO.7:8-2CO.7:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not quote the promises named in 7:1 or the wording of the prior letter, and it does not name the Macedonia conflicts or the inner fears.
- **Counterevidence or residue:** Paul both regretted and does not regret the letter, so the sorrow is not valued one way until he names repentance as its fruit, and he already claims comfort and joy in tribulation before he narrates Titus’s arrival.
- **Failed scale port:** Cleansing of flesh and spirit, bodily unrest in Macedonia, and communal sorrow after a letter do not show one relation at two scales.
- **What would falsify or revise the reading:** A report that the letter’s sorrow remained without repentance, or that godly sorrow produced death, would revise the test reading of verses 8 through 10.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul, addressing the beloved as having these promises, calls them to cleanse themselves from all filthiness of the flesh and spirit, perfecting holiness in the fear of God. | attested | 2CO.7:1 | Direct |
| Paul tells them to open their hearts to him and his companions, who have wronged no one, corrupted no one, and cheated no one. | attested | 2CO.7:2 | Direct |
| Paul says he does not say this to condemn, for they are in their hearts to die together and to live together. | attested | 2CO.7:3 | Direct |
| Paul names great boldness of speech toward them and great boasting on their behalf, and says he is filled with comfort and exceedingly joyful in all their tribulation. | attested | 2CO.7:4 | Direct |
| When they came to Macedonia, their bodies had no rest; they were troubled on every side, with conflicts outside and fears inside. | attested | 2CO.7:5 | Direct |
| God, who comforts the downcast, comforted them by the coming of Titus. | attested | 2CO.7:6 | Direct |
| Titus told of their earnest desire, mourning, and zeal for Paul, and by the consolation with which he was comforted in them Paul rejoiced even more. | attested | 2CO.7:7 | Direct |
| Paul made them sorry with his letter and does not regret it, though he did regret it; the same epistle made them sorry only for a while. | attested | 2CO.7:8 | Direct |
| Paul rejoices not that they were made sorry, but that their sorrow led to repentance; they were made sorry in a godly manner, that they might suffer loss from him in nothing. | attested | 2CO.7:9 | Direct |
| Godly sorrow produces repentance leading to salvation, not to be regretted; the sorrow of the world produces death. | attested | 2CO.7:10 | Direct |
