---
schemaId: loc.lens-readout.v1
pericopeId: 2JN.1:1-2JN.1:13
citation: "2 John 1:1–13"
bookCode: 2JN
chapterIds: [2JN.1]
historicalArc:
  genre: "short epistle from the Elder to the elect lady and her children: greeting, commandment reminder, warning, and close"
  actors: "the Elder, the elect lady, her children, all who have known the truth, God the Father, the Lord Jesus Christ the Son of the Father, many deceivers, anyone who does not bring this doctrine, the children of the elect sister"
  sequence: "The Elder addresses the elect lady and her children, loved in truth by him and by all who have known the truth, because the truth abides in us and will be with us forever; grace, mercy, and peace will be with them from God the Father and from the Lord Jesus Christ, the Son of the Father, in truth and love; he rejoices that he has found some of her children walking in truth as they received commandment from the Father; he pleads with the lady, not as writing a new commandment but that which they have had from the beginning, that they love one another; he says this is love, that they walk according to His commandments, and this is the commandment, that as they have heard from the beginning they should walk in it; many deceivers have gone out into the world who do not confess Jesus Christ as coming in the flesh, and this is a deceiver and an antichrist; he tells them to look to themselves so they do not lose those things they worked for but may receive a full reward; whoever transgresses and does not abide in the doctrine of Christ does not have God, while he who abides in the doctrine of Christ has both the Father and the Son; if anyone comes and does not bring this doctrine, they must not receive him into the house nor greet him, for he who greets him shares in his evil deeds; the Elder has many things to write but does not wish to do so with paper and ink, and hopes to come and speak face to face that their joy may be full; the children of her elect sister greet her; Amen."
  norms: "love one another as the commandment from the beginning; walk according to His commandments; confess Jesus Christ as coming in the flesh; abide in the doctrine of Christ; look to yourselves so as not to lose the work but receive a full reward; do not receive into the house or greet anyone who does not bring this doctrine, because greeting shares in his evil deeds"
  ending: "The letter closes with a hoped face-to-face visit for full joy, a greeting from the elect sister's children, and Amen; it does not show the Elder arriving, nor anyone received or turned away, nor whether the deceivers succeed."
moves:
  - id: M1
    description: "commends some children walking in truth and pleads the beginning commandment of mutual love"
    operator: bound-contain
    roles:
      formBearer: "the elect lady and her children"
      formServer: "the Elder"
      formDissolver: "none named"
      law: "the commandment from the beginning: love one another by walking according to His commandments"
    discriminators:
      telos: "that we love one another and walk according to His commandments"
      boundedness: "command: the commandment from the Father, heard from the beginning"
      trajectory: "undecided"
      reference: "participation: they walk in a commandment received from the Father, not as its source"
    witness: "2JN.1:4-2JN.1:6"
  - id: M2
    description: "names deceivers gone out who do not confess Jesus Christ coming in the flesh, and states that whoever transgresses and does not abide in the doctrine of Christ does not have God"
    operator: transgress
    roles:
      formBearer: "the doctrine of Christ"
      formServer: "none named"
      formDissolver: "deceivers who do not confess Jesus Christ as coming in the flesh; whoever transgresses and does not abide"
      law: "abide in the doctrine of Christ; confess Jesus Christ as coming in the flesh"
    discriminators:
      telos: "this is a deceiver and an antichrist; whoever transgresses does not have God"
      boundedness: "the doctrine of Christ; Jesus Christ as coming in the flesh"
      trajectory: "ray"
      reference: "undecided"
    witness: "2JN.1:7-2JN.1:9"
  - id: M3
    description: "forbids receiving into the house or greeting anyone who does not bring this doctrine"
    operator: bound-contain
    roles:
      formBearer: "the elect lady's house"
      formServer: "none named"
      formDissolver: "anyone who comes and does not bring this doctrine"
      law: "do not receive him into your house nor greet him; he who greets him shares in his evil deeds"
    discriminators:
      telos: "that the greeter not share in his evil deeds"
      boundedness: "command and place: do not receive him into your house nor greet him"
      trajectory: "undecided"
      reference: "greeting shares in his evil deeds"
    witness: "2JN.1:10-2JN.1:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The letter never identifies the elect lady or her elect sister by name, and it never shows the hoped visit or any visitor actually received or refused."
  counterevidence: "The Elder has found only some of the lady's children walking in truth, so the household does not stand uniformly inside the commandment he pleads."
  failedScalePort: "Walking in the commandment and shutting the house to those who lack the doctrine do not display the same relation at two distinct scales in this span."
  falsify: "A continuation in which the lady receives a teacher who does not bring this doctrine without sharing in evil deeds, or in which someone transgresses the doctrine and still has God, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "The Elder writes to the elect lady and her children, whom he loves in truth, and not only he but also all those who have known the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '2JN.1:1'}]
    inference: null
  - id: c2
    claim: "The truth abides in us and will be with us forever."
    rating: attested
    evidence: [{grade: OSB, ref: '2JN.1:2'}]
    inference: null
  - id: c3
    claim: "The Elder rejoiced that he found some of the lady's children walking in truth, as they received commandment from the Father."
    rating: attested
    evidence: [{grade: OSB, ref: '2JN.1:4'}]
    inference: null
  - id: c4
    claim: "He pleads with the lady, not as writing a new commandment, but that which they have had from the beginning: that they love one another."
    rating: attested
    evidence: [{grade: OSB, ref: '2JN.1:5'}]
    inference: null
  - id: c5
    claim: "This is love, that they walk according to His commandments; this is the commandment, that as they have heard from the beginning they should walk in it."
    rating: attested
    evidence: [{grade: OSB, ref: '2JN.1:6'}]
    inference: null
  - id: c6
    claim: "Many deceivers have gone out into the world who do not confess Jesus Christ as coming in the flesh; this is a deceiver and an antichrist."
    rating: attested
    evidence: [{grade: OSB, ref: '2JN.1:7'}]
    inference: null
  - id: c7
    claim: "Look to yourselves, that we do not lose those things we worked for, but that we may receive a full reward."
    rating: attested
    evidence: [{grade: OSB, ref: '2JN.1:8'}]
    inference: null
  - id: c8
    claim: "Whoever transgresses and does not abide in the doctrine of Christ does not have God; he who abides in the doctrine of Christ has both the Father and the Son."
    rating: attested
    evidence: [{grade: OSB, ref: '2JN.1:9'}]
    inference: null
  - id: c9
    claim: "If anyone comes and does not bring this doctrine, they must not receive him into the house nor greet him, for he who greets him shares in his evil deeds."
    rating: attested
    evidence: [{grade: OSB, ref: '2JN.1:10'}, {grade: OSB, ref: '2JN.1:11'}]
    inference: null
  - id: c10
    claim: "The Elder did not wish to write the remaining things with paper and ink, but hopes to come and speak face to face that their joy may be full."
    rating: attested
    evidence: [{grade: OSB, ref: '2JN.1:12'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The Elder writes to the elect lady and her children, whom he loves in truth, and not only he but also all those who have known the truth (2 John 1:1). The truth abides in us and will be with us forever (2 John 1:2). The Elder rejoiced that he found some of the lady's children walking in truth, as they received commandment from the Father (2 John 1:4). He pleads with the lady, not as writing a new commandment, but that which they have had from the beginning: that they love one another (2 John 1:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# 2 John 1:1–13 — Symbolic Lens

**Span:** 2JN.1:1–2JN.1:13  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** short epistle from the Elder to the elect lady and her children: greeting, commandment reminder, warning, and close

**Actors and stated stakes:** the Elder, the elect lady, her children, all who have known the truth, God the Father, the Lord Jesus Christ the Son of the Father, many deceivers, anyone who does not bring this doctrine, the children of the elect sister

**Narrative or argumentative sequence:**

1. The Elder addresses the elect lady and her children, loved in truth by him and by all who have known the truth, because the truth abides in us and will be with us forever.
2. grace, mercy, and peace will be with them from God the Father and from the Lord Jesus Christ, the Son of the Father, in truth and love.
3. he rejoices that he has found some of her children walking in truth as they received commandment from the Father.
4. he pleads with the lady, not as writing a new commandment but that which they have had from the beginning, that they love one another.
5. he says this is love, that they walk according to His commandments, and this is the commandment, that as they have heard from the beginning they should walk in it.
6. many deceivers have gone out into the world who do not confess Jesus Christ as coming in the flesh, and this is a deceiver and an antichrist.
7. he tells them to look to themselves so they do not lose those things they worked for but may receive a full reward.
8. whoever transgresses and does not abide in the doctrine of Christ does not have God, while he who abides in the doctrine of Christ has both the Father and the Son.
9. if anyone comes and does not bring this doctrine, they must not receive him into the house nor greet him, for he who greets him shares in his evil deeds.
10. the Elder has many things to write but does not wish to do so with paper and ink, and hopes to come and speak face to face that their joy may be full.
11. the children of her elect sister greet her.
12. Amen.

**Explicit norms and causes:** love one another as the commandment from the beginning; walk according to His commandments; confess Jesus Christ as coming in the flesh; abide in the doctrine of Christ; look to yourselves so as not to lose the work but receive a full reward; do not receive into the house or greet anyone who does not bring this doctrine, because greeting shares in his evil deeds

**Ending or unresolved state:** The letter closes with a hoped face-to-face visit for full joy, a greeting from the elect sister's children, and Amen; it does not show the Elder arriving, nor anyone received or turned away, nor whether the deceivers succeed.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| commends some children walking in truth and pleads the beginning commandment of mutual love | bound / contain; law = the commandment from the beginning: love one another by walking according to His commandments | telos: that we love one another and walk according to His commandments; boundedness: command: the commandment from the Father, heard from the beginning; trajectory: undecided; reference: participation: they walk in a commandment received from the Father, not as its source | 2JN.1:4-2JN.1:6 |
| names deceivers gone out who do not confess Jesus Christ coming in the flesh, and states that whoever transgresses and does not abide in the doctrine of Christ does not have God | transgress; law = abide in the doctrine of Christ; confess Jesus Christ as coming in the flesh | telos: this is a deceiver and an antichrist; whoever transgresses does not have God; boundedness: the doctrine of Christ; Jesus Christ as coming in the flesh; trajectory: ray; reference: undecided | 2JN.1:7-2JN.1:9 |
| forbids receiving into the house or greeting anyone who does not bring this doctrine | bound / contain; law = do not receive him into your house nor greet him; he who greets him shares in his evil deeds | telos: that the greeter not share in his evil deeds; boundedness: command and place: do not receive him into your house nor greet him; trajectory: undecided; reference: greeting shares in his evil deeds | 2JN.1:10-2JN.1:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The letter never identifies the elect lady or her elect sister by name, and it never shows the hoped visit or any visitor actually received or refused.
- **Counterevidence or residue:** The Elder has found only some of the lady's children walking in truth, so the household does not stand uniformly inside the commandment he pleads.
- **Failed scale port:** Walking in the commandment and shutting the house to those who lack the doctrine do not display the same relation at two distinct scales in this span.
- **What would falsify or revise the reading:** A continuation in which the lady receives a teacher who does not bring this doctrine without sharing in evil deeds, or in which someone transgresses the doctrine and still has God, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Elder writes to the elect lady and her children, whom he loves in truth, and not only he but also all those who have known the truth. | attested | 2JN.1:1 | Direct |
| The truth abides in us and will be with us forever. | attested | 2JN.1:2 | Direct |
| The Elder rejoiced that he found some of the lady's children walking in truth, as they received commandment from the Father. | attested | 2JN.1:4 | Direct |
| He pleads with the lady, not as writing a new commandment, but that which they have had from the beginning: that they love one another. | attested | 2JN.1:5 | Direct |
| This is love, that they walk according to His commandments; this is the commandment, that as they have heard from the beginning they should walk in it. | attested | 2JN.1:6 | Direct |
| Many deceivers have gone out into the world who do not confess Jesus Christ as coming in the flesh; this is a deceiver and an antichrist. | attested | 2JN.1:7 | Direct |
| Look to yourselves, that we do not lose those things we worked for, but that we may receive a full reward. | attested | 2JN.1:8 | Direct |
| Whoever transgresses and does not abide in the doctrine of Christ does not have God; he who abides in the doctrine of Christ has both the Father and the Son. | attested | 2JN.1:9 | Direct |
| If anyone comes and does not bring this doctrine, they must not receive him into the house nor greet him, for he who greets him shares in his evil deeds. | attested | 2JN.1:10, 2JN.1:11 | Direct |
| The Elder did not wish to write the remaining things with paper and ink, but hopes to come and speak face to face that their joy may be full. | attested | 2JN.1:12 | Direct |
