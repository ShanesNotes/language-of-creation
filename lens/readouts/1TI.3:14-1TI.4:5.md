---
schemaId: loc.lens-readout.v1
pericopeId: 1TI.3:14-1TI.4:5
citation: "1 Timothy 3:14–4:5"
bookCode: 1TI
chapterIds: [1TI.3, 1TI.4]
historicalArc:
  genre: "Pastoral letter excerpt: delayed-visit instruction for conduct in the church, a recitation of the mystery of godliness, and a warning against later departure that bans marriage and foods."
  actors: "the writer, the recipient, God, the church of the living God, angels, Gentiles, the world, the Spirit, some who will depart, deceiving spirits, demons, those who believe and know the truth"
  sequence: "the writer writes, hoping to come shortly; if delayed, he writes so the recipient may know how to conduct himself in the house of God, which is the church of the living God, the pillar and ground of the truth; without controversy great is the mystery of godliness: God was manifested in the flesh, justified in the Spirit, seen by angels, preached among the Gentiles, believed on in the world, received up in glory; the Spirit expressly says that in latter times some will depart from the faith, giving heed to deceiving spirits and doctrines of demons; they speak lies in hypocrisy, having their conscience seared with a hot iron; they forbid marriage and command abstaining from foods which God created to be received with thanksgiving by those who believe and know the truth; every creature of God is good, and nothing is to be refused if it is received with thanksgiving; it is sanctified by the word of God and prayer"
  norms: "how one ought to conduct oneself in the house of God; the church of the living God is the pillar and ground of the truth; the recited mystery of godliness; the Spirit's warning against latter-times departure from the faith; foods God created to be received with thanksgiving by those who believe and know the truth; every creature of God is good; nothing is to be refused if received with thanksgiving; sanctified by the word of God and prayer"
  ending: "the span closes by declaring every creature of God good and sanctified by the word of God and prayer when received with thanksgiving; the hoped visit is not shown, and the latter-times departure is announced rather than enacted"
moves:
  - id: M1
    description: "recite that God was manifested in the flesh and received up in glory"
    operator: descend-return
    roles:
      formBearer: "God"
      formServer: "none named"
      formDissolver: "none named"
      law: "the mystery of godliness"
    discriminators:
      telos: "the recited mystery of godliness ends received up in glory"
      boundedness: "the listed stages of the mystery"
      trajectory: "loop"
      reference: "participation: God was manifested in the flesh and received up in glory without the flesh replacing God"
    witness: "1TI.3:16"
  - id: M2
    description: "depart from the faith, giving heed to deceiving spirits and doctrines of demons"
    operator: transgress
    roles:
      formBearer: "the faith"
      formServer: "none named"
      formDissolver: "some who depart; deceiving spirits; doctrines of demons"
      law: "the faith"
    discriminators:
      telos: "depart from the faith toward deceiving spirits and doctrines of demons"
      boundedness: "latter times; the faith as the line they leave"
      trajectory: "ray"
      reference: "undecided"
    witness: "1TI.4:1-1TI.4:2"
  - id: M3
    description: "forbid marriage and command abstaining from foods God created to be received"
    operator: invert
    roles:
      formBearer: "marriage and foods God created"
      formServer: "none named"
      formDissolver: "those who forbid and command"
      law: "foods which God created to be received with thanksgiving"
    discriminators:
      telos: "replace reception-with-thanksgiving with refusal, and forbid marriage"
      boundedness: "the created purpose of foods; those who believe and know the truth as the intended receivers"
      trajectory: "ray"
      reference: "undecided"
    witness: "1TI.4:3"
  - id: M4
    description: "receive every creature with thanksgiving, sanctified by the word of God and prayer"
    operator: bound-contain
    roles:
      formBearer: "every creature of God"
      formServer: "those who receive with thanksgiving; the word of God and prayer"
      formDissolver: "none named"
      law: "every creature of God is good; nothing is to be refused if it is received with thanksgiving"
    discriminators:
      telos: "every creature of God is good when received with thanksgiving"
      boundedness: "thanksgiving; the word of God and prayer"
      trajectory: "undecided"
      reference: "participation: creatures remain God's and are sanctified by the word of God and prayer"
    witness: "1TI.4:4-1TI.4:5"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show the writer's arrival and leaves latter-times departure as an announcement rather than a narrated event."
  counterevidence: "The mystery recitation does not mention marriage, foods, or the house of God, so the later bans do not continue the flesh-glory sequence as one action."
  failedScalePort: "The reading does not port the church as pillar onto creature-reception, because the span never names one relation at both scales."
  falsify: "A wording that treated marriage and food bans as the house's own conduct rule would revise the departure and reversal readings of 4:1-3."
confidenceLedger:
  - id: c1
    claim: "The writer writes, hoping to come shortly, so that if delayed the recipient may know how to conduct himself in the house of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:14'}, {grade: OSB, ref: '1TI.3:15'}]
    inference: null
  - id: c2
    claim: "The house of God is the church of the living God, the pillar and ground of the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:15'}]
    inference: null
  - id: c3
    claim: "Without controversy great is the mystery of godliness: God was manifested in the flesh, justified in the Spirit, seen by angels, preached among the Gentiles, believed on in the world, received up in glory."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:16'}]
    inference: null
  - id: c4
    claim: "The Spirit expressly says that in latter times some will depart from the faith, giving heed to deceiving spirits and doctrines of demons."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:1'}]
    inference: null
  - id: c5
    claim: "They speak lies in hypocrisy, having their own conscience seared with a hot iron."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:2'}]
    inference: null
  - id: c6
    claim: "They forbid marriage and command to abstain from foods which God created to be received with thanksgiving by those who believe and know the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:3'}]
    inference: null
  - id: c7
    claim: "Every creature of God is good, and nothing is to be refused if it is received with thanksgiving."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:4'}]
    inference: null
  - id: c8
    claim: "It is sanctified by the word of God and prayer."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.4:5'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The house of God is the church of the living God, the pillar and ground of the truth (1 Timothy 3:15). Without controversy great is the mystery of godliness: God was manifested in the flesh, justified in the Spirit, seen by angels, preached among the Gentiles, believed on in the world, received up in glory (1 Timothy 3:16). They speak lies in hypocrisy, having their own conscience seared with a hot iron (1 Timothy 4:2). It is sanctified by the word of God and prayer (1 Timothy 4:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 1 Timothy 3:14–4:5 — Symbolic Lens

**Span:** 1TI.3:14–1TI.4:5  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pastoral letter excerpt: delayed-visit instruction for conduct in the church, a recitation of the mystery of godliness, and a warning against later departure that bans marriage and foods.

**Actors and stated stakes:** the writer, the recipient, God, the church of the living God, angels, Gentiles, the world, the Spirit, some who will depart, deceiving spirits, demons, those who believe and know the truth

**Narrative or argumentative sequence:**

1. the writer writes, hoping to come shortly.
2. if delayed, he writes so the recipient may know how to conduct himself in the house of God, which is the church of the living God, the pillar and ground of the truth.
3. without controversy great is the mystery of godliness: God was manifested in the flesh, justified in the Spirit, seen by angels, preached among the Gentiles, believed on in the world, received up in glory.
4. the Spirit expressly says that in latter times some will depart from the faith, giving heed to deceiving spirits and doctrines of demons.
5. they speak lies in hypocrisy, having their conscience seared with a hot iron.
6. they forbid marriage and command abstaining from foods which God created to be received with thanksgiving by those who believe and know the truth.
7. every creature of God is good, and nothing is to be refused if it is received with thanksgiving.
8. it is sanctified by the word of God and prayer.

**Explicit norms and causes:** how one ought to conduct oneself in the house of God; the church of the living God is the pillar and ground of the truth; the recited mystery of godliness; the Spirit's warning against latter-times departure from the faith; foods God created to be received with thanksgiving by those who believe and know the truth; every creature of God is good; nothing is to be refused if received with thanksgiving; sanctified by the word of God and prayer

**Ending or unresolved state:** the span closes by declaring every creature of God good and sanctified by the word of God and prayer when received with thanksgiving; the hoped visit is not shown, and the latter-times departure is announced rather than enacted

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| recite that God was manifested in the flesh and received up in glory | descend / return; law = the mystery of godliness | telos: the recited mystery of godliness ends received up in glory; boundedness: the listed stages of the mystery; trajectory: loop; reference: participation: God was manifested in the flesh and received up in glory without the flesh replacing God | 1TI.3:16 |
| depart from the faith, giving heed to deceiving spirits and doctrines of demons | transgress; law = the faith | telos: depart from the faith toward deceiving spirits and doctrines of demons; boundedness: latter times; the faith as the line they leave; trajectory: ray; reference: undecided | 1TI.4:1-1TI.4:2 |
| forbid marriage and command abstaining from foods God created to be received | invert; law = foods which God created to be received with thanksgiving | telos: replace reception-with-thanksgiving with refusal, and forbid marriage; boundedness: the created purpose of foods; those who believe and know the truth as the intended receivers; trajectory: ray; reference: undecided | 1TI.4:3 |
| receive every creature with thanksgiving, sanctified by the word of God and prayer | bound / contain; law = every creature of God is good; nothing is to be refused if it is received with thanksgiving | telos: every creature of God is good when received with thanksgiving; boundedness: thanksgiving; the word of God and prayer; trajectory: undecided; reference: participation: creatures remain God's and are sanctified by the word of God and prayer | 1TI.4:4-1TI.4:5 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show the writer's arrival and leaves latter-times departure as an announcement rather than a narrated event.
- **Counterevidence or residue:** The mystery recitation does not mention marriage, foods, or the house of God, so the later bans do not continue the flesh-glory sequence as one action.
- **Failed scale port:** The reading does not port the church as pillar onto creature-reception, because the span never names one relation at both scales.
- **What would falsify or revise the reading:** A wording that treated marriage and food bans as the house's own conduct rule would revise the departure and reversal readings of 4:1-3.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The writer writes, hoping to come shortly, so that if delayed the recipient may know how to conduct himself in the house of God. | attested | 1TI.3:14, 1TI.3:15 | Direct |
| The house of God is the church of the living God, the pillar and ground of the truth. | attested | 1TI.3:15 | Direct |
| Without controversy great is the mystery of godliness: God was manifested in the flesh, justified in the Spirit, seen by angels, preached among the Gentiles, believed on in the world, received up in glory. | attested | 1TI.3:16 | Direct |
| The Spirit expressly says that in latter times some will depart from the faith, giving heed to deceiving spirits and doctrines of demons. | attested | 1TI.4:1 | Direct |
| They speak lies in hypocrisy, having their own conscience seared with a hot iron. | attested | 1TI.4:2 | Direct |
| They forbid marriage and command to abstain from foods which God created to be received with thanksgiving by those who believe and know the truth. | attested | 1TI.4:3 | Direct |
| Every creature of God is good, and nothing is to be refused if it is received with thanksgiving. | attested | 1TI.4:4 | Direct |
| It is sanctified by the word of God and prayer. | attested | 1TI.4:5 | Direct |
