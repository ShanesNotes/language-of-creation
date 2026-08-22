---
schemaId: loc.lens-readout.v1
pericopeId: 2TI.4:9-2TI.4:22
citation: "2 Timothy 4:9–22"
bookCode: 2TI
chapterIds: [2TI.4]
historicalArc:
  genre: "Epistolary closing: travel summons, companion report, warning, first-defense memoir, greetings, and blessing"
  actors: "the writer (me), the addressee (you), Demas, Crescens, Titus, Luke, Mark, Tychicus, Carpus, Alexander the coppersmith, the Lord / the Lord Jesus Christ, the Gentiles, Prisca, Aquila, the household of Onesiphorus, Erastus, Trophimus, Eubulus, Pudens, Linus, Claudia, all the brethren"
  sequence: "The writer tells the addressee to come quickly; Demas has forsaken him, having loved this present world, and has departed for Thessalonica, Crescens for Galatia, Titus for Dalmatia; only Luke is with the writer; the addressee is to get Mark and bring him, for he is useful for ministry; the writer has sent Tychicus to Ephesus; the addressee is to bring the cloak left with Carpus at Troas, and the books, especially the parchments; Alexander the coppersmith did the writer much harm; the writer asks that the Lord repay him according to his works; the addressee must beware of him, for he has greatly resisted their words; at the first defense no one stood with the writer, but all forsook him; he asks that it not be charged against them; the Lord stood with him and strengthened him so the message might be preached fully through him and all the Gentiles might hear; he was delivered out of the mouth of the lion; the Lord will deliver him from every evil work and preserve him for His heavenly kingdom; glory to Him forever, Amen; greet Prisca and Aquila and the household of Onesiphorus; Erastus stayed in Corinth; Trophimus was left in Miletus sick; the addressee is to come before winter; Eubulus, Pudens, Linus, Claudia, and all the brethren greet the addressee; the Lord Jesus Christ be with the addressee's spirit; grace be with you; Amen"
  norms: "Be diligent to come quickly; get Mark and bring him because he is useful for ministry; bring the cloak, the books, and especially the parchments; may the Lord repay Alexander according to his works; beware of Alexander because he has greatly resisted our words; may the first-defense desertion not be charged against them; do your utmost to come before winter; greet Prisca, Aquila, and the household of Onesiphorus; to the Lord be glory forever"
  ending: "The span closes with greetings and the blessing 'The Lord Jesus Christ be with your spirit. Grace be with you. Amen.' The requested coming is not shown; winter remains a deadline; Trophimus remains sick; Alexander's repayment is asked, not enacted; preservation for the heavenly kingdom is promised, not shown as arrived."
moves:
  - id: M1
    description: "Alexander the coppersmith harms the writer and resists their words; the writer asks the Lord to repay him according to his works and tells the addressee to beware of him"
    operator: transgress
    roles:
      formBearer: "the writer and our words"
      formServer: "none named"
      formDissolver: "Alexander the coppersmith"
      law: "our words"
    discriminators:
      telos: "Alexander did much harm and greatly resisted our words; the petition asks the Lord to repay him according to his works"
      boundedness: "asked repayment is measured according to his works, and the addressee is told to beware; the resistance itself is not shown contained"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2TI.4:14-2TI.4:15"
  - id: M2
    description: "All forsake the writer at his first defense; the Lord stands with him, strengthens him so the message may be preached fully and the Gentiles hear, and delivers him out of the mouth of the lion"
    operator: descend-return
    roles:
      formBearer: "the writer"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "the message to be preached fully through the writer, that all the Gentiles might hear"
    discriminators:
      telos: "so that the message might be preached fully through me, and that all the Gentiles might hear"
      boundedness: "the first defense is the occasion; the mouth of the lion is the danger he is delivered out of"
      trajectory: "loop"
      reference: "participation: the Lord stood with me, sharing presence while Lord and writer remain distinct"
    witness: "2TI.4:16-2TI.4:17"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The winter deadline, Trophimus left sick in Miletus, the cloak and parchments at Troas, and the greeting-roll of Prisca, Aquila, Onesiphorus, Erastus, Eubulus, Pudens, Linus, and Claudia remain in the letter's travel and greeting register and do not receive operators."
  counterevidence: "Crescens, Titus, and Tychicus also leave the writer's side, yet only Demas is said to have forsaken him by loving this present world, and Tychicus is one the writer has sent, so departure here is not a single violation."
  failedScalePort: "The Lord's standing with the writer at the first defense does not reappear here at a household, civic, or cosmic scale; all the Gentiles might hear names the message's audience, not a second-scale copy of that standing-with."
  falsify: "A named law that Demas or the first-defense forsakers violated, or a naming of the lion, would revise the operators; an in-span arrival of the addressee or of the writer in the heavenly kingdom would close the open trajectories."
confidenceLedger:
  - id: c1
    claim: "Demas has forsaken the writer, having loved this present world, and has departed for Thessalonica."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.4:10'}]
    inference: null
  - id: c2
    claim: "Only Luke is with the writer; the addressee is to get Mark and bring him, for he is useful to the writer for ministry."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.4:11'}]
    inference: null
  - id: c3
    claim: "Alexander the coppersmith did the writer much harm; the writer asks that the Lord repay him according to his works."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.4:14'}]
    inference: null
  - id: c4
    claim: "The addressee must beware of Alexander, for he has greatly resisted our words."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.4:15'}]
    inference: null
  - id: c5
    claim: "At the first defense no one stood with the writer, but all forsook him; he asks that it not be charged against them."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.4:16'}]
    inference: null
  - id: c6
    claim: "The Lord stood with the writer and strengthened him, so that the message might be preached fully through him, and that all the Gentiles might hear."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.4:17'}]
    inference: null
  - id: c7
    claim: "The writer was delivered out of the mouth of the lion."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.4:17'}]
    inference: null
  - id: c8
    claim: "The Lord will deliver the writer from every evil work and preserve him for His heavenly kingdom."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.4:18'}]
    inference: null
  - id: c9
    claim: "The addressee is told to do his utmost to come before winter."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.4:21'}]
    inference: null
textDefects:
  - ref: 2TI.4:10
    kind: mash
    note: "2TI.4:10:mash"
  - ref: 2TI.4:13
    kind: mash
    note: "2TI.4:13:mash"
projection:
  status: approved
  note: "Demas has forsaken the writer, having loved this present world, and has departed for Thessalonica (2 Timothy 4:10). Only Luke is with the writer; the addressee is to get Mark and bring him, for he is useful to the writer for ministry (2 Timothy 4:11). Alexander the coppersmith did the writer much harm; the writer asks that the Lord repay him according to his works (2 Timothy 4:14). The addressee must beware of Alexander, for he has greatly resisted our words (2 Timothy 4:15). The writer was delivered out of the mouth of the lion (2 Timothy 4:17)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 2 Timothy 4:9–22 — Symbolic Lens

**Span:** 2TI.4:9–2TI.4:22  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistolary closing: travel summons, companion report, warning, first-defense memoir, greetings, and blessing

**Actors and stated stakes:** the writer (me), the addressee (you), Demas, Crescens, Titus, Luke, Mark, Tychicus, Carpus, Alexander the coppersmith, the Lord / the Lord Jesus Christ, the Gentiles, Prisca, Aquila, the household of Onesiphorus, Erastus, Trophimus, Eubulus, Pudens, Linus, Claudia, all the brethren

**Narrative or argumentative sequence:**

1. The writer tells the addressee to come quickly.
2. Demas has forsaken him, having loved this present world, and has departed for Thessalonica, Crescens for Galatia, Titus for Dalmatia.
3. only Luke is with the writer.
4. the addressee is to get Mark and bring him, for he is useful for ministry.
5. the writer has sent Tychicus to Ephesus.
6. the addressee is to bring the cloak left with Carpus at Troas, and the books, especially the parchments.
7. Alexander the coppersmith did the writer much harm.
8. the writer asks that the Lord repay him according to his works.
9. the addressee must beware of him, for he has greatly resisted their words.
10. at the first defense no one stood with the writer, but all forsook him.
11. he asks that it not be charged against them.
12. the Lord stood with him and strengthened him so the message might be preached fully through him and all the Gentiles might hear.
13. he was delivered out of the mouth of the lion.
14. the Lord will deliver him from every evil work and preserve him for His heavenly kingdom.
15. glory to Him forever, Amen.
16. greet Prisca and Aquila and the household of Onesiphorus.
17. Erastus stayed in Corinth.
18. Trophimus was left in Miletus sick.
19. the addressee is to come before winter.
20. Eubulus, Pudens, Linus, Claudia, and all the brethren greet the addressee.
21. the Lord Jesus Christ be with the addressee's spirit.
22. grace be with you.
23. Amen.

**Explicit norms and causes:** Be diligent to come quickly; get Mark and bring him because he is useful for ministry; bring the cloak, the books, and especially the parchments; may the Lord repay Alexander according to his works; beware of Alexander because he has greatly resisted our words; may the first-defense desertion not be charged against them; do your utmost to come before winter; greet Prisca, Aquila, and the household of Onesiphorus; to the Lord be glory forever

**Ending or unresolved state:** The span closes with greetings and the blessing 'The Lord Jesus Christ be with your spirit. Grace be with you. Amen.' The requested coming is not shown; winter remains a deadline; Trophimus remains sick; Alexander's repayment is asked, not enacted; preservation for the heavenly kingdom is promised, not shown as arrived.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Alexander the coppersmith harms the writer and resists their words; the writer asks the Lord to repay him according to his works and tells the addressee to beware of him | transgress; law = our words | telos: Alexander did much harm and greatly resisted our words; the petition asks the Lord to repay him according to his works; boundedness: asked repayment is measured according to his works, and the addressee is told to beware; the resistance itself is not shown contained; trajectory: undecided; reference: undecided | 2TI.4:14-2TI.4:15 |
| All forsake the writer at his first defense; the Lord stands with him, strengthens him so the message may be preached fully and the Gentiles hear, and delivers him out of the mouth of the lion | descend / return; law = the message to be preached fully through the writer, that all the Gentiles might hear | telos: so that the message might be preached fully through me, and that all the Gentiles might hear; boundedness: the first defense is the occasion; the mouth of the lion is the danger he is delivered out of; trajectory: loop; reference: participation: the Lord stood with me, sharing presence while Lord and writer remain distinct | 2TI.4:16-2TI.4:17 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The winter deadline, Trophimus left sick in Miletus, the cloak and parchments at Troas, and the greeting-roll of Prisca, Aquila, Onesiphorus, Erastus, Eubulus, Pudens, Linus, and Claudia remain in the letter's travel and greeting register and do not receive operators.
- **Counterevidence or residue:** Crescens, Titus, and Tychicus also leave the writer's side, yet only Demas is said to have forsaken him by loving this present world, and Tychicus is one the writer has sent, so departure here is not a single violation.
- **Failed scale port:** The Lord's standing with the writer at the first defense does not reappear here at a household, civic, or cosmic scale; all the Gentiles might hear names the message's audience, not a second-scale copy of that standing-with.
- **What would falsify or revise the reading:** A named law that Demas or the first-defense forsakers violated, or a naming of the lion, would revise the operators; an in-span arrival of the addressee or of the writer in the heavenly kingdom would close the open trajectories.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Demas has forsaken the writer, having loved this present world, and has departed for Thessalonica. | attested | 2TI.4:10 | Direct |
| Only Luke is with the writer; the addressee is to get Mark and bring him, for he is useful to the writer for ministry. | attested | 2TI.4:11 | Direct |
| Alexander the coppersmith did the writer much harm; the writer asks that the Lord repay him according to his works. | attested | 2TI.4:14 | Direct |
| The addressee must beware of Alexander, for he has greatly resisted our words. | attested | 2TI.4:15 | Direct |
| At the first defense no one stood with the writer, but all forsook him; he asks that it not be charged against them. | attested | 2TI.4:16 | Direct |
| The Lord stood with the writer and strengthened him, so that the message might be preached fully through him, and that all the Gentiles might hear. | attested | 2TI.4:17 | Direct |
| The writer was delivered out of the mouth of the lion. | attested | 2TI.4:17 | Direct |
| The Lord will deliver the writer from every evil work and preserve him for His heavenly kingdom. | attested | 2TI.4:18 | Direct |
| The addressee is told to do his utmost to come before winter. | attested | 2TI.4:21 | Direct |
