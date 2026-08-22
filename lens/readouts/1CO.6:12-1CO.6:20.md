---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.6:12-1CO.6:20
citation: "1 Corinthians 6:12–20"
bookCode: 1CO
chapterIds: [1CO.6]
historicalArc:
  genre: "epistle exhortation on lawful freedom, the body, and sexual immorality"
  actors: "the first-person speaker, the addressees, God, the Lord, Christ, a harlot, the Holy Spirit"
  sequence: "the speaker says all things are lawful for him but not all helpful, and he will not be brought under the power of any; foods are for the stomach and the stomach for foods, but God will destroy both; the body is not for sexual immorality but for the Lord, and the Lord for the body; God raised the Lord and will also raise us by His power; he asks whether they know their bodies are members of Christ, and refuses to take those members and make them members of a harlot; he who is joined to a harlot is one body with her, for the two shall become one flesh; he who is joined to the Lord is one spirit with Him; they are told to flee sexual immorality, which sins against one's own body unlike sins done outside the body; he asks whether they know the body is the temple of the Holy Spirit who is in them from God, and that they are not their own; they were bought at a price, so they are to glorify God in body and spirit, which are God's"
  norms: "all things lawful are not all helpful; do not be brought under the power of any; the body is not for sexual immorality but for the Lord; do not make members of Christ members of a harlot; flee sexual immorality; you are not your own; glorify God in your body and in your spirit, which are God's"
  ending: "the span closes by naming a purchase price and commanding them to glorify God in body and spirit as belonging to God; it does not narrate an actual joining to a harlot, name a specific offender, or show the promised raising as already done"
moves:
  - id: M1
    description: "limits lawful things as not all helpful and refuses to be brought under the power of any"
    operator: bound-contain
    roles:
      formBearer: "the speaker"
      formServer: "none named"
      formDissolver: "none named"
      law: "all things are lawful but not all helpful; I will not be brought under the power of any"
    discriminators:
      telos: "all things are not helpful; I will not be brought under the power of any"
      boundedness: "command: I will not be brought under the power of any"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.6:12"
  - id: M2
    description: "distinguishes the food-stomach pair God will destroy from the body-Lord pair and announces raising"
    operator: bound-contain
    roles:
      formBearer: "the body"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "the body is not for sexual immorality but for the Lord, and the Lord for the body; God will destroy foods and the stomach"
    discriminators:
      telos: "the body is not for sexual immorality but for the Lord, and the Lord for the body"
      boundedness: "purpose: the body is for the Lord; foods and stomach marked for destruction"
      trajectory: "undecided"
      reference: "participation: the Lord is for the body without identifying the body as the Lord"
    witness: "1CO.6:13-1CO.6:14"
  - id: M3
    description: "refuses to make members of Christ members of a harlot and contrasts one-flesh joining with one-spirit joining"
    operator: bound-contain
    roles:
      formBearer: "the addressees' bodies as members of Christ"
      formServer: "the Lord"
      formDissolver: "a harlot as partner of the forbidden joining"
      law: "bodies are members of Christ and must not be made members of a harlot; the two shall become one flesh"
    discriminators:
      telos: "Shall I then take the members of Christ and make them members of a harlot? Certainly not!"
      boundedness: "membership in Christ; the cited one-flesh saying as the joining rule"
      trajectory: "undecided"
      reference: "joining a harlot conflates two into one flesh; joining the Lord is named as one spirit while bodies remain members of Christ"
    witness: "1CO.6:15-1CO.6:17"
  - id: M4
    description: "commands flight from sexual immorality and names the body as the Spirit's temple, bought so as to glorify God"
    operator: bound-contain
    roles:
      formBearer: "your body"
      formServer: "the Holy Spirit who is in you"
      formDissolver: "he who commits sexual immorality"
      law: "flee sexual immorality; you are not your own; you were bought at a price; glorify God in your body and in your spirit, which are God's"
    discriminators:
      telos: "glorify God in your body and in your spirit, which are God's"
      boundedness: "temple of the Holy Spirit; ownership by purchase; command to flee"
      trajectory: "undecided"
      reference: "participation: the Spirit is in them from God; body and spirit are God's"
    witness: "1CO.6:18-1CO.6:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show a named person joining a harlot, and it does not show the purchase or the promised raising taking place."
  counterevidence: "Every sin is first placed outside the body, yet the next clause says sexual immorality sins against one's own body."
  failedScalePort: "Member-language and temple-language both concern the body, but they name membership and indwelling rather than one relation at two scales, so no scale-port is claimed."
  falsify: "The body-for-the-Lord reading would fail if the span kept foods-and-stomach as the body's rule, or if it accepted making members of Christ members of a harlot."
confidenceLedger:
  - id: c1
    claim: "The speaker says all things are lawful for him, but all things are not helpful, and he will not be brought under the power of any."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:12'}]
    inference: null
  - id: c2
    claim: "Foods are for the stomach and the stomach for foods, but God will destroy both; the body is not for sexual immorality but for the Lord, and the Lord for the body."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:13'}]
    inference: null
  - id: c3
    claim: "God both raised up the Lord and will also raise us up by His power."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:14'}]
    inference: null
  - id: c4
    claim: "Their bodies are members of Christ; the speaker refuses to take the members of Christ and make them members of a harlot."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:15'}]
    inference: null
  - id: c5
    claim: "He who is joined to a harlot is one body with her; the two, He says, shall become one flesh."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:16'}]
    inference: null
  - id: c6
    claim: "He who is joined to the Lord is one spirit with Him."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:17'}]
    inference: null
  - id: c7
    claim: "They are told to flee sexual immorality; he who commits sexual immorality sins against his own body."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:18'}]
    inference: null
  - id: c8
    claim: "Their body is the temple of the Holy Spirit who is in them, whom they have from God, and they are not their own."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:19'}]
    inference: null
  - id: c9
    claim: "They were bought at a price; therefore they are to glorify God in their body and in their spirit, which are God's."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.6:20'}]
    inference: null
textDefects:
  - ref: 1CO.6:16
    kind: mash
    note: "punctuation glued: He says,'shall become one flesh"
projection:
  status: approved
  note: "The speaker says all things are lawful for him, but all things are not helpful, and he will not be brought under the power of any (1 Corinthians 6:12). Foods are for the stomach and the stomach for foods, but God will destroy both; the body is not for sexual immorality but for the Lord, and the Lord for the body (1 Corinthians 6:13). God both raised up the Lord and will also raise us up by His power (1 Corinthians 6:14). Their bodies are members of Christ; the speaker refuses to take the members of Christ and make them members of a harlot (1 Corinthians 6:15)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 6:12–20 — Symbolic Lens

**Span:** 1CO.6:12–1CO.6:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation on lawful freedom, the body, and sexual immorality

**Actors and stated stakes:** the first-person speaker, the addressees, God, the Lord, Christ, a harlot, the Holy Spirit

**Narrative or argumentative sequence:**

1. the speaker says all things are lawful for him but not all helpful, and he will not be brought under the power of any.
2. foods are for the stomach and the stomach for foods, but God will destroy both.
3. the body is not for sexual immorality but for the Lord, and the Lord for the body.
4. God raised the Lord and will also raise us by His power.
5. he asks whether they know their bodies are members of Christ, and refuses to take those members and make them members of a harlot.
6. he who is joined to a harlot is one body with her, for the two shall become one flesh.
7. he who is joined to the Lord is one spirit with Him.
8. they are told to flee sexual immorality, which sins against one's own body unlike sins done outside the body.
9. he asks whether they know the body is the temple of the Holy Spirit who is in them from God, and that they are not their own.
10. they were bought at a price, so they are to glorify God in body and spirit, which are God's.

**Explicit norms and causes:** all things lawful are not all helpful; do not be brought under the power of any; the body is not for sexual immorality but for the Lord; do not make members of Christ members of a harlot; flee sexual immorality; you are not your own; glorify God in your body and in your spirit, which are God's

**Ending or unresolved state:** the span closes by naming a purchase price and commanding them to glorify God in body and spirit as belonging to God; it does not narrate an actual joining to a harlot, name a specific offender, or show the promised raising as already done

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| limits lawful things as not all helpful and refuses to be brought under the power of any | bound / contain; law = all things are lawful but not all helpful; I will not be brought under the power of any | telos: all things are not helpful; I will not be brought under the power of any; boundedness: command: I will not be brought under the power of any; trajectory: undecided; reference: undecided | 1CO.6:12 |
| distinguishes the food-stomach pair God will destroy from the body-Lord pair and announces raising | bound / contain; law = the body is not for sexual immorality but for the Lord, and the Lord for the body; God will destroy foods and the stomach | telos: the body is not for sexual immorality but for the Lord, and the Lord for the body; boundedness: purpose: the body is for the Lord; foods and stomach marked for destruction; trajectory: undecided; reference: participation: the Lord is for the body without identifying the body as the Lord | 1CO.6:13-1CO.6:14 |
| refuses to make members of Christ members of a harlot and contrasts one-flesh joining with one-spirit joining | bound / contain; law = bodies are members of Christ and must not be made members of a harlot; the two shall become one flesh | telos: Shall I then take the members of Christ and make them members of a harlot? Certainly not!; boundedness: membership in Christ; the cited one-flesh saying as the joining rule; trajectory: undecided; reference: joining a harlot conflates two into one flesh; joining the Lord is named as one spirit while bodies remain members of Christ | 1CO.6:15-1CO.6:17 |
| commands flight from sexual immorality and names the body as the Spirit's temple, bought so as to glorify God | bound / contain; law = flee sexual immorality; you are not your own; you were bought at a price; glorify God in your body and in your spirit, which are God's | telos: glorify God in your body and in your spirit, which are God's; boundedness: temple of the Holy Spirit; ownership by purchase; command to flee; trajectory: undecided; reference: participation: the Spirit is in them from God; body and spirit are God's | 1CO.6:18-1CO.6:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show a named person joining a harlot, and it does not show the purchase or the promised raising taking place.
- **Counterevidence or residue:** Every sin is first placed outside the body, yet the next clause says sexual immorality sins against one's own body.
- **Failed scale port:** Member-language and temple-language both concern the body, but they name membership and indwelling rather than one relation at two scales, so no scale-port is claimed.
- **What would falsify or revise the reading:** The body-for-the-Lord reading would fail if the span kept foods-and-stomach as the body's rule, or if it accepted making members of Christ members of a harlot.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker says all things are lawful for him, but all things are not helpful, and he will not be brought under the power of any. | attested | 1CO.6:12 | Direct |
| Foods are for the stomach and the stomach for foods, but God will destroy both; the body is not for sexual immorality but for the Lord, and the Lord for the body. | attested | 1CO.6:13 | Direct |
| God both raised up the Lord and will also raise us up by His power. | attested | 1CO.6:14 | Direct |
| Their bodies are members of Christ; the speaker refuses to take the members of Christ and make them members of a harlot. | attested | 1CO.6:15 | Direct |
| He who is joined to a harlot is one body with her; the two, He says, shall become one flesh. | attested | 1CO.6:16 | Direct |
| He who is joined to the Lord is one spirit with Him. | attested | 1CO.6:17 | Direct |
| They are told to flee sexual immorality; he who commits sexual immorality sins against his own body. | attested | 1CO.6:18 | Direct |
| Their body is the temple of the Holy Spirit who is in them, whom they have from God, and they are not their own. | attested | 1CO.6:19 | Direct |
| They were bought at a price; therefore they are to glorify God in their body and in their spirit, which are God's. | attested | 1CO.6:20 | Direct |
