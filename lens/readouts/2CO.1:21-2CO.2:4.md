---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.1:21-2CO.2:4
citation: "2 Corinthians 1:21–2:4"
bookCode: 2CO
chapterIds: [2CO.1, 2CO.2]
historicalArc:
  genre: "Pauline letter: an explanation of God’s establishing work, a withheld visit to Corinth, and a tearful letter sent instead of coming in sorrow."
  actors: "God, Christ, the Spirit, Paul (I/we), us with you, the Corinthians (you), the one made sorrowful by Paul"
  sequence: "God establishes us with you in Christ and has anointed us; God has sealed us and given the Spirit in our hearts as a guarantee; Paul calls God as witness against his soul that he came no more to Corinth to spare them; he denies dominion over their faith and names himself a fellow worker for their joy, for by faith they stand; he determined not to come again in sorrow; he asks who would make him glad if he made them sorrowful except the one made sorrowful by him; he wrote this very thing lest when he came he should have sorrow over those from whom he ought to have joy, having confidence that his joy is the joy of them all; he wrote out of much affliction and anguish of heart, with many tears, not that they should be grieved but that they might know the love he has so abundantly for them."
  norms: "God is called as witness against Paul’s soul; they do not have dominion over the Corinthians’ faith; they are fellow workers for joy; by faith the Corinthians stand; Paul ought to have joy from them; he wrote not that they should be grieved but that they might know his love."
  ending: "The span closes with the purpose of the letter: not grief but knowledge of Paul’s abundant love. It does not show the Corinthians receiving the letter, their reply, or Paul’s later coming."
moves:
  - id: M1
    description: "God establishes and anoints us with you in Christ, seals them, and gives the Spirit in their hearts as a guarantee."
    operator: bound-contain
    roles:
      formBearer: "us with you, established in Christ"
      formServer: "God, who establishes, anoints, seals, and gives the Spirit"
      formDissolver: "none named"
      law: "establishment in Christ; the Spirit given as a guarantee"
    discriminators:
      telos: "God establishes and anoints us with you in Christ and gives the Spirit as a guarantee."
      boundedness: "the company is established in Christ, sealed, and given the Spirit in the heart as a guarantee"
      trajectory: "undecided"
      reference: "participation: they are established in Christ as us with you, and the Spirit is given as a guarantee rather than as a stand-in that erases God"
    witness: "2CO.1:21-2CO.1:22"
  - id: M2
    description: "Paul calls God as witness against his soul that he stayed away from Corinth to spare them, and refuses dominion over their faith."
    operator: bound-contain
    roles:
      formBearer: "the Corinthians, who stand by faith"
      formServer: "Paul and company as fellow workers for their joy"
      formDissolver: "none named"
      law: "no dominion over their faith; by faith you stand; God as witness against Paul’s soul"
    discriminators:
      telos: "to spare you; fellow workers for your joy; by faith you stand"
      boundedness: "God is called as witness against Paul’s soul; the coming to Corinth is withheld; dominion over faith is refused"
      trajectory: "undecided"
      reference: "participation: they work with the Corinthians for joy and do not take dominion over their faith"
    witness: "2CO.1:23-2CO.1:24"
  - id: M3
    description: "Paul determines not to come again in sorrow, because the one he made sorrowful would be the one who makes him glad."
    operator: bound-contain
    roles:
      formBearer: "you, whom a coming in sorrow would make sorrowful"
      formServer: "Paul, determining not to come again in sorrow"
      formDissolver: "none named"
      law: "I would not come again to you in sorrow"
    discriminators:
      telos: "not to come again in sorrow, because the one made sorrowful would be the one who makes Paul glad"
      boundedness: "the determination within himself not to come again to them in sorrow"
      trajectory: "undecided"
      reference: "participation: gladness and sorrow are shared between Paul and the one he would make sorrowful, without collapsing the two"
    witness: "2CO.2:1-2CO.2:2"
  - id: M4
    description: "Paul writes from affliction and tears so that a coming would yield shared joy, and so they might know his love rather than be grieved."
    operator: bound-contain
    roles:
      formBearer: "the shared joy Paul says he ought to have from them all"
      formServer: "Paul writing from affliction and tears"
      formDissolver: "none named"
      law: "he ought to have joy from them; not that they should be grieved but that they might know his love"
    discriminators:
      telos: "lest when he came he should have sorrow over those from whom he ought to have joy; not that they should be grieved but that they might know his love"
      boundedness: "the letter written instead of a sorrowful coming; purpose limited to making love known rather than grieving"
      trajectory: "undecided"
      reference: "participation: my joy is the joy of you all, and love is made known without erasing writer and readers"
    witness: "2CO.2:3-2CO.2:4"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names a withheld coming and a letter written with tears, but it does not show the Corinthians receiving that letter or Paul arriving later."
  counterevidence: "Paul still speaks of a future coming and of confidence in shared joy, which resists reading the tearful letter as a finished descent with return already accomplished."
  failedScalePort: "The heart-seal and Spirit-guarantee do not get shown as the same relation as the withheld visit and the letter, so no scale port is claimed."
  falsify: "The reading would need revision if the span showed Paul claiming dominion over their faith, coming in order to grieve them, or treating the seal as a license to undo their standing."
confidenceLedger:
  - id: c1
    claim: "God establishes us with you in Christ and has anointed us."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:21'}]
    inference: null
  - id: c2
    claim: "God has sealed us and given us the Spirit in our hearts as a guarantee."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:22'}]
    inference: null
  - id: c3
    claim: "Paul calls God as witness against his soul that to spare them he came no more to Corinth."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:23'}]
    inference: null
  - id: c4
    claim: "They do not have dominion over the Corinthians’ faith but are fellow workers for their joy; by faith the Corinthians stand."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.1:24'}]
    inference: null
  - id: c5
    claim: "Paul determined within himself that he would not come again to them in sorrow."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:1'}]
    inference: null
  - id: c6
    claim: "If Paul makes them sorrowful, the one who makes him glad is the one made sorrowful by him."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:2'}]
    inference: null
  - id: c7
    claim: "Paul wrote this very thing lest when he came he should have sorrow over those from whom he ought to have joy, having confidence that his joy is the joy of them all."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:3'}]
    inference: null
  - id: c8
    claim: "Out of much affliction and anguish of heart, with many tears, he wrote not that they should be grieved but that they might know the love he has so abundantly for them."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:4'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "God establishes us with you in Christ and has anointed us (2 Corinthians 1:21). God has sealed us and given us the Spirit in our hearts as a guarantee (2 Corinthians 1:22). Paul calls God as witness against his soul that to spare them he came no more to Corinth (2 Corinthians 1:23). They do not have dominion over the Corinthians’ faith but are fellow workers for their joy; by faith the Corinthians stand (2 Corinthians 1:24). Paul determined within himself that he would not come again to them in sorrow (2 Corinthians 2:1)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 1:21–2:4 — Symbolic Lens

**Span:** 2CO.1:21–2CO.2:4  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline letter: an explanation of God’s establishing work, a withheld visit to Corinth, and a tearful letter sent instead of coming in sorrow.

**Actors and stated stakes:** God, Christ, the Spirit, Paul (I/we), us with you, the Corinthians (you), the one made sorrowful by Paul

**Narrative or argumentative sequence:**

1. God establishes us with you in Christ and has anointed us.
2. God has sealed us and given the Spirit in our hearts as a guarantee.
3. Paul calls God as witness against his soul that he came no more to Corinth to spare them.
4. he denies dominion over their faith and names himself a fellow worker for their joy, for by faith they stand.
5. he determined not to come again in sorrow.
6. he asks who would make him glad if he made them sorrowful except the one made sorrowful by him.
7. he wrote this very thing lest when he came he should have sorrow over those from whom he ought to have joy, having confidence that his joy is the joy of them all.
8. he wrote out of much affliction and anguish of heart, with many tears, not that they should be grieved but that they might know the love he has so abundantly for them.

**Explicit norms and causes:** God is called as witness against Paul’s soul; they do not have dominion over the Corinthians’ faith; they are fellow workers for joy; by faith the Corinthians stand; Paul ought to have joy from them; he wrote not that they should be grieved but that they might know his love.

**Ending or unresolved state:** The span closes with the purpose of the letter: not grief but knowledge of Paul’s abundant love. It does not show the Corinthians receiving the letter, their reply, or Paul’s later coming.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| God establishes and anoints us with you in Christ, seals them, and gives the Spirit in their hearts as a guarantee. | bound / contain; law = establishment in Christ; the Spirit given as a guarantee | telos: God establishes and anoints us with you in Christ and gives the Spirit as a guarantee.; boundedness: the company is established in Christ, sealed, and given the Spirit in the heart as a guarantee; trajectory: undecided; reference: participation: they are established in Christ as us with you, and the Spirit is given as a guarantee rather than as a stand-in that erases God | 2CO.1:21-2CO.1:22 |
| Paul calls God as witness against his soul that he stayed away from Corinth to spare them, and refuses dominion over their faith. | bound / contain; law = no dominion over their faith; by faith you stand; God as witness against Paul’s soul | telos: to spare you; fellow workers for your joy; by faith you stand; boundedness: God is called as witness against Paul’s soul; the coming to Corinth is withheld; dominion over faith is refused; trajectory: undecided; reference: participation: they work with the Corinthians for joy and do not take dominion over their faith | 2CO.1:23-2CO.1:24 |
| Paul determines not to come again in sorrow, because the one he made sorrowful would be the one who makes him glad. | bound / contain; law = I would not come again to you in sorrow | telos: not to come again in sorrow, because the one made sorrowful would be the one who makes Paul glad; boundedness: the determination within himself not to come again to them in sorrow; trajectory: undecided; reference: participation: gladness and sorrow are shared between Paul and the one he would make sorrowful, without collapsing the two | 2CO.2:1-2CO.2:2 |
| Paul writes from affliction and tears so that a coming would yield shared joy, and so they might know his love rather than be grieved. | bound / contain; law = he ought to have joy from them; not that they should be grieved but that they might know his love | telos: lest when he came he should have sorrow over those from whom he ought to have joy; not that they should be grieved but that they might know his love; boundedness: the letter written instead of a sorrowful coming; purpose limited to making love known rather than grieving; trajectory: undecided; reference: participation: my joy is the joy of you all, and love is made known without erasing writer and readers | 2CO.2:3-2CO.2:4 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names a withheld coming and a letter written with tears, but it does not show the Corinthians receiving that letter or Paul arriving later.
- **Counterevidence or residue:** Paul still speaks of a future coming and of confidence in shared joy, which resists reading the tearful letter as a finished descent with return already accomplished.
- **Failed scale port:** The heart-seal and Spirit-guarantee do not get shown as the same relation as the withheld visit and the letter, so no scale port is claimed.
- **What would falsify or revise the reading:** The reading would need revision if the span showed Paul claiming dominion over their faith, coming in order to grieve them, or treating the seal as a license to undo their standing.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| God establishes us with you in Christ and has anointed us. | attested | 2CO.1:21 | Direct |
| God has sealed us and given us the Spirit in our hearts as a guarantee. | attested | 2CO.1:22 | Direct |
| Paul calls God as witness against his soul that to spare them he came no more to Corinth. | attested | 2CO.1:23 | Direct |
| They do not have dominion over the Corinthians’ faith but are fellow workers for their joy; by faith the Corinthians stand. | attested | 2CO.1:24 | Direct |
| Paul determined within himself that he would not come again to them in sorrow. | attested | 2CO.2:1 | Direct |
| If Paul makes them sorrowful, the one who makes him glad is the one made sorrowful by him. | attested | 2CO.2:2 | Direct |
| Paul wrote this very thing lest when he came he should have sorrow over those from whom he ought to have joy, having confidence that his joy is the joy of them all. | attested | 2CO.2:3 | Direct |
| Out of much affliction and anguish of heart, with many tears, he wrote not that they should be grieved but that they might know the love he has so abundantly for them. | attested | 2CO.2:4 | Direct |
