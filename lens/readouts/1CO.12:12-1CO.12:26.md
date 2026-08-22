---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.12:12-1CO.12:26
citation: "1 Corinthians 12:12–26"
bookCode: 1CO
chapterIds: [1CO.12]
historicalArc:
  genre: "epistle argument that the baptized company is one body with many members"
  actors: "unnamed speaker; Christ; one Spirit; the baptized we, Jews or Greeks, slaves or free; foot, hand, ear, eye, head, and feet as hypothetical speakers; God"
  sequence: "the body is one and has many members, and those members are one body, so also is Christ; by one Spirit all were baptized into one body, whether Jews or Greeks, whether slaves or free, and all were made to drink into one Spirit; the body is not one member but many; a foot or ear that denies belonging because it is not a hand or eye is still of the body; a body that were all eye or all hearing would lack hearing or smelling; God has set each member in the body just as He pleased; if they were all one member, where would the body be; many members yet one body; the eye cannot say to the hand it has no need of it, nor the head to the feet; members that seem weaker are necessary; members thought less honorable receive greater honor, unpresentable parts have greater modesty, and presentable parts have no need; God composed the body, having given greater honor to the part that lacks it, so there should be no schism and the members should have the same care for one another; if one member suffers, all suffer with it, and if one is honored, all rejoice with it"
  norms: "God has set each member in the body just as He pleased; a member is not out of the body for not being another member; the eye cannot say to the hand, and the head cannot say to the feet, that they have no need of them; weaker members are necessary; greater honor goes to the part that lacks it; there should be no schism; members should have the same care for one another; if one suffers all suffer with it, and if one is honored all rejoice with it"
  ending: "the span closes with all members suffering or rejoicing with the one who suffers or is honored; it does not name particular gifts, offices, or a Corinthian faction, and it does not narrate the baptismal rite"
moves:
  - id: M1
    description: "identifies Christ with one body of many members and locates all the baptized in that body by one Spirit"
    operator: bound-contain
    roles:
      formBearer: "the one body, so also Christ"
      formServer: "one Spirit who baptizes into one body and makes all drink into one Spirit"
      formDissolver: "none named"
      law: "one body has many members and remains one body; by one Spirit all are baptized into it"
    discriminators:
      telos: "keep many members as one body, as Christ is, and bring all the baptized into that body"
      boundedness: "one body as the vessel; one Spirit; baptism into the body and drinking into one Spirit; Jews or Greeks and slaves or free remain named inside it"
      trajectory: "undecided"
      reference: "participation: members remain many while being one body; ethnic and status names stay distinct inside the one body"
    witness: "1CO.12:12-1CO.12:13"
  - id: M2
    description: "asks whether a foot or ear falls out of the body because it is not a hand or eye"
    operator: test
    roles:
      formBearer: "the body as membership of foot and ear"
      formServer: "none named"
      formDissolver: "hypothetical foot and ear speech that denies belonging"
      law: "not being another member does not put one out of the body"
    discriminators:
      telos: "keep the unlike member inside the body"
      boundedness: "the body as the membership-vessel the questions test"
      trajectory: "undecided"
      reference: "participation: foot stays foot and of the body; the rejected speech would deny that share"
    witness: "1CO.12:14-1CO.12:16"
  - id: M3
    description: "places each member in the body as God pleased and denies that a one-member body would still be a body"
    operator: bound-contain
    roles:
      formBearer: "the body as many members"
      formServer: "God who has set each member in the body just as He pleased"
      formDissolver: "none named"
      law: "God has set the members, each one of them, in the body just as He pleased; the body is not one member"
    discriminators:
      telos: "keep the body a body by keeping many different members as God set them"
      boundedness: "God sets each member in the body as He pleased"
      trajectory: "undecided"
      reference: "participation: many definite members related through one body; if all were one member the body would not be"
    witness: "1CO.12:17-1CO.12:20"
  - id: M4
    description: "forbids the eye and head from declaring hand and feet unneeded and bestows greater honor on members that seem weaker or lack honor"
    operator: invert
    roles:
      formBearer: "the body including weaker, less honorable, and unpresentable members"
      formServer: "God who composed the body and gave greater honor to the part that lacks it"
      formDissolver: "hypothetical eye and head speech that denies need"
      law: "weaker members are necessary; greater honor is given to the part that lacks it"
    discriminators:
      telos: "give greater honor to the part that lacks it so the body is composed without discarded members"
      boundedness: "honor is bestowed inside the body God composed"
      trajectory: "undecided"
      reference: "participation: weaker members remain distinct and necessary, not absorbed into the presentable parts"
    witness: "1CO.12:21-1CO.12:24"
  - id: M5
    description: "composes mutual care so there is no schism, with shared suffering and shared rejoicing"
    operator: bound-contain
    roles:
      formBearer: "the body that must not be in schism"
      formServer: "members who have the same care for one another"
      formDissolver: "none named"
      law: "no schism in the body; the same care for one another; shared suffering and shared rejoicing"
    discriminators:
      telos: "no schism in the body, same care, shared suffering and shared rejoicing"
      boundedness: "the body as the field of mutual care"
      trajectory: "undecided"
      reference: "participation: one member's suffering or honor is shared without erasing that member"
    witness: "1CO.12:25-1CO.12:26"
philology:
  []
scalePorts:
  - relation: "named difference does not cancel membership in the one body"
    otherScale: "Jews or Greeks and slaves or free in the baptized company, beside foot/hand and ear/eye in the anatomical body"
    status: "in-span both pairs remain inside one body; Christ is analogized as that one body"
resistanceLog:
  unexpressed: "The span names baptism and drinking into one Spirit without describing the rite, and it leaves unnamed any Corinthian faction or gift that the analogy answers."
  counterevidence: "Bestowing greater honor and modesty on unpresentable parts can describe ordinary covering rather than a reversed hierarchy, and presentable parts having no need sits beside the claim that weaker members are necessary."
  failedScalePort: "Head and feet introduce rank language that this span does not map onto a second cosmic scale, and Jew/Greek slave/free are listed as already inside the body rather than shown changing."
  falsify: "The membership-containment reading would need revision if the span treated weaker members as expendable or let the eye and head dismiss the hand and feet."
confidenceLedger:
  - id: c1
    claim: "The body is one and has many members, and all the members of that one body, being many, are one body; so also is Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:12'}]
    inference: null
  - id: c2
    claim: "By one Spirit all were baptized into one body, whether Jews or Greeks, whether slaves or free, and all have been made to drink into one Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:13'}]
    inference: null
  - id: c3
    claim: "A foot that says it is not of the body because it is not a hand is not therefore not of the body, and an ear that says it is not of the body because it is not an eye is not therefore not of the body."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:15'}, {grade: OSB, ref: '1CO.12:16'}]
    inference: null
  - id: c4
    claim: "If the whole body were an eye, there would be no hearing; if the whole were hearing, there would be no smelling."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:17'}]
    inference: null
  - id: c5
    claim: "God has set the members, each one of them, in the body just as He pleased."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:18'}]
    inference: null
  - id: c6
    claim: "The body is not one member but many; if they were all one member, where would the body be; now indeed there are many members, yet one body."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:14'}, {grade: OSB, ref: '1CO.12:19'}, {grade: OSB, ref: '1CO.12:20'}]
    inference: null
  - id: c7
    claim: "The eye cannot say to the hand, 'I have no need of you'; nor again the head to the feet, 'I have no need of you.'"
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:21'}]
    inference: null
  - id: c8
    claim: "Those members of the body which seem to be weaker are necessary."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:22'}]
    inference: null
  - id: c9
    claim: "Members thought less honorable receive greater honor, unpresentable parts have greater modesty, presentable parts have no need, and God composed the body having given greater honor to that part which lacks it."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:23'}, {grade: OSB, ref: '1CO.12:24'}]
    inference: null
  - id: c10
    claim: "God composed the body so that there should be no schism in the body, but that the members should have the same care for one another."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:24'}, {grade: OSB, ref: '1CO.12:25'}]
    inference: null
  - id: c11
    claim: "If one member suffers, all the members suffer with it; or if one member is honored, all the members rejoice with it."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.12:26'}]
    inference: null
textDefects:
  - ref: 1CO.12:13
    kind: mash
    note: "stored body-whether and free-and glue words across hyphens"
projection:
  status: approved
  note: "By one Spirit all were baptized into one body, whether Jews or Greeks, whether slaves or free, and all have been made to drink into one Spirit (1 Corinthians 12:13). A foot that says it is not of the body because it is not a hand is not therefore not of the body, and an ear that says it is not of the body because it is not an eye is not therefore not of the body (1 Corinthians 12:15–16). If one member suffers, all the members suffer with it; or if one member is honored, all the members rejoice with it (1 Corinthians 12:26)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 12:12–26 — Symbolic Lens

**Span:** 1CO.12:12–1CO.12:26  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument that the baptized company is one body with many members

**Actors and stated stakes:** unnamed speaker; Christ; one Spirit; the baptized we, Jews or Greeks, slaves or free; foot, hand, ear, eye, head, and feet as hypothetical speakers; God

**Narrative or argumentative sequence:**

1. the body is one and has many members, and those members are one body, so also is Christ.
2. by one Spirit all were baptized into one body, whether Jews or Greeks, whether slaves or free, and all were made to drink into one Spirit.
3. the body is not one member but many.
4. a foot or ear that denies belonging because it is not a hand or eye is still of the body.
5. a body that were all eye or all hearing would lack hearing or smelling.
6. God has set each member in the body just as He pleased.
7. if they were all one member, where would the body be.
8. many members yet one body.
9. the eye cannot say to the hand it has no need of it, nor the head to the feet.
10. members that seem weaker are necessary.
11. members thought less honorable receive greater honor, unpresentable parts have greater modesty, and presentable parts have no need.
12. God composed the body, having given greater honor to the part that lacks it, so there should be no schism and the members should have the same care for one another.
13. if one member suffers, all suffer with it, and if one is honored, all rejoice with it.

**Explicit norms and causes:** God has set each member in the body just as He pleased; a member is not out of the body for not being another member; the eye cannot say to the hand, and the head cannot say to the feet, that they have no need of them; weaker members are necessary; greater honor goes to the part that lacks it; there should be no schism; members should have the same care for one another; if one suffers all suffer with it, and if one is honored all rejoice with it

**Ending or unresolved state:** the span closes with all members suffering or rejoicing with the one who suffers or is honored; it does not name particular gifts, offices, or a Corinthian faction, and it does not narrate the baptismal rite

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| identifies Christ with one body of many members and locates all the baptized in that body by one Spirit | bound / contain; law = one body has many members and remains one body; by one Spirit all are baptized into it | telos: keep many members as one body, as Christ is, and bring all the baptized into that body; boundedness: one body as the vessel; one Spirit; baptism into the body and drinking into one Spirit; Jews or Greeks and slaves or free remain named inside it; trajectory: undecided; reference: participation: members remain many while being one body; ethnic and status names stay distinct inside the one body | 1CO.12:12-1CO.12:13 |
| asks whether a foot or ear falls out of the body because it is not a hand or eye | test; law = not being another member does not put one out of the body | telos: keep the unlike member inside the body; boundedness: the body as the membership-vessel the questions test; trajectory: undecided; reference: participation: foot stays foot and of the body; the rejected speech would deny that share | 1CO.12:14-1CO.12:16 |
| places each member in the body as God pleased and denies that a one-member body would still be a body | bound / contain; law = God has set the members, each one of them, in the body just as He pleased; the body is not one member | telos: keep the body a body by keeping many different members as God set them; boundedness: God sets each member in the body as He pleased; trajectory: undecided; reference: participation: many definite members related through one body; if all were one member the body would not be | 1CO.12:17-1CO.12:20 |
| forbids the eye and head from declaring hand and feet unneeded and bestows greater honor on members that seem weaker or lack honor | invert; law = weaker members are necessary; greater honor is given to the part that lacks it | telos: give greater honor to the part that lacks it so the body is composed without discarded members; boundedness: honor is bestowed inside the body God composed; trajectory: undecided; reference: participation: weaker members remain distinct and necessary, not absorbed into the presentable parts | 1CO.12:21-1CO.12:24 |
| composes mutual care so there is no schism, with shared suffering and shared rejoicing | bound / contain; law = no schism in the body; the same care for one another; shared suffering and shared rejoicing | telos: no schism in the body, same care, shared suffering and shared rejoicing; boundedness: the body as the field of mutual care; trajectory: undecided; reference: participation: one member's suffering or honor is shared without erasing that member | 1CO.12:25-1CO.12:26 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names baptism and drinking into one Spirit without describing the rite, and it leaves unnamed any Corinthian faction or gift that the analogy answers.
- **Counterevidence or residue:** Bestowing greater honor and modesty on unpresentable parts can describe ordinary covering rather than a reversed hierarchy, and presentable parts having no need sits beside the claim that weaker members are necessary.
- **Failed scale port:** Head and feet introduce rank language that this span does not map onto a second cosmic scale, and Jew/Greek slave/free are listed as already inside the body rather than shown changing.
- **What would falsify or revise the reading:** The membership-containment reading would need revision if the span treated weaker members as expendable or let the eye and head dismiss the hand and feet.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The body is one and has many members, and all the members of that one body, being many, are one body; so also is Christ. | attested | 1CO.12:12 | Direct |
| By one Spirit all were baptized into one body, whether Jews or Greeks, whether slaves or free, and all have been made to drink into one Spirit. | attested | 1CO.12:13 | Direct |
| A foot that says it is not of the body because it is not a hand is not therefore not of the body, and an ear that says it is not of the body because it is not an eye is not therefore not of the body. | attested | 1CO.12:15, 1CO.12:16 | Direct |
| If the whole body were an eye, there would be no hearing; if the whole were hearing, there would be no smelling. | attested | 1CO.12:17 | Direct |
| God has set the members, each one of them, in the body just as He pleased. | attested | 1CO.12:18 | Direct |
| The body is not one member but many; if they were all one member, where would the body be; now indeed there are many members, yet one body. | attested | 1CO.12:14, 1CO.12:19, 1CO.12:20 | Direct |
| The eye cannot say to the hand, 'I have no need of you'; nor again the head to the feet, 'I have no need of you.' | attested | 1CO.12:21 | Direct |
| Those members of the body which seem to be weaker are necessary. | attested | 1CO.12:22 | Direct |
| Members thought less honorable receive greater honor, unpresentable parts have greater modesty, presentable parts have no need, and God composed the body having given greater honor to that part which lacks it. | attested | 1CO.12:23, 1CO.12:24 | Direct |
| God composed the body so that there should be no schism in the body, but that the members should have the same care for one another. | attested | 1CO.12:24, 1CO.12:25 | Direct |
| If one member suffers, all the members suffer with it; or if one member is honored, all the members rejoice with it. | attested | 1CO.12:26 | Direct |
