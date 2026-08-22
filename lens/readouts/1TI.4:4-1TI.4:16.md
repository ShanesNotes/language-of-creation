---
schemaId: loc.lens-readout.v1
pericopeId: 1TI.4:4-1TI.4:16
citation: "1 Timothy 4:4–16"
bookCode: 1TI
chapterIds: [1TI.4]
historicalArc:
  genre: "Pastoral epistle charge to an addressee on receiving creatures, rejecting fables, personal example, the gift, and continuance in doctrine"
  actors: "God, Jesus Christ, the addressee (you), the writer (I/we), the brethren, the believers, the eldership, those who hear, all men, those who believe"
  sequence: "Every creature of God is good, and nothing is to be refused if received with thanksgiving; it is sanctified by the word of God and prayer; if the addressee instructs the brethren in these things he will be a good minister of Jesus Christ, nourished in the words of faith and of the good doctrine he has carefully followed; he is to reject profane and old wives' fables and exercise himself toward godliness; bodily exercise profits a little, but godliness is profitable for all things, having promise of the life that now is and of that which is to come; this is a faithful saying and worthy of all acceptance; they labor and suffer reproach because they trust in the living God, who is the Savior of all men, especially of those who believe; these things are to be commanded and taught; no one is to despise the addressee's youth, but he is to be an example to the believers in word, conduct, love, spirit, faith, and purity; until the writer comes he is to give attention to reading, exhortation, and doctrine; he is not to neglect the gift in him, given by prophecy with the laying on of the hands of the eldership; he is to meditate on these things and give himself entirely to them so that his progress may be evident to all; he is to take heed to himself and to the doctrine and continue in them, for in doing this he will save both himself and those who hear him"
  norms: "Receive every creature with thanksgiving and do not refuse it; instruct the brethren; reject profane and old wives' fables; exercise toward godliness; command and teach these things; let no one despise the addressee's youth; be an example in word, conduct, love, spirit, faith, and purity; give attention to reading, exhortation, and doctrine; do not neglect the gift; meditate and give yourself entirely; take heed to yourself and to the doctrine and continue in them. Named cause: they labor and suffer reproach because they trust in the living God. Named standard: a faithful saying worthy of all acceptance; godliness profitable for all things with promise of present and coming life."
  ending: "The span closes with the promise that taking heed to himself and to the doctrine and continuing in them will save the addressee and those who hear him. It does not show the writer's arrival, whether the gift is used, or the hearers actually saved."
moves:
  - id: M1
    description: "receive every creature as good under thanksgiving; word and prayer sanctify it"
    operator: bound-contain
    roles:
      formBearer: "every creature of God"
      formServer: "thanksgiving, the word of God and prayer"
      formDissolver: "none named"
      law: "nothing is to be refused if it is received with thanksgiving; it is sanctified by the word of God and prayer"
    discriminators:
      telos: "every creature of God is good; it is sanctified by the word of God and prayer"
      boundedness: "received with thanksgiving; sanctified by the word of God and prayer"
      trajectory: "undecided"
      reference: "participation"
    witness: "1TI.4:4-1TI.4:5"
  - id: M2
    description: "instruct the brethren, reject fables, exercise toward godliness, and labor under trust in the living God"
    operator: bound-contain
    roles:
      formBearer: "the addressee as minister; the good doctrine"
      formServer: "the addressee instructing and exercising toward godliness"
      formDissolver: "profane and old wives' fables"
      law: "good doctrine carefully followed; godliness is profitable for all things, having promise of the life that now is and of that which is to come"
    discriminators:
      telos: "a good minister of Jesus Christ; godliness profitable for all things"
      boundedness: "reject profane and old wives' fables; good doctrine carefully followed; Savior of all men, especially of those who believe"
      trajectory: "undecided"
      reference: "participation"
    witness: "1TI.4:6-1TI.4:10"
  - id: M3
    description: "command and teach these things; be an example so youth is not despised"
    operator: bound-contain
    roles:
      formBearer: "the addressee among the believers"
      formServer: "the addressee's word, conduct, love, spirit, faith, and purity"
      formDissolver: "none named"
      law: "be an example to the believers in word, in conduct, in love, in spirit, in faith, in purity"
    discriminators:
      telos: "be an example to the believers"
      boundedness: "these things command and teach; the sixfold example list"
      trajectory: "undecided"
      reference: "participation"
    witness: "1TI.4:11-1TI.4:12"
  - id: M4
    description: "attend to reading, exhortation, and doctrine; keep the gift; take heed and continue so as to save himself and his hearers"
    operator: bound-contain
    roles:
      formBearer: "the gift in the addressee; the addressee and the doctrine"
      formServer: "the addressee attending, meditating, and continuing; prophecy and the eldership's hands"
      formDissolver: "neglect of the gift"
      law: "do not neglect the gift; take heed to yourself and to the doctrine; continue in them"
    discriminators:
      telos: "your progress may be evident to all; you will save both yourself and those who hear you"
      boundedness: "till I come; the gift given by prophecy with the laying on of the hands of the eldership; take heed to yourself and to the doctrine"
      trajectory: "undecided"
      reference: "participation"
    witness: "1TI.4:13-1TI.4:16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span opens with For, so the prior reason for calling every creature good is not given in this file."
  counterevidence: "Bodily exercise still profits a little, so the godliness contrast does not reverse the body into harm."
  failedScalePort: "Present life and coming life are two times of one godliness-promise, not a demonstrated relation at two scales."
  falsify: "A scene in this span where thanksgiving-reception is condemned, the gift can be neglected without cost, or example fails to answer despised youth would revise the bound-contain reading."
confidenceLedger:
  - id: c1
    claim: "Every creature of God is good, and nothing is to be refused if it is received with thanksgiving."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:4'}]
    inference: null
  - id: c2
    claim: "It is sanctified by the word of God and prayer."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:5'}]
    inference: null
  - id: c3
    claim: "If the addressee instructs the brethren in these things, he will be a good minister of Jesus Christ, nourished in the words of faith and of the good doctrine which he has carefully followed."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:6'}]
    inference: null
  - id: c4
    claim: "The addressee is told to reject profane and old wives' fables and exercise himself toward godliness."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:7'}]
    inference: null
  - id: c5
    claim: "Bodily exercise profits a little, but godliness is profitable for all things, having promise of the life that now is and of that which is to come."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:8'}]
    inference: null
  - id: c6
    claim: "They labor and suffer reproach because they trust in the living God, who is the Savior of all men, especially of those who believe."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:10'}]
    inference: null
  - id: c7
    claim: "The addressee is told to let no one despise his youth but be an example to the believers in word, conduct, love, spirit, faith, and purity."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:12'}]
    inference: null
  - id: c8
    claim: "The gift in him was given by prophecy with the laying on of the hands of the eldership and is not to be neglected."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:14'}]
    inference: null
  - id: c9
    claim: "Taking heed to himself and to the doctrine and continuing in them will save both himself and those who hear him."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:16'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Every creature of God is good, and nothing is to be refused if it is received with thanksgiving (1 Timothy 4:4). It is sanctified by the word of God and prayer (1 Timothy 4:5). If the addressee instructs the brethren in these things, he will be a good minister of Jesus Christ, nourished in the words of faith and of the good doctrine which he has carefully followed (1 Timothy 4:6). The addressee is told to reject profane and old wives' fables and exercise himself toward godliness (1 Timothy 4:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 Timothy 4:4–16 — Symbolic Lens

**Span:** 1TI.4:4–1TI.4:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pastoral epistle charge to an addressee on receiving creatures, rejecting fables, personal example, the gift, and continuance in doctrine

**Actors and stated stakes:** God, Jesus Christ, the addressee (you), the writer (I/we), the brethren, the believers, the eldership, those who hear, all men, those who believe

**Narrative or argumentative sequence:**

1. Every creature of God is good, and nothing is to be refused if received with thanksgiving.
2. it is sanctified by the word of God and prayer.
3. if the addressee instructs the brethren in these things he will be a good minister of Jesus Christ, nourished in the words of faith and of the good doctrine he has carefully followed.
4. he is to reject profane and old wives' fables and exercise himself toward godliness.
5. bodily exercise profits a little, but godliness is profitable for all things, having promise of the life that now is and of that which is to come.
6. this is a faithful saying and worthy of all acceptance.
7. they labor and suffer reproach because they trust in the living God, who is the Savior of all men, especially of those who believe.
8. these things are to be commanded and taught.
9. no one is to despise the addressee's youth, but he is to be an example to the believers in word, conduct, love, spirit, faith, and purity.
10. until the writer comes he is to give attention to reading, exhortation, and doctrine.
11. he is not to neglect the gift in him, given by prophecy with the laying on of the hands of the eldership.
12. he is to meditate on these things and give himself entirely to them so that his progress may be evident to all.
13. he is to take heed to himself and to the doctrine and continue in them, for in doing this he will save both himself and those who hear him.

**Explicit norms and causes:** Receive every creature with thanksgiving and do not refuse it; instruct the brethren; reject profane and old wives' fables; exercise toward godliness; command and teach these things; let no one despise the addressee's youth; be an example in word, conduct, love, spirit, faith, and purity; give attention to reading, exhortation, and doctrine; do not neglect the gift; meditate and give yourself entirely; take heed to yourself and to the doctrine and continue in them. Named cause: they labor and suffer reproach because they trust in the living God. Named standard: a faithful saying worthy of all acceptance; godliness profitable for all things with promise of present and coming life.

**Ending or unresolved state:** The span closes with the promise that taking heed to himself and to the doctrine and continuing in them will save the addressee and those who hear him. It does not show the writer's arrival, whether the gift is used, or the hearers actually saved.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| receive every creature as good under thanksgiving; word and prayer sanctify it | bound / contain; law = nothing is to be refused if it is received with thanksgiving; it is sanctified by the word of God and prayer | telos: every creature of God is good; it is sanctified by the word of God and prayer; boundedness: received with thanksgiving; sanctified by the word of God and prayer; trajectory: undecided; reference: participation | 1TI.4:4-1TI.4:5 |
| instruct the brethren, reject fables, exercise toward godliness, and labor under trust in the living God | bound / contain; law = good doctrine carefully followed; godliness is profitable for all things, having promise of the life that now is and of that which is to come | telos: a good minister of Jesus Christ; godliness profitable for all things; boundedness: reject profane and old wives' fables; good doctrine carefully followed; Savior of all men, especially of those who believe; trajectory: undecided; reference: participation | 1TI.4:6-1TI.4:10 |
| command and teach these things; be an example so youth is not despised | bound / contain; law = be an example to the believers in word, in conduct, in love, in spirit, in faith, in purity | telos: be an example to the believers; boundedness: these things command and teach; the sixfold example list; trajectory: undecided; reference: participation | 1TI.4:11-1TI.4:12 |
| attend to reading, exhortation, and doctrine; keep the gift; take heed and continue so as to save himself and his hearers | bound / contain; law = do not neglect the gift; take heed to yourself and to the doctrine; continue in them | telos: your progress may be evident to all; you will save both yourself and those who hear you; boundedness: till I come; the gift given by prophecy with the laying on of the hands of the eldership; take heed to yourself and to the doctrine; trajectory: undecided; reference: participation | 1TI.4:13-1TI.4:16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span opens with For, so the prior reason for calling every creature good is not given in this file.
- **Counterevidence or residue:** Bodily exercise still profits a little, so the godliness contrast does not reverse the body into harm.
- **Failed scale port:** Present life and coming life are two times of one godliness-promise, not a demonstrated relation at two scales.
- **What would falsify or revise the reading:** A scene in this span where thanksgiving-reception is condemned, the gift can be neglected without cost, or example fails to answer despised youth would revise the bound-contain reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Every creature of God is good, and nothing is to be refused if it is received with thanksgiving. | attested | 1TI.4:4 | Direct |
| It is sanctified by the word of God and prayer. | attested | 1TI.4:5 | Direct |
| If the addressee instructs the brethren in these things, he will be a good minister of Jesus Christ, nourished in the words of faith and of the good doctrine which he has carefully followed. | attested | 1TI.4:6 | Direct |
| The addressee is told to reject profane and old wives' fables and exercise himself toward godliness. | attested | 1TI.4:7 | Direct |
| Bodily exercise profits a little, but godliness is profitable for all things, having promise of the life that now is and of that which is to come. | attested | 1TI.4:8 | Direct |
| They labor and suffer reproach because they trust in the living God, who is the Savior of all men, especially of those who believe. | attested | 1TI.4:10 | Direct |
| The addressee is told to let no one despise his youth but be an example to the believers in word, conduct, love, spirit, faith, and purity. | attested | 1TI.4:12 | Direct |
| The gift in him was given by prophecy with the laying on of the hands of the eldership and is not to be neglected. | attested | 1TI.4:14 | Direct |
| Taking heed to himself and to the doctrine and continuing in them will save both himself and those who hear him. | attested | 1TI.4:16 | Direct |
