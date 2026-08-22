---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.12:10-2CO.12:19
citation: "2 Corinthians 12:10–19"
bookCode: 2CO
chapterIds: [2CO.12]
historicalArc:
  genre: "epistle self-defense over apostolic standing, support, and a coming third visit"
  actors: "Paul, the Corinthian addressees, Christ, the most eminent apostles, other churches, parents and children as a stated rule, Titus, an unnamed brother, God"
  sequence: "Paul takes pleasure in infirmities, reproaches, needs, persecutions, and distresses for Christ's sake, and says that when he is weak he is strong; he has become a fool in boasting because they compelled him, though he ought to have been commended and was not behind the most eminent apostles while being nothing; the signs of an apostle were accomplished among them with perseverance, in signs and wonders and mighty deeds; he asks in what they were inferior to other churches except that he was not burdensome, and tells them to forgive this wrong; he is ready to come a third time, will not be burdensome, seeks them not theirs, and states that children ought not to lay up for parents but parents for children; he will spend and be spent for their souls, though the more he loves them the less he is loved; he says he did not burden them, then that being crafty he caught them by cunning; he asks whether he took advantage through anyone he sent, notes that he urged Titus and sent a brother, and asks whether Titus took advantage and whether they walked in the same spirit and steps; he asks whether they think he excuses himself to them, says they speak before God in Christ, and that they do all things for the addressees' edification"
  norms: "listed hardships are taken for Christ's sake; they ought to have commended him; signs of an apostle were done among them; he was not burdensome and will not be; he does not seek theirs but them; children ought not to lay up for parents but parents for children; he will spend and be spent for their souls; he asks whether he or those he sent took advantage; they walked in the same spirit and steps; they speak before God in Christ; they do all things for the addressees' edification"
  ending: "The span closes with speech before God in Christ aimed at their edification; the third visit is only readiness, the cunning charge is left as questions, and whether the addressees accept the defense is not shown"
moves:
  - id: M1
    description: "takes pleasure in listed hardships for Christ's sake and states that when he is weak he is strong"
    operator: invert
    roles:
      formBearer: "Paul"
      formServer: "none named"
      formDissolver: "none named"
      law: "for Christ's sake"
    discriminators:
      telos: "for Christ's sake"
      boundedness: "the listed hardships are held as for Christ's sake"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.12:10"
  - id: M2
    description: "boasts as a fool under their compulsion and points to apostolic signs already done among them"
    operator: test
    roles:
      formBearer: "Paul"
      formServer: "none named"
      formDissolver: "none named"
      law: "I ought to have been commended by you; the signs of an apostle"
    discriminators:
      telos: "I ought to have been commended by you"
      boundedness: "the signs of an apostle were accomplished among you"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.12:11-2CO.12:12"
  - id: M3
    description: "refuses to burden them, seeks them rather than their goods, and offers to spend himself for their souls"
    operator: bound-contain
    roles:
      formBearer: "the Corinthian addressees"
      formServer: "Paul"
      formDissolver: "none named"
      law: "the children ought not to lay up for the parents, but the parents for the children"
    discriminators:
      telos: "I do not seek yours, but you"
      boundedness: "I will not be burdensome to you"
      trajectory: "undecided"
      reference: "participation"
    witness: "2CO.12:13-2CO.12:15"
  - id: M4
    description: "voices a charge of catching them by cunning, questions whether he or Titus took advantage, and locates the speech before God in Christ for their edification"
    operator: test
    roles:
      formBearer: "the Corinthian addressees"
      formServer: "Paul, Titus, and the brother"
      formDissolver: "none named"
      law: "We speak before God in Christ; we do all things, beloved, for your edification"
    discriminators:
      telos: "we do all things, beloved, for your edification"
      boundedness: "We speak before God in Christ"
      trajectory: "undecided"
      reference: "participation"
    witness: "2CO.12:16-2CO.12:19"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The third-time visit count remains a chronological tally and does not itself enact a symbolic triad."
  counterevidence: "He calls not being burdensome a wrong to forgive and voices catching them by cunning, which resists a straight unironic-provision reading."
  failedScalePort: "The parent-child laying-up rule is stated as an ought, not shown as a second enacted household scene in this span."
  falsify: "The invert-and-containment reading would need revision if the cunning line were a confession of method rather than a charge he questions, or if the third visit showed him taking their goods."
confidenceLedger:
  - id: c1
    claim: "Paul takes pleasure in infirmities, reproaches, needs, persecutions, and distresses, for Christ's sake."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:10'}]
    inference: null
  - id: c2
    claim: "He says, \"For when I am weak, then I am strong.\""
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:10'}]
    inference: null
  - id: c3
    claim: "He has become a fool in boasting because they compelled him; he ought to have been commended by them, and in nothing was he behind the most eminent apostles, though he is nothing."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:11'}]
    inference: null
  - id: c4
    claim: "The signs of an apostle were accomplished among them with all perseverance, in signs and wonders and mighty deeds."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:12'}]
    inference: null
  - id: c5
    claim: "They were inferior to other churches only in that he was not burdensome, and he asks them to forgive this wrong."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:13'}]
    inference: null
  - id: c6
    claim: "He is ready to come a third time, will not be burdensome, does not seek theirs but them, and states that children ought not to lay up for the parents, but the parents for the children."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:14'}]
    inference: null
  - id: c7
    claim: "He will very gladly spend and be spent for their souls, though the more abundantly he loves them, the less he is loved."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:15'}]
    inference: null
  - id: c8
    claim: "He did not burden them; nevertheless, being crafty, he says he caught them by cunning."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:16'}]
    inference: null
  - id: c9
    claim: "He asks whether he took advantage of them by any of those he sent, whether Titus took advantage, and whether they walked in the same spirit and the same steps."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:17'}, {grade: OSB, ref: '2CO.12:18'}]
    inference: null
  - id: c10
    claim: "He asks whether they think he excuses himself to them; they speak before God in Christ and do all things, beloved, for their edification."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:19'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "He says, \"For when I am weak, then I am strong.\". Paul takes pleasure in infirmities, reproaches, needs, persecutions, and distresses, for Christ's sake (2 Corinthians 12:10). He has become a fool in boasting because they compelled him; he ought to have been commended by them, and in nothing was he behind the most eminent apostles, though he is nothing (2 Corinthians 12:11). The signs of an apostle were accomplished among them with all perseverance, in signs and wonders and mighty deeds (2 Corinthians 12:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [invert]
  threadClaims:
    invert: [c2]
---

# 2 Corinthians 12:10–19 — Symbolic Lens

**Span:** 2CO.12:10–2CO.12:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle self-defense over apostolic standing, support, and a coming third visit

**Actors and stated stakes:** Paul, the Corinthian addressees, Christ, the most eminent apostles, other churches, parents and children as a stated rule, Titus, an unnamed brother, God

**Narrative or argumentative sequence:**

1. Paul takes pleasure in infirmities, reproaches, needs, persecutions, and distresses for Christ's sake, and says that when he is weak he is strong.
2. he has become a fool in boasting because they compelled him, though he ought to have been commended and was not behind the most eminent apostles while being nothing.
3. the signs of an apostle were accomplished among them with perseverance, in signs and wonders and mighty deeds.
4. he asks in what they were inferior to other churches except that he was not burdensome, and tells them to forgive this wrong.
5. he is ready to come a third time, will not be burdensome, seeks them not theirs, and states that children ought not to lay up for parents but parents for children.
6. he will spend and be spent for their souls, though the more he loves them the less he is loved.
7. he says he did not burden them, then that being crafty he caught them by cunning.
8. he asks whether he took advantage through anyone he sent, notes that he urged Titus and sent a brother, and asks whether Titus took advantage and whether they walked in the same spirit and steps.
9. he asks whether they think he excuses himself to them, says they speak before God in Christ, and that they do all things for the addressees' edification.

**Explicit norms and causes:** listed hardships are taken for Christ's sake; they ought to have commended him; signs of an apostle were done among them; he was not burdensome and will not be; he does not seek theirs but them; children ought not to lay up for parents but parents for children; he will spend and be spent for their souls; he asks whether he or those he sent took advantage; they walked in the same spirit and steps; they speak before God in Christ; they do all things for the addressees' edification

**Ending or unresolved state:** The span closes with speech before God in Christ aimed at their edification; the third visit is only readiness, the cunning charge is left as questions, and whether the addressees accept the defense is not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| takes pleasure in listed hardships for Christ's sake and states that when he is weak he is strong | invert; law = for Christ's sake | telos: for Christ's sake; boundedness: the listed hardships are held as for Christ's sake; trajectory: undecided; reference: undecided | 2CO.12:10 |
| boasts as a fool under their compulsion and points to apostolic signs already done among them | test; law = I ought to have been commended by you; the signs of an apostle | telos: I ought to have been commended by you; boundedness: the signs of an apostle were accomplished among you; trajectory: undecided; reference: undecided | 2CO.12:11-2CO.12:12 |
| refuses to burden them, seeks them rather than their goods, and offers to spend himself for their souls | bound / contain; law = the children ought not to lay up for the parents, but the parents for the children | telos: I do not seek yours, but you; boundedness: I will not be burdensome to you; trajectory: undecided; reference: participation | 2CO.12:13-2CO.12:15 |
| voices a charge of catching them by cunning, questions whether he or Titus took advantage, and locates the speech before God in Christ for their edification | test; law = We speak before God in Christ; we do all things, beloved, for your edification | telos: we do all things, beloved, for your edification; boundedness: We speak before God in Christ; trajectory: undecided; reference: participation | 2CO.12:16-2CO.12:19 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The third-time visit count remains a chronological tally and does not itself enact a symbolic triad.
- **Counterevidence or residue:** He calls not being burdensome a wrong to forgive and voices catching them by cunning, which resists a straight unironic-provision reading.
- **Failed scale port:** The parent-child laying-up rule is stated as an ought, not shown as a second enacted household scene in this span.
- **What would falsify or revise the reading:** The invert-and-containment reading would need revision if the cunning line were a confession of method rather than a charge he questions, or if the third visit showed him taking their goods.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul takes pleasure in infirmities, reproaches, needs, persecutions, and distresses, for Christ's sake. | attested | 2CO.12:10 | Direct |
| He says, "For when I am weak, then I am strong." | attested | 2CO.12:10 | Direct |
| He has become a fool in boasting because they compelled him; he ought to have been commended by them, and in nothing was he behind the most eminent apostles, though he is nothing. | attested | 2CO.12:11 | Direct |
| The signs of an apostle were accomplished among them with all perseverance, in signs and wonders and mighty deeds. | attested | 2CO.12:12 | Direct |
| They were inferior to other churches only in that he was not burdensome, and he asks them to forgive this wrong. | attested | 2CO.12:13 | Direct |
| He is ready to come a third time, will not be burdensome, does not seek theirs but them, and states that children ought not to lay up for the parents, but the parents for the children. | attested | 2CO.12:14 | Direct |
| He will very gladly spend and be spent for their souls, though the more abundantly he loves them, the less he is loved. | attested | 2CO.12:15 | Direct |
| He did not burden them; nevertheless, being crafty, he says he caught them by cunning. | attested | 2CO.12:16 | Direct |
| He asks whether he took advantage of them by any of those he sent, whether Titus took advantage, and whether they walked in the same spirit and the same steps. | attested | 2CO.12:17, 2CO.12:18 | Direct |
| He asks whether they think he excuses himself to them; they speak before God in Christ and do all things, beloved, for their edification. | attested | 2CO.12:19 | Direct |
