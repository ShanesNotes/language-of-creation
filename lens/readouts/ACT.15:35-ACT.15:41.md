---
schemaId: loc.lens-readout.v1
pericopeId: ACT.15:35-ACT.15:41
citation: "Acts 15:35–41"
bookCode: ACT
chapterIds: [ACT.15]
historicalArc:
  genre: "Narrative episode: teaching in Antioch, then a proposed visit that parts Paul and Barnabas into two journeys"
  actors: "Paul, Barnabas, John called Mark, Silas, the brethren, many others, the churches in Syria and Cilicia"
  sequence: "Paul and Barnabas remain in Antioch, teaching and preaching the word of the Lord with many others; after some days Paul says to Barnabas they should go back and visit their brethren in every city where they have preached the word of the Lord, and see how they are doing; Barnabas is determined to take with them John called Mark; Paul insists they should not take the one who had departed from them in Pamphylia and had not gone with them to the work; the contention becomes so sharp that they part from one another; Barnabas takes Mark and sails to Cyprus; Paul chooses Silas and departs, being commended by the brethren to the grace of God; he goes through Syria and Cilicia, strengthening the churches"
  norms: "Paul's proposal to go back and visit the brethren and see how they are doing; Paul's insistence that they should not take the one who had departed from them in Pamphylia and had not gone with them to the work; the brethren commend Paul to the grace of God"
  ending: "Barnabas sails to Cyprus with Mark, and Paul goes through Syria and Cilicia with Silas, strengthening the churches; the span does not show the work in Cyprus, a later meeting of Paul and Barnabas, or whether Mark later goes with Paul"
moves:
  - id: M1
    description: "Barnabas determines to take John called Mark; Paul insists they not take the one who departed from the work; the contention becomes sharp and they part"
    operator: test
    roles:
      formBearer: "Paul and Barnabas as one visiting company"
      formServer: "none named"
      formDissolver: "none named"
      law: "they should not take with them the one who had departed from them in Pamphylia and had not gone with them to the work"
    discriminators:
      telos: "Paul would keep the departed one from the work; Barnabas was determined to take Mark"
      boundedness: "who may be taken with them to the work"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.15:37-ACT.15:39"
  - id: M2
    description: "Barnabas takes Mark and sails to Cyprus; Paul chooses Silas, is commended to the grace of God, and goes through Syria and Cilicia strengthening the churches"
    operator: bound-contain
    roles:
      formBearer: "Paul's company and Barnabas's company"
      formServer: "Silas, and the brethren who commend Paul"
      formDissolver: "none named"
      law: "commendation by the brethren to the grace of God, and the strengthening of the churches"
    discriminators:
      telos: "Paul strengthens the churches; Barnabas sails to Cyprus with Mark"
      boundedness: "Mark with Barnabas toward Cyprus; Silas with Paul through Syria and Cilicia, under commendation to the grace of God"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.15:39-ACT.15:41"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not tell what Barnabas and Mark do after they sail to Cyprus, or whether Paul and Barnabas later meet."
  counterevidence: "Paul is commended by the brethren to the grace of God and strengthens the churches, so the parting does not halt the work of the word."
  failedScalePort: "The split of one visiting company into two journeys does not appear at another scale in this span."
  falsify: "A notice that reunited Paul and Barnabas as one company, or that named the parting as a commanded judgment, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "Paul and Barnabas remained in Antioch, teaching and preaching the word of the Lord with many others."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.15:35'}]
    inference: null
  - id: c2
    claim: "Paul said to Barnabas they should go back and visit the brethren in every city where they had preached the word of the Lord, and see how they are doing."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.15:36'}]
    inference: null
  - id: c3
    claim: "Barnabas was determined to take with them John called Mark, and Paul insisted they should not take the one who had departed from them in Pamphylia and had not gone with them to the work."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.15:37'}, {grade: OSB, ref: 'ACT.15:38'}]
    inference: null
  - id: c4
    claim: "The contention became so sharp that they parted from one another."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.15:39'}]
    inference: null
  - id: c5
    claim: "Barnabas took Mark and sailed to Cyprus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.15:39'}]
    inference: null
  - id: c6
    claim: "Paul chose Silas and departed, being commended by the brethren to the grace of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.15:40'}]
    inference: null
  - id: c7
    claim: "He went through Syria and Cilicia, strengthening the churches."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.15:41'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Paul and Barnabas remained in Antioch, teaching and preaching the word of the Lord with many others (Acts 15:35). Paul said to Barnabas they should go back and visit the brethren in every city where they had preached the word of the Lord, and see how they are doing (Acts 15:36). Barnabas was determined to take with them John called Mark, and Paul insisted they should not take the one who had departed from them in Pamphylia and had not gone with them to the work (Acts 15:37–38). The contention became so sharp that they parted from one another (Acts 15:39)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Acts 15:35–41 — Symbolic Lens

**Span:** ACT.15:35–ACT.15:41  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative episode: teaching in Antioch, then a proposed visit that parts Paul and Barnabas into two journeys

**Actors and stated stakes:** Paul, Barnabas, John called Mark, Silas, the brethren, many others, the churches in Syria and Cilicia

**Narrative or argumentative sequence:**

1. Paul and Barnabas remain in Antioch, teaching and preaching the word of the Lord with many others.
2. after some days Paul says to Barnabas they should go back and visit their brethren in every city where they have preached the word of the Lord, and see how they are doing.
3. Barnabas is determined to take with them John called Mark.
4. Paul insists they should not take the one who had departed from them in Pamphylia and had not gone with them to the work.
5. the contention becomes so sharp that they part from one another.
6. Barnabas takes Mark and sails to Cyprus.
7. Paul chooses Silas and departs, being commended by the brethren to the grace of God.
8. he goes through Syria and Cilicia, strengthening the churches.

**Explicit norms and causes:** Paul's proposal to go back and visit the brethren and see how they are doing; Paul's insistence that they should not take the one who had departed from them in Pamphylia and had not gone with them to the work; the brethren commend Paul to the grace of God

**Ending or unresolved state:** Barnabas sails to Cyprus with Mark, and Paul goes through Syria and Cilicia with Silas, strengthening the churches; the span does not show the work in Cyprus, a later meeting of Paul and Barnabas, or whether Mark later goes with Paul

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Barnabas determines to take John called Mark; Paul insists they not take the one who departed from the work; the contention becomes sharp and they part | test; law = they should not take with them the one who had departed from them in Pamphylia and had not gone with them to the work | telos: Paul would keep the departed one from the work; Barnabas was determined to take Mark; boundedness: who may be taken with them to the work; trajectory: ray; reference: undecided | ACT.15:37-ACT.15:39 |
| Barnabas takes Mark and sails to Cyprus; Paul chooses Silas, is commended to the grace of God, and goes through Syria and Cilicia strengthening the churches | bound / contain; law = commendation by the brethren to the grace of God, and the strengthening of the churches | telos: Paul strengthens the churches; Barnabas sails to Cyprus with Mark; boundedness: Mark with Barnabas toward Cyprus; Silas with Paul through Syria and Cilicia, under commendation to the grace of God; trajectory: ray; reference: undecided | ACT.15:39-ACT.15:41 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not tell what Barnabas and Mark do after they sail to Cyprus, or whether Paul and Barnabas later meet.
- **Counterevidence or residue:** Paul is commended by the brethren to the grace of God and strengthens the churches, so the parting does not halt the work of the word.
- **Failed scale port:** The split of one visiting company into two journeys does not appear at another scale in this span.
- **What would falsify or revise the reading:** A notice that reunited Paul and Barnabas as one company, or that named the parting as a commanded judgment, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul and Barnabas remained in Antioch, teaching and preaching the word of the Lord with many others. | attested | ACT.15:35 | Direct |
| Paul said to Barnabas they should go back and visit the brethren in every city where they had preached the word of the Lord, and see how they are doing. | attested | ACT.15:36 | Direct |
| Barnabas was determined to take with them John called Mark, and Paul insisted they should not take the one who had departed from them in Pamphylia and had not gone with them to the work. | attested | ACT.15:37, ACT.15:38 | Direct |
| The contention became so sharp that they parted from one another. | attested | ACT.15:39 | Direct |
| Barnabas took Mark and sailed to Cyprus. | attested | ACT.15:39 | Direct |
| Paul chose Silas and departed, being commended by the brethren to the grace of God. | attested | ACT.15:40 | Direct |
| He went through Syria and Cilicia, strengthening the churches. | attested | ACT.15:41 | Direct |
