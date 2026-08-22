---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.8:7-2CO.8:15
citation: "2 Corinthians 8:7–15"
bookCode: 2CO
chapterIds: [2CO.8]
historicalArc:
  genre: "epistle counsel urging the addressees to complete a year-old gift"
  actors: "Paul, the addressees, others whose diligence is cited, the Lord Jesus Christ, unnamed others who lack, the gatherers in the written saying"
  sequence: "Paul notes that the addressees abound in everything in faith, speech, knowledge, all diligence, and their love for him and his company, and tells them to abound in this grace also; he says he speaks not by commandment but is testing the sincerity of their love by the diligence of others; he recalls that they know the grace of the Lord Jesus Christ, that though He was rich, yet for their sakes He became poor, that they through His poverty might become rich; he gives advice that it is to their advantage to be doing what they began and were desiring a year ago; they must now complete the doing, so that as there was a readiness to desire it, so there may be a completion out of what they have; a willing mind is accepted according to what one has and not according to what he does not have; he does not mean that others should be eased and they burdened; by an equality, now their abundance may supply the others' lack, and the others' abundance may supply their lack, that there may be equality; a written saying closes: he who gathered much had nothing left over, and he who gathered little had no lack"
  norms: "see that you abound in this grace also; the appeal is not by commandment; complete the doing out of what you have; a willing mind is accepted according to what one has and not according to what he does not have; others should not be eased and you burdened; equality; the written saying that he who gathered much had nothing left over and he who gathered little had no lack"
  ending: "The span closes with the written saying about gathering much and little; it does not show the gift completed, name who lacks, or report whether their love proved sincere."
moves:
  - id: M1
    description: "tests the sincerity of their love by the diligence of others, not by commandment"
    operator: test
    roles:
      formBearer: "the sincerity of the addressees' love"
      formServer: "Paul, testing by the diligence of others"
      formDissolver: "none named"
      law: "sincerity of love, not by commandment"
    discriminators:
      telos: "testing the sincerity of their love so they also abound in this grace"
      boundedness: "not by commandment; measured by the diligence of others"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.8:7-2CO.8:8"
  - id: M2
    description: "becomes poor though rich so the addressees might become rich through His poverty"
    operator: invert
    roles:
      formBearer: "the Lord Jesus Christ"
      formServer: "the Lord Jesus Christ, for their sakes"
      formDissolver: "none named"
      law: "the grace of our Lord Jesus Christ"
    discriminators:
      telos: "that they through His poverty might become rich"
      boundedness: "for their sakes, under the named grace"
      trajectory: "ray"
      reference: "participation: they become rich through His poverty while remaining distinct from Him"
    witness: "2CO.8:9"
  - id: M3
    description: "measures the gift by what one has and by equality of abundance and lack"
    operator: bound-contain
    roles:
      formBearer: "the addressees as givers, and the two parties' condition"
      formServer: "Paul advising; abundance supplying lack"
      formDissolver: "none named"
      law: "accepted according to what one has, not according to what he does not have; equality, not others eased and you burdened"
    discriminators:
      telos: "completion out of what they have, that there may be equality without their being burdened"
      boundedness: "out of what they have; according to what one has; now at this time; equality"
      trajectory: "undecided"
      reference: "participation: abundance and lack remain distinct while supplying one another; the two gatherers remain distinct"
    witness: "2CO.8:10-2CO.8:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the collection's recipients, the amount given, or whether the addressees complete the doing."
  counterevidence: "Paul is refusing to have the addressees burdened while others are eased, and is measuring acceptance by what they have, which contradicts reading their gift as a copy of His becoming poor."
  failedScalePort: "The Lord's rich-to-poor exchange is not holding at the scale of the addressees' gift, because their abundance is supplying lack without their being burdened."
  falsify: "A command in this span that they must become poor as He did, or a shown completion of the test, would revise the possession-limit and the still-open result."
confidenceLedger:
  - id: c1
    claim: "The addressees abound in faith, speech, knowledge, all diligence, and love for the speakers, and are told to abound in this grace also."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:7'}]
    inference: null
  - id: c2
    claim: "Paul speaks not by commandment, but is testing the sincerity of their love by the diligence of others."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:8'}]
    inference: null
  - id: c3
    claim: "Though the Lord Jesus Christ was rich, yet for their sakes He became poor, that they through His poverty might become rich."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:9'}]
    inference: null
  - id: c4
    claim: "If there is first a willing mind, it is accepted according to what one has, and not according to what he does not have."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:12'}]
    inference: null
  - id: c5
    claim: "Paul does not mean that others should be eased and they burdened, but by an equality, that now their abundance may supply the others' lack, that the others' abundance also may supply their lack."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:13'}, {grade: OSB, ref: '2CO.8:14'}]
    inference: null
  - id: c6
    claim: "As it is written, he who gathered much had nothing left over, and he who gathered little had no lack."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:15'}]
    inference: null
textDefects:
  - ref: 2CO.8:14
    kind: mash
    note: "hyphen glues a clause boundary"
  - ref: 2CO.8:7
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "The addressees abound in faith, speech, knowledge, all diligence, and love for the speakers, and are told to abound in this grace also (2 Corinthians 8:7). Paul speaks not by commandment, but is testing the sincerity of their love by the diligence of others (2 Corinthians 8:8). Though the Lord Jesus Christ was rich, yet for their sakes He became poor, that they through His poverty might become rich (2 Corinthians 8:9). If there is first a willing mind, it is accepted according to what one has, and not according to what he does not have (2 Corinthians 8:12)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 8:7–15 — Symbolic Lens

**Span:** 2CO.8:7–2CO.8:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle counsel urging the addressees to complete a year-old gift

**Actors and stated stakes:** Paul, the addressees, others whose diligence is cited, the Lord Jesus Christ, unnamed others who lack, the gatherers in the written saying

**Narrative or argumentative sequence:**

1. Paul notes that the addressees abound in everything in faith, speech, knowledge, all diligence, and their love for him and his company, and tells them to abound in this grace also.
2. he says he speaks not by commandment but is testing the sincerity of their love by the diligence of others.
3. he recalls that they know the grace of the Lord Jesus Christ, that though He was rich, yet for their sakes He became poor, that they through His poverty might become rich.
4. he gives advice that it is to their advantage to be doing what they began and were desiring a year ago.
5. they must now complete the doing, so that as there was a readiness to desire it, so there may be a completion out of what they have.
6. a willing mind is accepted according to what one has and not according to what he does not have.
7. he does not mean that others should be eased and they burdened.
8. by an equality, now their abundance may supply the others' lack, and the others' abundance may supply their lack, that there may be equality.
9. a written saying closes: he who gathered much had nothing left over, and he who gathered little had no lack.

**Explicit norms and causes:** see that you abound in this grace also; the appeal is not by commandment; complete the doing out of what you have; a willing mind is accepted according to what one has and not according to what he does not have; others should not be eased and you burdened; equality; the written saying that he who gathered much had nothing left over and he who gathered little had no lack

**Ending or unresolved state:** The span closes with the written saying about gathering much and little; it does not show the gift completed, name who lacks, or report whether their love proved sincere.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| tests the sincerity of their love by the diligence of others, not by commandment | test; law = sincerity of love, not by commandment | telos: testing the sincerity of their love so they also abound in this grace; boundedness: not by commandment; measured by the diligence of others; trajectory: undecided; reference: undecided | 2CO.8:7-2CO.8:8 |
| becomes poor though rich so the addressees might become rich through His poverty | invert; law = the grace of our Lord Jesus Christ | telos: that they through His poverty might become rich; boundedness: for their sakes, under the named grace; trajectory: ray; reference: participation: they become rich through His poverty while remaining distinct from Him | 2CO.8:9 |
| measures the gift by what one has and by equality of abundance and lack | bound / contain; law = accepted according to what one has, not according to what he does not have; equality, not others eased and you burdened | telos: completion out of what they have, that there may be equality without their being burdened; boundedness: out of what they have; according to what one has; now at this time; equality; trajectory: undecided; reference: participation: abundance and lack remain distinct while supplying one another; the two gatherers remain distinct | 2CO.8:10-2CO.8:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name the collection's recipients, the amount given, or whether the addressees complete the doing.
- **Counterevidence or residue:** Paul is refusing to have the addressees burdened while others are eased, and is measuring acceptance by what they have, which contradicts reading their gift as a copy of His becoming poor.
- **Failed scale port:** The Lord's rich-to-poor exchange is not holding at the scale of the addressees' gift, because their abundance is supplying lack without their being burdened.
- **What would falsify or revise the reading:** A command in this span that they must become poor as He did, or a shown completion of the test, would revise the possession-limit and the still-open result.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees abound in faith, speech, knowledge, all diligence, and love for the speakers, and are told to abound in this grace also. | attested | 2CO.8:7 | Direct |
| Paul speaks not by commandment, but is testing the sincerity of their love by the diligence of others. | attested | 2CO.8:8 | Direct |
| Though the Lord Jesus Christ was rich, yet for their sakes He became poor, that they through His poverty might become rich. | attested | 2CO.8:9 | Direct |
| If there is first a willing mind, it is accepted according to what one has, and not according to what he does not have. | attested | 2CO.8:12 | Direct |
| Paul does not mean that others should be eased and they burdened, but by an equality, that now their abundance may supply the others' lack, that the others' abundance also may supply their lack. | attested | 2CO.8:13, 2CO.8:14 | Direct |
| As it is written, he who gathered much had nothing left over, and he who gathered little had no lack. | attested | 2CO.8:15 | Direct |
