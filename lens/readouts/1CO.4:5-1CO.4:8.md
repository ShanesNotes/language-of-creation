---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.4:5-1CO.4:8
citation: "1 Corinthians 4:5–8"
bookCode: 1CO
chapterIds: [1CO.4]
historicalArc:
  genre: "Apostolic epistle paraenesis: a command not to judge before the Lord comes, a figurative application to Paul and Apollos, questions about receiving, and an address that they are already full, rich, and reigning."
  actors: "Paul, the brethren he addresses, the Lord who comes, God from whom praise will come, Apollos, the apostolic us who have not reigned with them"
  sequence: "Paul tells them to judge nothing before the time, until the Lord comes, who will bring to light the hidden things of darkness and reveal the counsels of the hearts; then each one's praise will come from God; he says he has figuratively transferred these things to himself and Apollos for their sakes, that they may learn in us not to think beyond what is written, and that none of them may be puffed up on behalf of one against the other; he asks who makes them differ from another, what they have that they did not receive, and why they boast as if they had not received it; he tells them they are already full, already rich, and have reigned as kings without us, and could wish they did reign, that we also might reign with them"
  norms: "Judge nothing before the time, until the Lord comes; learn not to think beyond what is written; none of you may be puffed up on behalf of one against the other; what they have they received, so boasting as if they had not received it is challenged"
  ending: "The span closes with Paul's wish that they did reign so that he and his company might reign with them; the Lord's coming, the bringing of hidden things to light, the revealing of the counsels of the hearts, and praise from God remain named as future and are not shown as having happened"
moves:
  - id: M1
    description: "forbid judging before the time until the Lord comes to bring hidden things to light and reveal the counsels of the hearts"
    operator: bound-contain
    roles:
      formBearer: "the addressees, whose judging is held until the Lord comes"
      formServer: "the Lord, who will bring hidden things to light and reveal the counsels of the hearts"
      formDissolver: "none named"
      law: "judge nothing before the time, until the Lord comes"
    discriminators:
      telos: "then each one's praise will come from God"
      boundedness: "before the time, until the Lord comes"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.4:5"
  - id: M2
    description: "transfer these things figuratively to Paul and Apollos so the brethren learn not to think beyond what is written"
    operator: bound-contain
    roles:
      formBearer: "the brethren, whose thinking and ranking of one against another is at issue"
      formServer: "Paul, with Apollos, as the figures of the transfer"
      formDissolver: "none named"
      law: "not to think beyond what is written"
    discriminators:
      telos: "that they may learn in us not to think beyond what is written, that none of them may be puffed up on behalf of one against the other"
      boundedness: "what is written; the transfer is to Paul and Apollos for their sakes"
      trajectory: "undecided"
      reference: "participation: they are to learn in Paul and Apollos, who remain distinct named figures"
    witness: "1CO.4:6"
  - id: M3
    description: "question who makes them differ and why they boast as if they had not received what they have"
    operator: test
    roles:
      formBearer: "the addressee who boasts"
      formServer: "Paul, who presses the questions"
      formDissolver: "none named"
      law: "what they have, they received"
    discriminators:
      telos: "to put boasting as if they had not received it under the fact of receiving"
      boundedness: "receiving as the source of what they have"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.4:7"
  - id: M4
    description: "address them as already full, rich, and reigning as kings without the apostolic company, then wish they did reign so that company might reign with them"
    operator: invert
    roles:
      formBearer: "the addressees, addressed as already full, rich, and reigning"
      formServer: "Paul, who wishes a reign with them"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "that they did reign, that we also might reign with you"
      boundedness: "without us versus with you; whether the reign is real stays undecided because it is then wished, not shown"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.4:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span leaves unspecified which prior things Paul has figuratively transferred, and it never shows the Lord's coming or the praise from God as having occurred."
  counterevidence: "The clause I could wish you did reign undercuts treating you have reigned as kings as a completed fact inside this span."
  failedScalePort: "Deferred judgment until the Lord comes does not reappear here at a bodily, civic, or cosmic scale, so no scale port is claimed."
  falsify: "A following clause that treated their fullness, riches, and reign as praise already given by God would force revision of the still-waiting, ironic reading."
confidenceLedger:
  - id: c1
    claim: "Paul tells them to judge nothing before the time, until the Lord comes."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:5'}]
    inference: null
  - id: c2
    claim: "The Lord who comes will bring to light the hidden things of darkness and reveal the counsels of the hearts."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:5'}]
    inference: null
  - id: c3
    claim: "Then each one's praise will come from God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:5'}]
    inference: null
  - id: c4
    claim: "Paul has figuratively transferred these things to himself and Apollos for their sakes, that they may learn in us not to think beyond what is written."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:6'}]
    inference: null
  - id: c5
    claim: "The transfer is so that none of them may be puffed up on behalf of one against the other."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:6'}]
    inference: null
  - id: c6
    claim: "Paul asks who makes them differ from another, what they have that they did not receive, and why they boast as if they had not received it."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:7'}]
    inference: null
  - id: c7
    claim: "He addresses them as already full, already rich, and having reigned as kings without us."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:8'}]
    inference: null
  - id: c8
    claim: "He could wish they did reign, that we also might reign with them."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.4:8'}]
    inference: null
textDefects:
  - ref: 1CO.4:8
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "Paul tells them to judge nothing before the time, until the Lord comes (1 Corinthians 4:5). The Lord who comes will bring to light the hidden things of darkness and reveal the counsels of the hearts (1 Corinthians 4:5). Then each one's praise will come from God (1 Corinthians 4:5). Paul has figuratively transferred these things to himself and Apollos for their sakes, that they may learn in us not to think beyond what is written (1 Corinthians 4:6). The transfer is so that none of them may be puffed up on behalf of one against the other (1 Corinthians 4:6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 4:5–8 — Symbolic Lens

**Span:** 1CO.4:5–1CO.4:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic epistle paraenesis: a command not to judge before the Lord comes, a figurative application to Paul and Apollos, questions about receiving, and an address that they are already full, rich, and reigning.

**Actors and stated stakes:** Paul, the brethren he addresses, the Lord who comes, God from whom praise will come, Apollos, the apostolic us who have not reigned with them

**Narrative or argumentative sequence:**

1. Paul tells them to judge nothing before the time, until the Lord comes, who will bring to light the hidden things of darkness and reveal the counsels of the hearts.
2. then each one's praise will come from God.
3. he says he has figuratively transferred these things to himself and Apollos for their sakes, that they may learn in us not to think beyond what is written, and that none of them may be puffed up on behalf of one against the other.
4. he asks who makes them differ from another, what they have that they did not receive, and why they boast as if they had not received it.
5. he tells them they are already full, already rich, and have reigned as kings without us, and could wish they did reign, that we also might reign with them.

**Explicit norms and causes:** Judge nothing before the time, until the Lord comes; learn not to think beyond what is written; none of you may be puffed up on behalf of one against the other; what they have they received, so boasting as if they had not received it is challenged

**Ending or unresolved state:** The span closes with Paul's wish that they did reign so that he and his company might reign with them; the Lord's coming, the bringing of hidden things to light, the revealing of the counsels of the hearts, and praise from God remain named as future and are not shown as having happened

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| forbid judging before the time until the Lord comes to bring hidden things to light and reveal the counsels of the hearts | bound / contain; law = judge nothing before the time, until the Lord comes | telos: then each one's praise will come from God; boundedness: before the time, until the Lord comes; trajectory: undecided; reference: undecided | 1CO.4:5 |
| transfer these things figuratively to Paul and Apollos so the brethren learn not to think beyond what is written | bound / contain; law = not to think beyond what is written | telos: that they may learn in us not to think beyond what is written, that none of them may be puffed up on behalf of one against the other; boundedness: what is written; the transfer is to Paul and Apollos for their sakes; trajectory: undecided; reference: participation: they are to learn in Paul and Apollos, who remain distinct named figures | 1CO.4:6 |
| question who makes them differ and why they boast as if they had not received what they have | test; law = what they have, they received | telos: to put boasting as if they had not received it under the fact of receiving; boundedness: receiving as the source of what they have; trajectory: undecided; reference: undecided | 1CO.4:7 |
| address them as already full, rich, and reigning as kings without the apostolic company, then wish they did reign so that company might reign with them | invert; law = none named | telos: that they did reign, that we also might reign with you; boundedness: without us versus with you; whether the reign is real stays undecided because it is then wished, not shown; trajectory: undecided; reference: undecided | 1CO.4:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span leaves unspecified which prior things Paul has figuratively transferred, and it never shows the Lord's coming or the praise from God as having occurred.
- **Counterevidence or residue:** The clause I could wish you did reign undercuts treating you have reigned as kings as a completed fact inside this span.
- **Failed scale port:** Deferred judgment until the Lord comes does not reappear here at a bodily, civic, or cosmic scale, so no scale port is claimed.
- **What would falsify or revise the reading:** A following clause that treated their fullness, riches, and reign as praise already given by God would force revision of the still-waiting, ironic reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul tells them to judge nothing before the time, until the Lord comes. | attested | 1CO.4:5 | Direct |
| The Lord who comes will bring to light the hidden things of darkness and reveal the counsels of the hearts. | attested | 1CO.4:5 | Direct |
| Then each one's praise will come from God. | attested | 1CO.4:5 | Direct |
| Paul has figuratively transferred these things to himself and Apollos for their sakes, that they may learn in us not to think beyond what is written. | attested | 1CO.4:6 | Direct |
| The transfer is so that none of them may be puffed up on behalf of one against the other. | attested | 1CO.4:6 | Direct |
| Paul asks who makes them differ from another, what they have that they did not receive, and why they boast as if they had not received it. | attested | 1CO.4:7 | Direct |
| He addresses them as already full, already rich, and having reigned as kings without us. | attested | 1CO.4:8 | Direct |
| He could wish they did reign, that we also might reign with them. | attested | 1CO.4:8 | Direct |
