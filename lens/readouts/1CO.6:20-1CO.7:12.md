---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.6:20-1CO.7:12
citation: "1 Corinthians 6:20–7:12"
bookCode: 1CO
chapterIds: [1CO.6, 1CO.7]
historicalArc:
  genre: "Pauline letter instruction answering a written question about touching, marriage, remaining unmarried, and divorce"
  actors: "Paul, the addressees, God, husbands and wives, Satan, the unmarried and widows, the Lord, a brother with an unbelieving wife"
  sequence: "Paul says they were bought at a price and therefore must glorify God in body and spirit, which are God's; he turns to what they wrote and says it is good for a man not to touch a woman; nevertheless, because of sexual immorality, each man is to have his own wife and each woman her own husband; husband and wife are to render the affection due, and neither has authority over his or her own body, but the other does; they are not to deprive one another except with consent for a time, to give themselves to fasting and prayer, and then come together again so Satan does not tempt them because of lack of self-control; Paul says this as a concession, not as a commandment, and wishes all were as he himself, though each has his own gift from God; he tells the unmarried and the widows it is good to remain as he is, but if they cannot exercise self-control they should marry, for it is better to marry than to burn with passion; to the married he commands, yet not he but the Lord, that a wife is not to depart from her husband; if she does depart she is to remain unmarried or be reconciled, and a husband is not to divorce his wife; to the rest he, not the Lord, says that if a brother has a wife who does not believe and she is willing to live with him, he is not to divorce her"
  norms: "Glorify God in body and spirit because they were bought at a price and are God's; it is good for a man not to touch a woman; because of sexual immorality each is to have his or her own spouse; render due affection; neither spouse has authority over their own body; do not deprive one another except with consent for a time for fasting and prayer, then come together again; this is a concession, not a commandment; remain as Paul if unmarried or widowed, but marry if they cannot exercise self-control; a wife is not to depart; if she departs, remain unmarried or be reconciled; a husband is not to divorce his wife; a brother is not to divorce an unbelieving wife who is willing to live with him"
  ending: "The span closes with Paul's word, not the Lord's, that a brother must not divorce an unbelieving wife who is willing to live with him; it does not show her side of the case, an unwilling spouse, or any enacted outcome"
moves:
  - id: M1
    description: "Declare the addressees bought at a price and command them to glorify God in body and spirit, which are God's"
    operator: bound-contain
    roles:
      formBearer: "the addressees' body and spirit"
      formServer: "none named"
      formDissolver: "none named"
      law: "they were bought at a price; body and spirit are God's"
    discriminators:
      telos: "glorify God in body and spirit because they are God's"
      boundedness: "purchase at a price; body and spirit named as God's"
      trajectory: "undecided"
      reference: "participation: body and spirit belong to God without being identified as God"
    witness: "1CO.6:20"
  - id: M2
    description: "Answer their letter that it is good not to touch a woman, yet because of sexual immorality pair each with an own spouse under mutual due affection and mutual body-authority, forbidding deprivation except consented time for fasting and prayer before coming together again"
    operator: bound-contain
    roles:
      formBearer: "husband and wife, and each spouse's body"
      formServer: "none named"
      formDissolver: "none named"
      law: "each man his own wife and each woman her own husband; mutual due affection; neither has authority over their own body; do not deprive except with consent for a time for fasting and prayer, then come together again"
    discriminators:
      telos: "because of sexual immorality each has an own spouse; prevent Satan tempting through lack of self-control"
      boundedness: "own-wife and own-husband pairing; mutual body-authority; deprivation only by consent, for a time, for fasting and prayer, then reunion"
      trajectory: "loop"
      reference: "participation: two spouses remain distinct while each holds authority over the other's body"
    witness: "1CO.7:1-1CO.7:5"
  - id: M3
    description: "Call remaining as Paul a concession-framed good and a gift, and direct those who cannot exercise self-control to marry rather than burn with passion"
    operator: bound-contain
    roles:
      formBearer: "the unmarried and the widows"
      formServer: "none named"
      formDissolver: "none named"
      law: "this is a concession, not a commandment; each has his own gift from God; it is good to remain as Paul is; if they cannot exercise self-control, let them marry"
    discriminators:
      telos: "it is good to remain as Paul is; if they cannot exercise self-control, marry rather than burn with passion"
      boundedness: "Paul's concession rather than commandment; gift from God, one in this manner and another in that; address limited to the unmarried and the widows"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.7:6-1CO.7:9"
  - id: M4
    description: "Command the married, as the Lord's word not Paul's, that a wife not depart, and if she does, remain unmarried or be reconciled, and that a husband not divorce his wife"
    operator: bound-contain
    roles:
      formBearer: "the married wife and husband"
      formServer: "none named"
      formDissolver: "none named"
      law: "a wife is not to depart from her husband; if she departs, remain unmarried or be reconciled; a husband is not to divorce his wife; the Lord commands this, not Paul"
    discriminators:
      telos: "keep the marriage; if a wife departs, remain unmarried or be reconciled rather than take another course"
      boundedness: "the Lord's command to the married; remaining unmarried or reconciliation as the only named paths after departure"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.7:10-1CO.7:11"
  - id: M5
    description: "Tell the rest, as Paul's word not the Lord's, that a brother must not divorce an unbelieving wife who is willing to live with him"
    operator: bound-contain
    roles:
      formBearer: "a brother and his unbelieving wife"
      formServer: "none named"
      formDissolver: "none named"
      law: "if she is willing to live with him, let him not divorce her; Paul says this, not the Lord"
    discriminators:
      telos: "do not divorce an unbelieving wife who is willing to live with him"
      boundedness: "her willingness to live with him; Paul's word addressed to the rest, distinct from the Lord's command"
      trajectory: "undecided"
      reference: "participation: she does not believe, yet may still live with him"
    witness: "1CO.7:12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the price of the purchase, quote the letter they wrote, or show what follows if the unbelieving wife is unwilling to live with him."
  counterevidence: "Paul calls not touching a woman good and wishes all were as he is, yet he also commands each to have a spouse because of sexual immorality."
  failedScalePort: "The purchase of body and spirit does not recur as the same relation at the scale of divorce or mixed marriage."
  falsify: "A following verse that licensed a departed wife to marry another man, or that detached the body from being God's, would revise the standing limits claimed here."
confidenceLedger:
  - id: c1
    claim: "The addressees were bought at a price; therefore they are to glorify God in body and spirit, which are God's."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:20'}]
    inference: null
  - id: c2
    claim: "Concerning the things of which they wrote, Paul says it is good for a man not to touch a woman."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:1'}]
    inference: null
  - id: c3
    claim: "Because of sexual immorality, each man is to have his own wife, and each woman her own husband."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:2'}]
    inference: null
  - id: c4
    claim: "The husband is to render to his wife the affection due her, and likewise the wife to her husband; the wife does not have authority over her own body, but the husband does, and likewise the husband does not have authority over his own body, but the wife does."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:3'}, {grade: OSB, ref: '1CO.7:4'}]
    inference: null
  - id: c5
    claim: "They are not to deprive one another except with consent for a time, that they may give themselves to fasting and prayer, and are to come together again so that Satan does not tempt them because of their lack of self-control."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:5'}]
    inference: null
  - id: c6
    claim: "Paul says this as a concession, not as a commandment; he wishes all men were even as he himself, but each one has his own gift from God, one in this manner and another in that."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:6'}, {grade: OSB, ref: '1CO.7:7'}]
    inference: null
  - id: c7
    claim: "To the unmarried and the widows, it is good to remain even as Paul is, but if they cannot exercise self-control they are to marry, for it is better to marry than to burn with passion."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:8'}, {grade: OSB, ref: '1CO.7:9'}]
    inference: null
  - id: c8
    claim: "To the married Paul commands, yet not he but the Lord: a wife is not to depart from her husband; if she does depart, she is to remain unmarried or be reconciled to her husband, and a husband is not to divorce his wife."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:10'}, {grade: OSB, ref: '1CO.7:11'}]
    inference: null
  - id: c9
    claim: "To the rest Paul, not the Lord, says: if any brother has a wife who does not believe, and she is willing to live with him, let him not divorce her."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.7:12'}]
    inference: null
textDefects:
  - ref: 1CO.7:5
    kind: mash
    note: "selfcontrol glued without hyphen; 7:9 stores self-control"
projection:
  status: approved
  note: "The addressees were bought at a price; therefore they are to glorify God in body and spirit, which are God's (1 Corinthians 6:20). Concerning the things of which they wrote, Paul says it is good for a man not to touch a woman (1 Corinthians 7:1). Because of sexual immorality, each man is to have his own wife, and each woman her own husband (1 Corinthians 7:2). Paul says this as a concession, not as a commandment; he wishes all men were even as he himself, but each one has his own gift from God, one in this manner and another in that (1 Corinthians 7:6–7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 6:20–7:12 — Symbolic Lens

**Span:** 1CO.6:20–1CO.7:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline letter instruction answering a written question about touching, marriage, remaining unmarried, and divorce

**Actors and stated stakes:** Paul, the addressees, God, husbands and wives, Satan, the unmarried and widows, the Lord, a brother with an unbelieving wife

**Narrative or argumentative sequence:**

1. Paul says they were bought at a price and therefore must glorify God in body and spirit, which are God's.
2. he turns to what they wrote and says it is good for a man not to touch a woman.
3. nevertheless, because of sexual immorality, each man is to have his own wife and each woman her own husband.
4. husband and wife are to render the affection due, and neither has authority over his or her own body, but the other does.
5. they are not to deprive one another except with consent for a time, to give themselves to fasting and prayer, and then come together again so Satan does not tempt them because of lack of self-control.
6. Paul says this as a concession, not as a commandment, and wishes all were as he himself, though each has his own gift from God.
7. he tells the unmarried and the widows it is good to remain as he is, but if they cannot exercise self-control they should marry, for it is better to marry than to burn with passion.
8. to the married he commands, yet not he but the Lord, that a wife is not to depart from her husband.
9. if she does depart she is to remain unmarried or be reconciled, and a husband is not to divorce his wife.
10. to the rest he, not the Lord, says that if a brother has a wife who does not believe and she is willing to live with him, he is not to divorce her.

**Explicit norms and causes:** Glorify God in body and spirit because they were bought at a price and are God's; it is good for a man not to touch a woman; because of sexual immorality each is to have his or her own spouse; render due affection; neither spouse has authority over their own body; do not deprive one another except with consent for a time for fasting and prayer, then come together again; this is a concession, not a commandment; remain as Paul if unmarried or widowed, but marry if they cannot exercise self-control; a wife is not to depart; if she departs, remain unmarried or be reconciled; a husband is not to divorce his wife; a brother is not to divorce an unbelieving wife who is willing to live with him

**Ending or unresolved state:** The span closes with Paul's word, not the Lord's, that a brother must not divorce an unbelieving wife who is willing to live with him; it does not show her side of the case, an unwilling spouse, or any enacted outcome

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Declare the addressees bought at a price and command them to glorify God in body and spirit, which are God's | bound / contain; law = they were bought at a price; body and spirit are God's | telos: glorify God in body and spirit because they are God's; boundedness: purchase at a price; body and spirit named as God's; trajectory: undecided; reference: participation: body and spirit belong to God without being identified as God | 1CO.6:20 |
| Answer their letter that it is good not to touch a woman, yet because of sexual immorality pair each with an own spouse under mutual due affection and mutual body-authority, forbidding deprivation except consented time for fasting and prayer before coming together again | bound / contain; law = each man his own wife and each woman her own husband; mutual due affection; neither has authority over their own body; do not deprive except with consent for a time for fasting and prayer, then come together again | telos: because of sexual immorality each has an own spouse; prevent Satan tempting through lack of self-control; boundedness: own-wife and own-husband pairing; mutual body-authority; deprivation only by consent, for a time, for fasting and prayer, then reunion; trajectory: loop; reference: participation: two spouses remain distinct while each holds authority over the other's body | 1CO.7:1-1CO.7:5 |
| Call remaining as Paul a concession-framed good and a gift, and direct those who cannot exercise self-control to marry rather than burn with passion | bound / contain; law = this is a concession, not a commandment; each has his own gift from God; it is good to remain as Paul is; if they cannot exercise self-control, let them marry | telos: it is good to remain as Paul is; if they cannot exercise self-control, marry rather than burn with passion; boundedness: Paul's concession rather than commandment; gift from God, one in this manner and another in that; address limited to the unmarried and the widows; trajectory: undecided; reference: undecided | 1CO.7:6-1CO.7:9 |
| Command the married, as the Lord's word not Paul's, that a wife not depart, and if she does, remain unmarried or be reconciled, and that a husband not divorce his wife | bound / contain; law = a wife is not to depart from her husband; if she departs, remain unmarried or be reconciled; a husband is not to divorce his wife; the Lord commands this, not Paul | telos: keep the marriage; if a wife departs, remain unmarried or be reconciled rather than take another course; boundedness: the Lord's command to the married; remaining unmarried or reconciliation as the only named paths after departure; trajectory: undecided; reference: undecided | 1CO.7:10-1CO.7:11 |
| Tell the rest, as Paul's word not the Lord's, that a brother must not divorce an unbelieving wife who is willing to live with him | bound / contain; law = if she is willing to live with him, let him not divorce her; Paul says this, not the Lord | telos: do not divorce an unbelieving wife who is willing to live with him; boundedness: her willingness to live with him; Paul's word addressed to the rest, distinct from the Lord's command; trajectory: undecided; reference: participation: she does not believe, yet may still live with him | 1CO.7:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name the price of the purchase, quote the letter they wrote, or show what follows if the unbelieving wife is unwilling to live with him.
- **Counterevidence or residue:** Paul calls not touching a woman good and wishes all were as he is, yet he also commands each to have a spouse because of sexual immorality.
- **Failed scale port:** The purchase of body and spirit does not recur as the same relation at the scale of divorce or mixed marriage.
- **What would falsify or revise the reading:** A following verse that licensed a departed wife to marry another man, or that detached the body from being God's, would revise the standing limits claimed here.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees were bought at a price; therefore they are to glorify God in body and spirit, which are God's. | attested | 1CO.6:20 | Direct |
| Concerning the things of which they wrote, Paul says it is good for a man not to touch a woman. | attested | 1CO.7:1 | Direct |
| Because of sexual immorality, each man is to have his own wife, and each woman her own husband. | attested | 1CO.7:2 | Direct |
| The husband is to render to his wife the affection due her, and likewise the wife to her husband; the wife does not have authority over her own body, but the husband does, and likewise the husband does not have authority over his own body, but the wife does. | attested | 1CO.7:3, 1CO.7:4 | Direct |
| They are not to deprive one another except with consent for a time, that they may give themselves to fasting and prayer, and are to come together again so that Satan does not tempt them because of their lack of self-control. | attested | 1CO.7:5 | Direct |
| Paul says this as a concession, not as a commandment; he wishes all men were even as he himself, but each one has his own gift from God, one in this manner and another in that. | attested | 1CO.7:6, 1CO.7:7 | Direct |
| To the unmarried and the widows, it is good to remain even as Paul is, but if they cannot exercise self-control they are to marry, for it is better to marry than to burn with passion. | attested | 1CO.7:8, 1CO.7:9 | Direct |
| To the married Paul commands, yet not he but the Lord: a wife is not to depart from her husband; if she does depart, she is to remain unmarried or be reconciled to her husband, and a husband is not to divorce his wife. | attested | 1CO.7:10, 1CO.7:11 | Direct |
| To the rest Paul, not the Lord, says: if any brother has a wife who does not believe, and she is willing to live with him, let him not divorce her. | attested | 1CO.7:12 | Direct |
