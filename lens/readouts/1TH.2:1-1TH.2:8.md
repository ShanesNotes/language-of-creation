---
schemaId: loc.lens-readout.v1
pericopeId: 1TH.2:1-1TH.2:8
citation: "1 Thessalonians 2:1–8"
bookCode: 1TH
chapterIds: [1TH.2]
historicalArc:
  genre: "Pauline letter; a defense of the speakers' past coming and of how they exhorted the Thessalonian brethren"
  actors: "the speakers (we), the Thessalonian brethren (you), God, men from whom glory might be sought, apostles of Christ, a nursing mother in comparison, those at Philippi who treated them spitefully"
  sequence: "The speakers remind the brethren that their coming was not in vain; after they had suffered and been spitefully treated at Philippi they were bold in God to speak the gospel of God in much conflict; they say their exhortation did not come from error or uncleanness, nor was it in deceit; God approved them and entrusted them with the gospel, and they speak not as pleasing men but God who tests their hearts; they used neither flattering words nor a cloak for covetousness, God as witness, and did not seek glory from men, though they might have made demands as apostles of Christ; they were gentle among the hearers as a nursing mother cherishes her own children; they were well pleased to impart the gospel of God and their own lives because the hearers had become dear"
  norms: "Coming not in vain; exhortation not from error or uncleanness nor in deceit; speak not as pleasing men but God who tests hearts; no flattering words; no cloak for covetousness, with God as witness; not seeking glory from men; a named right to make demands as apostles of Christ that they do not use; gentleness like a nursing mother cherishing her own children; imparting the gospel and their lives because the hearers became dear"
  ending: "The span closes with their being well pleased to impart the gospel of God and their own lives; it does not show what the hearers did with that gift, nor how the conflict ended"
moves:
  - id: M1
    description: "speak the gospel of God boldly to the brethren after suffering at Philippi and amid much conflict"
    operator: test
    roles:
      formBearer: "the speakers' coming and gospel-speech"
      formServer: "the speakers, bold in God"
      formDissolver: "none named"
      law: "the gospel of God"
    discriminators:
      telos: "the coming was not in vain; they speak the gospel of God"
      boundedness: "speech located in our God, toward you, after named suffering at Philippi"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TH.2:1-1TH.2:2"
  - id: M2
    description: "keep exhortation off error, uncleanness, and deceit, and speak as God-approved trustees to God who tests their hearts, not to please men"
    operator: test
    roles:
      formBearer: "the speakers' hearts"
      formServer: "none named"
      formDissolver: "none named"
      law: "God who tests our hearts; the gospel entrusted by God"
    discriminators:
      telos: "they speak to please God, not men"
      boundedness: "approved by God and entrusted with the gospel; exhortation not from error or uncleanness nor in deceit"
      trajectory: "undecided"
      reference: "participation"
    witness: "1TH.2:3-1TH.2:4"
  - id: M3
    description: "refuse flattering words, a cloak for covetousness, and glory from men, remaining gentle as a nursing mother and imparting the gospel and their own lives"
    operator: bound-contain
    roles:
      formBearer: "the visit among the brethren"
      formServer: "the speakers, gentle as a nursing mother"
      formDissolver: "none named"
      law: "God is witness; apostles of Christ whose demands they do not make"
    discriminators:
      telos: "no flattery, cloaked covetousness, or glory from men; they cherish the hearers and impart gospel and lives because they had become dear"
      boundedness: "among you, as with her own children; God named as witness"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TH.2:5-1TH.2:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names spiteful treatment at Philippi and the oath-formula God is witness without narrating that city's events or turning the witness-clause into a vessel."
  counterevidence: "The speakers still name themselves apostles of Christ who might have made demands, so gentleness does not cancel the office they refuse to press."
  failedScalePort: "Much conflict around the visit and God's testing of hearts both press the speakers, yet the span never maps those pressures as one relation at two scales."
  falsify: "The reading would need revision if conflict were only travel color with no pressure on speech, or if the nursing-mother turn reversed apostolic rank rather than naming refused demands plus gentleness."
confidenceLedger:
  - id: c1
    claim: "The brethren themselves know that the speakers' coming to them was not in vain."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.2:1'}]
    inference: null
  - id: c2
    claim: "After they had suffered and been spitefully treated at Philippi, they were bold in their God to speak to the brethren the gospel of God in much conflict."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.2:2'}]
    inference: null
  - id: c3
    claim: "Their exhortation did not come from error or uncleanness, nor was it in deceit."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.2:3'}]
    inference: null
  - id: c4
    claim: "They have been approved by God to be entrusted with the gospel, and they speak not as pleasing men but God who tests their hearts."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.2:4'}]
    inference: null
  - id: c5
    claim: "They did not use flattering words, nor a cloak for covetousness; God is witness."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.2:5'}]
    inference: null
  - id: c6
    claim: "They did not seek glory from men, from the hearers or from others, when they might have made demands as apostles of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.2:6'}]
    inference: null
  - id: c7
    claim: "They were gentle among the hearers, just as a nursing mother cherishes her own children."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.2:7'}]
    inference: null
  - id: c8
    claim: "Affectionately longing for them, they were well pleased to impart not only the gospel of God but also their own lives, because the hearers had become dear to them."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.2:8'}]
    inference: null
textDefects:
  - ref: 1TH.2:5
    kind: mash
    note: "hyphen glues covetousness to God is witness"
projection:
  status: approved
  note: "The brethren themselves know that the speakers' coming to them was not in vain (1 Thessalonians 2:1). After they had suffered and been spitefully treated at Philippi, they were bold in their God to speak to the brethren the gospel of God in much conflict (1 Thessalonians 2:2). Their exhortation did not come from error or uncleanness, nor was it in deceit (1 Thessalonians 2:3). They have been approved by God to be entrusted with the gospel, and they speak not as pleasing men but God who tests their hearts (1 Thessalonians 2:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 1 Thessalonians 2:1–8 — Symbolic Lens

**Span:** 1TH.2:1–1TH.2:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline letter; a defense of the speakers' past coming and of how they exhorted the Thessalonian brethren

**Actors and stated stakes:** the speakers (we), the Thessalonian brethren (you), God, men from whom glory might be sought, apostles of Christ, a nursing mother in comparison, those at Philippi who treated them spitefully

**Narrative or argumentative sequence:**

1. The speakers remind the brethren that their coming was not in vain.
2. after they had suffered and been spitefully treated at Philippi they were bold in God to speak the gospel of God in much conflict.
3. they say their exhortation did not come from error or uncleanness, nor was it in deceit.
4. God approved them and entrusted them with the gospel, and they speak not as pleasing men but God who tests their hearts.
5. they used neither flattering words nor a cloak for covetousness, God as witness, and did not seek glory from men, though they might have made demands as apostles of Christ.
6. they were gentle among the hearers as a nursing mother cherishes her own children.
7. they were well pleased to impart the gospel of God and their own lives because the hearers had become dear.

**Explicit norms and causes:** Coming not in vain; exhortation not from error or uncleanness nor in deceit; speak not as pleasing men but God who tests hearts; no flattering words; no cloak for covetousness, with God as witness; not seeking glory from men; a named right to make demands as apostles of Christ that they do not use; gentleness like a nursing mother cherishing her own children; imparting the gospel and their lives because the hearers became dear

**Ending or unresolved state:** The span closes with their being well pleased to impart the gospel of God and their own lives; it does not show what the hearers did with that gift, nor how the conflict ended

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| speak the gospel of God boldly to the brethren after suffering at Philippi and amid much conflict | test; law = the gospel of God | telos: the coming was not in vain; they speak the gospel of God; boundedness: speech located in our God, toward you, after named suffering at Philippi; trajectory: undecided; reference: undecided | 1TH.2:1-1TH.2:2 |
| keep exhortation off error, uncleanness, and deceit, and speak as God-approved trustees to God who tests their hearts, not to please men | test; law = God who tests our hearts; the gospel entrusted by God | telos: they speak to please God, not men; boundedness: approved by God and entrusted with the gospel; exhortation not from error or uncleanness nor in deceit; trajectory: undecided; reference: participation | 1TH.2:3-1TH.2:4 |
| refuse flattering words, a cloak for covetousness, and glory from men, remaining gentle as a nursing mother and imparting the gospel and their own lives | bound / contain; law = God is witness; apostles of Christ whose demands they do not make | telos: no flattery, cloaked covetousness, or glory from men; they cherish the hearers and impart gospel and lives because they had become dear; boundedness: among you, as with her own children; God named as witness; trajectory: undecided; reference: undecided | 1TH.2:5-1TH.2:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names spiteful treatment at Philippi and the oath-formula God is witness without narrating that city's events or turning the witness-clause into a vessel.
- **Counterevidence or residue:** The speakers still name themselves apostles of Christ who might have made demands, so gentleness does not cancel the office they refuse to press.
- **Failed scale port:** Much conflict around the visit and God's testing of hearts both press the speakers, yet the span never maps those pressures as one relation at two scales.
- **What would falsify or revise the reading:** The reading would need revision if conflict were only travel color with no pressure on speech, or if the nursing-mother turn reversed apostolic rank rather than naming refused demands plus gentleness.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The brethren themselves know that the speakers' coming to them was not in vain. | attested | 1TH.2:1 | Direct |
| After they had suffered and been spitefully treated at Philippi, they were bold in their God to speak to the brethren the gospel of God in much conflict. | attested | 1TH.2:2 | Direct |
| Their exhortation did not come from error or uncleanness, nor was it in deceit. | attested | 1TH.2:3 | Direct |
| They have been approved by God to be entrusted with the gospel, and they speak not as pleasing men but God who tests their hearts. | attested | 1TH.2:4 | Direct |
| They did not use flattering words, nor a cloak for covetousness; God is witness. | attested | 1TH.2:5 | Direct |
| They did not seek glory from men, from the hearers or from others, when they might have made demands as apostles of Christ. | attested | 1TH.2:6 | Direct |
| They were gentle among the hearers, just as a nursing mother cherishes her own children. | attested | 1TH.2:7 | Direct |
| Affectionately longing for them, they were well pleased to impart not only the gospel of God but also their own lives, because the hearers had become dear to them. | attested | 1TH.2:8 | Direct |
