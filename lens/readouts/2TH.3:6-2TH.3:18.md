---
schemaId: loc.lens-readout.v1
pericopeId: 2TH.3:6-2TH.3:18
citation: "2 Thessalonians 3:6–18"
bookCode: 2TH
chapterIds: [2TH.3]
historicalArc:
  genre: "epistle close: apostolic command against idle disorder, labor-example, limited non-company, signed blessing"
  actors: "the senders (we), Paul, the brethren addressed, every brother who walks disorderly, idle busybodies among them, our Lord Jesus Christ, the Lord of peace"
  sequence: "the senders command the brethren, in the name of our Lord Jesus Christ, to withdraw from every brother who walks disorderly and not according to the tradition received from them; they remind the addressees they know how they ought to follow the senders, who were not disorderly among them; the senders did not eat anyone's bread free of charge, but worked with labor and toil night and day, that they might not be a burden; they did this not from lack of authority but to make themselves an example to follow; they recall their earlier command: if anyone will not work, neither shall he eat; they hear that some walk among the addressees in a disorderly manner, not working at all, but busybodies; they command and exhort such people through our Lord Jesus Christ to work in quietness and eat their own bread; they tell the brethren not to grow weary in doing good; if anyone does not obey their word in this epistle, the addressees are to note that person and not keep company with him, that he may be ashamed; yet they are not to count him as an enemy, but to admonish him as a brother; they ask that the Lord of peace Himself give peace always in every way, and that the Lord be with them all; Paul marks the salutation with his own hand as a sign in every epistle; they close with the grace of our Lord Jesus Christ with them all, Amen"
  norms: "withdraw from the brother who walks disorderly and not according to the tradition received from the senders; follow the senders' example; the senders have authority; if anyone will not work, neither shall he eat; such idle people are to work in quietness and eat their own bread; brethren are not to grow weary in doing good; note the one who disobeys this epistle and do not keep company with him, that he may be ashamed; do not count him as an enemy, but admonish him as a brother"
  ending: "the span closes with a peace blessing, Paul's handwritten salutation named as a sign in every epistle, and a grace blessing; it does not show whether the idle obey, whether company is withheld, or whether shame changes anyone"
moves:
  - id: M1
    description: "command the brethren to withdraw from every brother who walks disorderly, not according to the received tradition"
    operator: bound-contain
    roles:
      formBearer: "the brethren commanded to keep the received tradition"
      formServer: "we who command in the name of our Lord Jesus Christ"
      formDissolver: "every brother who walks disorderly and not according to the tradition"
      law: "the tradition received from us, commanded in the name of our Lord Jesus Christ"
    discriminators:
      telos: "withdraw from every brother who walks disorderly and not according to the tradition"
      boundedness: "command in the name of our Lord Jesus Christ; the tradition received from us"
      trajectory: "undecided"
      reference: "participation"
    witness: "2TH.3:6"
  - id: M2
    description: "exhibit night-and-day labor without free bread as an example, and restate that whoever will not work shall not eat"
    operator: bound-contain
    roles:
      formBearer: "the addressees who ought to follow the senders"
      formServer: "we who worked with labor and toil night and day"
      formDissolver: "none named"
      law: "how you ought to follow us; if anyone will not work, neither shall he eat"
    discriminators:
      telos: "make ourselves an example of how you should follow us; that we might not be a burden to any of you"
      boundedness: "among you; night and day; authority held but not used to eat bread free of charge"
      trajectory: "undecided"
      reference: "participation"
    witness: "2TH.3:7-2TH.3:10"
  - id: M3
    description: "report that some among the addressees walk disorderly, not working at all, but busybodies"
    operator: transgress
    roles:
      formBearer: "the addressees among whom these people walk"
      formServer: "none named"
      formDissolver: "some who walk in a disorderly manner, not working at all, but busybodies"
      law: "if anyone will not work, neither shall he eat; the tradition of orderly walk"
    discriminators:
      telos: "walk among you in a disorderly manner, not working at all, but are busybodies"
      boundedness: "among you, outside the work command"
      trajectory: "ray"
      reference: "undecided"
    witness: "2TH.3:11"
  - id: M4
    description: "command the idle to work in quietness and eat their own bread, and tell the brethren not to grow weary in doing good"
    operator: bound-contain
    roles:
      formBearer: "those who are such, and the brethren told not to grow weary"
      formServer: "we who command and exhort through our Lord Jesus Christ"
      formDissolver: "none named"
      law: "work in quietness and eat their own bread; do not grow weary in doing good"
    discriminators:
      telos: "that they work in quietness and eat their own bread; do not grow weary in doing good"
      boundedness: "command and exhort through our Lord Jesus Christ; own bread; quietness"
      trajectory: "undecided"
      reference: "participation"
    witness: "2TH.3:12-2TH.3:13"
  - id: M5
    description: "instruct the brethren to note the disobedient and withhold company for shame, yet admonish him as a brother, not an enemy"
    operator: bound-contain
    roles:
      formBearer: "anyone who does not obey this epistle, still named a brother"
      formServer: "the brethren who note, withhold company, and admonish"
      formDissolver: "none named"
      law: "our word in this epistle; do not keep company, that he may be ashamed; do not count him as an enemy"
    discriminators:
      telos: "that he may be ashamed; admonish him as a brother"
      boundedness: "this epistle; note; do not keep company; not as an enemy; as a brother"
      trajectory: "undecided"
      reference: "participation"
    witness: "2TH.3:14-2TH.3:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Paul's handwritten salutation named as a sign in every epistle belongs to letter-authentication and does not enter the work-and-company moves."
  counterevidence: "The idle remain brethren to be admonished as a brother, and they are busybodies rather than inert, which blocks reading withdrawal as total casting-out or idleness as mere emptiness."
  failedScalePort: "Apostolic labor that forgoes a stated authority does not reappear at a second scale; ordinary members are commanded to work without being said to hold that unused authority."
  falsify: "If this span counted the disobedient as an enemy, or showed company restored after shame, the nested-withdrawal reading would have to be revised."
confidenceLedger:
  - id: c1
    claim: "The senders command the brethren, in the name of our Lord Jesus Christ, to withdraw from every brother who walks disorderly and not according to the tradition which he received from them."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:6'}]
    inference: null
  - id: c2
    claim: "The senders were not disorderly among the addressees, did not eat anyone's bread free of charge, and worked with labor and toil night and day, that they might not be a burden to any of them."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:7'}, {grade: OSB, ref: '2TH.3:8'}]
    inference: null
  - id: c3
    claim: "They say they did this not because they lack authority, but to make themselves an example of how the addressees should follow them."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:9'}]
    inference: null
  - id: c4
    claim: "When they were with the addressees they commanded: If anyone will not work, neither shall he eat."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:10'}]
    inference: null
  - id: c5
    claim: "They hear that some walk among the addressees in a disorderly manner, not working at all, but are busybodies."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:11'}]
    inference: null
  - id: c6
    claim: "They command and exhort such people through our Lord Jesus Christ to work in quietness and eat their own bread."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:12'}]
    inference: null
  - id: c7
    claim: "They tell the brethren not to grow weary in doing good."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:13'}]
    inference: null
  - id: c8
    claim: "If anyone does not obey their word in this epistle, the addressees are to note that person and not keep company with him, that he may be ashamed."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:14'}]
    inference: null
  - id: c9
    claim: "They are not to count that person as an enemy, but to admonish him as a brother."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:15'}]
    inference: null
  - id: c10
    claim: "The salutation of Paul with his own hand is a sign in every epistle."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:17'}]
    inference: null
  - id: c11
    claim: "They ask that the Lord of peace Himself give the addressees peace always in every way, and that the grace of our Lord Jesus Christ be with them all."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:16'}, {grade: OSB, ref: '2TH.3:18'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The senders command the brethren, in the name of our Lord Jesus Christ, to withdraw from every brother who walks disorderly and not according to the tradition which he received from them (2 Thessalonians 3:6). The senders were not disorderly among the addressees, did not eat anyone's bread free of charge, and worked with labor and toil night and day, that they might not be a burden to any of them (2 Thessalonians 3:7–8). They say they did this not because they lack authority, but to make themselves an example of how the addressees should follow them (2 Thessalonians 3:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# 2 Thessalonians 3:6–18 — Symbolic Lens

**Span:** 2TH.3:6–2TH.3:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle close: apostolic command against idle disorder, labor-example, limited non-company, signed blessing

**Actors and stated stakes:** the senders (we), Paul, the brethren addressed, every brother who walks disorderly, idle busybodies among them, our Lord Jesus Christ, the Lord of peace

**Narrative or argumentative sequence:**

1. the senders command the brethren, in the name of our Lord Jesus Christ, to withdraw from every brother who walks disorderly and not according to the tradition received from them.
2. they remind the addressees they know how they ought to follow the senders, who were not disorderly among them.
3. the senders did not eat anyone's bread free of charge, but worked with labor and toil night and day, that they might not be a burden.
4. they did this not from lack of authority but to make themselves an example to follow.
5. they recall their earlier command: if anyone will not work, neither shall he eat.
6. they hear that some walk among the addressees in a disorderly manner, not working at all, but busybodies.
7. they command and exhort such people through our Lord Jesus Christ to work in quietness and eat their own bread.
8. they tell the brethren not to grow weary in doing good.
9. if anyone does not obey their word in this epistle, the addressees are to note that person and not keep company with him, that he may be ashamed.
10. yet they are not to count him as an enemy, but to admonish him as a brother.
11. they ask that the Lord of peace Himself give peace always in every way, and that the Lord be with them all.
12. Paul marks the salutation with his own hand as a sign in every epistle.
13. they close with the grace of our Lord Jesus Christ with them all, Amen.

**Explicit norms and causes:** withdraw from the brother who walks disorderly and not according to the tradition received from the senders; follow the senders' example; the senders have authority; if anyone will not work, neither shall he eat; such idle people are to work in quietness and eat their own bread; brethren are not to grow weary in doing good; note the one who disobeys this epistle and do not keep company with him, that he may be ashamed; do not count him as an enemy, but admonish him as a brother

**Ending or unresolved state:** the span closes with a peace blessing, Paul's handwritten salutation named as a sign in every epistle, and a grace blessing; it does not show whether the idle obey, whether company is withheld, or whether shame changes anyone

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the brethren to withdraw from every brother who walks disorderly, not according to the received tradition | bound / contain; law = the tradition received from us, commanded in the name of our Lord Jesus Christ | telos: withdraw from every brother who walks disorderly and not according to the tradition; boundedness: command in the name of our Lord Jesus Christ; the tradition received from us; trajectory: undecided; reference: participation | 2TH.3:6 |
| exhibit night-and-day labor without free bread as an example, and restate that whoever will not work shall not eat | bound / contain; law = how you ought to follow us; if anyone will not work, neither shall he eat | telos: make ourselves an example of how you should follow us; that we might not be a burden to any of you; boundedness: among you; night and day; authority held but not used to eat bread free of charge; trajectory: undecided; reference: participation | 2TH.3:7-2TH.3:10 |
| report that some among the addressees walk disorderly, not working at all, but busybodies | transgress; law = if anyone will not work, neither shall he eat; the tradition of orderly walk | telos: walk among you in a disorderly manner, not working at all, but are busybodies; boundedness: among you, outside the work command; trajectory: ray; reference: undecided | 2TH.3:11 |
| command the idle to work in quietness and eat their own bread, and tell the brethren not to grow weary in doing good | bound / contain; law = work in quietness and eat their own bread; do not grow weary in doing good | telos: that they work in quietness and eat their own bread; do not grow weary in doing good; boundedness: command and exhort through our Lord Jesus Christ; own bread; quietness; trajectory: undecided; reference: participation | 2TH.3:12-2TH.3:13 |
| instruct the brethren to note the disobedient and withhold company for shame, yet admonish him as a brother, not an enemy | bound / contain; law = our word in this epistle; do not keep company, that he may be ashamed; do not count him as an enemy | telos: that he may be ashamed; admonish him as a brother; boundedness: this epistle; note; do not keep company; not as an enemy; as a brother; trajectory: undecided; reference: participation | 2TH.3:14-2TH.3:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Paul's handwritten salutation named as a sign in every epistle belongs to letter-authentication and does not enter the work-and-company moves.
- **Counterevidence or residue:** The idle remain brethren to be admonished as a brother, and they are busybodies rather than inert, which blocks reading withdrawal as total casting-out or idleness as mere emptiness.
- **Failed scale port:** Apostolic labor that forgoes a stated authority does not reappear at a second scale; ordinary members are commanded to work without being said to hold that unused authority.
- **What would falsify or revise the reading:** If this span counted the disobedient as an enemy, or showed company restored after shame, the nested-withdrawal reading would have to be revised.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The senders command the brethren, in the name of our Lord Jesus Christ, to withdraw from every brother who walks disorderly and not according to the tradition which he received from them. | attested | 2TH.3:6 | Direct |
| The senders were not disorderly among the addressees, did not eat anyone's bread free of charge, and worked with labor and toil night and day, that they might not be a burden to any of them. | attested | 2TH.3:7, 2TH.3:8 | Direct |
| They say they did this not because they lack authority, but to make themselves an example of how the addressees should follow them. | attested | 2TH.3:9 | Direct |
| When they were with the addressees they commanded: If anyone will not work, neither shall he eat. | attested | 2TH.3:10 | Direct |
| They hear that some walk among the addressees in a disorderly manner, not working at all, but are busybodies. | attested | 2TH.3:11 | Direct |
| They command and exhort such people through our Lord Jesus Christ to work in quietness and eat their own bread. | attested | 2TH.3:12 | Direct |
| They tell the brethren not to grow weary in doing good. | attested | 2TH.3:13 | Direct |
| If anyone does not obey their word in this epistle, the addressees are to note that person and not keep company with him, that he may be ashamed. | attested | 2TH.3:14 | Direct |
| They are not to count that person as an enemy, but to admonish him as a brother. | attested | 2TH.3:15 | Direct |
| The salutation of Paul with his own hand is a sign in every epistle. | attested | 2TH.3:17 | Direct |
| They ask that the Lord of peace Himself give the addressees peace always in every way, and that the grace of our Lord Jesus Christ be with them all. | attested | 2TH.3:16, 2TH.3:18 | Direct |
