---
schemaId: loc.lens-readout.v1
pericopeId: LUK.20:27-LUK.20:44
citation: "Luke 20:27–44"
bookCode: LUK
chapterIds: [LUK.20]
historicalArc:
  genre: "controversy dialogue: a Sadducee riddle about resurrection, then Jesus' psalm question about the Christ"
  actors: "Sadducees, Jesus, Moses (cited), seven brothers and one wife (in the riddle), some scribes, David (cited), Abraham, Isaac, Jacob (named), the Christ, the Lord"
  sequence: "Sadducees who deny that there is a resurrection come and ask Jesus; they cite Moses that if a man's brother dies having a wife and dies without children, his brother should take his wife and raise up offspring for his brother; they tell of seven brothers who each take her and die childless, then the woman dies last; they ask whose wife she becomes in the resurrection, for all seven had her as wife; Jesus says the sons of this age marry and are given in marriage; those counted worthy to attain that age and the resurrection from the dead neither marry nor are given in marriage; they cannot die anymore, for they are equal to the angels and are sons of God, being sons of the resurrection; he says Moses showed in the burning bush passage that the dead are raised when he called the Lord the God of Abraham, the God of Isaac, and the God of Jacob; he says He is not the God of the dead but of the living, for all live to Him; some scribes say, Teacher, You have spoken well; after that they dared not question Him anymore; Jesus asks how they can say that the Christ is the Son of David; he quotes David in the Book of Psalms: The Lord said to my Lord, Sit at My right hand, till I make Your enemies Your footstool; he asks, David calls Him Lord, how is He then his Son"
  norms: "Moses wrote that a brother should take the wife and raise up offspring; the Sadducees deny that there is a resurrection; those counted worthy attain that age and the resurrection from the dead; they neither marry nor die; they are equal to the angels and are sons of God, being sons of the resurrection; Moses' bush naming of the Lord as God of Abraham, Isaac, and Jacob; He is not the God of the dead but of the living; all live to Him; the saying that the Christ is the Son of David; Sit at My right hand till I make Your enemies Your footstool"
  ending: "The span closes on Jesus' unanswered question how the Christ is David's Son if David calls Him Lord; after the scribes say He has spoken well they dare not question Him anymore; no reply to the psalm question is shown"
moves:
  - id: M1
    description: "Sadducees who deny the resurrection pose a seven-brother levirate riddle asking whose wife she is in the resurrection"
    operator: test
    roles:
      formBearer: "the resurrection (the claim they deny and question)"
      formServer: "none named"
      formDissolver: "Sadducees who deny that there is a resurrection"
      law: "Moses wrote that a brother should take his wife and raise up offspring for his brother"
    discriminators:
      telos: "whose wife does she become in the resurrection, given their denial that there is a resurrection"
      boundedness: "command: Moses wrote the brother's-wife rule, staged as seven successive marriages"
      trajectory: "ray"
      reference: "conflation: this age's marrying is treated as the resurrection's rule"
    witness: "LUK.20:27-LUK.20:33"
  - id: M2
    description: "Jesus locates marrying in this age and withholds marrying and dying from those counted worthy of that age and the resurrection"
    operator: bound-contain
    roles:
      formBearer: "those counted worthy to attain that age and the resurrection from the dead"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "those counted worthy neither marry nor are given in marriage; nor can they die anymore"
    discriminators:
      telos: "counted worthy to attain that age, and the resurrection from the dead"
      boundedness: "time: this age versus that age, under worthiness to attain the resurrection from the dead"
      trajectory: "undecided"
      reference: "participation: equal to the angels and sons of God, being sons of the resurrection"
    witness: "LUK.20:34-LUK.20:36"
  - id: M3
    description: "Jesus reads Moses' burning-bush naming of the Lord as God of Abraham, Isaac, and Jacob to show the dead are raised, because God is of the living"
    operator: bound-contain
    roles:
      formBearer: "Abraham, Isaac, and Jacob"
      formServer: "Moses, as Jesus cites the burning bush passage"
      formDissolver: "none named"
      law: "He is not the God of the dead but of the living, for all live to Him"
    discriminators:
      telos: "the dead are raised; all live to Him"
      boundedness: "place: the burning bush passage, under the spoken name God of Abraham, Isaac, and Jacob"
      trajectory: "undecided"
      reference: "participation: the patriarchs live to Him as named of God, not as God"
    witness: "LUK.20:37-LUK.20:38"
  - id: M4
    description: "Jesus asks how the Christ is David's Son if David in the Psalms calls Him Lord seated at God's right hand"
    operator: test
    roles:
      formBearer: "the Christ"
      formServer: "David"
      formDissolver: "none named"
      law: "David calls Him Lord; Sit at My right hand till I make Your enemies Your footstool"
    discriminators:
      telos: "Sit at My right hand, till I make Your enemies Your footstool"
      boundedness: "office: sit at My right hand; time: till I make Your enemies Your footstool"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.20:41-LUK.20:44"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The seven-brother succession count and the technical levirate duty stay in a legal-hypothetical register the lens does not convert into an operator."
  counterevidence: "Some scribes praise the answer while the span never shows the Sadducees retracting their denial of resurrection."
  failedScalePort: "The bush-name proof that the patriarchs live and the psalm seating of David's Lord do not display one same relation at two distinct scales in this span."
  falsify: "The reading would need revision if Jesus assigned the woman to a husband in the resurrection, or if the span answered that the Christ is David's Son without remainder."
confidenceLedger:
  - id: c1
    claim: "Some of the Sadducees, who deny that there is a resurrection, came to Him and asked Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.20:27'}]
    inference: null
  - id: c2
    claim: "They cite Moses: if a man's brother dies, having a wife, and dies without children, his brother should take his wife and raise up offspring for his brother."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.20:28'}]
    inference: null
  - id: c3
    claim: "Seven brothers take the same wife and die childless; last of all the woman dies; they ask whose wife she becomes in the resurrection, for all seven had her as wife."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.20:29'}, {grade: OSB, ref: 'LUK.20:32'}, {grade: OSB, ref: 'LUK.20:33'}]
    inference: null
  - id: c4
    claim: "The sons of this age marry and are given in marriage, but those counted worthy to attain that age and the resurrection from the dead neither marry nor are given in marriage."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.20:34'}, {grade: OSB, ref: 'LUK.20:35'}]
    inference: null
  - id: c5
    claim: "They cannot die anymore, for they are equal to the angels and are sons of God, being sons of the resurrection."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.20:36'}]
    inference: null
  - id: c6
    claim: "Moses showed in the burning bush passage that the dead are raised, when he called the Lord the God of Abraham, the God of Isaac, and the God of Jacob."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.20:37'}]
    inference: null
  - id: c7
    claim: "He is not the God of the dead but of the living, for all live to Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.20:38'}]
    inference: null
  - id: c8
    claim: "Some of the scribes say, Teacher, You have spoken well; after that they dared not question Him anymore."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.20:39'}, {grade: OSB, ref: 'LUK.20:40'}]
    inference: null
  - id: c9
    claim: "Jesus asks how they can say that the Christ is the Son of David, quoting David in the Book of Psalms: The Lord said to my Lord, Sit at My right hand, till I make Your enemies Your footstool."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.20:41'}, {grade: OSB, ref: 'LUK.20:42'}, {grade: OSB, ref: 'LUK.20:43'}]
    inference: null
  - id: c10
    claim: "Therefore David calls Him Lord; how is He then his Son?"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.20:44'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "They cite Moses: if a man's brother dies, having a wife, and dies without children, his brother should take his wife and raise up offspring for his brother (Luke 20:28). Seven brothers take the same wife and die childless; last of all the woman dies; they ask whose wife she becomes in the resurrection, for all seven had her as wife (Luke 20:29–33). They cannot die anymore, for they are equal to the angels and are sons of God, being sons of the resurrection (Luke 20:36). Therefore David calls Him Lord; how is He then his Son? (Luke 20:44)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# Luke 20:27–44 — Symbolic Lens

**Span:** LUK.20:27–LUK.20:44  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** controversy dialogue: a Sadducee riddle about resurrection, then Jesus' psalm question about the Christ

**Actors and stated stakes:** Sadducees, Jesus, Moses (cited), seven brothers and one wife (in the riddle), some scribes, David (cited), Abraham, Isaac, Jacob (named), the Christ, the Lord

**Narrative or argumentative sequence:**

1. Sadducees who deny that there is a resurrection come and ask Jesus.
2. they cite Moses that if a man's brother dies having a wife and dies without children, his brother should take his wife and raise up offspring for his brother.
3. they tell of seven brothers who each take her and die childless, then the woman dies last.
4. they ask whose wife she becomes in the resurrection, for all seven had her as wife.
5. Jesus says the sons of this age marry and are given in marriage.
6. those counted worthy to attain that age and the resurrection from the dead neither marry nor are given in marriage.
7. they cannot die anymore, for they are equal to the angels and are sons of God, being sons of the resurrection.
8. he says Moses showed in the burning bush passage that the dead are raised when he called the Lord the God of Abraham, the God of Isaac, and the God of Jacob.
9. he says He is not the God of the dead but of the living, for all live to Him.
10. some scribes say, Teacher, You have spoken well.
11. after that they dared not question Him anymore.
12. Jesus asks how they can say that the Christ is the Son of David.
13. he quotes David in the Book of Psalms: The Lord said to my Lord, Sit at My right hand, till I make Your enemies Your footstool.
14. he asks, David calls Him Lord, how is He then his Son.

**Explicit norms and causes:** Moses wrote that a brother should take the wife and raise up offspring; the Sadducees deny that there is a resurrection; those counted worthy attain that age and the resurrection from the dead; they neither marry nor die; they are equal to the angels and are sons of God, being sons of the resurrection; Moses' bush naming of the Lord as God of Abraham, Isaac, and Jacob; He is not the God of the dead but of the living; all live to Him; the saying that the Christ is the Son of David; Sit at My right hand till I make Your enemies Your footstool

**Ending or unresolved state:** The span closes on Jesus' unanswered question how the Christ is David's Son if David calls Him Lord; after the scribes say He has spoken well they dare not question Him anymore; no reply to the psalm question is shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Sadducees who deny the resurrection pose a seven-brother levirate riddle asking whose wife she is in the resurrection | test; law = Moses wrote that a brother should take his wife and raise up offspring for his brother | telos: whose wife does she become in the resurrection, given their denial that there is a resurrection; boundedness: command: Moses wrote the brother's-wife rule, staged as seven successive marriages; trajectory: ray; reference: conflation: this age's marrying is treated as the resurrection's rule | LUK.20:27-LUK.20:33 |
| Jesus locates marrying in this age and withholds marrying and dying from those counted worthy of that age and the resurrection | bound / contain; law = those counted worthy neither marry nor are given in marriage; nor can they die anymore | telos: counted worthy to attain that age, and the resurrection from the dead; boundedness: time: this age versus that age, under worthiness to attain the resurrection from the dead; trajectory: undecided; reference: participation: equal to the angels and sons of God, being sons of the resurrection | LUK.20:34-LUK.20:36 |
| Jesus reads Moses' burning-bush naming of the Lord as God of Abraham, Isaac, and Jacob to show the dead are raised, because God is of the living | bound / contain; law = He is not the God of the dead but of the living, for all live to Him | telos: the dead are raised; all live to Him; boundedness: place: the burning bush passage, under the spoken name God of Abraham, Isaac, and Jacob; trajectory: undecided; reference: participation: the patriarchs live to Him as named of God, not as God | LUK.20:37-LUK.20:38 |
| Jesus asks how the Christ is David's Son if David in the Psalms calls Him Lord seated at God's right hand | test; law = David calls Him Lord; Sit at My right hand till I make Your enemies Your footstool | telos: Sit at My right hand, till I make Your enemies Your footstool; boundedness: office: sit at My right hand; time: till I make Your enemies Your footstool; trajectory: undecided; reference: undecided | LUK.20:41-LUK.20:44 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The seven-brother succession count and the technical levirate duty stay in a legal-hypothetical register the lens does not convert into an operator.
- **Counterevidence or residue:** Some scribes praise the answer while the span never shows the Sadducees retracting their denial of resurrection.
- **Failed scale port:** The bush-name proof that the patriarchs live and the psalm seating of David's Lord do not display one same relation at two distinct scales in this span.
- **What would falsify or revise the reading:** The reading would need revision if Jesus assigned the woman to a husband in the resurrection, or if the span answered that the Christ is David's Son without remainder.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Some of the Sadducees, who deny that there is a resurrection, came to Him and asked Him. | attested | LUK.20:27 | Direct |
| They cite Moses: if a man's brother dies, having a wife, and dies without children, his brother should take his wife and raise up offspring for his brother. | attested | LUK.20:28 | Direct |
| Seven brothers take the same wife and die childless; last of all the woman dies; they ask whose wife she becomes in the resurrection, for all seven had her as wife. | attested | LUK.20:29, LUK.20:32, LUK.20:33 | Direct |
| The sons of this age marry and are given in marriage, but those counted worthy to attain that age and the resurrection from the dead neither marry nor are given in marriage. | attested | LUK.20:34, LUK.20:35 | Direct |
| They cannot die anymore, for they are equal to the angels and are sons of God, being sons of the resurrection. | attested | LUK.20:36 | Direct |
| Moses showed in the burning bush passage that the dead are raised, when he called the Lord the God of Abraham, the God of Isaac, and the God of Jacob. | attested | LUK.20:37 | Direct |
| He is not the God of the dead but of the living, for all live to Him. | attested | LUK.20:38 | Direct |
| Some of the scribes say, Teacher, You have spoken well; after that they dared not question Him anymore. | attested | LUK.20:39, LUK.20:40 | Direct |
| Jesus asks how they can say that the Christ is the Son of David, quoting David in the Book of Psalms: The Lord said to my Lord, Sit at My right hand, till I make Your enemies Your footstool. | attested | LUK.20:41, LUK.20:42, LUK.20:43 | Direct |
| Therefore David calls Him Lord; how is He then his Son? | attested | LUK.20:44 | Direct |
