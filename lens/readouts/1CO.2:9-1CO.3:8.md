---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.2:9-1CO.3:8
citation: "1 Corinthians 2:9–3:8"
bookCode: 1CO
chapterIds: [1CO.2, 1CO.3]
historicalArc:
  genre: "epistle argument on how God's gifts are known and how named ministers relate to a divided church"
  actors: "God, the Spirit of God / Holy Spirit, Paul and fellow speakers (we), the natural man, he who is spiritual, the LORD, Christ, the Corinthian brethren, Apollos, the Lord who gave to each"
  sequence: "A quotation says eye, ear, and man's heart have not received the things God prepared for those who love Him; God has revealed them to us through His Spirit, who searches all things, even the deep things of God; as only a man's own spirit knows that man's things, only the Spirit of God knows the things of God; we received not the spirit of the world but the Spirit who is from God, that we might know what God freely gave; we also speak those things not in words man's wisdom teaches but which the Holy Spirit teaches, comparing spiritual things with spiritual; the natural man does not receive the things of the Spirit of God, for they are foolishness to him, and he cannot know them because they are spiritually discerned; he who is spiritual judges all things, yet he himself is rightly judged by no one; a quotation asks who has known the mind of the LORD that he may instruct Him, but we have the mind of Christ; Paul could not speak to the brethren as to spiritual people but as to carnal, as to babes in Christ; he fed them milk and not solid food, for they were not able to receive it and even now are still not able; they are still carnal, shown by envy, strife, and divisions among them and by behaving like mere men; when one says 'I am of Paul' and another 'I am of Apollos,' they are asked whether they are not carnal; Paul and Apollos are ministers through whom they believed, as the Lord gave to each one; Paul planted, Apollos watered, but God gave the increase; neither he who plants nor he who waters is anything, but God who gives the increase; he who plants and he who waters are one, and each will receive his own reward according to his own labor"
  norms: "God prepared things for those who love Him; only the Spirit of God knows the things of God; the received Spirit is from God, not of the world, so that they might know what God freely gave; speech uses words the Holy Spirit teaches, not man's wisdom; the natural man does not receive or know the things of the Spirit, because they are spiritually discerned; he who is spiritual judges all things and is rightly judged by no one; envy, strife, divisions, and 'I am of Paul' / 'I am of Apollos' mark carnal behavior like mere men; Paul and Apollos are ministers through whom they believed, as the Lord gave to each; God gives the increase; neither planter nor waterer is anything; planter and waterer are one; each receives his own reward according to his own labor"
  ending: "The span closes by calling planter and waterer one and saying each will receive his own reward according to his own labor; it does not show that reward given, the increase unfolding, or the brethren becoming able to receive solid food."
moves:
  - id: M1
    description: "reveal through the Spirit what eye, ear, and heart of man have not received"
    operator: bound-contain
    roles:
      formBearer: "the things God prepared / the things of God"
      formServer: "the Spirit of God, who searches and reveals"
      formDissolver: "none named"
      law: "no one knows the things of God except the Spirit of God"
    discriminators:
      telos: "that we might know the things freely given to us by God"
      boundedness: "the Spirit who is from God, not the spirit of the world; the spirit of the man which is in him"
      trajectory: "undecided"
      reference: "participation: they receive the Spirit from God and so know, while only the Spirit of God knows God's things"
    witness: "1CO.2:9-1CO.2:12"
  - id: M2
    description: "speak Spirit-taught things the natural man cannot receive and the spiritual one judges"
    operator: bound-contain
    roles:
      formBearer: "the things of the Spirit of God"
      formServer: "the Holy Spirit who teaches the words; he who is spiritual"
      formDissolver: "none named"
      law: "they are spiritually discerned; words the Holy Spirit teaches, not man's wisdom"
    discriminators:
      telos: "speak what the Holy Spirit teaches and keep the things spiritually discerned"
      boundedness: "words which the Holy Spirit teaches; spiritually discerned"
      trajectory: "undecided"
      reference: "participation: comparing spiritual things with spiritual, and having the mind of Christ without claiming to instruct the LORD"
    witness: "1CO.2:13-1CO.2:16"
  - id: M3
    description: "feed the brethren milk not solid food and name their divisions and slogans as carnal"
    operator: bound-contain
    roles:
      formBearer: "the brethren addressed as babes in Christ"
      formServer: "Paul feeding milk"
      formDissolver: "none named"
      law: "milk and not solid food while they are not able to receive it"
    discriminators:
      telos: "feed only what they can receive and mark envy, strife, divisions, and party slogans as carnal"
      boundedness: "milk not solid food; until now, and even now they are still not able"
      trajectory: "undecided"
      reference: "babes in Christ keeps them in Christ at milk; 'I am of Paul' and 'I am of Apollos' treat ministers as the one they belong to"
    witness: "1CO.3:1-1CO.3:4"
  - id: M4
    description: "name Paul and Apollos as ministers who plant and water while God gives the increase"
    operator: bound-contain
    roles:
      formBearer: "those who believed / the increase"
      formServer: "Paul and Apollos as ministers who plant and water"
      formDissolver: "none named"
      law: "God gives the increase; the Lord gave to each; each receives reward according to his own labor"
    discriminators:
      telos: "God gives the increase; ministers are those through whom they believed; planter and waterer are one"
      boundedness: "as the Lord gave to each one; reward according to his own labor"
      trajectory: "undecided"
      reference: "participation: ministers through whom they believed, distinct from God who gives the increase"
    witness: "1CO.3:5-1CO.3:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names a future reward according to labor but never shows that reward paid or the brethren becoming able to receive solid food."
  counterevidence: "After saying the spiritual one is judged by no one and we have the mind of Christ, Paul cannot speak to these brethren as spiritual people."
  failedScalePort: "The planting-watering-increase figure stays with ministerial labor and does not reappear at a bodily or cosmic scale in this span."
  falsify: "A wording that made Paul or Apollos the giver of increase, or that treated the party slogans as spiritual discernment, would revise the instrument-bound on ministers."
confidenceLedger:
  - id: c1
    claim: "Eye has not seen, nor ear heard, nor have entered into the heart of man the things which God has prepared for those who love Him."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:9'}]
    inference: null
  - id: c2
    claim: "God has revealed them to us through His Spirit, who searches all things, yes, the deep things of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:10'}]
    inference: null
  - id: c3
    claim: "No one knows the things of God except the Spirit of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:11'}]
    inference: null
  - id: c4
    claim: "We have received not the spirit of the world but the Spirit who is from God, that we might know the things that have been freely given to us by God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:12'}]
    inference: null
  - id: c5
    claim: "These things we speak not in words which man's wisdom teaches but which the Holy Spirit teaches, comparing spiritual things with spiritual."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:13'}]
    inference: null
  - id: c6
    claim: "The natural man does not receive the things of the Spirit of God, for they are foolishness to him; nor can he know them, because they are spiritually discerned."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:14'}]
    inference: null
  - id: c7
    claim: "He who is spiritual judges all things, yet he himself is rightly judged by no one."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:15'}]
    inference: null
  - id: c8
    claim: "We have the mind of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:16'}]
    inference: null
  - id: c9
    claim: "Paul could not speak to the brethren as to spiritual people but as to carnal, as to babes in Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:1'}]
    inference: null
  - id: c10
    claim: "He fed them with milk and not with solid food, for until now they were not able to receive it, and even now they are still not able."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:2'}]
    inference: null
  - id: c11
    claim: "They are still carnal, for envy, strife, and divisions among them show they are behaving like mere men."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:3'}]
    inference: null
  - id: c12
    claim: "When one says, 'I am of Paul,' and another, 'I am of Apollos,' they are called carnal."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:4'}]
    inference: null
  - id: c13
    claim: "Paul and Apollos are ministers through whom they believed, as the Lord gave to each one."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:5'}]
    inference: null
  - id: c14
    claim: "Paul planted, Apollos watered, but God gave the increase."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:6'}]
    inference: null
  - id: c15
    claim: "Neither he who plants is anything, nor he who waters, but God who gives the increase."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:7'}]
    inference: null
  - id: c16
    claim: "He who plants and he who waters are one, and each one will receive his own reward according to his own labor."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:8'}]
    inference: null
textDefects:
  - ref: 1CO.2:16
    kind: mash
    note: "punctuation glued to next word"
projection:
  status: approved
  note: "Eye has not seen, nor ear heard, nor have entered into the heart of man the things which God has prepared for those who love Him (1 Corinthians 2:9). God has revealed them to us through His Spirit, who searches all things, yes, the deep things of God (1 Corinthians 2:10). No one knows the things of God except the Spirit of God (1 Corinthians 2:11). We have received not the spirit of the world but the Spirit who is from God, that we might know the things that have been freely given to us by God (1 Corinthians 2:12). We have the mind of Christ (1 Corinthians 2:16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 2:9–3:8 — Symbolic Lens

**Span:** 1CO.2:9–1CO.3:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument on how God's gifts are known and how named ministers relate to a divided church

**Actors and stated stakes:** God, the Spirit of God / Holy Spirit, Paul and fellow speakers (we), the natural man, he who is spiritual, the LORD, Christ, the Corinthian brethren, Apollos, the Lord who gave to each

**Narrative or argumentative sequence:**

1. A quotation says eye, ear, and man's heart have not received the things God prepared for those who love Him.
2. God has revealed them to us through His Spirit, who searches all things, even the deep things of God.
3. as only a man's own spirit knows that man's things, only the Spirit of God knows the things of God.
4. we received not the spirit of the world but the Spirit who is from God, that we might know what God freely gave.
5. we also speak those things not in words man's wisdom teaches but which the Holy Spirit teaches, comparing spiritual things with spiritual.
6. the natural man does not receive the things of the Spirit of God, for they are foolishness to him, and he cannot know them because they are spiritually discerned.
7. he who is spiritual judges all things, yet he himself is rightly judged by no one.
8. a quotation asks who has known the mind of the LORD that he may instruct Him, but we have the mind of Christ.
9. Paul could not speak to the brethren as to spiritual people but as to carnal, as to babes in Christ.
10. he fed them milk and not solid food, for they were not able to receive it and even now are still not able.
11. they are still carnal, shown by envy, strife, and divisions among them and by behaving like mere men.
12. when one says 'I am of Paul' and another 'I am of Apollos,' they are asked whether they are not carnal.
13. Paul and Apollos are ministers through whom they believed, as the Lord gave to each one.
14. Paul planted, Apollos watered, but God gave the increase.
15. neither he who plants nor he who waters is anything, but God who gives the increase.
16. he who plants and he who waters are one, and each will receive his own reward according to his own labor.

**Explicit norms and causes:** God prepared things for those who love Him; only the Spirit of God knows the things of God; the received Spirit is from God, not of the world, so that they might know what God freely gave; speech uses words the Holy Spirit teaches, not man's wisdom; the natural man does not receive or know the things of the Spirit, because they are spiritually discerned; he who is spiritual judges all things and is rightly judged by no one; envy, strife, divisions, and 'I am of Paul' / 'I am of Apollos' mark carnal behavior like mere men; Paul and Apollos are ministers through whom they believed, as the Lord gave to each; God gives the increase; neither planter nor waterer is anything; planter and waterer are one; each receives his own reward according to his own labor

**Ending or unresolved state:** The span closes by calling planter and waterer one and saying each will receive his own reward according to his own labor; it does not show that reward given, the increase unfolding, or the brethren becoming able to receive solid food.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| reveal through the Spirit what eye, ear, and heart of man have not received | bound / contain; law = no one knows the things of God except the Spirit of God | telos: that we might know the things freely given to us by God; boundedness: the Spirit who is from God, not the spirit of the world; the spirit of the man which is in him; trajectory: undecided; reference: participation: they receive the Spirit from God and so know, while only the Spirit of God knows God's things | 1CO.2:9-1CO.2:12 |
| speak Spirit-taught things the natural man cannot receive and the spiritual one judges | bound / contain; law = they are spiritually discerned; words the Holy Spirit teaches, not man's wisdom | telos: speak what the Holy Spirit teaches and keep the things spiritually discerned; boundedness: words which the Holy Spirit teaches; spiritually discerned; trajectory: undecided; reference: participation: comparing spiritual things with spiritual, and having the mind of Christ without claiming to instruct the LORD | 1CO.2:13-1CO.2:16 |
| feed the brethren milk not solid food and name their divisions and slogans as carnal | bound / contain; law = milk and not solid food while they are not able to receive it | telos: feed only what they can receive and mark envy, strife, divisions, and party slogans as carnal; boundedness: milk not solid food; until now, and even now they are still not able; trajectory: undecided; reference: babes in Christ keeps them in Christ at milk; 'I am of Paul' and 'I am of Apollos' treat ministers as the one they belong to | 1CO.3:1-1CO.3:4 |
| name Paul and Apollos as ministers who plant and water while God gives the increase | bound / contain; law = God gives the increase; the Lord gave to each; each receives reward according to his own labor | telos: God gives the increase; ministers are those through whom they believed; planter and waterer are one; boundedness: as the Lord gave to each one; reward according to his own labor; trajectory: undecided; reference: participation: ministers through whom they believed, distinct from God who gives the increase | 1CO.3:5-1CO.3:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names a future reward according to labor but never shows that reward paid or the brethren becoming able to receive solid food.
- **Counterevidence or residue:** After saying the spiritual one is judged by no one and we have the mind of Christ, Paul cannot speak to these brethren as spiritual people.
- **Failed scale port:** The planting-watering-increase figure stays with ministerial labor and does not reappear at a bodily or cosmic scale in this span.
- **What would falsify or revise the reading:** A wording that made Paul or Apollos the giver of increase, or that treated the party slogans as spiritual discernment, would revise the instrument-bound on ministers.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Eye has not seen, nor ear heard, nor have entered into the heart of man the things which God has prepared for those who love Him. | attested | 1CO.2:9 | Direct |
| God has revealed them to us through His Spirit, who searches all things, yes, the deep things of God. | attested | 1CO.2:10 | Direct |
| No one knows the things of God except the Spirit of God. | attested | 1CO.2:11 | Direct |
| We have received not the spirit of the world but the Spirit who is from God, that we might know the things that have been freely given to us by God. | attested | 1CO.2:12 | Direct |
| These things we speak not in words which man's wisdom teaches but which the Holy Spirit teaches, comparing spiritual things with spiritual. | attested | 1CO.2:13 | Direct |
| The natural man does not receive the things of the Spirit of God, for they are foolishness to him; nor can he know them, because they are spiritually discerned. | attested | 1CO.2:14 | Direct |
| He who is spiritual judges all things, yet he himself is rightly judged by no one. | attested | 1CO.2:15 | Direct |
| We have the mind of Christ. | attested | 1CO.2:16 | Direct |
| Paul could not speak to the brethren as to spiritual people but as to carnal, as to babes in Christ. | attested | 1CO.3:1 | Direct |
| He fed them with milk and not with solid food, for until now they were not able to receive it, and even now they are still not able. | attested | 1CO.3:2 | Direct |
| They are still carnal, for envy, strife, and divisions among them show they are behaving like mere men. | attested | 1CO.3:3 | Direct |
| When one says, 'I am of Paul,' and another, 'I am of Apollos,' they are called carnal. | attested | 1CO.3:4 | Direct |
| Paul and Apollos are ministers through whom they believed, as the Lord gave to each one. | attested | 1CO.3:5 | Direct |
| Paul planted, Apollos watered, but God gave the increase. | attested | 1CO.3:6 | Direct |
| Neither he who plants is anything, nor he who waters, but God who gives the increase. | attested | 1CO.3:7 | Direct |
| He who plants and he who waters are one, and each one will receive his own reward according to his own labor. | attested | 1CO.3:8 | Direct |
