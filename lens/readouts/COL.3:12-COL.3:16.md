---
schemaId: loc.lens-readout.v1
pericopeId: COL.3:12-COL.3:16
citation: "Colossians 3:12–16"
bookCode: COL
chapterIds: [COL.3]
historicalArc:
  genre: "hortatory epistle commands to the elect on clothing, forgiveness, love, peace, and the word"
  actors: "the addressees (elect of God, holy and beloved), Christ, God, one another, anyone who has a complaint, the Lord"
  sequence: "as the elect of God, holy and beloved, they are told to put on tender mercies, kindness, humility, meekness, and longsuffering; they are to bear with one another and forgive one another if anyone has a complaint against another, doing as Christ forgave them; above all these things they are to put on love, which is the bond of perfection; the peace of God is to rule in their hearts, to which they were called in one body, and they are to be thankful; the word of Christ is to dwell in them richly in all wisdom as they teach and admonish one another in psalms and hymns and spiritual songs, singing with grace in their hearts to the Lord"
  norms: "put on tender mercies, kindness, humility, meekness, longsuffering; bear with one another; forgive one another if anyone has a complaint; as Christ forgave you, so you also must do; above all these things put on love; love is the bond of perfection; let the peace of God rule in your hearts; you were called in one body; be thankful; let the word of Christ dwell in you richly in all wisdom; teach and admonish one another in psalms and hymns and spiritual songs; sing with grace in your hearts to the Lord"
  ending: "the span closes by commanding the word of Christ to dwell richly and by commanding teaching, admonishing, and singing with grace to the Lord; it does not show them doing so, and it never enacts a particular complaint or its forgiveness"
moves:
  - id: M1
    description: "command the elect, holy and beloved, to put on listed virtues and to bear with and forgive one another as Christ forgave them"
    operator: bound-contain
    roles:
      formBearer: "the elect addressees, holy and beloved"
      formServer: "the addressees putting on the listed qualities and forgiving one another"
      formDissolver: "none named"
      law: "even as Christ forgave you, so you also must do"
    discriminators:
      telos: "kept mutual bearing and forgiveness among the elect, matching Christ's forgiveness"
      boundedness: "command to the elect of God; Christ's forgiveness as the must-do standard; complaint given only as a condition"
      trajectory: "undecided"
      reference: "participation"
    witness: "COL.3:12-COL.3:13"
  - id: M2
    description: "command them to put on love above all these things as the bond of perfection"
    operator: bound-contain
    roles:
      formBearer: "the addressees and all these things being bound"
      formServer: "love, put on as the bond"
      formDissolver: "none named"
      law: "love is the bond of perfection"
    discriminators:
      telos: "love as the bond of perfection above the other things"
      boundedness: "command to put on love above all these things; love named as bond"
      trajectory: "undecided"
      reference: "undecided"
    witness: "COL.3:14"
  - id: M3
    description: "command that the peace of God rule in their hearts, to which they were called in one body, and that they be thankful"
    operator: bound-contain
    roles:
      formBearer: "their hearts; the one body"
      formServer: "the peace of God"
      formDissolver: "none named"
      law: "you were called to this peace in one body"
    discriminators:
      telos: "the peace of God ruling in hearts, with thankfulness, in the one body of the calling"
      boundedness: "hearts; one body; the calling"
      trajectory: "undecided"
      reference: "participation"
    witness: "COL.3:15"
  - id: M4
    description: "command that the word of Christ dwell in them richly in all wisdom while they teach and admonish one another in psalms, hymns, and spiritual songs and sing with grace to the Lord"
    operator: bound-contain
    roles:
      formBearer: "the addressees in whom the word is to dwell"
      formServer: "the word of Christ; the addressees teaching and admonishing one another"
      formDissolver: "none named"
      law: "let the word of Christ dwell in you richly in all wisdom"
    discriminators:
      telos: "the word of Christ dwelling richly, with mutual teaching, admonishing, and singing to the Lord"
      boundedness: "in you; in all wisdom; in your hearts; psalms and hymns and spiritual songs"
      trajectory: "undecided"
      reference: "participation"
    witness: "COL.3:16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The opening Therefore leaves the prior ground outside this span, and no particular complaint is enacted, only named as a condition."
  counterevidence: "Thankfulness, teaching, admonishing, and singing with grace to the Lord are directed address and speech among them, not only a housing of qualities inside a body."
  failedScalePort: "Peace ruling in hearts and the call in one body share one sentence but do not independently show the same relation at two scales."
  falsify: "The containing-and-participation reading would need revision if love, peace, or the word were shown consuming the addressees or displacing Christ as source."
confidenceLedger:
  - id: c1
    claim: "As the elect of God, holy and beloved, the addressees are told to put on tender mercies, kindness, humility, meekness, longsuffering."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:12'}]
    inference: null
  - id: c2
    claim: "They are to bear with one another and forgive one another if anyone has a complaint against another; as Christ forgave them, so they also must do."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:13'}]
    inference: null
  - id: c3
    claim: "Above all these things they are to put on love, which is the bond of perfection."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:14'}]
    inference: null
  - id: c4
    claim: "The peace of God is to rule in their hearts, to which they were called in one body, and they are to be thankful."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:15'}]
    inference: null
  - id: c5
    claim: "The word of Christ is to dwell in them richly in all wisdom, teaching and admonishing one another in psalms and hymns and spiritual songs, singing with grace in their hearts to the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:16'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "As the elect of God, holy and beloved, they are told to put on tender mercies, kindness, humility, meekness, longsuffering (Colossians 3:12). They are to bear with one another and forgive; even as Christ forgave them, so they also must do (Colossians 3:13). Above all they are to put on love, the bond of perfection (Colossians 3:14). The peace of God is to rule in their hearts, to which they were called in one body (Colossians 3:15). The word of Christ is to dwell in them richly in all wisdom, with psalms, hymns, and spiritual songs (Colossians 3:16)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: []
  threadClaims: {}
---

# Colossians 3:12–16 — Symbolic Lens

**Span:** COL.3:12–COL.3:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** hortatory epistle commands to the elect on clothing, forgiveness, love, peace, and the word

**Actors and stated stakes:** the addressees (elect of God, holy and beloved), Christ, God, one another, anyone who has a complaint, the Lord

**Narrative or argumentative sequence:**

1. as the elect of God, holy and beloved, they are told to put on tender mercies, kindness, humility, meekness, and longsuffering.
2. they are to bear with one another and forgive one another if anyone has a complaint against another, doing as Christ forgave them.
3. above all these things they are to put on love, which is the bond of perfection.
4. the peace of God is to rule in their hearts, to which they were called in one body, and they are to be thankful.
5. the word of Christ is to dwell in them richly in all wisdom as they teach and admonish one another in psalms and hymns and spiritual songs, singing with grace in their hearts to the Lord.

**Explicit norms and causes:** put on tender mercies, kindness, humility, meekness, longsuffering; bear with one another; forgive one another if anyone has a complaint; as Christ forgave you, so you also must do; above all these things put on love; love is the bond of perfection; let the peace of God rule in your hearts; you were called in one body; be thankful; let the word of Christ dwell in you richly in all wisdom; teach and admonish one another in psalms and hymns and spiritual songs; sing with grace in your hearts to the Lord

**Ending or unresolved state:** the span closes by commanding the word of Christ to dwell richly and by commanding teaching, admonishing, and singing with grace to the Lord; it does not show them doing so, and it never enacts a particular complaint or its forgiveness

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the elect, holy and beloved, to put on listed virtues and to bear with and forgive one another as Christ forgave them | bound / contain; law = even as Christ forgave you, so you also must do | telos: kept mutual bearing and forgiveness among the elect, matching Christ's forgiveness; boundedness: command to the elect of God; Christ's forgiveness as the must-do standard; complaint given only as a condition; trajectory: undecided; reference: participation | COL.3:12-COL.3:13 |
| command them to put on love above all these things as the bond of perfection | bound / contain; law = love is the bond of perfection | telos: love as the bond of perfection above the other things; boundedness: command to put on love above all these things; love named as bond; trajectory: undecided; reference: undecided | COL.3:14 |
| command that the peace of God rule in their hearts, to which they were called in one body, and that they be thankful | bound / contain; law = you were called to this peace in one body | telos: the peace of God ruling in hearts, with thankfulness, in the one body of the calling; boundedness: hearts; one body; the calling; trajectory: undecided; reference: participation | COL.3:15 |
| command that the word of Christ dwell in them richly in all wisdom while they teach and admonish one another in psalms, hymns, and spiritual songs and sing with grace to the Lord | bound / contain; law = let the word of Christ dwell in you richly in all wisdom | telos: the word of Christ dwelling richly, with mutual teaching, admonishing, and singing to the Lord; boundedness: in you; in all wisdom; in your hearts; psalms and hymns and spiritual songs; trajectory: undecided; reference: participation | COL.3:16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The opening Therefore leaves the prior ground outside this span, and no particular complaint is enacted, only named as a condition.
- **Counterevidence or residue:** Thankfulness, teaching, admonishing, and singing with grace to the Lord are directed address and speech among them, not only a housing of qualities inside a body.
- **Failed scale port:** Peace ruling in hearts and the call in one body share one sentence but do not independently show the same relation at two scales.
- **What would falsify or revise the reading:** The containing-and-participation reading would need revision if love, peace, or the word were shown consuming the addressees or displacing Christ as source.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| As the elect of God, holy and beloved, the addressees are told to put on tender mercies, kindness, humility, meekness, longsuffering. | attested | COL.3:12 | Direct |
| They are to bear with one another and forgive one another if anyone has a complaint against another; as Christ forgave them, so they also must do. | attested | COL.3:13 | Direct |
| Above all these things they are to put on love, which is the bond of perfection. | attested | COL.3:14 | Direct |
| The peace of God is to rule in their hearts, to which they were called in one body, and they are to be thankful. | attested | COL.3:15 | Direct |
| The word of Christ is to dwell in them richly in all wisdom, teaching and admonishing one another in psalms and hymns and spiritual songs, singing with grace in their hearts to the Lord. | attested | COL.3:16 | Direct |
