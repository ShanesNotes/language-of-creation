---
schemaId: loc.lens-readout.v1
pericopeId: EPH.4:7-EPH.4:13
citation: "Ephesians 4:7–13"
bookCode: EPH
chapterIds: [EPH.4]
historicalArc:
  genre: "Pauline epistle argument on measured grace, a cited ascent saying, and appointed ministries"
  actors: "Christ, He who ascended and first descended, each one of us, men, apostles, prophets, evangelists, pastors and teachers, the saints, we all, the body of Christ, the Son of God"
  sequence: "Grace was given to each one according to the measure of Christ's gift; a saying follows that when He ascended on high He led captivity captive and gave gifts to men; the writer asks what 'He ascended' means and answers that He also first descended into the lower parts of the earth; the one who descended is also the one who ascended far above all the heavens, that He might fill all things; He Himself gave some as apostles, prophets, evangelists, and pastors and teachers; this is for equipping the saints for the work of ministry and for edifying the body of Christ; the span stops at the till-clause, till we all come to the unity of the faith and of the knowledge of the Son of God, to a perfect man, to the measure of the stature of the fullness of Christ"
  norms: "Grace is given according to the measure of Christ's gift; the one who descended is the same one who ascended; the given offices are for the equipping of the saints for the work of ministry and for the edifying of the body of Christ; the named end is the unity of the faith and of the knowledge of the Son of God, a perfect man, and the measure of the stature of the fullness of Christ"
  ending: "The span closes on the till-clause naming that coming; it does not show that we all have already arrived, and the sentence is cut after a semicolon"
moves:
  - id: M1
    description: "give grace to each one according to the measure of Christ's gift"
    operator: bound-contain
    roles:
      formBearer: "none named"
      formServer: "none named"
      formDissolver: "none named"
      law: "grace was given according to the measure of Christ's gift"
    discriminators:
      telos: "grace was given to each one according to the measure of Christ's gift"
      boundedness: "the measure of Christ's gift"
      trajectory: "undecided"
      reference: "participation"
    witness: "EPH.4:7"
  - id: M2
    description: "descend first into the lower parts of the earth, then ascend far above all the heavens as the same One and give gifts to men"
    operator: descend-return
    roles:
      formBearer: "He who descended, who is also the One who ascended"
      formServer: "none named"
      formDissolver: "none named"
      law: "He who descended is also the One who ascended, that He might fill all things"
    discriminators:
      telos: "that He might fill all things, having given gifts to men"
      boundedness: "the lower parts of the earth, then far above all the heavens"
      trajectory: "loop"
      reference: "participation"
    witness: "EPH.4:8-EPH.4:10"
  - id: M3
    description: "give some as apostles, prophets, evangelists, and pastors and teachers for equipping and edifying until the named measure"
    operator: bound-contain
    roles:
      formBearer: "the body of Christ"
      formServer: "apostles, prophets, evangelists, pastors and teachers"
      formDissolver: "none named"
      law: "till we all come to the unity of the faith and of the knowledge of the Son of God, to a perfect man, to the measure of the stature of the fullness of Christ"
    discriminators:
      telos: "equipping of the saints for the work of ministry, for the edifying of the body of Christ, till we all come to the unity of the faith and of the knowledge of the Son of God"
      boundedness: "till we all come to the measure of the stature of the fullness of Christ"
      trajectory: "undecided"
      reference: "participation"
    witness: "EPH.4:11-EPH.4:13"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The saying led captivity captive names a reversal of captivity that the descent-return operator does not carry."
  counterevidence: "Verse 8 can be read as ascent, spoils, and gift-giving before verses 9-10 argue that ascent requires a prior descent."
  failedScalePort: "Measure in 4:7 governs allotment of grace to each one, while measure in 4:13 names a stature we all come to, so the same word does not prove one relation at two scales."
  falsify: "The loop reading would be revised if descended into the lower parts of the earth were only a figure for ascent and not a prior going-down of the same One."
confidenceLedger:
  - id: c1
    claim: "Grace was given to each one of us according to the measure of Christ's gift."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:7'}]
    inference: null
  - id: c2
    claim: "When He ascended on high, He led captivity captive, and gave gifts to men."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:8'}]
    inference: null
  - id: c3
    claim: "'He ascended' means that He also first descended into the lower parts of the earth."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:9'}]
    inference: null
  - id: c4
    claim: "He who descended is also the One who ascended far above all the heavens, that He might fill all things."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:10'}]
    inference: null
  - id: c5
    claim: "He Himself gave some to be apostles, some prophets, some evangelists, and some pastors and teachers, for the equipping of the saints for the work of ministry, for the edifying of the body of Christ, till we all come to the unity of the faith and of the knowledge of the Son of God, to a perfect man, to the measure of the stature of the fullness of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:11'}, {grade: OSB, ref: 'EPH.4:12'}, {grade: OSB, ref: 'EPH.4:13'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "He who descended is also the One who ascended far above all the heavens, that He might fill all things. Grace was given to each one of us according to the measure of Christ's gift (Ephesians 4:7). When He ascended on high, He led captivity captive, and gave gifts to men (Ephesians 4:8). 'He ascended' means that He also first descended into the lower parts of the earth (Ephesians 4:9)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c4]
---

# Ephesians 4:7–13 — Symbolic Lens

**Span:** EPH.4:7–EPH.4:13  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline epistle argument on measured grace, a cited ascent saying, and appointed ministries

**Actors and stated stakes:** Christ, He who ascended and first descended, each one of us, men, apostles, prophets, evangelists, pastors and teachers, the saints, we all, the body of Christ, the Son of God

**Narrative or argumentative sequence:**

1. Grace was given to each one according to the measure of Christ's gift.
2. a saying follows that when He ascended on high He led captivity captive and gave gifts to men.
3. the writer asks what 'He ascended' means and answers that He also first descended into the lower parts of the earth.
4. the one who descended is also the one who ascended far above all the heavens, that He might fill all things.
5. He Himself gave some as apostles, prophets, evangelists, and pastors and teachers.
6. this is for equipping the saints for the work of ministry and for edifying the body of Christ.
7. the span stops at the till-clause, till we all come to the unity of the faith and of the knowledge of the Son of God, to a perfect man, to the measure of the stature of the fullness of Christ.

**Explicit norms and causes:** Grace is given according to the measure of Christ's gift; the one who descended is the same one who ascended; the given offices are for the equipping of the saints for the work of ministry and for the edifying of the body of Christ; the named end is the unity of the faith and of the knowledge of the Son of God, a perfect man, and the measure of the stature of the fullness of Christ

**Ending or unresolved state:** The span closes on the till-clause naming that coming; it does not show that we all have already arrived, and the sentence is cut after a semicolon

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| give grace to each one according to the measure of Christ's gift | bound / contain; law = grace was given according to the measure of Christ's gift | telos: grace was given to each one according to the measure of Christ's gift; boundedness: the measure of Christ's gift; trajectory: undecided; reference: participation | EPH.4:7 |
| descend first into the lower parts of the earth, then ascend far above all the heavens as the same One and give gifts to men | descend / return; law = He who descended is also the One who ascended, that He might fill all things | telos: that He might fill all things, having given gifts to men; boundedness: the lower parts of the earth, then far above all the heavens; trajectory: loop; reference: participation | EPH.4:8-EPH.4:10 |
| give some as apostles, prophets, evangelists, and pastors and teachers for equipping and edifying until the named measure | bound / contain; law = till we all come to the unity of the faith and of the knowledge of the Son of God, to a perfect man, to the measure of the stature of the fullness of Christ | telos: equipping of the saints for the work of ministry, for the edifying of the body of Christ, till we all come to the unity of the faith and of the knowledge of the Son of God; boundedness: till we all come to the measure of the stature of the fullness of Christ; trajectory: undecided; reference: participation | EPH.4:11-EPH.4:13 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The saying led captivity captive names a reversal of captivity that the descent-return operator does not carry.
- **Counterevidence or residue:** Verse 8 can be read as ascent, spoils, and gift-giving before verses 9-10 argue that ascent requires a prior descent.
- **Failed scale port:** Measure in 4:7 governs allotment of grace to each one, while measure in 4:13 names a stature we all come to, so the same word does not prove one relation at two scales.
- **What would falsify or revise the reading:** The loop reading would be revised if descended into the lower parts of the earth were only a figure for ascent and not a prior going-down of the same One.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Grace was given to each one of us according to the measure of Christ's gift. | attested | EPH.4:7 | Direct |
| When He ascended on high, He led captivity captive, and gave gifts to men. | attested | EPH.4:8 | Direct |
| 'He ascended' means that He also first descended into the lower parts of the earth. | attested | EPH.4:9 | Direct |
| He who descended is also the One who ascended far above all the heavens, that He might fill all things. | attested | EPH.4:10 | Direct |
| He Himself gave some to be apostles, some prophets, some evangelists, and some pastors and teachers, for the equipping of the saints for the work of ministry, for the edifying of the body of Christ, till we all come to the unity of the faith and of the knowledge of the Son of God, to a perfect man, to the measure of the stature of the fullness of Christ. | attested | EPH.4:11, EPH.4:12, EPH.4:13 | Direct |
