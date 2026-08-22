---
schemaId: loc.lens-readout.v1
pericopeId: EPH.2:19-EPH.3:7
citation: "Ephesians 2:19–3:7"
bookCode: EPH
chapterIds: [EPH.2, EPH.3]
historicalArc:
  genre: "Pauline epistle: status announcement to Gentile readers, then building language, then Paul’s report of a revealed mystery and his ministry."
  actors: "the addressees (you), saints, household of God, apostles and prophets, Jesus Christ, the Lord, God, the Spirit, Paul, Gentiles, sons of men, Christ"
  sequence: "The addressees are no longer strangers and foreigners but fellow citizens with the saints and members of the household of God; they have been built on the foundation of the apostles and prophets, Jesus Christ Himself being the chief corner stone; in him the whole building, being fitted together, grows into a holy temple in the Lord; in him they also are being built together for a dwelling place of God in the Spirit; Paul, prisoner of Christ Jesus for the Gentiles, speaks of the dispensation of the grace of God given to him for them; by revelation God made known to him the mystery, as he has briefly written already; when they read they may understand his knowledge in the mystery of Christ; in other ages this was not made known to the sons of men as it has now been revealed by the Spirit to His holy apostles and prophets; the Gentiles should be fellow heirs, of the same body, and partakers of His promise in Christ through the gospel; Paul became a minister of this according to the gift of the grace of God given to him by the effective working of His power."
  norms: "Named standards are fellow citizenship with the saints, membership in the household of God, the foundation of the apostles and prophets, Jesus Christ as chief corner stone, a holy temple in the Lord, a dwelling place of God in the Spirit, the dispensation of the grace of God given to Paul for them, revelation as the way the mystery is made known, the Spirit’s present revealing to His holy apostles and prophets, Gentile share as fellow heirs of the same body and partakers of the promise in Christ through the gospel, and ministry according to the gift of grace by the effective working of God’s power; no imperative command appears."
  ending: "The span closes with Paul having become a minister of this gospel by the gift of God’s grace and the effective working of His power; it does not quote the earlier brief writing, finish the sentence that begins with Paul the prisoner, or show the dwelling completed."
moves:
  - id: M1
    description: "Reclassify the addressees from strangers and foreigners to fellow citizens with the saints and members of the household of God"
    operator: bound-contain
    roles:
      formBearer: "the household of God whose membership is now named"
      formServer: "none named"
      formDissolver: "none named"
      law: "no longer strangers and foreigners, but fellow citizens with the saints and members of the household of God"
    discriminators:
      telos: "they are fellow citizens with the saints and members of the household of God"
      boundedness: "the household of God and citizenship with the saints"
      trajectory: "ray"
      reference: "participation: fellow citizens with the saints, still distinguished from their former stranger status"
    witness: "EPH.2:19"
  - id: M2
    description: "Build the addressees on the foundation of the apostles and prophets, Jesus Christ the chief corner stone, so the fitted building grows into a holy temple and a dwelling place of God in the Spirit"
    operator: bound-contain
    roles:
      formBearer: "the whole building growing into a holy temple"
      formServer: "Jesus Christ as chief corner stone; apostles and prophets as foundation"
      formDissolver: "none named"
      law: "the foundation of the apostles and prophets, Jesus Christ Himself being the chief corner stone"
    discriminators:
      telos: "the building grows into a holy temple in the Lord and a dwelling place of God in the Spirit"
      boundedness: "the apostolic-prophetic foundation; Christ the corner stone; in the Lord; in the Spirit"
      trajectory: "undecided"
      reference: "participation: parts fitted together in him, Christ remaining distinct as corner stone"
    witness: "EPH.2:20-EPH.2:22"
  - id: M3
    description: "Make known by revelation the formerly hidden mystery that the Gentiles are fellow heirs, of the same body, and partakers of the promise, and make Paul its minister by the gift of grace"
    operator: bound-contain
    roles:
      formBearer: "the same body in which Gentiles are named fellow heirs"
      formServer: "Paul as minister; the Spirit revealing to His holy apostles and prophets"
      formDissolver: "none named"
      law: "the mystery of Christ revealed by the Spirit; His promise in Christ through the gospel; the dispensation of grace given to Paul"
    discriminators:
      telos: "the Gentiles should be fellow heirs, of the same body, and partakers of His promise in Christ through the gospel"
      boundedness: "the dispensation of grace given to Paul for them; revelation to the holy apostles and prophets; in Christ through the gospel"
      trajectory: "ray"
      reference: "participation: Gentiles remain named as Gentiles while becoming fellow heirs and partakers of the same body"
    witness: "EPH.3:1-EPH.3:7"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names a prior brief writing and a prisoner-sentence that does not finish, but it never quotes that writing or narrates the imprisonment."
  counterevidence: "The clause if indeed you have heard leaves open that the addressees may not have heard the dispensation, and the building still grows rather than standing as a finished house."
  failedScalePort: "Household, temple, and body remain stacked images in one argument and never enact the same membership relation at a second independent scale."
  falsify: "If the Gentiles remained strangers, if the mystery stayed hidden from the apostles and prophets, or if the building were raised apart from Christ the corner stone, the inclusion-and-disclosure reading would have to be revised."
confidenceLedger:
  - id: c1
    claim: "The addressees are no longer strangers and foreigners, but fellow citizens with the saints and members of the household of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.2:19'}]
    inference: null
  - id: c2
    claim: "They have been built on the foundation of the apostles and prophets, Jesus Christ Himself being the chief corner stone."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.2:20'}]
    inference: null
  - id: c3
    claim: "In him the whole building, being fitted together, grows into a holy temple in the Lord, and they also are being built together for a dwelling place of God in the Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.2:21'}, {grade: OSB, ref: 'EPH.2:22'}]
    inference: null
  - id: c4
    claim: "Paul is the prisoner of Christ Jesus for the Gentiles, and the dispensation of the grace of God was given to him for them."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:1'}, {grade: OSB, ref: 'EPH.3:2'}]
    inference: null
  - id: c5
    claim: "By revelation He made known to Paul the mystery, by which, when they read, they may understand his knowledge in the mystery of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:3'}, {grade: OSB, ref: 'EPH.3:4'}]
    inference: null
  - id: c6
    claim: "In other ages this was not made known to the sons of men, as it has now been revealed by the Spirit to His holy apostles and prophets."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:5'}]
    inference: null
  - id: c7
    claim: "The Gentiles should be fellow heirs, of the same body, and partakers of His promise in Christ through the gospel."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:6'}]
    inference: null
  - id: c8
    claim: "Paul became a minister of this according to the gift of the grace of God given to him by the effective working of His power."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:7'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The addressees are no longer strangers and foreigners, but fellow citizens with the saints and members of the household of God (Ephesians 2:19). They have been built on the foundation of the apostles and prophets, Jesus Christ Himself being the chief corner stone (Ephesians 2:20). In him the whole building, being fitted together, grows into a holy temple in the Lord, and they also are being built together for a dwelling place of God in the Spirit (Ephesians 2:21–22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Ephesians 2:19–3:7 — Symbolic Lens

**Span:** EPH.2:19–EPH.3:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline epistle: status announcement to Gentile readers, then building language, then Paul’s report of a revealed mystery and his ministry.

**Actors and stated stakes:** the addressees (you), saints, household of God, apostles and prophets, Jesus Christ, the Lord, God, the Spirit, Paul, Gentiles, sons of men, Christ

**Narrative or argumentative sequence:**

1. The addressees are no longer strangers and foreigners but fellow citizens with the saints and members of the household of God.
2. they have been built on the foundation of the apostles and prophets, Jesus Christ Himself being the chief corner stone.
3. in him the whole building, being fitted together, grows into a holy temple in the Lord.
4. in him they also are being built together for a dwelling place of God in the Spirit.
5. Paul, prisoner of Christ Jesus for the Gentiles, speaks of the dispensation of the grace of God given to him for them.
6. by revelation God made known to him the mystery, as he has briefly written already.
7. when they read they may understand his knowledge in the mystery of Christ.
8. in other ages this was not made known to the sons of men as it has now been revealed by the Spirit to His holy apostles and prophets.
9. the Gentiles should be fellow heirs, of the same body, and partakers of His promise in Christ through the gospel.
10. Paul became a minister of this according to the gift of the grace of God given to him by the effective working of His power.

**Explicit norms and causes:** Named standards are fellow citizenship with the saints, membership in the household of God, the foundation of the apostles and prophets, Jesus Christ as chief corner stone, a holy temple in the Lord, a dwelling place of God in the Spirit, the dispensation of the grace of God given to Paul for them, revelation as the way the mystery is made known, the Spirit’s present revealing to His holy apostles and prophets, Gentile share as fellow heirs of the same body and partakers of the promise in Christ through the gospel, and ministry according to the gift of grace by the effective working of God’s power; no imperative command appears.

**Ending or unresolved state:** The span closes with Paul having become a minister of this gospel by the gift of God’s grace and the effective working of His power; it does not quote the earlier brief writing, finish the sentence that begins with Paul the prisoner, or show the dwelling completed.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Reclassify the addressees from strangers and foreigners to fellow citizens with the saints and members of the household of God | bound / contain; law = no longer strangers and foreigners, but fellow citizens with the saints and members of the household of God | telos: they are fellow citizens with the saints and members of the household of God; boundedness: the household of God and citizenship with the saints; trajectory: ray; reference: participation: fellow citizens with the saints, still distinguished from their former stranger status | EPH.2:19 |
| Build the addressees on the foundation of the apostles and prophets, Jesus Christ the chief corner stone, so the fitted building grows into a holy temple and a dwelling place of God in the Spirit | bound / contain; law = the foundation of the apostles and prophets, Jesus Christ Himself being the chief corner stone | telos: the building grows into a holy temple in the Lord and a dwelling place of God in the Spirit; boundedness: the apostolic-prophetic foundation; Christ the corner stone; in the Lord; in the Spirit; trajectory: undecided; reference: participation: parts fitted together in him, Christ remaining distinct as corner stone | EPH.2:20-EPH.2:22 |
| Make known by revelation the formerly hidden mystery that the Gentiles are fellow heirs, of the same body, and partakers of the promise, and make Paul its minister by the gift of grace | bound / contain; law = the mystery of Christ revealed by the Spirit; His promise in Christ through the gospel; the dispensation of grace given to Paul | telos: the Gentiles should be fellow heirs, of the same body, and partakers of His promise in Christ through the gospel; boundedness: the dispensation of grace given to Paul for them; revelation to the holy apostles and prophets; in Christ through the gospel; trajectory: ray; reference: participation: Gentiles remain named as Gentiles while becoming fellow heirs and partakers of the same body | EPH.3:1-EPH.3:7 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names a prior brief writing and a prisoner-sentence that does not finish, but it never quotes that writing or narrates the imprisonment.
- **Counterevidence or residue:** The clause if indeed you have heard leaves open that the addressees may not have heard the dispensation, and the building still grows rather than standing as a finished house.
- **Failed scale port:** Household, temple, and body remain stacked images in one argument and never enact the same membership relation at a second independent scale.
- **What would falsify or revise the reading:** If the Gentiles remained strangers, if the mystery stayed hidden from the apostles and prophets, or if the building were raised apart from Christ the corner stone, the inclusion-and-disclosure reading would have to be revised.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees are no longer strangers and foreigners, but fellow citizens with the saints and members of the household of God. | attested | EPH.2:19 | Direct |
| They have been built on the foundation of the apostles and prophets, Jesus Christ Himself being the chief corner stone. | attested | EPH.2:20 | Direct |
| In him the whole building, being fitted together, grows into a holy temple in the Lord, and they also are being built together for a dwelling place of God in the Spirit. | attested | EPH.2:21, EPH.2:22 | Direct |
| Paul is the prisoner of Christ Jesus for the Gentiles, and the dispensation of the grace of God was given to him for them. | attested | EPH.3:1, EPH.3:2 | Direct |
| By revelation He made known to Paul the mystery, by which, when they read, they may understand his knowledge in the mystery of Christ. | attested | EPH.3:3, EPH.3:4 | Direct |
| In other ages this was not made known to the sons of men, as it has now been revealed by the Spirit to His holy apostles and prophets. | attested | EPH.3:5 | Direct |
| The Gentiles should be fellow heirs, of the same body, and partakers of His promise in Christ through the gospel. | attested | EPH.3:6 | Direct |
| Paul became a minister of this according to the gift of the grace of God given to him by the effective working of His power. | attested | EPH.3:7 | Direct |
