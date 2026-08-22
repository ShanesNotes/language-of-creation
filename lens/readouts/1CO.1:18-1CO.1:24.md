---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.1:18-1CO.1:24
citation: 1 Corinthians 1:18–24
bookCode: 1CO
chapterIds: [1CO.1]
historicalArc:
  genre: epistle argument; the cross as foolishness and as power
  actors: those who are perishing; us who are being saved; the wise, the scribe, the disputer of this age; Jews; Greeks; the called; God
  sequence: "the message of the cross is foolishness to those perishing, but to us who are being saved it is the power of God; it is written, I will destroy the wisdom of the wise and bring to nothing the understanding of the prudent; where is the wise, the scribe, the disputer; God has made foolish the wisdom of this world; since the world through wisdom did not know God, it pleased God through the foolishness of the message preached to save those who believe; Jews request a sign, Greeks seek wisdom; we preach Christ crucified, to Jews a stumbling block, to Greeks foolishness, but to the called, Jews and Greeks, Christ the power of God and the wisdom of God"
  norms: the written word against the wisdom of the wise; preaching Christ crucified
  ending: the called receive the crucified as power and wisdom; no conversion of a named wise man is shown
moves:
  - id: M1
    description: rank the message of the cross as foolishness to the perishing and as the power of God to those being saved; destroy the wisdom of the wise
    operator: invert
    roles:
      formBearer: the message of the cross
      formServer: none named
      formDissolver: none named
      law: I will destroy the wisdom of the wise, And bring to nothing the understanding of the prudent
    discriminators:
      telos: save those who believe through what the world ranks as foolish
      boundedness: the message preached; those being saved versus those perishing
      trajectory: undecided — destruction of worldly wisdom is stated, not a narrated scene
      reference: the cross-message is not fused with the world's wisdom; the two rankings are kept distinct
    witness: 1CO.1:18-21
  - id: M2
    description: preach Christ crucified as stumbling block and foolishness, and as power and wisdom to the called
    operator: invert
    roles:
      formBearer: Christ crucified
      formServer: none named
      formDissolver: none named
      law: we preach Christ crucified
    discriminators:
      telos: name the crucified as God's power and wisdom to the called
      boundedness: Jews and Greeks; the called of both
      trajectory: undecided
      reference: stumbling block and foolishness remain distinct from power and wisdom; the same Christ is not two Christs
    witness: 1CO.1:22-24
philology:
  []
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: No named Corinthian scene is told. The written citation is not given a prophet's name in this span.
  counterevidence: Jews still request a sign and Greeks still seek wisdom; those requests are not shown as already destroyed.
  failedScalePort: Wisdom of this world is not a second creation-map. Cross is not a geometry-port.
  falsify: A close that made the world's wisdom the power of God, or that withheld the crucified from the called, would revise the reading.
confidenceLedger:
  - id: c1
    claim: The message of the cross is foolishness to those who are perishing, but to us who are being saved it is the power of God.
    rating: attested
    evidence: [{grade: OSB, ref: 1CO.1:18}]
    inference: null
  - id: c2
    claim: It is written, I will destroy the wisdom of the wise, and bring to nothing the understanding of the prudent.
    rating: attested
    evidence: [{grade: OSB, ref: 1CO.1:19}]
    inference: null
  - id: c3
    claim: God has made foolish the wisdom of this world; since the world through wisdom did not know God, it pleased God through the foolishness of the message preached to save those who believe.
    rating: attested
    evidence: [{grade: OSB, ref: 1CO.1:20}, {grade: OSB, ref: 1CO.1:21}]
    inference: null
  - id: c4
    claim: Jews request a sign, and Greeks seek after wisdom, but we preach Christ crucified, to the Jews a stumbling block and to the Greeks foolishness.
    rating: attested
    evidence: [{grade: OSB, ref: 1CO.1:22}, {grade: OSB, ref: 1CO.1:23}]
    inference: null
  - id: c5
    claim: To those who are called, both Jews and Greeks, Christ is the power of God and the wisdom of God.
    rating: attested
    evidence: [{grade: OSB, ref: 1CO.1:24}]
    inference: null
  - id: c6
    claim: "The expected honor of the world's wisdom is reversed: God makes that wisdom foolish, and the crucified, a stumbling block, is power and wisdom to the called."
    rating: derived
    evidence: [{grade: OSB, ref: 1CO.1:20}, {grade: OSB, ref: 1CO.1:23}, {grade: OSB, ref: 1CO.1:24}]
    inference: 1:20 states God made foolish the world's wisdom; 1:23–24 assign the crucified as stumbling/foolishness and then as power and wisdom to the called.
  - id: c7
    claim: The cross is a parody of wisdom copied to displace God.
    rating: speculative
    evidence: [{grade: OSB, ref: 1CO.1:18}, {grade: OSB, ref: 1CO.1:21}]
    inference: Foolishness is a ranking, not a copied form in a medium used to attack; capped out.
textDefects:
  []
projection:
  status: approved
  note: "The message of the cross is foolishness to those perishing, but to us who are being saved it is the power of God (1 Corinthians 1:18). God has made foolish the wisdom of this world; it pleased Him through the foolishness of the preached message to save those who believe (1 Corinthians 1:20–21). Jews request a sign and Greeks seek wisdom, but we preach Christ crucified, a stumbling block and foolishness, and to the called, the power of God and the wisdom of God (1 Corinthians 1:22–24)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [invert]
  threadClaims:
    invert: [c6]
---

# 1 Corinthians 1:18–24 — Symbolic Lens

**Span:** 1CO.1:18–1CO.1:24  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument; the cross as foolishness and as power

**Actors and stated stakes:** those who are perishing; us who are being saved; the wise, the scribe, the disputer of this age; Jews; Greeks; the called; God

**Narrative or argumentative sequence:**

1. the message of the cross is foolishness to those perishing, but to us who are being saved it is the power of God.
2. it is written, I will destroy the wisdom of the wise and bring to nothing the understanding of the prudent.
3. where is the wise, the scribe, the disputer; God has made foolish the wisdom of this world.
4. since the world through wisdom did not know God, it pleased God through the foolishness of the message preached to save those who believe.
5. Jews request a sign, Greeks seek wisdom.
6. we preach Christ crucified, to Jews a stumbling block, to Greeks foolishness, but to the called, Jews and Greeks, Christ the power of God and the wisdom of God.

**Explicit norms and causes:** the written word against the wisdom of the wise; preaching Christ crucified

**Ending or unresolved state:** the called receive the crucified as power and wisdom; no conversion of a named wise man is shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| rank the message of the cross as foolishness to the perishing and as the power of God to those being saved; destroy the wisdom of the wise | invert; law = I will destroy the wisdom of the wise, And bring to nothing the understanding of the prudent | telos: save those who believe through what the world ranks as foolish; boundedness: the message preached; those being saved versus those perishing; trajectory: undecided — destruction of worldly wisdom is stated, not a narrated scene; reference: the cross-message is not fused with the world's wisdom; the two rankings are kept distinct | 1CO.1:18-21 |
| preach Christ crucified as stumbling block and foolishness, and as power and wisdom to the called | invert; law = we preach Christ crucified | telos: name the crucified as God's power and wisdom to the called; boundedness: Jews and Greeks; the called of both; trajectory: undecided; reference: stumbling block and foolishness remain distinct from power and wisdom; the same Christ is not two Christs | 1CO.1:22-24 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** No named Corinthian scene is told. The written citation is not given a prophet's name in this span.
- **Counterevidence or residue:** Jews still request a sign and Greeks still seek wisdom; those requests are not shown as already destroyed.
- **Failed scale port:** Wisdom of this world is not a second creation-map. Cross is not a geometry-port.
- **What would falsify or revise the reading:** A close that made the world's wisdom the power of God, or that withheld the crucified from the called, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The message of the cross is foolishness to those who are perishing, but to us who are being saved it is the power of God. | attested | 1CO.1:18 | Direct |
| It is written, I will destroy the wisdom of the wise, and bring to nothing the understanding of the prudent. | attested | 1CO.1:19 | Direct |
| God has made foolish the wisdom of this world; since the world through wisdom did not know God, it pleased God through the foolishness of the message preached to save those who believe. | attested | 1CO.1:20, 1CO.1:21 | Direct |
| Jews request a sign, and Greeks seek after wisdom, but we preach Christ crucified, to the Jews a stumbling block and to the Greeks foolishness. | attested | 1CO.1:22, 1CO.1:23 | Direct |
| To those who are called, both Jews and Greeks, Christ is the power of God and the wisdom of God. | attested | 1CO.1:24 | Direct |
| The expected honor of the world's wisdom is reversed: God makes that wisdom foolish, and the crucified, a stumbling block, is power and wisdom to the called. | derived | 1CO.1:20, 1CO.1:23, 1CO.1:24 | 1:20 states God made foolish the world's wisdom; 1:23–24 assign the crucified as stumbling/foolishness and then as power and wisdom to the called. |
| The cross is a parody of wisdom copied to displace God. | speculative | 1CO.1:18, 1CO.1:21 | Foolishness is a ranking, not a copied form in a medium used to attack; capped out. |
