---
schemaId: loc.lens-readout.v1
pericopeId: 1JN.4:12-1JN.4:19
citation: "1 John 4:12–19"
bookCode: 1JN
chapterIds: [1JN.4]
historicalArc:
  genre: "Johannine epistle teaching on unseen God, mutual abiding, confession of Jesus, perfected love, and fear"
  actors: "we, God, His Spirit, the Father, the Son (Jesus), whoever confesses, he who abides in love, he who fears"
  sequence: "No one has seen God at any time; if we love one another, God abides in us and His love has been perfected in us; we know we abide in Him and He in us because He has given us of His Spirit; we have seen and testify that the Father has sent the Son as Savior of the world; whoever confesses that Jesus is the Son of God, God abides in him and he in God; we have known and believed the love God has for us; God is love, and he who abides in love abides in God and God in him; love has been perfected among us so we may have boldness in the day of judgment, because as He is, so are we in this world; there is no fear in love, and perfect love casts out fear, because fear involves torment; he who fears has not been made perfect in love; we love Him because He first loved us"
  norms: "Love one another; confess that Jesus is the Son of God; abide in love; there is no fear in love; we love Him because He first loved us"
  ending: "The span closes by saying we love Him because He first loved us; it does not show anyone seeing God, does not enact the day of judgment, and does not show a named person's fear being cast out"
moves:
  - id: M1
    description: "Condition God's abiding and the perfecting of His love on loving one another, and know mutual abiding from the given Spirit"
    operator: bound-contain
    roles:
      formBearer: "His love"
      formServer: "we who love one another"
      formDissolver: "none named"
      law: "If we love one another, God abides in us, and His love has been perfected in us"
    discriminators:
      telos: "God abides in us, and His love has been perfected in us"
      boundedness: "command and place: if we love one another, God abides in us"
      trajectory: "undecided"
      reference: "participation: God abides in us while no one has seen God"
    witness: "1JN.4:12-1JN.4:13"
  - id: M2
    description: "Testify that the Father sent the Son as Savior, and condition mutual abiding on confessing Jesus as the Son of God"
    operator: bound-contain
    roles:
      formBearer: "whoever confesses that Jesus is the Son of God"
      formServer: "none named"
      formDissolver: "none named"
      law: "Whoever confesses that Jesus is the Son of God, God abides in him, and he in God"
    discriminators:
      telos: "God abides in him, and he in God"
      boundedness: "confession that Jesus is the Son of God"
      trajectory: "undecided"
      reference: "participation: God in him and he in God; Jesus confessed as the Son of God"
    witness: "1JN.4:14-1JN.4:15"
  - id: M3
    description: "Name God as love and locate abiding in God with abiding in love"
    operator: bound-contain
    roles:
      formBearer: "he who abides in love"
      formServer: "none named"
      formDissolver: "none named"
      law: "God is love, and he who abides in love abides in God, and God in him"
    discriminators:
      telos: "he who abides in love abides in God, and God in him"
      boundedness: "place: in love, in God, in him"
      trajectory: "undecided"
      reference: "participation: he abides in God and God in him"
    witness: "1JN.4:16"
  - id: M4
    description: "Perfect love among us for boldness in the day of judgment, cast out fear, and trace our love to His having first loved us"
    operator: bound-contain
    roles:
      formBearer: "we among whom love has been perfected"
      formServer: "perfect love"
      formDissolver: "fear"
      law: "There is no fear in love; We love Him because He first loved us"
    discriminators:
      telos: "that we may have boldness in the day of judgment; perfect love casts out fear"
      boundedness: "time: the day of judgment; place: in this world; love as the bound that has no fear"
      trajectory: "undecided"
      reference: "participation: as He is, so are we in this world"
    witness: "1JN.4:17-1JN.4:19"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show how the unseen God abides in those who have not seen Him, and it does not enact the day of judgment."
  counterevidence: "We have seen and testify sits beside No one has seen God at any time, so seeing does not simply equal abiding."
  failedScalePort: "Savior of the world and as He is, so are we in this world do not replay the mutual-abiding relation at a second scale."
  falsify: "A sentence in this span that required fear as the mark of perfected love, or that made seeing God the condition of His abiding, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "No one has seen God at any time."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:12'}]
    inference: null
  - id: c2
    claim: "If we love one another, God abides in us, and His love has been perfected in us."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:12'}]
    inference: null
  - id: c3
    claim: "By this we know that we abide in Him, and He in us, because He has given us of His Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:13'}]
    inference: null
  - id: c4
    claim: "We have seen and testify that the Father has sent the Son as Savior of the world."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:14'}]
    inference: null
  - id: c5
    claim: "Whoever confesses that Jesus is the Son of God, God abides in him, and he in God."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:15'}]
    inference: null
  - id: c6
    claim: "God is love, and he who abides in love abides in God, and God in him."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:16'}]
    inference: null
  - id: c7
    claim: "Love has been perfected among us in this: that we may have boldness in the day of judgment; because as He is, so are we in this world."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:17'}]
    inference: null
  - id: c8
    claim: "There is no fear in love; but perfect love casts out fear, because fear involves torment; he who fears has not been made perfect in love."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:18'}]
    inference: null
  - id: c9
    claim: "We love Him because He first loved us."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:19'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "No one has seen God at any time (1 John 4:12). If we love one another, God abides in us, and His love has been perfected in us (1 John 4:12). By this we know that we abide in Him, and He in us, because He has given us of His Spirit (1 John 4:13). We have seen and testify that the Father has sent the Son as Savior of the world (1 John 4:14). Whoever confesses that Jesus is the Son of God, God abides in him, and he in God (1 John 4:15). God is love, and he who abides in love abides in God, and God in him (1 John 4:16). We love Him because He first loved us (1 John 4:19)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 John 4:12–19 — Symbolic Lens

**Span:** 1JN.4:12–1JN.4:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Johannine epistle teaching on unseen God, mutual abiding, confession of Jesus, perfected love, and fear

**Actors and stated stakes:** we, God, His Spirit, the Father, the Son (Jesus), whoever confesses, he who abides in love, he who fears

**Narrative or argumentative sequence:**

1. No one has seen God at any time.
2. if we love one another, God abides in us and His love has been perfected in us.
3. we know we abide in Him and He in us because He has given us of His Spirit.
4. we have seen and testify that the Father has sent the Son as Savior of the world.
5. whoever confesses that Jesus is the Son of God, God abides in him and he in God.
6. we have known and believed the love God has for us.
7. God is love, and he who abides in love abides in God and God in him.
8. love has been perfected among us so we may have boldness in the day of judgment, because as He is, so are we in this world.
9. there is no fear in love, and perfect love casts out fear, because fear involves torment.
10. he who fears has not been made perfect in love.
11. we love Him because He first loved us.

**Explicit norms and causes:** Love one another; confess that Jesus is the Son of God; abide in love; there is no fear in love; we love Him because He first loved us

**Ending or unresolved state:** The span closes by saying we love Him because He first loved us; it does not show anyone seeing God, does not enact the day of judgment, and does not show a named person's fear being cast out

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Condition God's abiding and the perfecting of His love on loving one another, and know mutual abiding from the given Spirit | bound / contain; law = If we love one another, God abides in us, and His love has been perfected in us | telos: God abides in us, and His love has been perfected in us; boundedness: command and place: if we love one another, God abides in us; trajectory: undecided; reference: participation: God abides in us while no one has seen God | 1JN.4:12-1JN.4:13 |
| Testify that the Father sent the Son as Savior, and condition mutual abiding on confessing Jesus as the Son of God | bound / contain; law = Whoever confesses that Jesus is the Son of God, God abides in him, and he in God | telos: God abides in him, and he in God; boundedness: confession that Jesus is the Son of God; trajectory: undecided; reference: participation: God in him and he in God; Jesus confessed as the Son of God | 1JN.4:14-1JN.4:15 |
| Name God as love and locate abiding in God with abiding in love | bound / contain; law = God is love, and he who abides in love abides in God, and God in him | telos: he who abides in love abides in God, and God in him; boundedness: place: in love, in God, in him; trajectory: undecided; reference: participation: he abides in God and God in him | 1JN.4:16 |
| Perfect love among us for boldness in the day of judgment, cast out fear, and trace our love to His having first loved us | bound / contain; law = There is no fear in love; We love Him because He first loved us | telos: that we may have boldness in the day of judgment; perfect love casts out fear; boundedness: time: the day of judgment; place: in this world; love as the bound that has no fear; trajectory: undecided; reference: participation: as He is, so are we in this world | 1JN.4:17-1JN.4:19 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show how the unseen God abides in those who have not seen Him, and it does not enact the day of judgment.
- **Counterevidence or residue:** We have seen and testify sits beside No one has seen God at any time, so seeing does not simply equal abiding.
- **Failed scale port:** Savior of the world and as He is, so are we in this world do not replay the mutual-abiding relation at a second scale.
- **What would falsify or revise the reading:** A sentence in this span that required fear as the mark of perfected love, or that made seeing God the condition of His abiding, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| No one has seen God at any time. | attested | 1JN.4:12 | Direct |
| If we love one another, God abides in us, and His love has been perfected in us. | attested | 1JN.4:12 | Direct |
| By this we know that we abide in Him, and He in us, because He has given us of His Spirit. | attested | 1JN.4:13 | Direct |
| We have seen and testify that the Father has sent the Son as Savior of the world. | attested | 1JN.4:14 | Direct |
| Whoever confesses that Jesus is the Son of God, God abides in him, and he in God. | attested | 1JN.4:15 | Direct |
| God is love, and he who abides in love abides in God, and God in him. | attested | 1JN.4:16 | Direct |
| Love has been perfected among us in this: that we may have boldness in the day of judgment; because as He is, so are we in this world. | attested | 1JN.4:17 | Direct |
| There is no fear in love; but perfect love casts out fear, because fear involves torment; he who fears has not been made perfect in love. | attested | 1JN.4:18 | Direct |
| We love Him because He first loved us. | attested | 1JN.4:19 | Direct |
