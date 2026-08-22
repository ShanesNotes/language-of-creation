---
schemaId: loc.lens-readout.v1
pericopeId: 1PE.1:1-1PE.2:10
citation: "1 Peter 1:1–2:10"
bookCode: 1PE
chapterIds: [1PE.1, 1PE.2]
historicalArc:
  genre: "Apostolic letter: Peter writes to elect pilgrims of the Dispersion in named Asia Minor provinces."
  actors: "Peter an apostle of Jesus Christ, God the Father, the Spirit, Jesus Christ, the elect addressees, prophets, gospel preachers, angels, men who reject the stone, disobedient people, builders"
  sequence: "Peter addresses the pilgrims of the Dispersion as elect according to the Father's foreknowledge, in sanctification of the Spirit, for obedience and sprinkling of the blood of Jesus Christ; he blesses God who according to mercy has begotten them again to a living hope through the resurrection of Jesus Christ from the dead; an inheritance incorruptible, undefiled, and unfading is reserved in heaven, and they are kept by God's power through faith for salvation ready to be revealed in the last time; they rejoice while, for a little while if need be, they have been grieved by various trials, so that the genuineness of their faith, tested by fire, may be found to praise, honor, and glory at the revelation of Jesus Christ; they love Him without having seen Him, believe without now seeing, and receive the salvation of their souls as the end of their faith; prophets inquired into this salvation, and the Spirit of Christ in them testified beforehand the sufferings of Christ and the glories that would follow; it was revealed that they ministered not to themselves but to the addressees, through those who preached the gospel by the Holy Spirit sent from heaven, things angels desire to look into; therefore they must gird up the loins of the mind, be sober, and rest hope fully on the grace to be brought at the revelation of Jesus Christ; as obedient children they must not conform to former lusts as in ignorance, but be holy in all conduct, because it is written, Be holy, for I am holy; calling on the Father who judges each one's work without partiality, they must conduct the time of their stay in fear; they were not redeemed with corruptible silver or gold from aimless conduct received by tradition from their fathers, but with the precious blood of Christ as of a lamb without blemish and without spot; He was foreordained before the foundation of the world and manifest in these last times; through Him they believe in God, who raised Him from the dead and gave Him glory, so that their faith and hope are in God; having purified their souls in obeying the truth, they must love one another, having been born again of incorruptible seed through the word of God which lives and abides forever; all flesh is as grass and its flower falls, but the word of the Lord endures forever, and this is the word preached to them as gospel; they must lay aside malice, deceit, hypocrisy, envy, and evil speaking, and as newborn babes desire the pure milk of the word to grow, if they have tasted that the Lord is gracious; coming to Him as to a living stone, rejected by men but chosen by God and precious, they also as living stones are being built up a spiritual house, a holy priesthood, to offer spiritual sacrifices acceptable to God through Jesus Christ; Scripture lays in Zion a chief cornerstone, elect and precious, and the one who believes on Him will not be put to shame; to those who believe He is precious, but to the disobedient the stone the builders rejected has become the chief cornerstone, a stone of stumbling and a rock of offense; they stumble, being disobedient to the word, to which they also were appointed; the addressees are a chosen generation, a royal priesthood, a holy nation, His own special people, to proclaim the praises of Him who called them out of darkness into His marvelous light; they once were not a people but now are the people of God, and they had not obtained mercy but now have obtained mercy."
  norms: "Obedience and sprinkling of the blood of Jesus Christ; gird the mind, be sober, and rest hope on the coming grace; do not conform to former lusts; be holy in all conduct, because it is written, Be holy, for I am holy; conduct the stay in fear before the Father who judges each one's work without partiality; love one another fervently with a pure heart; lay aside malice, deceit, hypocrisy, envy, and evil speaking; desire the pure milk of the word; believe on the cornerstone."
  ending: "The span closes by naming the addressees a people who now have mercy and must proclaim the praises of the one who called them out of darkness into light; it does not show the last-time revealing of salvation, the revelation of Jesus Christ, or the Father's judgment of each one's work."
moves:
  - id: M1
    description: "beget the addressees again to a living hope through the resurrection of Jesus Christ from the dead, reserving an inheritance and keeping them for salvation"
    operator: descend-return
    roles:
      formBearer: "Jesus Christ, raised from the dead"
      formServer: "God the Father, who begets them again according to mercy and keeps them by His power"
      formDissolver: "none named"
      law: "the resurrection of Jesus Christ from the dead"
    discriminators:
      telos: "a living hope, an incorruptible inheritance, and salvation ready to be revealed in the last time"
      boundedness: "the inheritance is reserved in heaven; they are kept by the power of God through faith; the revealing is dated to the last time"
      trajectory: "loop"
      reference: "participation: they are begotten again through His resurrection without being named as the raised one"
    witness: "1PE.1:3-1PE.1:5"
  - id: M2
    description: "grieve the addressees with various trials for a little while to prove the genuineness of their faith"
    operator: test
    roles:
      formBearer: "the genuineness of their faith"
      formServer: "none named"
      formDissolver: "none named"
      law: "faith more precious than gold that perishes, tested by fire"
    discriminators:
      telos: "that proven faith may be found to praise, honor, and glory at the revelation of Jesus Christ"
      boundedness: "now for a little while, if need be"
      trajectory: "undecided"
      reference: "undecided: gold-by-fire is a comparison of testing, not an identified copy of a source"
    witness: "1PE.1:6-1PE.1:7"
  - id: M3
    description: "command the addressees not to conform to former lusts but to be holy in all conduct during the time of their stay"
    operator: bound-contain
    roles:
      formBearer: "the addressees as obedient children"
      formServer: "none named"
      formDissolver: "former lusts, as in ignorance"
      law: "Be holy, for I am holy"
    discriminators:
      telos: "holiness in all conduct matching the one who called them"
      boundedness: "the written command; the time of their stay here; the Father who judges each one's work without partiality"
      trajectory: "undecided"
      reference: "participation: they are to be holy as He who called them is holy, without being named as that caller"
    witness: "1PE.1:13-1PE.1:17"
  - id: M4
    description: "redeem the addressees from ancestral aimless conduct with the precious blood of Christ as of an unblemished lamb, not with silver or gold"
    operator: bound-contain
    roles:
      formBearer: "the addressees, taken from aimless ancestral conduct"
      formServer: "Christ, as of a lamb without blemish and without spot"
      formDissolver: "none named"
      law: "a lamb without blemish and without spot"
    discriminators:
      telos: "redemption from aimless conduct received by tradition from their fathers"
      boundedness: "the unblemished and spotless qualification of the lamb; He was manifest in these last times for them"
      trajectory: "undecided"
      reference: "participation: His blood is as of a lamb; the addressees are not named as the lamb"
    witness: "1PE.1:18-1PE.1:19"
  - id: M5
    description: "beget them again of incorruptible seed through the abiding word, then have them lay aside malice and desire that word as milk"
    operator: bound-contain
    roles:
      formBearer: "the addressees, born again and addressed as newborn babes"
      formServer: "the word of God which lives and abides forever"
      formDissolver: "malice, deceit, hypocrisy, envy, and evil speaking, to be laid aside"
      law: "the word of God which lives and abides forever"
    discriminators:
      telos: "new birth through the word, brotherly love, and growth thereby"
      boundedness: "incorruptible seed against corruptible seed; the word endures while flesh withers as grass"
      trajectory: "undecided"
      reference: "participation: they are born through the word, which 1PE.1:25 identifies with the preached gospel, without becoming that word"
    witness: "1PE.1:22-1PE.2:3"
  - id: M6
    description: "build the addressees as living stones into a spiritual house and holy priesthood as they come to Him as to a living stone"
    operator: bound-contain
    roles:
      formBearer: "the addressees as living stones, being built a spiritual house"
      formServer: "Jesus Christ, the living stone they come to"
      formDissolver: "none named"
      law: "spiritual sacrifices acceptable to God through Jesus Christ"
    discriminators:
      telos: "a spiritual house and holy priesthood offering sacrifices acceptable to God through Jesus Christ"
      boundedness: "the house and priesthood; acceptability is through Jesus Christ"
      trajectory: "undecided"
      reference: "participation: they also are living stones while still coming to Him as to a living stone"
    witness: "1PE.2:4-1PE.2:5"
  - id: M7
    description: "make the stone rejected by the builders the chief cornerstone, precious to believers and a stumbling stone to the disobedient"
    operator: invert
    roles:
      formBearer: "the stone laid in Zion, which has become the chief cornerstone"
      formServer: "God, who lays the elect precious cornerstone"
      formDissolver: "the disobedient builders who reject the stone"
      law: "the Scripture that lays a chief cornerstone in Zion and names a stone of stumbling"
    discriminators:
      telos: "the believer will by no means be put to shame; the disobedient stumble, being disobedient to the word"
      boundedness: "Zion; the word to which they also were appointed"
      trajectory: "undecided"
      reference: "undecided: one stone remains itself while belief and disobedience meet it as precious or as offense"
    witness: "1PE.2:6-1PE.2:8"
  - id: M8
    description: "call them out of darkness into marvelous light and name them a people who have now obtained mercy"
    operator: invert
    roles:
      formBearer: "the addressees, now named the people of God"
      formServer: "Him who called them out of darkness into His marvelous light"
      formDissolver: "none named"
      law: "a chosen generation, a royal priesthood, a holy nation, His own special people"
    discriminators:
      telos: "that they may proclaim the praises of the one who called them"
      boundedness: "His own special people; a holy nation and royal priesthood"
      trajectory: "ray"
      reference: "participation: they are His people, distinct from Him who called them"
    witness: "1PE.2:9-1PE.2:10"
philology:
  - term: "the word of the LORD endures forever"
    rootFamily: "none claimed from stored English"
    grammaticalWork: "After the grass-and-flower quotation, 1PE.1:25 names that enduring word as the gospel word already preached to the addressees."
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "a living stone chosen by God is set in a house"
    otherScale: "the one living stone they come to as chief cornerstone, and the many addressees built as living stones into a spiritual house"
    status: "in-span only; 1PE.2:4-1PE.2:6 states you also as living stones beside the cornerstone laid in Zion"
resistanceLog:
  unexpressed: "The prophets' search into what manner of time, the angels' desire to look, and salvation ready to be revealed in the last time stay in a chronological and spectator register this reading does not turn into an operator."
  counterevidence: "The same cornerstone is precious to believers and a rock of offense to the disobedient, which blocks any single telos for the stone."
  failedScalePort: "The gold tested by fire remains an analogy for faith's genuineness and never appears as a second enacted metallurgical or temple scale in this span."
  falsify: "The reading would need revision if the addressees' new birth through resurrection were taken as their own completed descent and return, because the span still locates their salvation as ready to be revealed and their Christ as presently unseen."
confidenceLedger:
  - id: c1
    claim: "God has begotten the addressees again to a living hope through the resurrection of Jesus Christ from the dead."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:3'}]
    inference: null
  - id: c2
    claim: "Their inheritance is incorruptible, undefiled, and unfading, reserved in heaven for them."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:4'}]
    inference: null
  - id: c3
    claim: "They are kept by the power of God through faith for salvation ready to be revealed in the last time."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:5'}]
    inference: null
  - id: c4
    claim: "They have been grieved by various trials for a little while, if need be."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:6'}]
    inference: null
  - id: c5
    claim: "The genuineness of their faith is tested by fire so that it may be found to praise, honor, and glory at the revelation of Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:7'}]
    inference: null
  - id: c6
    claim: "They are to be holy in all conduct because it is written, Be holy, for I am holy."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:15'}, {grade: OSB, ref: '1PE.1:16'}]
    inference: null
  - id: c7
    claim: "They were redeemed from aimless ancestral conduct not with silver or gold but with the precious blood of Christ as of a lamb without blemish and without spot."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:18'}, {grade: OSB, ref: '1PE.1:19'}]
    inference: null
  - id: c8
    claim: "They have been born again, not of corruptible seed but incorruptible, through the word of God which lives and abides forever."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:23'}]
    inference: null
  - id: c9
    claim: "Coming to Him as to a living stone, they also as living stones are being built up a spiritual house, a holy priesthood."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:4'}, {grade: OSB, ref: '1PE.2:5'}]
    inference: null
  - id: c10
    claim: "To those who are disobedient, the stone which the builders rejected has become the chief cornerstone."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:7'}]
    inference: null
  - id: c11
    claim: "They stumble, being disobedient to the word, at a stone of stumbling and a rock of offense."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:8'}]
    inference: null
  - id: c12
    claim: "They are a chosen generation, a royal priesthood, a holy nation, His own special people, called out of darkness into His marvelous light."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:9'}]
    inference: null
  - id: c13
    claim: "They once were not a people but are now the people of God; they had not obtained mercy but now have obtained mercy."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:10'}]
    inference: null
textDefects:
  - ref: 1PE.1:9
    kind: mash
    note: "hyphen glues faith to the in faith-the salvation"
  - ref: 1PE.1:12
    kind: mash
    note: "hyphen glues heaven to things in heaven-things which angels"
  - ref: 1PE.1:25
    kind: mash
    note: "quote glues to Now in forever.'Now this is the word"
  - ref: 1PE.2:7
    kind: mash
    note: "comma-quote glues to The in disobedient,'The stone"
  - ref: 1PE.2:8
    kind: mash
    note: "quote glues to They in offense.'They stumble"
projection:
  status: approved
  note: "Their inheritance is incorruptible, undefiled, and unfading, reserved in heaven for them (1 Peter 1:4). They are kept by the power of God through faith for salvation ready to be revealed in the last time (1 Peter 1:5). They have been grieved by various trials for a little while, if need be (1 Peter 1:6). The genuineness of their faith is tested by fire so that it may be found to praise, honor, and glory at the revelation of Jesus Christ (1 Peter 1:7). They once were not a people but are now the people of God; they had not obtained mercy but now have obtained mercy (1 Peter 2:10)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]
  threadIds: [test, invert]
  threadClaims:
    test: [c5]
    invert: [c10]
---

# 1 Peter 1:1–2:10 — Symbolic Lens

**Span:** 1PE.1:1–1PE.2:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic letter: Peter writes to elect pilgrims of the Dispersion in named Asia Minor provinces.

**Actors and stated stakes:** Peter an apostle of Jesus Christ, God the Father, the Spirit, Jesus Christ, the elect addressees, prophets, gospel preachers, angels, men who reject the stone, disobedient people, builders

**Narrative or argumentative sequence:**

1. Peter addresses the pilgrims of the Dispersion as elect according to the Father's foreknowledge, in sanctification of the Spirit, for obedience and sprinkling of the blood of Jesus Christ.
2. he blesses God who according to mercy has begotten them again to a living hope through the resurrection of Jesus Christ from the dead.
3. an inheritance incorruptible, undefiled, and unfading is reserved in heaven, and they are kept by God's power through faith for salvation ready to be revealed in the last time.
4. they rejoice while, for a little while if need be, they have been grieved by various trials, so that the genuineness of their faith, tested by fire, may be found to praise, honor, and glory at the revelation of Jesus Christ.
5. they love Him without having seen Him, believe without now seeing, and receive the salvation of their souls as the end of their faith.
6. prophets inquired into this salvation, and the Spirit of Christ in them testified beforehand the sufferings of Christ and the glories that would follow.
7. it was revealed that they ministered not to themselves but to the addressees, through those who preached the gospel by the Holy Spirit sent from heaven, things angels desire to look into.
8. therefore they must gird up the loins of the mind, be sober, and rest hope fully on the grace to be brought at the revelation of Jesus Christ.
9. as obedient children they must not conform to former lusts as in ignorance, but be holy in all conduct, because it is written, Be holy, for I am holy.
10. calling on the Father who judges each one's work without partiality, they must conduct the time of their stay in fear.
11. they were not redeemed with corruptible silver or gold from aimless conduct received by tradition from their fathers, but with the precious blood of Christ as of a lamb without blemish and without spot.
12. He was foreordained before the foundation of the world and manifest in these last times.
13. through Him they believe in God, who raised Him from the dead and gave Him glory, so that their faith and hope are in God.
14. having purified their souls in obeying the truth, they must love one another, having been born again of incorruptible seed through the word of God which lives and abides forever.
15. all flesh is as grass and its flower falls, but the word of the Lord endures forever, and this is the word preached to them as gospel.
16. they must lay aside malice, deceit, hypocrisy, envy, and evil speaking, and as newborn babes desire the pure milk of the word to grow, if they have tasted that the Lord is gracious.
17. coming to Him as to a living stone, rejected by men but chosen by God and precious, they also as living stones are being built up a spiritual house, a holy priesthood, to offer spiritual sacrifices acceptable to God through Jesus Christ.
18. Scripture lays in Zion a chief cornerstone, elect and precious, and the one who believes on Him will not be put to shame.
19. to those who believe He is precious, but to the disobedient the stone the builders rejected has become the chief cornerstone, a stone of stumbling and a rock of offense.
20. they stumble, being disobedient to the word, to which they also were appointed.
21. the addressees are a chosen generation, a royal priesthood, a holy nation, His own special people, to proclaim the praises of Him who called them out of darkness into His marvelous light.
22. they once were not a people but now are the people of God, and they had not obtained mercy but now have obtained mercy.

**Explicit norms and causes:** Obedience and sprinkling of the blood of Jesus Christ; gird the mind, be sober, and rest hope on the coming grace; do not conform to former lusts; be holy in all conduct, because it is written, Be holy, for I am holy; conduct the stay in fear before the Father who judges each one's work without partiality; love one another fervently with a pure heart; lay aside malice, deceit, hypocrisy, envy, and evil speaking; desire the pure milk of the word; believe on the cornerstone.

**Ending or unresolved state:** The span closes by naming the addressees a people who now have mercy and must proclaim the praises of the one who called them out of darkness into light; it does not show the last-time revealing of salvation, the revelation of Jesus Christ, or the Father's judgment of each one's work.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| beget the addressees again to a living hope through the resurrection of Jesus Christ from the dead, reserving an inheritance and keeping them for salvation | descend / return; law = the resurrection of Jesus Christ from the dead | telos: a living hope, an incorruptible inheritance, and salvation ready to be revealed in the last time; boundedness: the inheritance is reserved in heaven; they are kept by the power of God through faith; the revealing is dated to the last time; trajectory: loop; reference: participation: they are begotten again through His resurrection without being named as the raised one | 1PE.1:3-1PE.1:5 |
| grieve the addressees with various trials for a little while to prove the genuineness of their faith | test; law = faith more precious than gold that perishes, tested by fire | telos: that proven faith may be found to praise, honor, and glory at the revelation of Jesus Christ; boundedness: now for a little while, if need be; trajectory: undecided; reference: undecided: gold-by-fire is a comparison of testing, not an identified copy of a source | 1PE.1:6-1PE.1:7 |
| command the addressees not to conform to former lusts but to be holy in all conduct during the time of their stay | bound / contain; law = Be holy, for I am holy | telos: holiness in all conduct matching the one who called them; boundedness: the written command; the time of their stay here; the Father who judges each one's work without partiality; trajectory: undecided; reference: participation: they are to be holy as He who called them is holy, without being named as that caller | 1PE.1:13-1PE.1:17 |
| redeem the addressees from ancestral aimless conduct with the precious blood of Christ as of an unblemished lamb, not with silver or gold | bound / contain; law = a lamb without blemish and without spot | telos: redemption from aimless conduct received by tradition from their fathers; boundedness: the unblemished and spotless qualification of the lamb; He was manifest in these last times for them; trajectory: undecided; reference: participation: His blood is as of a lamb; the addressees are not named as the lamb | 1PE.1:18-1PE.1:19 |
| beget them again of incorruptible seed through the abiding word, then have them lay aside malice and desire that word as milk | bound / contain; law = the word of God which lives and abides forever | telos: new birth through the word, brotherly love, and growth thereby; boundedness: incorruptible seed against corruptible seed; the word endures while flesh withers as grass; trajectory: undecided; reference: participation: they are born through the word, which 1PE.1:25 identifies with the preached gospel, without becoming that word | 1PE.1:22-1PE.2:3 |
| build the addressees as living stones into a spiritual house and holy priesthood as they come to Him as to a living stone | bound / contain; law = spiritual sacrifices acceptable to God through Jesus Christ | telos: a spiritual house and holy priesthood offering sacrifices acceptable to God through Jesus Christ; boundedness: the house and priesthood; acceptability is through Jesus Christ; trajectory: undecided; reference: participation: they also are living stones while still coming to Him as to a living stone | 1PE.2:4-1PE.2:5 |
| make the stone rejected by the builders the chief cornerstone, precious to believers and a stumbling stone to the disobedient | invert; law = the Scripture that lays a chief cornerstone in Zion and names a stone of stumbling | telos: the believer will by no means be put to shame; the disobedient stumble, being disobedient to the word; boundedness: Zion; the word to which they also were appointed; trajectory: undecided; reference: undecided: one stone remains itself while belief and disobedience meet it as precious or as offense | 1PE.2:6-1PE.2:8 |
| call them out of darkness into marvelous light and name them a people who have now obtained mercy | invert; law = a chosen generation, a royal priesthood, a holy nation, His own special people | telos: that they may proclaim the praises of the one who called them; boundedness: His own special people; a holy nation and royal priesthood; trajectory: ray; reference: participation: they are His people, distinct from Him who called them | 1PE.2:9-1PE.2:10 |

## Philology notes

- **Term or formula:** the word of the LORD endures forever.
- **Root-family or textual relation:** none claimed from stored English.
- **Grammatical work performed:** After the grass-and-flower quotation, 1PE.1:25 names that enduring word as the gospel word already preached to the addressees..
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The prophets' search into what manner of time, the angels' desire to look, and salvation ready to be revealed in the last time stay in a chronological and spectator register this reading does not turn into an operator.
- **Counterevidence or residue:** The same cornerstone is precious to believers and a rock of offense to the disobedient, which blocks any single telos for the stone.
- **Failed scale port:** The gold tested by fire remains an analogy for faith's genuineness and never appears as a second enacted metallurgical or temple scale in this span.
- **What would falsify or revise the reading:** The reading would need revision if the addressees' new birth through resurrection were taken as their own completed descent and return, because the span still locates their salvation as ready to be revealed and their Christ as presently unseen.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| God has begotten the addressees again to a living hope through the resurrection of Jesus Christ from the dead. | attested | 1PE.1:3 | Direct |
| Their inheritance is incorruptible, undefiled, and unfading, reserved in heaven for them. | attested | 1PE.1:4 | Direct |
| They are kept by the power of God through faith for salvation ready to be revealed in the last time. | attested | 1PE.1:5 | Direct |
| They have been grieved by various trials for a little while, if need be. | attested | 1PE.1:6 | Direct |
| The genuineness of their faith is tested by fire so that it may be found to praise, honor, and glory at the revelation of Jesus Christ. | attested | 1PE.1:7 | Direct |
| They are to be holy in all conduct because it is written, Be holy, for I am holy. | attested | 1PE.1:15, 1PE.1:16 | Direct |
| They were redeemed from aimless ancestral conduct not with silver or gold but with the precious blood of Christ as of a lamb without blemish and without spot. | attested | 1PE.1:18, 1PE.1:19 | Direct |
| They have been born again, not of corruptible seed but incorruptible, through the word of God which lives and abides forever. | attested | 1PE.1:23 | Direct |
| Coming to Him as to a living stone, they also as living stones are being built up a spiritual house, a holy priesthood. | attested | 1PE.2:4, 1PE.2:5 | Direct |
| To those who are disobedient, the stone which the builders rejected has become the chief cornerstone. | attested | 1PE.2:7 | Direct |
| They stumble, being disobedient to the word, at a stone of stumbling and a rock of offense. | attested | 1PE.2:8 | Direct |
| They are a chosen generation, a royal priesthood, a holy nation, His own special people, called out of darkness into His marvelous light. | attested | 1PE.2:9 | Direct |
| They once were not a people but are now the people of God; they had not obtained mercy but now have obtained mercy. | attested | 1PE.2:10 | Direct |
