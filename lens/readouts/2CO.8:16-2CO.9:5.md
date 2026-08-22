---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.8:16-2CO.9:5
citation: "2 Corinthians 8:16–9:5"
bookCode: 2CO
chapterIds: [2CO.8, 2CO.9]
historicalArc:
  genre: "Apostolic letter commissioning messengers for a collection and pressing a promised gift to be ready"
  actors: "God, Titus, Paul, a brother praised in the gospel, the churches, another brother proved diligent, the brethren, the Corinthians, the Lord, Christ, the Macedonians, Achaia, the saints"
  sequence: "God puts the same earnest care for the Corinthians into Titus's heart; Titus accepts the exhortation and goes to them of his own accord, more diligent; Paul sends with him a brother praised in the gospel throughout the churches, who was also chosen by the churches to travel with this gift, administered to the glory of the Lord and to show their ready mind; they avoid blame in the lavish gift and provide honorable things in the sight of the Lord and of men; they send with them a brother often proved diligent, now more diligent because of confidence in the Corinthians; if anyone inquires, Titus is Paul's partner and fellow worker concerning them, and the brethren are messengers of the churches, the glory of Christ; the Corinthians are to show them, before the churches, the proof of their love and of Paul's boasting on their behalf; Paul says writing about the ministering to the saints is superfluous; he knows their willingness, boasts to the Macedonians that Achaia was ready a year ago, and their zeal has stirred up the majority; yet he has sent the brethren lest that boasting be in vain, that they may be ready; lest Macedonians come with him and find them unprepared, they would be ashamed of this confident boasting; he therefore thought it necessary to exhort the brethren to go ahead and prepare the previously promised generous gift, that it may be ready as generosity and not as a grudging obligation"
  norms: "The gift is administered to the glory of the Lord and to show a ready mind; avoid blame in the lavish gift; provide honorable things in the sight of the Lord and of men; show proof of love and of the boasting before the churches; be ready as already promised; the gift as generosity and not as a grudging obligation"
  ending: "Paul sends the brethren ahead to prepare the promised gift as generosity rather than grudging obligation; the Macedonian visit, the handing over of the gift, and whether they are found ready or ashamed are not shown"
moves:
  - id: M1
    description: "God puts earnest care into Titus; Titus goes of his own accord; Paul sends church-chosen and proved brothers with him to administer the gift, avoiding blame by providing honorable things in the sight of the Lord and of men"
    operator: bound-contain
    roles:
      formBearer: "the lavish gift administered by Paul"
      formServer: "Titus and the sent brothers"
      formDissolver: "none named"
      law: "honorable things in the sight of the Lord and of men; the gift administered to the glory of the Lord Himself"
    discriminators:
      telos: "keep the administered gift from blame, to the Lord's glory and to show a ready mind"
      boundedness: "church-chosen travel with the gift; administration by Paul; the sight of the Lord and of men"
      trajectory: "undecided"
      reference: "participation: the companions share the travel and administration without replacing the Lord to whose glory the gift is administered"
    witness: "2CO.8:16-2CO.8:22"
  - id: M2
    description: "Paul names Titus partner and fellow worker and the brethren messengers of the churches, and commands the Corinthians to show them, before the churches, the proof of their love and of the boasting"
    operator: test
    roles:
      formBearer: "the Corinthians' love and the boasting on their behalf"
      formServer: "none named"
      formDissolver: "none named"
      law: "proof of love and of the boasting, shown before the churches"
    discriminators:
      telos: "display whether their love matches the boasting, before the churches"
      boundedness: "before the churches; inquiry about Titus and the brethren"
      trajectory: "undecided"
      reference: "participation: the shown love is to match the boast without the messengers becoming its source"
    witness: "2CO.8:23-2CO.8:24"
  - id: M3
    description: "Paul sends the brethren ahead to prepare the previously promised gift so it is ready as generosity and not as a grudging obligation, lest Macedonians find them unprepared"
    operator: bound-contain
    roles:
      formBearer: "the previously promised generous gift and the boast of Achaia's readiness"
      formServer: "the brethren sent ahead"
      formDissolver: "none named"
      law: "ready as a matter of generosity and not as a grudging obligation"
    discriminators:
      telos: "keep the gift ready as generosity and keep the boasting from being in vain or shamed"
      boundedness: "ahead of time; the prior promise; generosity rather than grudging obligation"
      trajectory: "undecided"
      reference: "participation: the forthcoming gift is to match the prior promise and the boast to the Macedonians"
    witness: "2CO.9:1-2CO.9:5"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span is silent on the unnamed brothers' identities, the gift's amount, and the saints who receive the ministry."
  counterevidence: "Paul is calling it superfluous to write about the ministering to the saints and then writing the readiness, shame, and generosity conditions."
  failedScalePort: "The honor-limit before the Lord and men is not shown at a bodily or cosmic scale in this span."
  falsify: "The reading would need revision if the brethren were sent ahead to catch the Corinthians unprepared rather than to make the promised gift ready as generosity."
confidenceLedger:
  - id: c1
    claim: "God puts the same earnest care for the Corinthians into the heart of Titus."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:16'}]
    inference: null
  - id: c2
    claim: "Titus accepted the exhortation and, being more diligent, went to them of his own accord."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:17'}]
    inference: null
  - id: c3
    claim: "A brother whose praise is in the gospel throughout all the churches was also chosen by the churches to travel with them with this gift."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:18'}, {grade: OSB, ref: '2CO.8:19'}]
    inference: null
  - id: c4
    claim: "The gift is administered by them to the glory of the Lord Himself and to show the Corinthians' ready mind."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:19'}]
    inference: null
  - id: c5
    claim: "They avoid blame in this lavish gift and provide honorable things not only in the sight of the Lord but also in the sight of men."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:20'}, {grade: OSB, ref: '2CO.8:21'}]
    inference: null
  - id: c6
    claim: "They sent with them a brother often proved diligent, now much more diligent because of the great confidence they have in the Corinthians."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:22'}]
    inference: null
  - id: c7
    claim: "Titus is Paul's partner and fellow worker concerning them; the brethren are messengers of the churches, the glory of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:23'}]
    inference: null
  - id: c8
    claim: "They are to show to them, and before the churches, the proof of their love and of Paul's boasting on their behalf."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.8:24'}]
    inference: null
  - id: c9
    claim: "Paul knows their willingness, boasts of them to the Macedonians that Achaia was ready a year ago, and their zeal has stirred up the majority."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.9:2'}]
    inference: null
  - id: c10
    claim: "Paul has sent the brethren lest the boasting of them should be in vain in this respect, that they may be ready."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.9:3'}]
    inference: null
  - id: c11
    claim: "If some Macedonians come with him and find them unprepared, they would be ashamed of this confident boasting."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.9:4'}]
    inference: null
  - id: c12
    claim: "Paul thought it necessary to exhort the brethren to go ahead and prepare the previously promised generous gift, that it may be ready as a matter of generosity and not as a grudging obligation."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.9:5'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "God puts the same earnest care for the Corinthians into the heart of Titus (2 Corinthians 8:16). Titus accepted the exhortation and, being more diligent, went to them of his own accord (2 Corinthians 8:17). A brother whose praise is in the gospel throughout all the churches was also chosen by the churches to travel with them with this gift (2 Corinthians 8:18–19). The gift is administered by them to the glory of the Lord Himself and to show the Corinthians' ready mind (2 Corinthians 8:19)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 8:16–9:5 — Symbolic Lens

**Span:** 2CO.8:16–2CO.9:5  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic letter commissioning messengers for a collection and pressing a promised gift to be ready

**Actors and stated stakes:** God, Titus, Paul, a brother praised in the gospel, the churches, another brother proved diligent, the brethren, the Corinthians, the Lord, Christ, the Macedonians, Achaia, the saints

**Narrative or argumentative sequence:**

1. God puts the same earnest care for the Corinthians into Titus's heart.
2. Titus accepts the exhortation and goes to them of his own accord, more diligent.
3. Paul sends with him a brother praised in the gospel throughout the churches, who was also chosen by the churches to travel with this gift, administered to the glory of the Lord and to show their ready mind.
4. they avoid blame in the lavish gift and provide honorable things in the sight of the Lord and of men.
5. they send with them a brother often proved diligent, now more diligent because of confidence in the Corinthians.
6. if anyone inquires, Titus is Paul's partner and fellow worker concerning them, and the brethren are messengers of the churches, the glory of Christ.
7. the Corinthians are to show them, before the churches, the proof of their love and of Paul's boasting on their behalf.
8. Paul says writing about the ministering to the saints is superfluous.
9. he knows their willingness, boasts to the Macedonians that Achaia was ready a year ago, and their zeal has stirred up the majority.
10. yet he has sent the brethren lest that boasting be in vain, that they may be ready.
11. lest Macedonians come with him and find them unprepared, they would be ashamed of this confident boasting.
12. he therefore thought it necessary to exhort the brethren to go ahead and prepare the previously promised generous gift, that it may be ready as generosity and not as a grudging obligation.

**Explicit norms and causes:** The gift is administered to the glory of the Lord and to show a ready mind; avoid blame in the lavish gift; provide honorable things in the sight of the Lord and of men; show proof of love and of the boasting before the churches; be ready as already promised; the gift as generosity and not as a grudging obligation

**Ending or unresolved state:** Paul sends the brethren ahead to prepare the promised gift as generosity rather than grudging obligation; the Macedonian visit, the handing over of the gift, and whether they are found ready or ashamed are not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| God puts earnest care into Titus; Titus goes of his own accord; Paul sends church-chosen and proved brothers with him to administer the gift, avoiding blame by providing honorable things in the sight of the Lord and of men | bound / contain; law = honorable things in the sight of the Lord and of men; the gift administered to the glory of the Lord Himself | telos: keep the administered gift from blame, to the Lord's glory and to show a ready mind; boundedness: church-chosen travel with the gift; administration by Paul; the sight of the Lord and of men; trajectory: undecided; reference: participation: the companions share the travel and administration without replacing the Lord to whose glory the gift is administered | 2CO.8:16-2CO.8:22 |
| Paul names Titus partner and fellow worker and the brethren messengers of the churches, and commands the Corinthians to show them, before the churches, the proof of their love and of the boasting | test; law = proof of love and of the boasting, shown before the churches | telos: display whether their love matches the boasting, before the churches; boundedness: before the churches; inquiry about Titus and the brethren; trajectory: undecided; reference: participation: the shown love is to match the boast without the messengers becoming its source | 2CO.8:23-2CO.8:24 |
| Paul sends the brethren ahead to prepare the previously promised gift so it is ready as generosity and not as a grudging obligation, lest Macedonians find them unprepared | bound / contain; law = ready as a matter of generosity and not as a grudging obligation | telos: keep the gift ready as generosity and keep the boasting from being in vain or shamed; boundedness: ahead of time; the prior promise; generosity rather than grudging obligation; trajectory: undecided; reference: participation: the forthcoming gift is to match the prior promise and the boast to the Macedonians | 2CO.9:1-2CO.9:5 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span is silent on the unnamed brothers' identities, the gift's amount, and the saints who receive the ministry.
- **Counterevidence or residue:** Paul is calling it superfluous to write about the ministering to the saints and then writing the readiness, shame, and generosity conditions.
- **Failed scale port:** The honor-limit before the Lord and men is not shown at a bodily or cosmic scale in this span.
- **What would falsify or revise the reading:** The reading would need revision if the brethren were sent ahead to catch the Corinthians unprepared rather than to make the promised gift ready as generosity.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| God puts the same earnest care for the Corinthians into the heart of Titus. | attested | 2CO.8:16 | Direct |
| Titus accepted the exhortation and, being more diligent, went to them of his own accord. | attested | 2CO.8:17 | Direct |
| A brother whose praise is in the gospel throughout all the churches was also chosen by the churches to travel with them with this gift. | attested | 2CO.8:18, 2CO.8:19 | Direct |
| The gift is administered by them to the glory of the Lord Himself and to show the Corinthians' ready mind. | attested | 2CO.8:19 | Direct |
| They avoid blame in this lavish gift and provide honorable things not only in the sight of the Lord but also in the sight of men. | attested | 2CO.8:20, 2CO.8:21 | Direct |
| They sent with them a brother often proved diligent, now much more diligent because of the great confidence they have in the Corinthians. | attested | 2CO.8:22 | Direct |
| Titus is Paul's partner and fellow worker concerning them; the brethren are messengers of the churches, the glory of Christ. | attested | 2CO.8:23 | Direct |
| They are to show to them, and before the churches, the proof of their love and of Paul's boasting on their behalf. | attested | 2CO.8:24 | Direct |
| Paul knows their willingness, boasts of them to the Macedonians that Achaia was ready a year ago, and their zeal has stirred up the majority. | attested | 2CO.9:2 | Direct |
| Paul has sent the brethren lest the boasting of them should be in vain in this respect, that they may be ready. | attested | 2CO.9:3 | Direct |
| If some Macedonians come with him and find them unprepared, they would be ashamed of this confident boasting. | attested | 2CO.9:4 | Direct |
| Paul thought it necessary to exhort the brethren to go ahead and prepare the previously promised generous gift, that it may be ready as a matter of generosity and not as a grudging obligation. | attested | 2CO.9:5 | Direct |
