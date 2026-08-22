---
schemaId: loc.lens-readout.v1
pericopeId: COL.2:1-COL.2:7
citation: "Colossians 2:1–7"
bookCode: COL
chapterIds: [COL.2]
historicalArc:
  genre: "hortatory epistle paragraph: a letter-writer discloses struggle, warns against deception, and commands continuance in a received Lord"
  actors: "the speaker (I), you (the addressees), those in Laodicea, as many as have not seen the speaker's face in the flesh, anyone who might deceive, God, the Father, Christ / Christ Jesus the Lord"
  sequence: "the speaker wants the addressees, those in Laodicea, and those who have not seen his face in the flesh to know what great conflict he has for them; he wants their hearts encouraged, knit together in love, and brought to all riches of the full assurance of understanding, to the knowledge of the mystery of God, both of the Father and of Christ; he states that in whom are hidden all the treasures of wisdom and knowledge; he says this lest anyone deceive them with persuasive words; though absent in the flesh he is with them in spirit, rejoicing to see their good order and the steadfastness of their faith in Christ; as they have received Christ Jesus the Lord they are to walk in Him, rooted and built up in Him and established in the faith as they have been taught, abounding in it with thanksgiving"
  norms: "they must not be deceived by persuasive words; as they have received Christ Jesus the Lord they are to walk in Him; they are to be rooted, built up, and established in the faith as taught; love, good order, steadfastness of faith, and thanksgiving are named as wanted conditions"
  ending: "the span closes on rooted, built up, established, and abounding with thanksgiving; it does not show the conflict's outcome, any actual deceiver at work, or whether the addressees walk as commanded"
moves:
  - id: M1
    description: "disclose a great conflict for the addressees, those in Laodicea, and the unseen, so their hearts may be encouraged, knit together in love, and attain knowledge of the mystery of God, in whom are hidden all the treasures of wisdom and knowledge"
    operator: bound-contain
    roles:
      formBearer: "the addressees' hearts, with those in Laodicea and those who have not seen the speaker's face"
      formServer: "the speaker, through the named conflict"
      formDissolver: "none named"
      law: "the mystery of God, both of the Father and of Christ; love as the knitting condition"
    discriminators:
      telos: "that their hearts may be encouraged, knit together in love, and attain knowledge of the mystery of God"
      boundedness: "conflict is for named groups; knitting is in love; treasures are hidden in the whom of that mystery"
      trajectory: "undecided"
      reference: "participation: knowledge of the mystery of God, both of the Father and of Christ; treasures hidden in whom, not equated with the addressees"
    witness: "COL.2:1-COL.2:3"
  - id: M2
    description: "warn the addressees lest anyone deceive them with persuasive words"
    operator: bound-contain
    roles:
      formBearer: "the addressees (you)"
      formServer: "the speaker, by saying this lest they be deceived"
      formDissolver: "anyone who would deceive with persuasive words (not shown acting)"
      law: "they must not be deceived by persuasive words"
    discriminators:
      telos: "lest anyone should deceive you with persuasive words"
      boundedness: "the warning is a spoken limit (Now this I say lest); the anyone is unnamed and not shown acting"
      trajectory: "undecided"
      reference: "undecided"
    witness: "COL.2:4"
  - id: M3
    description: "remain with the addressees in spirit while absent in the flesh and rejoice to see their good order and the steadfastness of their faith in Christ"
    operator: bound-contain
    roles:
      formBearer: "the addressees' good order and faith in Christ"
      formServer: "the speaker, present in spirit"
      formDissolver: "none named"
      law: "good order; steadfastness of faith in Christ"
    discriminators:
      telos: "rejoicing to see your good order and the steadfastness of your faith in Christ"
      boundedness: "absent in the flesh yet with you in spirit; faith located in Christ; good order as the seen condition"
      trajectory: "undecided"
      reference: "participation: with you in spirit, not in the flesh; faith in Christ"
    witness: "COL.2:5"
  - id: M4
    description: "command those who have received Christ Jesus the Lord to walk in Him, rooted and built up in Him and established in the faith as taught, abounding with thanksgiving"
    operator: bound-contain
    roles:
      formBearer: "the addressees who have received Christ Jesus the Lord"
      formServer: "the prior teaching (as you have been taught)"
      formDissolver: "none named"
      law: "Christ Jesus the Lord as received; the faith as you have been taught"
    discriminators:
      telos: "walk in Him, rooted and built up in Him and established in the faith, abounding in it with thanksgiving"
      boundedness: "in Him; as you have been taught; the prior receiving of Christ Jesus the Lord"
      trajectory: "undecided"
      reference: "participation: walk in Him and rooted in Him, kept distinct from the Lord they received"
    witness: "COL.2:6-COL.2:7"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names a great conflict and a possible deceiver but does not show the conflict's content, duration, or opponents, nor any enacted persuasion."
  counterevidence: "Absent in the flesh yet with you in spirit stands as a simultaneous contrast and does not descend, return, invert, or parody; hidden treasures can be read as concealment rather than a kept limit."
  failedScalePort: "Hearts knit together in love and treasures hidden in the mystery both use in-location language, but the span does not demonstrate the same relation at a second scale."
  falsify: "An enacted deception, a shown counterfeit of the mystery, or a descent-and-return inside this span would revise the containing-only reading."
confidenceLedger:
  - id: c1
    claim: "The speaker wants the addressees, those in Laodicea, and as many as have not seen his face in the flesh to know what great conflict he has for them."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:1'}]
    inference: null
  - id: c2
    claim: "He wants their hearts encouraged, knit together in love, and brought to the knowledge of the mystery of God, both of the Father and of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:2'}]
    inference: null
  - id: c3
    claim: "In whom are hidden all the treasures of wisdom and knowledge."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:3'}]
    inference: null
  - id: c4
    claim: "The speaker says this lest anyone should deceive the addressees with persuasive words."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:4'}]
    inference: null
  - id: c5
    claim: "Though absent in the flesh, the speaker is with them in spirit, rejoicing to see their good order and the steadfastness of their faith in Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:5'}]
    inference: null
  - id: c6
    claim: "As they have received Christ Jesus the Lord, they are told to walk in Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:6'}]
    inference: null
  - id: c7
    claim: "They are to be rooted and built up in Him and established in the faith as they have been taught, abounding in it with thanksgiving."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.2:7'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The speaker wants the addressees, those in Laodicea, and as many as have not seen his face in the flesh to know what great conflict he has for them (Colossians 2:1). He wants their hearts encouraged, knit together in love, and brought to the knowledge of the mystery of God, both of the Father and of Christ (Colossians 2:2). In whom are hidden all the treasures of wisdom and knowledge (Colossians 2:3). The speaker says this lest anyone should deceive the addressees with persuasive words (Colossians 2:4). As they have received Christ Jesus the Lord, they are told to walk in Him (Colossians 2:6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Colossians 2:1–7 — Symbolic Lens

**Span:** COL.2:1–COL.2:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** hortatory epistle paragraph: a letter-writer discloses struggle, warns against deception, and commands continuance in a received Lord

**Actors and stated stakes:** the speaker (I), you (the addressees), those in Laodicea, as many as have not seen the speaker's face in the flesh, anyone who might deceive, God, the Father, Christ / Christ Jesus the Lord

**Narrative or argumentative sequence:**

1. the speaker wants the addressees, those in Laodicea, and those who have not seen his face in the flesh to know what great conflict he has for them.
2. he wants their hearts encouraged, knit together in love, and brought to all riches of the full assurance of understanding, to the knowledge of the mystery of God, both of the Father and of Christ.
3. he states that in whom are hidden all the treasures of wisdom and knowledge.
4. he says this lest anyone deceive them with persuasive words.
5. though absent in the flesh he is with them in spirit, rejoicing to see their good order and the steadfastness of their faith in Christ.
6. as they have received Christ Jesus the Lord they are to walk in Him, rooted and built up in Him and established in the faith as they have been taught, abounding in it with thanksgiving.

**Explicit norms and causes:** they must not be deceived by persuasive words; as they have received Christ Jesus the Lord they are to walk in Him; they are to be rooted, built up, and established in the faith as taught; love, good order, steadfastness of faith, and thanksgiving are named as wanted conditions

**Ending or unresolved state:** the span closes on rooted, built up, established, and abounding with thanksgiving; it does not show the conflict's outcome, any actual deceiver at work, or whether the addressees walk as commanded

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| disclose a great conflict for the addressees, those in Laodicea, and the unseen, so their hearts may be encouraged, knit together in love, and attain knowledge of the mystery of God, in whom are hidden all the treasures of wisdom and knowledge | bound / contain; law = the mystery of God, both of the Father and of Christ; love as the knitting condition | telos: that their hearts may be encouraged, knit together in love, and attain knowledge of the mystery of God; boundedness: conflict is for named groups; knitting is in love; treasures are hidden in the whom of that mystery; trajectory: undecided; reference: participation: knowledge of the mystery of God, both of the Father and of Christ; treasures hidden in whom, not equated with the addressees | COL.2:1-COL.2:3 |
| warn the addressees lest anyone deceive them with persuasive words | bound / contain; law = they must not be deceived by persuasive words | telos: lest anyone should deceive you with persuasive words; boundedness: the warning is a spoken limit (Now this I say lest); the anyone is unnamed and not shown acting; trajectory: undecided; reference: undecided | COL.2:4 |
| remain with the addressees in spirit while absent in the flesh and rejoice to see their good order and the steadfastness of their faith in Christ | bound / contain; law = good order; steadfastness of faith in Christ | telos: rejoicing to see your good order and the steadfastness of your faith in Christ; boundedness: absent in the flesh yet with you in spirit; faith located in Christ; good order as the seen condition; trajectory: undecided; reference: participation: with you in spirit, not in the flesh; faith in Christ | COL.2:5 |
| command those who have received Christ Jesus the Lord to walk in Him, rooted and built up in Him and established in the faith as taught, abounding with thanksgiving | bound / contain; law = Christ Jesus the Lord as received; the faith as you have been taught | telos: walk in Him, rooted and built up in Him and established in the faith, abounding in it with thanksgiving; boundedness: in Him; as you have been taught; the prior receiving of Christ Jesus the Lord; trajectory: undecided; reference: participation: walk in Him and rooted in Him, kept distinct from the Lord they received | COL.2:6-COL.2:7 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names a great conflict and a possible deceiver but does not show the conflict's content, duration, or opponents, nor any enacted persuasion.
- **Counterevidence or residue:** Absent in the flesh yet with you in spirit stands as a simultaneous contrast and does not descend, return, invert, or parody; hidden treasures can be read as concealment rather than a kept limit.
- **Failed scale port:** Hearts knit together in love and treasures hidden in the mystery both use in-location language, but the span does not demonstrate the same relation at a second scale.
- **What would falsify or revise the reading:** An enacted deception, a shown counterfeit of the mystery, or a descent-and-return inside this span would revise the containing-only reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker wants the addressees, those in Laodicea, and as many as have not seen his face in the flesh to know what great conflict he has for them. | attested | COL.2:1 | Direct |
| He wants their hearts encouraged, knit together in love, and brought to the knowledge of the mystery of God, both of the Father and of Christ. | attested | COL.2:2 | Direct |
| In whom are hidden all the treasures of wisdom and knowledge. | attested | COL.2:3 | Direct |
| The speaker says this lest anyone should deceive the addressees with persuasive words. | attested | COL.2:4 | Direct |
| Though absent in the flesh, the speaker is with them in spirit, rejoicing to see their good order and the steadfastness of their faith in Christ. | attested | COL.2:5 | Direct |
| As they have received Christ Jesus the Lord, they are told to walk in Him. | attested | COL.2:6 | Direct |
| They are to be rooted and built up in Him and established in the faith as they have been taught, abounding in it with thanksgiving. | attested | COL.2:7 | Direct |
