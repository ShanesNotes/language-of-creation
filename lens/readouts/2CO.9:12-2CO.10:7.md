---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.9:12-2CO.10:7
citation: "2 Corinthians 9:12–10:7"
bookCode: 2CO
chapterIds: [2CO.9, 2CO.10]
historicalArc:
  genre: "Pauline epistle: collection-ministry results, then an apostolic plea and warfare argument"
  actors: "Paul, the addressees, the saints, the ministry's recipients who glorify God and pray, God, Christ, some who think Paul walks according to the flesh, anyone convinced he is Christ's"
  sequence: "The administration of this service supplies the needs of the saints and abounds through many thanksgivings to God; through the proof of this ministry they glorify God for the obedience of the addressees' confession to the gospel of Christ and for liberal sharing with them and all men; they pray for the addressees and long for them because of the exceeding grace of God in them; thanks is given to God for His indescribable gift; Paul himself pleads by the meekness and gentleness of Christ, lowly in presence among them but bold toward them when absent; he begs that when present he may not be bold with the confidence he intends against some who think they walk according to the flesh; though they walk in the flesh they do not war according to the flesh; the weapons of their warfare are not carnal but mighty in God for pulling down strongholds; they cast down arguments and every high thing that exalts itself against the knowledge of God and bring every thought into captivity to the obedience of Christ; they stand ready to punish all disobedience when the addressees' obedience is fulfilled; he asks whether they look at things according to the outward appearance and tells anyone convinced he is Christ's to consider that just as he is Christ's, even so they are Christ's"
  norms: "The service supplies the saints' needs and yields thanksgivings to God; obedience of confession to the gospel of Christ; liberal sharing; meekness and gentleness of Christ; not warring according to the flesh; weapons mighty in God; every thought captive to the obedience of Christ; punishment of all disobedience when your obedience is fulfilled; anyone Christ's must consider that Paul and company are Christ's as well"
  ending: "The span closes with Paul's question about outward appearance and his claim that he and his company are Christ's just as the self-convinced person is; it does not show the visit, the reserved boldness used, the strongholds actually pulled down, or the punishment of disobedience"
moves:
  - id: M1
    description: "The administered service supplies the saints' needs and abounds in thanksgivings to God, while its proof draws glory for the givers' confession and the recipients' prayer"
    operator: bound-contain
    roles:
      formBearer: "the saints"
      formServer: "the addressees' administered service and liberal sharing"
      formDissolver: "none named"
      law: "the gospel of Christ"
    discriminators:
      telos: "supplies the needs of the saints and yields thanksgivings and glory to God"
      boundedness: "the administration of this service; the proof of this ministry"
      trajectory: "undecided"
      reference: "participation: confession to the gospel of Christ and the grace of God in the givers, with God, givers, and recipients kept distinct"
    witness: "2CO.9:12-2CO.9:15"
  - id: M2
    description: "Paul pleads by the meekness and gentleness of Christ that he not have to be bold in person against some who think they walk according to the flesh"
    operator: bound-contain
    roles:
      formBearer: "Paul's apostolic presence among the addressees"
      formServer: "Paul pleading by the meekness and gentleness of Christ"
      formDissolver: "none named"
      law: "the meekness and gentleness of Christ"
    discriminators:
      telos: "he begs that when present he may not have to be bold against some"
      boundedness: "when I am present; boldness reserved against some; the meekness and gentleness of Christ as the mode of the plea"
      trajectory: "undecided"
      reference: "participation: he pleads by the meekness and gentleness of Christ without claiming to be Christ"
    witness: "2CO.10:1-2CO.10:2"
  - id: M3
    description: "Walking in the flesh they refuse to war according to the flesh, pull down strongholds, cast down arguments and every high thing against the knowledge of God, bring every thought into captivity to the obedience of Christ, and stand ready to punish disobedience when the addressees' obedience is fulfilled"
    operator: bound-contain
    roles:
      formBearer: "the knowledge of God"
      formServer: "Paul and company, with weapons mighty in God"
      formDissolver: "every high thing that exalts itself against the knowledge of God"
      law: "the obedience of Christ"
    discriminators:
      telos: "pull down strongholds, cast down what exalts itself against the knowledge of God, and take every thought captive to the obedience of Christ"
      boundedness: "weapons mighty in God; captivity to the obedience of Christ; punishment gated until your obedience is fulfilled"
      trajectory: "undecided"
      reference: "participation: weapons mighty in God and thoughts held to the obedience of Christ, distinction from God and Christ kept"
    witness: "2CO.10:3-2CO.10:6"
  - id: M4
    description: "Paul asks whether they look at things according to the outward appearance and tells anyone convinced he is Christ's to consider that just as he is Christ's, even so Paul and company are Christ's"
    operator: test
    roles:
      formBearer: "anyone convinced in himself that he is Christ's"
      formServer: "Paul applying the question and the command to consider again"
      formDissolver: "none named"
      law: "just as he is Christ's, even so we are Christ's"
    discriminators:
      telos: "correct looking by outward appearance and have the self-convinced person consider that Paul and company are Christ's as well"
      boundedness: "the consideration is in himself; the shared claim is being Christ's"
      trajectory: "undecided"
      reference: "participation: he and we share being Christ's without collapsing the two parties"
    witness: "2CO.10:7"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show the collection arriving, Paul becoming present, the reserved boldness used, or the punishment of disobedience after obedience is fulfilled."
  counterevidence: "The ministry is said to share with them and all men, and the thanksgiving for the gift is not joined by a stated cause to the plea that follows."
  failedScalePort: "Supplying the saints' needs and taking thoughts captive to Christ do not exhibit the same relation at two scales inside this span."
  falsify: "Tagging invert on the lowly-present and bold-absent contrast would fail once those lines are read as two named modes rather than a reversed hierarchy, and the warfare's bound-contain claim would fail if the high things were left standing or thoughts were not brought under Christ's obedience."
confidenceLedger:
  - id: c1
    claim: "The administration of this service supplies the needs of the saints and is abounding through many thanksgivings to God."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.9:12'}]
    inference: null
  - id: c2
    claim: "Through the proof of this ministry they glorify God for the obedience of the addressees' confession to the gospel of Christ and for liberal sharing with them and all men."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.9:13'}]
    inference: null
  - id: c3
    claim: "By their prayer for the addressees they long for them because of the exceeding grace of God in them."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.9:14'}]
    inference: null
  - id: c4
    claim: "Thanks be to God for His indescribable gift."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.9:15'}]
    inference: null
  - id: c5
    claim: "Paul himself pleads by the meekness and gentleness of Christ; in presence he is lowly among them, but being absent he is bold toward them."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:1'}]
    inference: null
  - id: c6
    claim: "He begs that when he is present he may not be bold with that confidence by which he intends to be bold against some who think of them as if they walked according to the flesh."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:2'}]
    inference: null
  - id: c7
    claim: "Though they walk in the flesh, they do not war according to the flesh."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:3'}]
    inference: null
  - id: c8
    claim: "The weapons of their warfare are not carnal but mighty in God for pulling down strongholds."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:4'}]
    inference: null
  - id: c9
    claim: "They cast down arguments and every high thing that exalts itself against the knowledge of God, bringing every thought into captivity to the obedience of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:5'}]
    inference: null
  - id: c10
    claim: "They are ready to punish all disobedience when the addressees' obedience is fulfilled."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:6'}]
    inference: null
  - id: c11
    claim: "Paul asks whether they look at things according to the outward appearance, and says that if anyone is convinced in himself that he is Christ's, just as he is Christ's, even so they are Christ's."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.10:7'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The administration of this service supplies the needs of the saints and is abounding through many thanksgivings to God (2 Corinthians 9:12). Through the proof of this ministry they glorify God for the obedience of the addressees' confession to the gospel of Christ and for liberal sharing with them and all men (2 Corinthians 9:13). By their prayer for the addressees they long for them because of the exceeding grace of God in them (2 Corinthians 9:14). Thanks be to God for His indescribable gift (2 Corinthians 9:15)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 9:12–10:7 — Symbolic Lens

**Span:** 2CO.9:12–2CO.10:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline epistle: collection-ministry results, then an apostolic plea and warfare argument

**Actors and stated stakes:** Paul, the addressees, the saints, the ministry's recipients who glorify God and pray, God, Christ, some who think Paul walks according to the flesh, anyone convinced he is Christ's

**Narrative or argumentative sequence:**

1. The administration of this service supplies the needs of the saints and abounds through many thanksgivings to God.
2. through the proof of this ministry they glorify God for the obedience of the addressees' confession to the gospel of Christ and for liberal sharing with them and all men.
3. they pray for the addressees and long for them because of the exceeding grace of God in them.
4. thanks is given to God for His indescribable gift.
5. Paul himself pleads by the meekness and gentleness of Christ, lowly in presence among them but bold toward them when absent.
6. he begs that when present he may not be bold with the confidence he intends against some who think they walk according to the flesh.
7. though they walk in the flesh they do not war according to the flesh.
8. the weapons of their warfare are not carnal but mighty in God for pulling down strongholds.
9. they cast down arguments and every high thing that exalts itself against the knowledge of God and bring every thought into captivity to the obedience of Christ.
10. they stand ready to punish all disobedience when the addressees' obedience is fulfilled.
11. he asks whether they look at things according to the outward appearance and tells anyone convinced he is Christ's to consider that just as he is Christ's, even so they are Christ's.

**Explicit norms and causes:** The service supplies the saints' needs and yields thanksgivings to God; obedience of confession to the gospel of Christ; liberal sharing; meekness and gentleness of Christ; not warring according to the flesh; weapons mighty in God; every thought captive to the obedience of Christ; punishment of all disobedience when your obedience is fulfilled; anyone Christ's must consider that Paul and company are Christ's as well

**Ending or unresolved state:** The span closes with Paul's question about outward appearance and his claim that he and his company are Christ's just as the self-convinced person is; it does not show the visit, the reserved boldness used, the strongholds actually pulled down, or the punishment of disobedience

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| The administered service supplies the saints' needs and abounds in thanksgivings to God, while its proof draws glory for the givers' confession and the recipients' prayer | bound / contain; law = the gospel of Christ | telos: supplies the needs of the saints and yields thanksgivings and glory to God; boundedness: the administration of this service; the proof of this ministry; trajectory: undecided; reference: participation: confession to the gospel of Christ and the grace of God in the givers, with God, givers, and recipients kept distinct | 2CO.9:12-2CO.9:15 |
| Paul pleads by the meekness and gentleness of Christ that he not have to be bold in person against some who think they walk according to the flesh | bound / contain; law = the meekness and gentleness of Christ | telos: he begs that when present he may not have to be bold against some; boundedness: when I am present; boldness reserved against some; the meekness and gentleness of Christ as the mode of the plea; trajectory: undecided; reference: participation: he pleads by the meekness and gentleness of Christ without claiming to be Christ | 2CO.10:1-2CO.10:2 |
| Walking in the flesh they refuse to war according to the flesh, pull down strongholds, cast down arguments and every high thing against the knowledge of God, bring every thought into captivity to the obedience of Christ, and stand ready to punish disobedience when the addressees' obedience is fulfilled | bound / contain; law = the obedience of Christ | telos: pull down strongholds, cast down what exalts itself against the knowledge of God, and take every thought captive to the obedience of Christ; boundedness: weapons mighty in God; captivity to the obedience of Christ; punishment gated until your obedience is fulfilled; trajectory: undecided; reference: participation: weapons mighty in God and thoughts held to the obedience of Christ, distinction from God and Christ kept | 2CO.10:3-2CO.10:6 |
| Paul asks whether they look at things according to the outward appearance and tells anyone convinced he is Christ's to consider that just as he is Christ's, even so Paul and company are Christ's | test; law = just as he is Christ's, even so we are Christ's | telos: correct looking by outward appearance and have the self-convinced person consider that Paul and company are Christ's as well; boundedness: the consideration is in himself; the shared claim is being Christ's; trajectory: undecided; reference: participation: he and we share being Christ's without collapsing the two parties | 2CO.10:7 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show the collection arriving, Paul becoming present, the reserved boldness used, or the punishment of disobedience after obedience is fulfilled.
- **Counterevidence or residue:** The ministry is said to share with them and all men, and the thanksgiving for the gift is not joined by a stated cause to the plea that follows.
- **Failed scale port:** Supplying the saints' needs and taking thoughts captive to Christ do not exhibit the same relation at two scales inside this span.
- **What would falsify or revise the reading:** Tagging invert on the lowly-present and bold-absent contrast would fail once those lines are read as two named modes rather than a reversed hierarchy, and the warfare's bound-contain claim would fail if the high things were left standing or thoughts were not brought under Christ's obedience.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The administration of this service supplies the needs of the saints and is abounding through many thanksgivings to God. | attested | 2CO.9:12 | Direct |
| Through the proof of this ministry they glorify God for the obedience of the addressees' confession to the gospel of Christ and for liberal sharing with them and all men. | attested | 2CO.9:13 | Direct |
| By their prayer for the addressees they long for them because of the exceeding grace of God in them. | attested | 2CO.9:14 | Direct |
| Thanks be to God for His indescribable gift. | attested | 2CO.9:15 | Direct |
| Paul himself pleads by the meekness and gentleness of Christ; in presence he is lowly among them, but being absent he is bold toward them. | attested | 2CO.10:1 | Direct |
| He begs that when he is present he may not be bold with that confidence by which he intends to be bold against some who think of them as if they walked according to the flesh. | attested | 2CO.10:2 | Direct |
| Though they walk in the flesh, they do not war according to the flesh. | attested | 2CO.10:3 | Direct |
| The weapons of their warfare are not carnal but mighty in God for pulling down strongholds. | attested | 2CO.10:4 | Direct |
| They cast down arguments and every high thing that exalts itself against the knowledge of God, bringing every thought into captivity to the obedience of Christ. | attested | 2CO.10:5 | Direct |
| They are ready to punish all disobedience when the addressees' obedience is fulfilled. | attested | 2CO.10:6 | Direct |
| Paul asks whether they look at things according to the outward appearance, and says that if anyone is convinced in himself that he is Christ's, just as he is Christ's, even so they are Christ's. | attested | 2CO.10:7 | Direct |
