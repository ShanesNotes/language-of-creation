---
schemaId: loc.lens-readout.v1
pericopeId: 1PE.1:1-1PE.2:6
citation: "1 Peter 1:1–2:6"
bookCode: 1PE
chapterIds: [1PE.1, 1PE.2]
historicalArc:
  genre: "Apostolic letter opening: greeting to Dispersion pilgrims, blessing for new begetting, exhortation to holy sojourn, and a closing Scripture citation; not a scene-narrative."
  actors: "Peter the apostle (speaker), the pilgrim addressees of the Dispersion, God the Father, the Spirit / Holy Spirit / Spirit of Christ, Jesus Christ, the prophets, those who preached the gospel, angels, men who reject the living stone, the fathers whose tradition handed on aimless conduct"
  sequence: "Peter, an apostle of Jesus Christ, writes to the pilgrims of the Dispersion in Pontus, Galatia, Cappadocia, Asia, and Bithynia, elect according to the Father's foreknowledge, in sanctification of the Spirit, for obedience and sprinkling of the blood of Jesus Christ; he blesses God who according to abundant mercy has begotten them again to a living hope through the resurrection of Jesus Christ from the dead, to an inheritance incorruptible, undefiled, and unfading, reserved in heaven, they being kept by God's power through faith for salvation ready to be revealed in the last time; they greatly rejoice, though now for a little while, if need be, they have been grieved by various trials, so that the genuineness of their faith, more precious than gold that perishes though tested by fire, may be found to praise, honor, and glory at the revelation of Jesus Christ; having not seen Him they love Him, and not now seeing they believe and rejoice with joy inexpressible and full of glory, receiving the end of their faith, the salvation of their souls; the prophets inquired and searched this salvation, the Spirit of Christ in them testifying beforehand the sufferings of Christ and the glories that would follow; it was revealed that they were ministering not to themselves but to the addressees, and these things have now been reported through those who preached the gospel by the Holy Spirit sent from heaven, things which angels desire to look into; therefore they are to gird up the loins of their mind, be sober, and rest hope fully on the grace to be brought at the revelation of Jesus Christ; as obedient children they must not conform to former lusts as in ignorance, but as He who called them is holy they also must be holy in all conduct, because it is written, Be holy, for I am holy; calling on the Father who without partiality judges according to each one's work, they must conduct themselves throughout the time of their stay here in fear, knowing they were not redeemed with corruptible silver or gold from aimless conduct received by tradition from their fathers, but with the precious blood of Christ as of a lamb without blemish and without spot; He was foreordained before the foundation of the world and was manifest in these last times for them who through Him believe in God, who raised Him from the dead and gave Him glory, so that their faith and hope are in God; having purified their souls in obeying the truth through the Spirit in sincere love of the brethren, they are to love one another fervently with a pure heart, having been born again not of corruptible seed but incorruptible through the word of God which lives and abides forever; all flesh is as grass and the glory of man as the flower of the grass, which withers and falls, but the word of the LORD endures forever, and this is the word preached to them by the gospel; therefore laying aside all malice, deceit, hypocrisy, envy, and evil speaking, they are as newborn babes to desire the pure milk of the word in order to grow, if indeed they have tasted that the Lord is gracious; coming to Him as to a living stone, rejected by men but chosen by God and precious, they also as living stones are being built up a spiritual house, a holy priesthood, to offer spiritual sacrifices acceptable to God through Jesus Christ; the span ends with Scripture, Behold I lay in Zion a chief cornerstone, elect, precious, and he who believes on Him will by no means be put to shame."
  norms: "Election is for obedience and sprinkling of the blood of Jesus Christ; they are kept by the power of God through faith; gird up the loins of the mind, be sober, rest hope fully on the coming grace; do not conform to former lusts; be holy in all conduct, because it is written, Be holy, for I am holy; the Father judges without partiality according to each one's work; conduct the time of stay in fear; love one another fervently with a pure heart; lay aside all malice, deceit, hypocrisy, envy, and evil speaking; desire the pure milk of the word in order to grow; he who believes on Him will by no means be put to shame."
  ending: "The span closes on the Zion cornerstone citation and the promise that the believer will not be put to shame; it does not show the last-time revealing of salvation occurring, nor the angels looking, nor the spiritual house finished."
moves:
  - id: M1
    description: "Beget the addressees again to a living hope through Jesus Christ's resurrection from the dead and keep them for an inheritance reserved in heaven"
    operator: descend-return
    roles:
      formBearer: "Jesus Christ raised from the dead; the addressees as those begotten again through Him"
      formServer: "God the Father, who begets them again according to abundant mercy and keeps them by His power"
      formDissolver: "none named"
      law: "the resurrection of Jesus Christ from the dead; they are kept by the power of God through faith"
    discriminators:
      telos: "a living hope and an incorruptible, undefiled, unfading inheritance; salvation ready to be revealed in the last time"
      boundedness: "the inheritance is reserved in heaven; they are kept by the power of God through faith until the last time"
      trajectory: "loop"
      reference: "participation: they are begotten again through His resurrection; the inheritance is reserved for them"
    witness: "1PE.1:3-1PE.1:5"
  - id: M2
    description: "Grieve the addressees by various trials for a little while so that the genuineness of their faith is tested by fire"
    operator: test
    roles:
      formBearer: "the genuineness of their faith"
      formServer: "none named"
      formDissolver: "none named"
      law: "faith is much more precious than gold that perishes; the finding is at the revelation of Jesus Christ"
    discriminators:
      telos: "that genuineness of faith may be found to praise, honor, and glory at the revelation of Jesus Christ; they receive the end of their faith, the salvation of their souls"
      boundedness: "now for a little while, if need be"
      trajectory: "undecided"
      reference: "participation: the gold comparison keeps distinction, because gold perishes while faith is called more precious"
    witness: "1PE.1:6-1PE.1:9"
  - id: M3
    description: "Command them not to conform to former lusts but to be holy during the time of their stay, having been redeemed from aimless ancestral conduct with the unblemished lamb's blood rather than with silver or gold"
    operator: bound-contain
    roles:
      formBearer: "the addressees as obedient children during the time of their stay"
      formServer: "Christ as the lamb without blemish and without spot whose blood redeems them"
      formDissolver: "none named"
      law: "Be holy, for I am holy; the Father without partiality judges according to each one's work; a lamb without blemish and without spot"
    discriminators:
      telos: "holiness in all conduct and hope fully on the grace to be brought at the revelation of Jesus Christ; they have been redeemed from aimless conduct"
      boundedness: "the written holiness command; the time of their stay here; the unblemished lamb rather than corruptible silver or gold"
      trajectory: "undecided"
      reference: "participation: they are to be holy as He who called them is holy; the blood is as of a lamb, the as keeping likeness with distinction"
    witness: "1PE.1:13-1PE.1:19"
  - id: M4
    description: "Bear them again of incorruptible seed through the word that lives and abides, have them lay aside vice, and as newborn babes desire the pure milk of the word"
    operator: bound-contain
    roles:
      formBearer: "their souls; the addressees as newborn babes"
      formServer: "the word of God which lives and abides forever; the Spirit through whom they obeyed the truth"
      formDissolver: "none named"
      law: "the word of God which lives and abides forever; the word of the LORD endures forever"
    discriminators:
      telos: "love one another fervently with a pure heart; grow by the pure milk of the word"
      boundedness: "the abiding word; souls purified in obeying the truth; named vices laid aside"
      trajectory: "undecided"
      reference: "participation: they are born through the word; all flesh is as grass; the preached gospel is identified as that enduring word"
    witness: "1PE.1:22-1PE.2:3"
  - id: M5
    description: "Build the addressees as living stones into a spiritual house and holy priesthood as they come to the living stone rejected by men and chosen by God"
    operator: bound-contain
    roles:
      formBearer: "the living stone they come to; the addressees as living stones being built"
      formServer: "God who chooses the stone and lays a chief cornerstone in Zion"
      formDissolver: "none named"
      law: "Scripture: I lay in Zion a chief cornerstone, elect, precious; he who believes on Him will by no means be put to shame"
    discriminators:
      telos: "a spiritual house and holy priesthood offering spiritual sacrifices acceptable to God through Jesus Christ; the believer will not be put to shame"
      boundedness: "Zion as the place of laying; the spiritual house and holy priesthood; sacrifices offered through Jesus Christ"
      trajectory: "undecided"
      reference: "participation: they come to Him as to a living stone and are themselves living stones, distinct from the chief cornerstone they believe on"
    witness: "1PE.2:4-1PE.2:6"
philology:
  []
scalePorts:
  - relation: "fire-testing discloses whether what is called precious is genuine, while gold itself perishes"
    otherScale: "perishable gold versus the addressees' faith under trials"
    status: "in-span comparison at 1PE.1:7; not claimed beyond this span"
resistanceLog:
  unexpressed: "The provincial list of Pontus, Galatia, Cappadocia, Asia, and Bithynia, together with the last time and before the foundation of the world, is a map-and-calendar register the operators do not absorb."
  counterevidence: "The addressees are rejoicing and loving one they have not seen while being grieved, and men are rejecting the living stone God is choosing, so grief and human rejection are not shown as undoing what God keeps."
  failedScalePort: "The Dispersion map is not repeating the heavenly reservation as the same relation, and flesh being compared to grass is not making the spiritual house a plant."
  falsify: "The reading would need revising if the span showed them remaining in aimless ancestral conduct, or the trials consuming faith rather than proving it, or the rejected stone staying only rejected without being laid as cornerstone in Zion."
confidenceLedger:
  - id: c1
    claim: "God has begotten the addressees again to a living hope through the resurrection of Jesus Christ from the dead."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:3'}]
    inference: null
  - id: c2
    claim: "An inheritance incorruptible and undefiled and that does not fade away is reserved in heaven for them."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:4'}]
    inference: null
  - id: c3
    claim: "They are kept by the power of God through faith for salvation ready to be revealed in the last time."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:5'}]
    inference: null
  - id: c4
    claim: "They have been grieved by various trials now for a little while, if need be."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:6'}]
    inference: null
  - id: c5
    claim: "The genuineness of their faith, more precious than gold that perishes, is tested by fire so that it may be found to praise, honor, and glory at the revelation of Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:7'}]
    inference: null
  - id: c7
    claim: "As He who called them is holy, they also are to be holy in all their conduct, because it is written, Be holy, for I am holy."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:15'}, {grade: OSB, ref: '1PE.1:16'}]
    inference: null
  - id: c8
    claim: "The Father without partiality judges according to each one's work, and they are to conduct themselves throughout the time of their stay here in fear."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:17'}]
    inference: null
  - id: c9
    claim: "They were not redeemed with corruptible things, like silver or gold, from aimless conduct received by tradition from their fathers."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:18'}]
    inference: null
  - id: c10
    claim: "They were redeemed with the precious blood of Christ, as of a lamb without blemish and without spot."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:19'}]
    inference: null
  - id: c11
    claim: "God raised Him from the dead and gave Him glory, so that their faith and hope are in God."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:21'}]
    inference: null
  - id: c12
    claim: "They have been born again, not of corruptible seed but incorruptible, through the word of God which lives and abides forever."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:23'}]
    inference: null
  - id: c13
    claim: "The word of the LORD endures forever, and this is the word which by the gospel was preached to them."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.1:25'}]
    inference: null
  - id: c14
    claim: "They are to lay aside all malice, all deceit, hypocrisy, envy, and all evil speaking."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:1'}]
    inference: null
  - id: c15
    claim: "They come to Him as to a living stone, rejected indeed by men, but chosen by God and precious."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:4'}]
    inference: null
  - id: c16
    claim: "They also, as living stones, are being built up a spiritual house, a holy priesthood, to offer up spiritual sacrifices acceptable to God through Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:5'}]
    inference: null
  - id: c17
    claim: "Scripture contains: a chief cornerstone is laid in Zion, elect and precious, and he who believes on Him will by no means be put to shame."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:6'}]
    inference: null
  - id: c20
    claim: "Reading the apostle's name Peter as the living stone or the Zion cornerstone fails in this span, because the greeting never glosses the name and the stone they come to is the one rejected by men, chosen by God, and believed on."
    rating: speculative
    evidence: [{grade: OSB, ref: '1PE.1:1'}, {grade: OSB, ref: '1PE.2:4'}, {grade: OSB, ref: '1PE.2:6'}]
    inference: "A name-to-stone identification would need an in-span gloss or equation that the stored English does not give."
textDefects:
  - ref: 1PE.1:9
    kind: mash
    note: "faith-the glues faith to the salvation clause without a space after the hyphen"
  - ref: 1PE.1:12
    kind: mash
    note: "heaven-things glues the heaven clause to the angels clause with a hyphen"
  - ref: 1PE.1:25
    kind: mash
    note: "forever.'Now glues the closing quote to Now without a space"
projection:
  status: approved
  note: "God has begotten them again to a living hope through the resurrection of Jesus Christ from the dead; an inheritance is reserved in heaven (1 Peter 1:3–4). They have been grieved by trials so that the genuineness of their faith, tested by fire, may be found to praise (1 Peter 1:6–7). As He who called them is holy, they are to be holy; they were redeemed with Christ's precious blood (1 Peter 1:15–19). Born again through the abiding word, they are built as living stones into a spiritual house (1 Peter 1:23; 1 Peter 2:4–5). He who believes on the Zion cornerstone will not be shamed (1 Peter 2:6)."
  claimIds: [c1, c2, c3, c4, c5, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17]
  threadIds: [test]
  threadClaims:
    test: [c5]
---

# 1 Peter 1:1–2:6 — Symbolic Lens

**Span:** 1PE.1:1–1PE.2:6  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic letter opening: greeting to Dispersion pilgrims, blessing for new begetting, exhortation to holy sojourn, and a closing Scripture citation; not a scene-narrative.

**Actors and stated stakes:** Peter the apostle (speaker), the pilgrim addressees of the Dispersion, God the Father, the Spirit / Holy Spirit / Spirit of Christ, Jesus Christ, the prophets, those who preached the gospel, angels, men who reject the living stone, the fathers whose tradition handed on aimless conduct

**Narrative or argumentative sequence:**

1. Peter, an apostle of Jesus Christ, writes to the pilgrims of the Dispersion in Pontus, Galatia, Cappadocia, Asia, and Bithynia, elect according to the Father's foreknowledge, in sanctification of the Spirit, for obedience and sprinkling of the blood of Jesus Christ.
2. he blesses God who according to abundant mercy has begotten them again to a living hope through the resurrection of Jesus Christ from the dead, to an inheritance incorruptible, undefiled, and unfading, reserved in heaven, they being kept by God's power through faith for salvation ready to be revealed in the last time.
3. they greatly rejoice, though now for a little while, if need be, they have been grieved by various trials, so that the genuineness of their faith, more precious than gold that perishes though tested by fire, may be found to praise, honor, and glory at the revelation of Jesus Christ.
4. having not seen Him they love Him, and not now seeing they believe and rejoice with joy inexpressible and full of glory, receiving the end of their faith, the salvation of their souls.
5. the prophets inquired and searched this salvation, the Spirit of Christ in them testifying beforehand the sufferings of Christ and the glories that would follow.
6. it was revealed that they were ministering not to themselves but to the addressees, and these things have now been reported through those who preached the gospel by the Holy Spirit sent from heaven, things which angels desire to look into.
7. therefore they are to gird up the loins of their mind, be sober, and rest hope fully on the grace to be brought at the revelation of Jesus Christ.
8. as obedient children they must not conform to former lusts as in ignorance, but as He who called them is holy they also must be holy in all conduct, because it is written, Be holy, for I am holy.
9. calling on the Father who without partiality judges according to each one's work, they must conduct themselves throughout the time of their stay here in fear, knowing they were not redeemed with corruptible silver or gold from aimless conduct received by tradition from their fathers, but with the precious blood of Christ as of a lamb without blemish and without spot.
10. He was foreordained before the foundation of the world and was manifest in these last times for them who through Him believe in God, who raised Him from the dead and gave Him glory, so that their faith and hope are in God.
11. having purified their souls in obeying the truth through the Spirit in sincere love of the brethren, they are to love one another fervently with a pure heart, having been born again not of corruptible seed but incorruptible through the word of God which lives and abides forever.
12. all flesh is as grass and the glory of man as the flower of the grass, which withers and falls, but the word of the LORD endures forever, and this is the word preached to them by the gospel.
13. therefore laying aside all malice, deceit, hypocrisy, envy, and evil speaking, they are as newborn babes to desire the pure milk of the word in order to grow, if indeed they have tasted that the Lord is gracious.
14. coming to Him as to a living stone, rejected by men but chosen by God and precious, they also as living stones are being built up a spiritual house, a holy priesthood, to offer spiritual sacrifices acceptable to God through Jesus Christ.
15. the span ends with Scripture, Behold I lay in Zion a chief cornerstone, elect, precious, and he who believes on Him will by no means be put to shame.

**Explicit norms and causes:** Election is for obedience and sprinkling of the blood of Jesus Christ; they are kept by the power of God through faith; gird up the loins of the mind, be sober, rest hope fully on the coming grace; do not conform to former lusts; be holy in all conduct, because it is written, Be holy, for I am holy; the Father judges without partiality according to each one's work; conduct the time of stay in fear; love one another fervently with a pure heart; lay aside all malice, deceit, hypocrisy, envy, and evil speaking; desire the pure milk of the word in order to grow; he who believes on Him will by no means be put to shame.

**Ending or unresolved state:** The span closes on the Zion cornerstone citation and the promise that the believer will not be put to shame; it does not show the last-time revealing of salvation occurring, nor the angels looking, nor the spiritual house finished.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Beget the addressees again to a living hope through Jesus Christ's resurrection from the dead and keep them for an inheritance reserved in heaven | descend / return; law = the resurrection of Jesus Christ from the dead; they are kept by the power of God through faith | telos: a living hope and an incorruptible, undefiled, unfading inheritance; salvation ready to be revealed in the last time; boundedness: the inheritance is reserved in heaven; they are kept by the power of God through faith until the last time; trajectory: loop; reference: participation: they are begotten again through His resurrection; the inheritance is reserved for them | 1PE.1:3-1PE.1:5 |
| Grieve the addressees by various trials for a little while so that the genuineness of their faith is tested by fire | test; law = faith is much more precious than gold that perishes; the finding is at the revelation of Jesus Christ | telos: that genuineness of faith may be found to praise, honor, and glory at the revelation of Jesus Christ; they receive the end of their faith, the salvation of their souls; boundedness: now for a little while, if need be; trajectory: undecided; reference: participation: the gold comparison keeps distinction, because gold perishes while faith is called more precious | 1PE.1:6-1PE.1:9 |
| Command them not to conform to former lusts but to be holy during the time of their stay, having been redeemed from aimless ancestral conduct with the unblemished lamb's blood rather than with silver or gold | bound / contain; law = Be holy, for I am holy; the Father without partiality judges according to each one's work; a lamb without blemish and without spot | telos: holiness in all conduct and hope fully on the grace to be brought at the revelation of Jesus Christ; they have been redeemed from aimless conduct; boundedness: the written holiness command; the time of their stay here; the unblemished lamb rather than corruptible silver or gold; trajectory: undecided; reference: participation: they are to be holy as He who called them is holy; the blood is as of a lamb, the as keeping likeness with distinction | 1PE.1:13-1PE.1:19 |
| Bear them again of incorruptible seed through the word that lives and abides, have them lay aside vice, and as newborn babes desire the pure milk of the word | bound / contain; law = the word of God which lives and abides forever; the word of the LORD endures forever | telos: love one another fervently with a pure heart; grow by the pure milk of the word; boundedness: the abiding word; souls purified in obeying the truth; named vices laid aside; trajectory: undecided; reference: participation: they are born through the word; all flesh is as grass; the preached gospel is identified as that enduring word | 1PE.1:22-1PE.2:3 |
| Build the addressees as living stones into a spiritual house and holy priesthood as they come to the living stone rejected by men and chosen by God | bound / contain; law = Scripture: I lay in Zion a chief cornerstone, elect, precious; he who believes on Him will by no means be put to shame | telos: a spiritual house and holy priesthood offering spiritual sacrifices acceptable to God through Jesus Christ; the believer will not be put to shame; boundedness: Zion as the place of laying; the spiritual house and holy priesthood; sacrifices offered through Jesus Christ; trajectory: undecided; reference: participation: they come to Him as to a living stone and are themselves living stones, distinct from the chief cornerstone they believe on | 1PE.2:4-1PE.2:6 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The provincial list of Pontus, Galatia, Cappadocia, Asia, and Bithynia, together with the last time and before the foundation of the world, is a map-and-calendar register the operators do not absorb.
- **Counterevidence or residue:** The addressees are rejoicing and loving one they have not seen while being grieved, and men are rejecting the living stone God is choosing, so grief and human rejection are not shown as undoing what God keeps.
- **Failed scale port:** The Dispersion map is not repeating the heavenly reservation as the same relation, and flesh being compared to grass is not making the spiritual house a plant.
- **What would falsify or revise the reading:** The reading would need revising if the span showed them remaining in aimless ancestral conduct, or the trials consuming faith rather than proving it, or the rejected stone staying only rejected without being laid as cornerstone in Zion.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| God has begotten the addressees again to a living hope through the resurrection of Jesus Christ from the dead. | attested | 1PE.1:3 | Direct |
| An inheritance incorruptible and undefiled and that does not fade away is reserved in heaven for them. | attested | 1PE.1:4 | Direct |
| They are kept by the power of God through faith for salvation ready to be revealed in the last time. | attested | 1PE.1:5 | Direct |
| They have been grieved by various trials now for a little while, if need be. | attested | 1PE.1:6 | Direct |
| The genuineness of their faith, more precious than gold that perishes, is tested by fire so that it may be found to praise, honor, and glory at the revelation of Jesus Christ. | attested | 1PE.1:7 | Direct |
| As He who called them is holy, they also are to be holy in all their conduct, because it is written, Be holy, for I am holy. | attested | 1PE.1:15, 1PE.1:16 | Direct |
| The Father without partiality judges according to each one's work, and they are to conduct themselves throughout the time of their stay here in fear. | attested | 1PE.1:17 | Direct |
| They were not redeemed with corruptible things, like silver or gold, from aimless conduct received by tradition from their fathers. | attested | 1PE.1:18 | Direct |
| They were redeemed with the precious blood of Christ, as of a lamb without blemish and without spot. | attested | 1PE.1:19 | Direct |
| God raised Him from the dead and gave Him glory, so that their faith and hope are in God. | attested | 1PE.1:21 | Direct |
| They have been born again, not of corruptible seed but incorruptible, through the word of God which lives and abides forever. | attested | 1PE.1:23 | Direct |
| The word of the LORD endures forever, and this is the word which by the gospel was preached to them. | attested | 1PE.1:25 | Direct |
| They are to lay aside all malice, all deceit, hypocrisy, envy, and all evil speaking. | attested | 1PE.2:1 | Direct |
| They come to Him as to a living stone, rejected indeed by men, but chosen by God and precious. | attested | 1PE.2:4 | Direct |
| They also, as living stones, are being built up a spiritual house, a holy priesthood, to offer up spiritual sacrifices acceptable to God through Jesus Christ. | attested | 1PE.2:5 | Direct |
| Scripture contains: a chief cornerstone is laid in Zion, elect and precious, and he who believes on Him will by no means be put to shame. | attested | 1PE.2:6 | Direct |
| Reading the apostle's name Peter as the living stone or the Zion cornerstone fails in this span, because the greeting never glosses the name and the stone they come to is the one rejected by men, chosen by God, and believed on. | speculative | 1PE.1:1, 1PE.2:4, 1PE.2:6 | A name-to-stone identification would need an in-span gloss or equation that the stored English does not give. |
