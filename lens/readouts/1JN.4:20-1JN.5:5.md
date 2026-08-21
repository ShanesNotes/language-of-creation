---
schemaId: loc.lens-readout.v1
pericopeId: 1JN.4:20-1JN.5:5
citation: 1 John 4:20–5:5
bookCode: 1JN
chapterIds: [1JN.4, 1JN.5]
historicalArc:
  genre: epistle argument; the liar who claims to love God, then faith that overcomes the world
  actors: someone who says I love God; his brother; God; whoever believes Jesus is the Christ; the world
  sequence: if someone says I love God and hates his brother, he is a liar; he who does not love the brother he has seen cannot love God whom he has not seen; the commandment is that he who loves God must love his brother also; whoever believes Jesus is the Christ is born of God, and loves the begotten; we know we love the children of God when we love God and keep His commandments; this is the love of God, that we keep His commandments, and they are not burdensome; whatever is born of God overcomes the world; this is the victory, our faith; who overcomes the world but he who believes that Jesus is the Son of God
  norms: love the seen brother; keep the commandments; they are not burdensome
  ending: overcoming is located in believing Jesus is the Son of God; no scene of a world-overthrow is shown
moves:
  - id: M1
    description: saying I love God while hating the seen brother is named a lie; the commandment is to love the brother also
    operator: reflect-parody
    roles:
      formBearer: the brother who has been seen
      formServer: none named
      formDissolver: the one who says I love God and hates his brother
      law: he who does not love his brother whom he has seen, how can he love God whom he has not seen
    discriminators:
      telos: the spoken I-love-God copies love and displaces it by hate of the seen brother
      boundedness: the seen brother; the unseen God
      trajectory: undecided
      reference: the saying is named a lie, not granted as love
    witness: 1JN.4:20-21
  - id: M2
    description: whoever believes Jesus is the Christ is born of God and loves the begotten; love of God is keeping commandments, which are not burdensome
    operator: invert
    roles:
      formBearer: whoever believes that Jesus is the Christ
      formServer: none named
      formDissolver: none named
      law: His commandments are not burdensome
    discriminators:
      telos: rank the commandments as not burdensome, against expected heaviness
      boundedness: born of God; keep His commandments
      trajectory: undecided
      reference: born of God, not as God
    witness: 1JN.5:1-3
  - id: M3
    description: whatever is born of God overcomes the world; the victory is our faith; he who believes Jesus is the Son of God overcomes
    operator: test
    roles:
      formBearer: he who believes that Jesus is the Son of God
      formServer: none named
      formDissolver: the world
      law: this is the victory that has overcome the world — our faith
    discriminators:
      telos: disclose overcoming as faith in the Son of God
      boundedness: the world; our faith
      trajectory: stated as having overcome; no battle-scene
      reference: faith in the Son of God, not identification as the world-conqueror in His place
    witness: 1JN.5:4-5
philology:
  []
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: No named hater is tried. Born of God is not a nativity scene.
  counterevidence: Commandments not burdensome sits in the same letter-family as testing and warning. Both remain.
  failedScalePort: World-overcoming is not a war-port. Seeing versus not-seeing is not a cosmic veil-diagram.
  falsify: A saying that love of unseen God could stand with hate of the seen brother, or that made the commandments burdensome as their definition, would revise the reading.
confidenceLedger:
  - id: c1
    claim: If someone says, I love God, and hates his brother, he is a liar; he who does not love his brother whom he has seen, how can he love God whom he has not seen.
    rating: attested
    evidence: [{grade: OSB, ref: 1JN.4:20}]
    inference: null
  - id: c2
    claim: "This commandment we have from Him: that he who loves God must love his brother also."
    rating: attested
    evidence: [{grade: OSB, ref: 1JN.4:21}]
    inference: null
  - id: c3
    claim: Whoever believes that Jesus is the Christ is born of God, and everyone who loves Him who begot also loves him who is begotten of Him. By this we know that we love the children of God, when we love God and keep His commandments.
    rating: attested
    evidence: [{grade: OSB, ref: 1JN.5:1}, {grade: OSB, ref: 1JN.5:2}]
    inference: null
  - id: c4
    claim: This is the love of God, that we keep His commandments. And His commandments are not burdensome.
    rating: attested
    evidence: [{grade: OSB, ref: 1JN.5:3}]
    inference: null
  - id: c5
    claim: Whatever is born of God overcomes the world. This is the victory that has overcome the world — our faith. Who is he who overcomes the world, but he who believes that Jesus is the Son of God.
    rating: attested
    evidence: [{grade: OSB, ref: 1JN.5:4}, {grade: OSB, ref: 1JN.5:5}]
    inference: null
  - id: c6
    claim: The I-love-God saying is named a lie when paired with hate of the seen brother; love of the unseen is not granted apart from the seen.
    rating: derived
    evidence: [{grade: OSB, ref: 1JN.4:20}, {grade: OSB, ref: 1JN.4:21}]
    inference: 20 names the liar; 21 restates the commandment as must love the brother also.
  - id: c7
    claim: Not burdensome is a descent of the law into formlessness.
    rating: speculative
    evidence: [{grade: OSB, ref: 1JN.5:3}]
    inference: A ranking of weight, not a dissolving of commandment; capped out.
textDefects:
  []
projection:
  status: approved
  note: "If someone says, I love God, and hates his brother, he is a liar; how can he love God whom he has not seen if he does not love the brother he has seen (1 John 4:20). He who loves God must love his brother also (1 John 4:21). Whoever believes that Jesus is the Christ is born of God (1 John 5:1). This is the love of God, that we keep His commandments, and they are not burdensome (1 John 5:3). The victory that has overcome the world is our faith, the faith of the one who believes that Jesus is the Son of God (1 John 5:4–5)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [invert, reflect-parody]
  threadClaims:
    invert: [c6]
    reflect-parody: [c6]
---

# 1 John 4:20–5:5 — Symbolic Lens

**Span:** 1JN.4:20–1JN.5:5  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument; the liar who claims to love God, then faith that overcomes the world

**Actors and stated stakes:** someone who says I love God; his brother; God; whoever believes Jesus is the Christ; the world

**Narrative or argumentative sequence:**

1. if someone says I love God and hates his brother, he is a liar.
2. he who does not love the brother he has seen cannot love God whom he has not seen.
3. the commandment is that he who loves God must love his brother also.
4. whoever believes Jesus is the Christ is born of God, and loves the begotten.
5. we know we love the children of God when we love God and keep His commandments.
6. this is the love of God, that we keep His commandments, and they are not burdensome.
7. whatever is born of God overcomes the world.
8. this is the victory, our faith.
9. who overcomes the world but he who believes that Jesus is the Son of God.

**Explicit norms and causes:** love the seen brother; keep the commandments; they are not burdensome

**Ending or unresolved state:** overcoming is located in believing Jesus is the Son of God; no scene of a world-overthrow is shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| saying I love God while hating the seen brother is named a lie; the commandment is to love the brother also | reflect / parody; law = he who does not love his brother whom he has seen, how can he love God whom he has not seen | telos: the spoken I-love-God copies love and displaces it by hate of the seen brother; boundedness: the seen brother; the unseen God; trajectory: undecided; reference: the saying is named a lie, not granted as love | 1JN.4:20-21 |
| whoever believes Jesus is the Christ is born of God and loves the begotten; love of God is keeping commandments, which are not burdensome | invert; law = His commandments are not burdensome | telos: rank the commandments as not burdensome, against expected heaviness; boundedness: born of God; keep His commandments; trajectory: undecided; reference: born of God, not as God | 1JN.5:1-3 |
| whatever is born of God overcomes the world; the victory is our faith; he who believes Jesus is the Son of God overcomes | test; law = this is the victory that has overcome the world — our faith | telos: disclose overcoming as faith in the Son of God; boundedness: the world; our faith; trajectory: stated as having overcome; no battle-scene; reference: faith in the Son of God, not identification as the world-conqueror in His place | 1JN.5:4-5 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** No named hater is tried. Born of God is not a nativity scene.
- **Counterevidence or residue:** Commandments not burdensome sits in the same letter-family as testing and warning. Both remain.
- **Failed scale port:** World-overcoming is not a war-port. Seeing versus not-seeing is not a cosmic veil-diagram.
- **What would falsify or revise the reading:** A saying that love of unseen God could stand with hate of the seen brother, or that made the commandments burdensome as their definition, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If someone says, I love God, and hates his brother, he is a liar; he who does not love his brother whom he has seen, how can he love God whom he has not seen. | attested | 1JN.4:20 | Direct |
| This commandment we have from Him: that he who loves God must love his brother also. | attested | 1JN.4:21 | Direct |
| Whoever believes that Jesus is the Christ is born of God, and everyone who loves Him who begot also loves him who is begotten of Him. By this we know that we love the children of God, when we love God and keep His commandments. | attested | 1JN.5:1, 1JN.5:2 | Direct |
| This is the love of God, that we keep His commandments. And His commandments are not burdensome. | attested | 1JN.5:3 | Direct |
| Whatever is born of God overcomes the world. This is the victory that has overcome the world — our faith. Who is he who overcomes the world, but he who believes that Jesus is the Son of God. | attested | 1JN.5:4, 1JN.5:5 | Direct |
| The I-love-God saying is named a lie when paired with hate of the seen brother; love of the unseen is not granted apart from the seen. | derived | 1JN.4:20, 1JN.4:21 | 20 names the liar; 21 restates the commandment as must love the brother also. |
| Not burdensome is a descent of the law into formlessness. | speculative | 1JN.5:3 | A ranking of weight, not a dissolving of commandment; capped out. |
