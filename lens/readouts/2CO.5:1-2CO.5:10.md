---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.5:1-2CO.5:10
citation: "2 Corinthians 5:1–10"
bookCode: 2CO
chapterIds: [2CO.5]
historicalArc:
  genre: "epistle teaching on the present body, a future house from God, and appearing before Christ’s judgment seat"
  actors: "we (the speaker and those included with him), God, the Lord, Christ, each one who has done good or bad"
  sequence: "they know that if their earthly house, this tent, is destroyed, they have a building from God, a house not made with hands, eternal in the heavens; they groan in this, desiring to be clothed with the habitation from heaven, and if clothed they shall not be found naked; those in this tent groan, burdened, not wanting to be unclothed but further clothed, that mortality may be swallowed up by life; God has prepared them for this very thing and has given the Spirit as a guarantee; they are always confident, knowing that while at home in the body they are absent from the Lord; they walk by faith, not by sight; they are confident and well pleased rather to be absent from the body and present with the Lord; therefore they aim, whether present or absent, to be well pleasing to Him; all must appear before the judgment seat of Christ, that each one may receive the things done in the body, according to what he has done, whether good or bad"
  norms: "they walk by faith, not by sight; they aim to be well pleasing to Him whether present or absent; all must appear before the judgment seat of Christ; each receives according to what he has done in the body, whether good or bad"
  ending: "the span closes with the required appearance before Christ’s judgment seat and repayment for deeds done in the body; it does not show the tent destroyed, the heavenly clothing put on, or the judgment carried out"
moves:
  - id: M1
    description: "know that if the earthly tent-house is destroyed they have a God-given heavenly house, and groan to be further clothed from heaven rather than found naked"
    operator: bound-contain
    roles:
      formBearer: "the speakers whose earthly tent may be destroyed"
      formServer: "God, who supplies the house not made with hands"
      formDissolver: "none named"
      law: "a house not made with hands, eternal in the heavens; having been clothed, not found naked"
    discriminators:
      telos: "to have a building from God and to be further clothed, that mortality may be swallowed up by life"
      boundedness: "the earthly tent-house versus the heavenly habitation as clothing against nakedness"
      trajectory: "undecided"
      reference: "participation"
    witness: "2CO.5:1-2CO.5:4"
  - id: M2
    description: "name God as the one who prepared them for this and gave the Spirit as a guarantee"
    operator: bound-contain
    roles:
      formBearer: "those God has prepared for this very thing"
      formServer: "God, who prepared them and gave the Spirit as a guarantee"
      formDissolver: "none named"
      law: "the Spirit given as a guarantee of what God prepared"
    discriminators:
      telos: "God prepared them for this very thing and secured it by the Spirit as a guarantee"
      boundedness: "the Spirit as a guarantee"
      trajectory: "undecided"
      reference: "participation"
    witness: "2CO.5:5"
  - id: M3
    description: "confess they are at home in the body and absent from the Lord, walk by faith not by sight, and prefer to be present with the Lord"
    operator: bound-contain
    roles:
      formBearer: "the speakers at home in the body"
      formServer: "none named"
      formDissolver: "none named"
      law: "we walk by faith, not by sight"
    discriminators:
      telos: "to be present with the Lord rather than at home in the body"
      boundedness: "the body as present home; walking by faith, not by sight"
      trajectory: "undecided"
      reference: "participation"
    witness: "2CO.5:6-2CO.5:8"
  - id: M4
    description: "aim to be well pleasing to Him whether present or absent, and require all to appear before Christ’s judgment seat to receive according to bodily deeds"
    operator: test
    roles:
      formBearer: "each one who has done things in the body"
      formServer: "none named"
      formDissolver: "none named"
      law: "appear before the judgment seat of Christ; receive according to what he has done, whether good or bad; be well pleasing to Him"
    discriminators:
      telos: "to be well pleasing to Him; each receives the things done in the body, whether good or bad"
      boundedness: "the judgment seat of Christ; things done in the body; whether present or absent"
      trajectory: "ray"
      reference: "participation"
    witness: "2CO.5:9-2CO.5:10"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not say who destroys the tent, when the heavenly clothing arrives, or how the judgment seat proceeds as a hearing."
  counterevidence: "The speakers refuse mere unclothing and still aim to please Him whether present or absent, which blocks a simple flight-from-the-body reading."
  failedScalePort: "The tent-and-house relation does not recur at a civic or cosmic scale inside this span."
  falsify: "The reading would need revision if the heavenly house were the same building as the earthly tent, or if the speakers wanted to be unclothed rather than further clothed."
confidenceLedger:
  - id: c1
    claim: "If the earthly house, this tent, is destroyed, they have a building from God, a house not made with hands, eternal in the heavens."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:1'}]
    inference: null
  - id: c2
    claim: "They groan, earnestly desiring to be clothed with the habitation which is from heaven, so that, having been clothed, they shall not be found naked."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:2'}, {grade: OSB, ref: '2CO.5:3'}]
    inference: null
  - id: c3
    claim: "Those in this tent groan, burdened, not because they want to be unclothed, but further clothed, that mortality may be swallowed up by life."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:4'}]
    inference: null
  - id: c4
    claim: "God has prepared them for this very thing and has given them the Spirit as a guarantee."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:5'}]
    inference: null
  - id: c5
    claim: "While they are at home in the body they are absent from the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:6'}]
    inference: null
  - id: c6
    claim: "They walk by faith, not by sight."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:7'}]
    inference: null
  - id: c7
    claim: "They are well pleased rather to be absent from the body and to be present with the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:8'}]
    inference: null
  - id: c8
    claim: "They make it their aim, whether present or absent, to be well pleasing to Him."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:9'}]
    inference: null
  - id: c9
    claim: "All must appear before the judgment seat of Christ, that each one may receive the things done in the body, according to what he has done, whether good or bad."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.5:10'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "If the earthly house, this tent, is destroyed, they have a building from God, a house not made with hands, eternal in the heavens (2 Corinthians 5:1). They groan, earnestly desiring to be clothed with the habitation which is from heaven, so that, having been clothed, they shall not be found naked (2 Corinthians 5:2–3). Those in this tent groan, burdened, not because they want to be unclothed, but further clothed, that mortality may be swallowed up by life (2 Corinthians 5:4). God has prepared them for this very thing and has given them the Spirit as a guarantee (2 Corinthians 5:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 5:1–10 — Symbolic Lens

**Span:** 2CO.5:1–2CO.5:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle teaching on the present body, a future house from God, and appearing before Christ’s judgment seat

**Actors and stated stakes:** we (the speaker and those included with him), God, the Lord, Christ, each one who has done good or bad

**Narrative or argumentative sequence:**

1. they know that if their earthly house, this tent, is destroyed, they have a building from God, a house not made with hands, eternal in the heavens.
2. they groan in this, desiring to be clothed with the habitation from heaven, and if clothed they shall not be found naked.
3. those in this tent groan, burdened, not wanting to be unclothed but further clothed, that mortality may be swallowed up by life.
4. God has prepared them for this very thing and has given the Spirit as a guarantee.
5. they are always confident, knowing that while at home in the body they are absent from the Lord.
6. they walk by faith, not by sight.
7. they are confident and well pleased rather to be absent from the body and present with the Lord.
8. therefore they aim, whether present or absent, to be well pleasing to Him.
9. all must appear before the judgment seat of Christ, that each one may receive the things done in the body, according to what he has done, whether good or bad.

**Explicit norms and causes:** they walk by faith, not by sight; they aim to be well pleasing to Him whether present or absent; all must appear before the judgment seat of Christ; each receives according to what he has done in the body, whether good or bad

**Ending or unresolved state:** the span closes with the required appearance before Christ’s judgment seat and repayment for deeds done in the body; it does not show the tent destroyed, the heavenly clothing put on, or the judgment carried out

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| know that if the earthly tent-house is destroyed they have a God-given heavenly house, and groan to be further clothed from heaven rather than found naked | bound / contain; law = a house not made with hands, eternal in the heavens; having been clothed, not found naked | telos: to have a building from God and to be further clothed, that mortality may be swallowed up by life; boundedness: the earthly tent-house versus the heavenly habitation as clothing against nakedness; trajectory: undecided; reference: participation | 2CO.5:1-2CO.5:4 |
| name God as the one who prepared them for this and gave the Spirit as a guarantee | bound / contain; law = the Spirit given as a guarantee of what God prepared | telos: God prepared them for this very thing and secured it by the Spirit as a guarantee; boundedness: the Spirit as a guarantee; trajectory: undecided; reference: participation | 2CO.5:5 |
| confess they are at home in the body and absent from the Lord, walk by faith not by sight, and prefer to be present with the Lord | bound / contain; law = we walk by faith, not by sight | telos: to be present with the Lord rather than at home in the body; boundedness: the body as present home; walking by faith, not by sight; trajectory: undecided; reference: participation | 2CO.5:6-2CO.5:8 |
| aim to be well pleasing to Him whether present or absent, and require all to appear before Christ’s judgment seat to receive according to bodily deeds | test; law = appear before the judgment seat of Christ; receive according to what he has done, whether good or bad; be well pleasing to Him | telos: to be well pleasing to Him; each receives the things done in the body, whether good or bad; boundedness: the judgment seat of Christ; things done in the body; whether present or absent; trajectory: ray; reference: participation | 2CO.5:9-2CO.5:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not say who destroys the tent, when the heavenly clothing arrives, or how the judgment seat proceeds as a hearing.
- **Counterevidence or residue:** The speakers refuse mere unclothing and still aim to please Him whether present or absent, which blocks a simple flight-from-the-body reading.
- **Failed scale port:** The tent-and-house relation does not recur at a civic or cosmic scale inside this span.
- **What would falsify or revise the reading:** The reading would need revision if the heavenly house were the same building as the earthly tent, or if the speakers wanted to be unclothed rather than further clothed.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If the earthly house, this tent, is destroyed, they have a building from God, a house not made with hands, eternal in the heavens. | attested | 2CO.5:1 | Direct |
| They groan, earnestly desiring to be clothed with the habitation which is from heaven, so that, having been clothed, they shall not be found naked. | attested | 2CO.5:2, 2CO.5:3 | Direct |
| Those in this tent groan, burdened, not because they want to be unclothed, but further clothed, that mortality may be swallowed up by life. | attested | 2CO.5:4 | Direct |
| God has prepared them for this very thing and has given them the Spirit as a guarantee. | attested | 2CO.5:5 | Direct |
| While they are at home in the body they are absent from the Lord. | attested | 2CO.5:6 | Direct |
| They walk by faith, not by sight. | attested | 2CO.5:7 | Direct |
| They are well pleased rather to be absent from the body and to be present with the Lord. | attested | 2CO.5:8 | Direct |
| They make it their aim, whether present or absent, to be well pleasing to Him. | attested | 2CO.5:9 | Direct |
| All must appear before the judgment seat of Christ, that each one may receive the things done in the body, according to what he has done, whether good or bad. | attested | 2CO.5:10 | Direct |
