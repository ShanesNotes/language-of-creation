---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.9:19-1CO.9:27
citation: "1 Corinthians 9:19–27"
bookCode: 1CO
chapterIds: [1CO.9]
historicalArc:
  genre: "Pauline first-person argument: missionary accommodation to several groups, then a race-and-fight comparison about temperance and bodily subjection toward a prize."
  actors: "the speaker (I), all men, Jews, those under the law, those without law, the weak, the addressees (you), those who run in a race, everyone who competes, we, the speaker's body"
  sequence: "Though free from all men, the speaker has made himself a servant to all, to win the more; to the Jews he became as a Jew, to win Jews, and to those under the law as under the law, to win those under the law; to those without law he became as without law, not being without law toward God but under law toward Christ, to win those without law; to the weak he became as weak, and he has become all things to all men, to save some by all means; he does this for the gospel's sake, to be partaker of it with the addressees; he asks whether they know that those who run in a race all run, but one receives the prize, and tells them to run so as to obtain it; everyone who competes for the prize is temperate in all things; they do it to obtain a perishable crown, but we for an imperishable crown; therefore he runs not with uncertainty and fights not as one who beats the air; he disciplines his body and brings it into subjection, lest when he has preached to others he himself should become disqualified."
  norms: "He is not without law toward God, but under law toward Christ; becoming as each group is for winning them, and becoming all things is to save some by all means; he does this for the gospel's sake, to be partaker of it with the addressees; run so as to obtain the prize; everyone who competes is temperate in all things; they aim at a perishable crown, we at an imperishable; run not with uncertainty; fight not as one who beats the air; discipline the body and bring it into subjection so as not to be disqualified after preaching."
  ending: "The span closes with the speaker disciplining his body and bringing it into subjection lest, after preaching to others, he himself become disqualified; it does not show the prize obtained, the addressees running, or anyone actually won or saved."
moves:
  - id: M1
    description: "makes himself a servant to all and becomes as Jew, as under the law, as without law, and as weak, becoming all things to all men to win and save some"
    operator: invert
    roles:
      formBearer: "the speaker's standing under law toward Christ"
      formServer: "the speaker made servant to all"
      formDissolver: "none named"
      law: "not without law toward God, but under law toward Christ"
    discriminators:
      telos: "that I might win the more, save some, and be partaker of the gospel with you"
      boundedness: "not being without law toward God, but under law toward Christ"
      trajectory: "undecided"
      reference: "participation: he becomes as those without law while remaining under law toward Christ, keeping distinction from actual lawlessness"
    witness: "1CO.9:19-1CO.9:23"
  - id: M2
    description: "runs to obtain the prize, keeps temperance in all things, and brings his body into subjection lest he be disqualified after preaching"
    operator: bound-contain
    roles:
      formBearer: "the speaker's body"
      formServer: "the speaker who disciplines the body"
      formDissolver: "none named"
      law: "temperance in all things; bring the body into subjection so as not to be disqualified"
    discriminators:
      telos: "obtain the prize and an imperishable crown; lest he himself become disqualified"
      boundedness: "temperate in all things; the body brought into subjection"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.9:24-1CO.9:27"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span is leaving prize, crown, and disqualification as contest outcomes without a finished obtaining or a shown disqualification."
  counterevidence: "The speaker is still free from all men, and the race is giving the prize to one runner while we seek an imperishable crown."
  failedScalePort: "Body-subjection and the stadium race are sharing contest language without showing the same relation independently at a second scale in this span."
  falsify: "The bounded becoming-as reading would be revised if the speaker were shown actually without law toward God, or if becoming all things dropped the Christward law-limit."
confidenceLedger:
  - id: c1
    claim: "Though free from all men, the speaker has made himself a servant to all, that he might win the more."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:19'}]
    inference: null
  - id: c2
    claim: "To the Jews he became as a Jew, that he might win Jews; to those under the law, as under the law, that he might win those under the law."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:20'}]
    inference: null
  - id: c3
    claim: "To those without law he became as without law, not being without law toward God but under law toward Christ, that he might win those without law."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:21'}]
    inference: null
  - id: c4
    claim: "To the weak he became as weak; he has become all things to all men, that he might by all means save some."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:22'}]
    inference: null
  - id: c5
    claim: "He does this for the gospel's sake, that he may be partaker of it with you."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:23'}]
    inference: null
  - id: c6
    claim: "Those who run in a race all run, but one receives the prize; run in such a way that you may obtain it."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:24'}]
    inference: null
  - id: c7
    claim: "Everyone who competes for the prize is temperate in all things; they do it to obtain a perishable crown, but we for an imperishable crown."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:25'}]
    inference: null
  - id: c8
    claim: "He runs not with uncertainty, fights not as one who beats the air, and disciplines his body and brings it into subjection, lest when he has preached to others he himself should become disqualified."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:26'}, {grade: OSB, ref: '1CO.9:27'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Though free from all men, the speaker has made himself a servant to all, that he might win the more. To the Jews he became as a Jew, that he might win Jews; to those under the law, as under the law, that he might win those under the law (1 Corinthians 9:20). To those without law he became as without law, not being without law toward God but under law toward Christ, that he might win those without law (1 Corinthians 9:21). To the weak he became as weak; he has become all things to all men, that he might by all means save some (1 Corinthians 9:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: [invert]
  threadClaims:
    invert: [c1]
---

# 1 Corinthians 9:19–27 — Symbolic Lens

**Span:** 1CO.9:19–1CO.9:27  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline first-person argument: missionary accommodation to several groups, then a race-and-fight comparison about temperance and bodily subjection toward a prize.

**Actors and stated stakes:** the speaker (I), all men, Jews, those under the law, those without law, the weak, the addressees (you), those who run in a race, everyone who competes, we, the speaker's body

**Narrative or argumentative sequence:**

1. Though free from all men, the speaker has made himself a servant to all, to win the more.
2. to the Jews he became as a Jew, to win Jews, and to those under the law as under the law, to win those under the law.
3. to those without law he became as without law, not being without law toward God but under law toward Christ, to win those without law.
4. to the weak he became as weak, and he has become all things to all men, to save some by all means.
5. he does this for the gospel's sake, to be partaker of it with the addressees.
6. he asks whether they know that those who run in a race all run, but one receives the prize, and tells them to run so as to obtain it.
7. everyone who competes for the prize is temperate in all things.
8. they do it to obtain a perishable crown, but we for an imperishable crown.
9. therefore he runs not with uncertainty and fights not as one who beats the air.
10. he disciplines his body and brings it into subjection, lest when he has preached to others he himself should become disqualified.

**Explicit norms and causes:** He is not without law toward God, but under law toward Christ; becoming as each group is for winning them, and becoming all things is to save some by all means; he does this for the gospel's sake, to be partaker of it with the addressees; run so as to obtain the prize; everyone who competes is temperate in all things; they aim at a perishable crown, we at an imperishable; run not with uncertainty; fight not as one who beats the air; discipline the body and bring it into subjection so as not to be disqualified after preaching.

**Ending or unresolved state:** The span closes with the speaker disciplining his body and bringing it into subjection lest, after preaching to others, he himself become disqualified; it does not show the prize obtained, the addressees running, or anyone actually won or saved.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| makes himself a servant to all and becomes as Jew, as under the law, as without law, and as weak, becoming all things to all men to win and save some | invert; law = not without law toward God, but under law toward Christ | telos: that I might win the more, save some, and be partaker of the gospel with you; boundedness: not being without law toward God, but under law toward Christ; trajectory: undecided; reference: participation: he becomes as those without law while remaining under law toward Christ, keeping distinction from actual lawlessness | 1CO.9:19-1CO.9:23 |
| runs to obtain the prize, keeps temperance in all things, and brings his body into subjection lest he be disqualified after preaching | bound / contain; law = temperance in all things; bring the body into subjection so as not to be disqualified | telos: obtain the prize and an imperishable crown; lest he himself become disqualified; boundedness: temperate in all things; the body brought into subjection; trajectory: undecided; reference: undecided | 1CO.9:24-1CO.9:27 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span is leaving prize, crown, and disqualification as contest outcomes without a finished obtaining or a shown disqualification.
- **Counterevidence or residue:** The speaker is still free from all men, and the race is giving the prize to one runner while we seek an imperishable crown.
- **Failed scale port:** Body-subjection and the stadium race are sharing contest language without showing the same relation independently at a second scale in this span.
- **What would falsify or revise the reading:** The bounded becoming-as reading would be revised if the speaker were shown actually without law toward God, or if becoming all things dropped the Christward law-limit.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Though free from all men, the speaker has made himself a servant to all, that he might win the more. | attested | 1CO.9:19 | Direct |
| To the Jews he became as a Jew, that he might win Jews; to those under the law, as under the law, that he might win those under the law. | attested | 1CO.9:20 | Direct |
| To those without law he became as without law, not being without law toward God but under law toward Christ, that he might win those without law. | attested | 1CO.9:21 | Direct |
| To the weak he became as weak; he has become all things to all men, that he might by all means save some. | attested | 1CO.9:22 | Direct |
| He does this for the gospel's sake, that he may be partaker of it with you. | attested | 1CO.9:23 | Direct |
| Those who run in a race all run, but one receives the prize; run in such a way that you may obtain it. | attested | 1CO.9:24 | Direct |
| Everyone who competes for the prize is temperate in all things; they do it to obtain a perishable crown, but we for an imperishable crown. | attested | 1CO.9:25 | Direct |
| He runs not with uncertainty, fights not as one who beats the air, and disciplines his body and brings it into subjection, lest when he has preached to others he himself should become disqualified. | attested | 1CO.9:26, 1CO.9:27 | Direct |
