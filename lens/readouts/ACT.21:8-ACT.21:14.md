---
schemaId: loc.lens-readout.v1
pericopeId: ACT.21:8-ACT.21:14
citation: "Acts 21:8–14"
bookCode: ACT
chapterIds: [ACT.21]
historicalArc:
  genre: "First-person Acts travel narrative: a Caesarea house-stay, a prophet's belt-sign, and a dispute over going up to Jerusalem."
  actors: "Paul's companions, Paul, Philip the evangelist, Philip's four virgin daughters, Agabus, people of that place, the Holy Spirit, Jews at Jerusalem, Gentiles, the Lord Jesus, the Lord"
  sequence: "On the next day Paul's companions departed and came to Caesarea, entered the house of Philip the evangelist, who was one of the seven, and stayed with him; this man had four virgin daughters who prophesied; as they stayed many days, a prophet named Agabus came down from Judea; Agabus took Paul's belt, bound his own hands and feet, and said the Holy Spirit says the Jews at Jerusalem shall bind the man who owns this belt and deliver him into the hands of the Gentiles; the companions and those from that place pleaded with Paul not to go up to Jerusalem; Paul asked what they meant by weeping and breaking his heart, and said he was ready not only to be bound but also to die at Jerusalem for the name of the Lord Jesus; when he would not be persuaded they ceased, saying the will of the Lord be done."
  norms: "Agabus speaks under 'Thus says the Holy Spirit'; hearing that word, the company and locals plead that Paul not go up to Jerusalem; Paul names readiness to be bound and to die for the name of the Lord Jesus; they finally name 'the will of the Lord' as what should be done."
  ending: "Paul is not persuaded; they stop pleading and say the will of the Lord be done. The span does not show the going up, the binding at Jerusalem, the delivery to the Gentiles, or any death."
moves:
  - id: M1
    description: "Agabus takes Paul's belt, binds his own hands and feet, and speaks the Holy Spirit's word that the Jews at Jerusalem shall bind the owner and deliver him to the Gentiles"
    operator: bound-contain
    roles:
      formBearer: "Paul as the man who owns the belt"
      formServer: "Agabus"
      formDissolver: "none named"
      law: "Thus says the Holy Spirit"
    discriminators:
      telos: "The sign and word show that the Jews at Jerusalem shall bind the belt's owner and deliver him into the hands of the Gentiles."
      boundedness: "Agabus binds his own hands and feet with Paul's belt; the spoken event is located at Jerusalem."
      trajectory: "ray"
      reference: "participation: Agabus's bound body shows what will befall the man who owns the belt without becoming that man"
    witness: "ACT.21:11"
  - id: M2
    description: "Companions and locals plead with Paul not to go up to Jerusalem; Paul answers that he is ready to be bound and to die there for the name of the Lord Jesus"
    operator: test
    roles:
      formBearer: "Paul"
      formServer: "none named"
      formDissolver: "none named"
      law: "the name of the Lord Jesus"
    discriminators:
      telos: "The plea aims to keep Paul from going up to Jerusalem; Paul's answer aims at being bound or dying there for the name of the Lord Jesus."
      boundedness: "The dispute is held during the stay; Jerusalem is the named place of going up, binding, and dying."
      trajectory: "undecided"
      reference: "participation: Paul states readiness for the name of the Lord Jesus without identifying himself as that name"
    witness: "ACT.21:12-ACT.21:13"
  - id: M3
    description: "When Paul would not be persuaded, the company ceases and says the will of the Lord be done"
    operator: bound-contain
    roles:
      formBearer: "the company with Paul"
      formServer: "the companions who cease"
      formDissolver: "none named"
      law: "the will of the Lord"
    discriminators:
      telos: "They stop persuading and commit what should be done to the will of the Lord."
      boundedness: "Persuasion ceases; the will of the Lord is named as the remaining measure."
      trajectory: "undecided"
      reference: "participation: they refer the outcome to the Lord's will rather than making their plea the last word"
    witness: "ACT.21:14"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The four virgin daughters who prophesied are named but do not speak or act in this span."
  counterevidence: "The Holy Spirit's quoted word states a future binding and delivery and does not command Paul to go or to stay."
  failedScalePort: "The sign-binding on Agabus's body and the spoken binding at Jerusalem are not both completed events here, so the same relation is not shown at two finished scales."
  falsify: "An in-span turn in which Paul is persuaded not to go up, or in which the Spirit's word is restated as a prohibition on going, would revise the test-and-cession reading."
confidenceLedger:
  - id: c1
    claim: "On the next day Paul's companions departed, came to Caesarea, entered the house of Philip the evangelist, who was one of the seven, and stayed with him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:8'}]
    inference: null
  - id: c2
    claim: "Philip had four virgin daughters who prophesied."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:9'}]
    inference: null
  - id: c3
    claim: "As they stayed many days, a prophet named Agabus came down from Judea."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:10'}]
    inference: null
  - id: c4
    claim: "Agabus took Paul's belt, bound his own hands and feet, and said, 'Thus says the Holy Spirit, So shall the Jews at Jerusalem bind the man who owns this belt, and deliver him into the hands of the Gentiles.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:11'}]
    inference: null
  - id: c5
    claim: "Both the companions and those from that place pleaded with Paul not to go up to Jerusalem."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:12'}]
    inference: null
  - id: c6
    claim: "Paul answered that he was ready not only to be bound but also to die at Jerusalem for the name of the Lord Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:13'}]
    inference: null
  - id: c7
    claim: "When Paul would not be persuaded, they ceased, saying, 'The will of the Lord be done.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.21:14'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "On the next day Paul's companions departed, came to Caesarea, entered the house of Philip the evangelist, who was one of the seven, and stayed with him (Acts 21:8). Philip had four virgin daughters who prophesied (Acts 21:9). As they stayed many days, a prophet named Agabus came down from Judea (Acts 21:10). Agabus took Paul's belt, bound his own hands and feet, and said, 'Thus says the Holy Spirit, So shall the Jews at Jerusalem bind the man who owns this belt, and deliver him into the hands of the Gentiles.' (Acts 21:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Acts 21:8–14 — Symbolic Lens

**Span:** ACT.21:8–ACT.21:14  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** First-person Acts travel narrative: a Caesarea house-stay, a prophet's belt-sign, and a dispute over going up to Jerusalem.

**Actors and stated stakes:** Paul's companions, Paul, Philip the evangelist, Philip's four virgin daughters, Agabus, people of that place, the Holy Spirit, Jews at Jerusalem, Gentiles, the Lord Jesus, the Lord

**Narrative or argumentative sequence:**

1. On the next day Paul's companions departed and came to Caesarea, entered the house of Philip the evangelist, who was one of the seven, and stayed with him.
2. this man had four virgin daughters who prophesied.
3. as they stayed many days, a prophet named Agabus came down from Judea.
4. Agabus took Paul's belt, bound his own hands and feet, and said the Holy Spirit says the Jews at Jerusalem shall bind the man who owns this belt and deliver him into the hands of the Gentiles.
5. the companions and those from that place pleaded with Paul not to go up to Jerusalem.
6. Paul asked what they meant by weeping and breaking his heart, and said he was ready not only to be bound but also to die at Jerusalem for the name of the Lord Jesus.
7. when he would not be persuaded they ceased, saying the will of the Lord be done.

**Explicit norms and causes:** Agabus speaks under 'Thus says the Holy Spirit'; hearing that word, the company and locals plead that Paul not go up to Jerusalem; Paul names readiness to be bound and to die for the name of the Lord Jesus; they finally name 'the will of the Lord' as what should be done.

**Ending or unresolved state:** Paul is not persuaded; they stop pleading and say the will of the Lord be done. The span does not show the going up, the binding at Jerusalem, the delivery to the Gentiles, or any death.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Agabus takes Paul's belt, binds his own hands and feet, and speaks the Holy Spirit's word that the Jews at Jerusalem shall bind the owner and deliver him to the Gentiles | bound / contain; law = Thus says the Holy Spirit | telos: The sign and word show that the Jews at Jerusalem shall bind the belt's owner and deliver him into the hands of the Gentiles.; boundedness: Agabus binds his own hands and feet with Paul's belt; the spoken event is located at Jerusalem.; trajectory: ray; reference: participation: Agabus's bound body shows what will befall the man who owns the belt without becoming that man | ACT.21:11 |
| Companions and locals plead with Paul not to go up to Jerusalem; Paul answers that he is ready to be bound and to die there for the name of the Lord Jesus | test; law = the name of the Lord Jesus | telos: The plea aims to keep Paul from going up to Jerusalem; Paul's answer aims at being bound or dying there for the name of the Lord Jesus.; boundedness: The dispute is held during the stay; Jerusalem is the named place of going up, binding, and dying.; trajectory: undecided; reference: participation: Paul states readiness for the name of the Lord Jesus without identifying himself as that name | ACT.21:12-ACT.21:13 |
| When Paul would not be persuaded, the company ceases and says the will of the Lord be done | bound / contain; law = the will of the Lord | telos: They stop persuading and commit what should be done to the will of the Lord.; boundedness: Persuasion ceases; the will of the Lord is named as the remaining measure.; trajectory: undecided; reference: participation: they refer the outcome to the Lord's will rather than making their plea the last word | ACT.21:14 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The four virgin daughters who prophesied are named but do not speak or act in this span.
- **Counterevidence or residue:** The Holy Spirit's quoted word states a future binding and delivery and does not command Paul to go or to stay.
- **Failed scale port:** The sign-binding on Agabus's body and the spoken binding at Jerusalem are not both completed events here, so the same relation is not shown at two finished scales.
- **What would falsify or revise the reading:** An in-span turn in which Paul is persuaded not to go up, or in which the Spirit's word is restated as a prohibition on going, would revise the test-and-cession reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| On the next day Paul's companions departed, came to Caesarea, entered the house of Philip the evangelist, who was one of the seven, and stayed with him. | attested | ACT.21:8 | Direct |
| Philip had four virgin daughters who prophesied. | attested | ACT.21:9 | Direct |
| As they stayed many days, a prophet named Agabus came down from Judea. | attested | ACT.21:10 | Direct |
| Agabus took Paul's belt, bound his own hands and feet, and said, 'Thus says the Holy Spirit, So shall the Jews at Jerusalem bind the man who owns this belt, and deliver him into the hands of the Gentiles.' | attested | ACT.21:11 | Direct |
| Both the companions and those from that place pleaded with Paul not to go up to Jerusalem. | attested | ACT.21:12 | Direct |
| Paul answered that he was ready not only to be bound but also to die at Jerusalem for the name of the Lord Jesus. | attested | ACT.21:13 | Direct |
| When Paul would not be persuaded, they ceased, saying, 'The will of the Lord be done.' | attested | ACT.21:14 | Direct |
