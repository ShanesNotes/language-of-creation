---
schemaId: loc.lens-readout.v1
pericopeId: 2PE.1:10-2PE.1:19
citation: "2 Peter 1:10–19"
bookCode: 2PE
chapterIds: [2PE.1]
historicalArc:
  genre: "epistle exhortation that turns into first-person apostolic testimony"
  actors: "the writer, the brethren/addressees, Lord and Savior Jesus Christ, God the Father, the voice from the Excellent Glory"
  sequence: "the writer tells the brethren to be even more diligent to make their call and election sure, because if they do these things they will never stumble; an entrance will be supplied to them abundantly into the everlasting kingdom of their Lord and Savior Jesus Christ; for this reason he will not be negligent to remind them always of these things, though they know and are established in the present truth; he thinks it right, as long as he is in this tent, to stir them up by reminding; he knows that shortly he must put off his tent, just as the Lord Jesus Christ showed him; he will be careful to ensure that they always have a reminder of these things after his decease; he says they did not follow cunningly devised fables when they made known the power and coming of the Lord Jesus Christ, but were eyewitnesses of His majesty; the Lord received honor and glory from God the Father when a voice came to Him from the Excellent Glory naming Him beloved Son; they heard this voice from heaven when they were with Him on the holy mountain; they therefore have the prophetic word confirmed, which the addressees do well to heed as a light that shines in a dark place until the day dawns and the morning star rises in their hearts"
  norms: "be even more diligent to make call and election sure; if you do these things you will never stumble; the writer must not be negligent to remind; it is right to stir them by reminding while he is in this tent; ensure a reminder after his decease; do not follow cunningly devised fables; you do well to heed the confirmed prophetic word"
  ending: "the span closes with the prophetic word already confirmed and still to be heeded as a light in a dark place until a future dawn and morning-star rising in their hearts; it does not show the brethren entering the kingdom, the writer putting off the tent, or the day dawning"
moves:
  - id: M1
    description: "exhorts the brethren to make their call and election sure so they will not stumble and an entrance will be supplied into the everlasting kingdom"
    operator: bound-contain
    roles:
      formBearer: "the brethren's call and election"
      formServer: "the brethren being diligent"
      formDissolver: "none named"
      law: "if you do these things you will never stumble"
    discriminators:
      telos: "make call and election sure so they never stumble and an entrance is supplied into the everlasting kingdom"
      boundedness: "the command to be diligent and the condition if you do these things"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2PE.1:10-2PE.1:11"
  - id: M2
    description: "keeps reminding the addressees while he remains in this tent and arranges that they still have a reminder after he puts the tent off"
    operator: bound-contain
    roles:
      formBearer: "these things / the present truth already in the addressees"
      formServer: "the writer"
      formDissolver: "none named"
      law: "it is right, as long as he is in this tent, to stir them by reminding, and to leave a reminder after his decease"
    discriminators:
      telos: "keep them stirred in what they already know, and leave that reminder after his decease"
      boundedness: "time and tent of remaining life; after my decease"
      trajectory: "ray"
      reference: "participation"
    witness: "2PE.1:12-2PE.1:15"
  - id: M3
    description: "grounds the Lord's power and coming in eyewitness of majesty and the Father's voice on the holy mountain, and holds the confirmed prophetic word as a light to heed until the day dawns"
    operator: bound-contain
    roles:
      formBearer: "the made-known power and coming of the Lord Jesus Christ, and the prophetic word"
      formServer: "the eyewitnesses; the voice from the Excellent Glory"
      formDissolver: "none named"
      law: "they did not follow cunningly devised fables; the voice names Him My beloved Son; heed the confirmed prophetic word until the day dawns"
    discriminators:
      telos: "keep the made-known coming answerable to eyewitness and the Father's voice, and keep the confirmed prophetic word heeded until the day dawns"
      boundedness: "the holy mountain; the voice from heaven and the Excellent Glory; until the day dawns"
      trajectory: "undecided"
      reference: "participation"
    witness: "2PE.1:16-2PE.1:19"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The phrase these things points back before this span, and the text never lists here what the brethren must do beyond remaining diligent, receiving the reminder, and heeding the word."
  counterevidence: "The addressees already know and are established in the present truth, which resists treating the reminder as a first giving, and the prophetic word still shines in a dark place even after being called confirmed."
  failedScalePort: "The writer's tent of remaining life and the dawn or morning star in the addressees' hearts do not display the same relation at two scales inside this span."
  falsify: "A showing that the tent is already put off, that the brethren have already entered the kingdom, or that the mountain voice is classed with fables would revise this sequence."
confidenceLedger:
  - id: c1
    claim: "The writer tells the brethren to be even more diligent to make their call and election sure, for if they do these things they will never stumble."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:10'}]
    inference: null
  - id: c2
    claim: "An entrance will be supplied to them abundantly into the everlasting kingdom of their Lord and Savior Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:11'}]
    inference: null
  - id: c3
    claim: "The writer will not be negligent to remind them always of these things, though they know and are established in the present truth."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:12'}]
    inference: null
  - id: c4
    claim: "He thinks it right, as long as he is in this tent, to stir them up by reminding, knowing that shortly he must put off his tent just as the Lord Jesus Christ showed him."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:13'}, {grade: OSB, ref: '2PE.1:14'}]
    inference: null
  - id: c5
    claim: "He will be careful to ensure that they always have a reminder of these things after his decease."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:15'}]
    inference: null
  - id: c6
    claim: "They did not follow cunningly devised fables when they made known the power and coming of the Lord Jesus Christ, but were eyewitnesses of His majesty."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:16'}]
    inference: null
  - id: c7
    claim: "He received from God the Father honor and glory when a voice came to Him from the Excellent Glory: This is My beloved Son, in whom I am well pleased."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:17'}]
    inference: null
  - id: c8
    claim: "They heard this voice which came from heaven when they were with Him on the holy mountain."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:18'}]
    inference: null
  - id: c9
    claim: "They have the prophetic word confirmed, which the addressees do well to heed as a light that shines in a dark place until the day dawns and the morning star rises in their hearts."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:19'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The writer tells the brethren to be even more diligent to make their call and election sure, for if they do these things they will never stumble (2 Peter 1:10). An entrance will be supplied to them abundantly into the everlasting kingdom of their Lord and Savior Jesus Christ (2 Peter 1:11). The writer will not be negligent to remind them always of these things, though they know and are established in the present truth (2 Peter 1:12). He will be careful to ensure that they always have a reminder of these things after his decease (2 Peter 1:15)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 2 Peter 1:10–19 — Symbolic Lens

**Span:** 2PE.1:10–2PE.1:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation that turns into first-person apostolic testimony

**Actors and stated stakes:** the writer, the brethren/addressees, Lord and Savior Jesus Christ, God the Father, the voice from the Excellent Glory

**Narrative or argumentative sequence:**

1. the writer tells the brethren to be even more diligent to make their call and election sure, because if they do these things they will never stumble.
2. an entrance will be supplied to them abundantly into the everlasting kingdom of their Lord and Savior Jesus Christ.
3. for this reason he will not be negligent to remind them always of these things, though they know and are established in the present truth.
4. he thinks it right, as long as he is in this tent, to stir them up by reminding.
5. he knows that shortly he must put off his tent, just as the Lord Jesus Christ showed him.
6. he will be careful to ensure that they always have a reminder of these things after his decease.
7. he says they did not follow cunningly devised fables when they made known the power and coming of the Lord Jesus Christ, but were eyewitnesses of His majesty.
8. the Lord received honor and glory from God the Father when a voice came to Him from the Excellent Glory naming Him beloved Son.
9. they heard this voice from heaven when they were with Him on the holy mountain.
10. they therefore have the prophetic word confirmed, which the addressees do well to heed as a light that shines in a dark place until the day dawns and the morning star rises in their hearts.

**Explicit norms and causes:** be even more diligent to make call and election sure; if you do these things you will never stumble; the writer must not be negligent to remind; it is right to stir them by reminding while he is in this tent; ensure a reminder after his decease; do not follow cunningly devised fables; you do well to heed the confirmed prophetic word

**Ending or unresolved state:** the span closes with the prophetic word already confirmed and still to be heeded as a light in a dark place until a future dawn and morning-star rising in their hearts; it does not show the brethren entering the kingdom, the writer putting off the tent, or the day dawning

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| exhorts the brethren to make their call and election sure so they will not stumble and an entrance will be supplied into the everlasting kingdom | bound / contain; law = if you do these things you will never stumble | telos: make call and election sure so they never stumble and an entrance is supplied into the everlasting kingdom; boundedness: the command to be diligent and the condition if you do these things; trajectory: undecided; reference: undecided | 2PE.1:10-2PE.1:11 |
| keeps reminding the addressees while he remains in this tent and arranges that they still have a reminder after he puts the tent off | bound / contain; law = it is right, as long as he is in this tent, to stir them by reminding, and to leave a reminder after his decease | telos: keep them stirred in what they already know, and leave that reminder after his decease; boundedness: time and tent of remaining life; after my decease; trajectory: ray; reference: participation | 2PE.1:12-2PE.1:15 |
| grounds the Lord's power and coming in eyewitness of majesty and the Father's voice on the holy mountain, and holds the confirmed prophetic word as a light to heed until the day dawns | bound / contain; law = they did not follow cunningly devised fables; the voice names Him My beloved Son; heed the confirmed prophetic word until the day dawns | telos: keep the made-known coming answerable to eyewitness and the Father's voice, and keep the confirmed prophetic word heeded until the day dawns; boundedness: the holy mountain; the voice from heaven and the Excellent Glory; until the day dawns; trajectory: undecided; reference: participation | 2PE.1:16-2PE.1:19 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The phrase these things points back before this span, and the text never lists here what the brethren must do beyond remaining diligent, receiving the reminder, and heeding the word.
- **Counterevidence or residue:** The addressees already know and are established in the present truth, which resists treating the reminder as a first giving, and the prophetic word still shines in a dark place even after being called confirmed.
- **Failed scale port:** The writer's tent of remaining life and the dawn or morning star in the addressees' hearts do not display the same relation at two scales inside this span.
- **What would falsify or revise the reading:** A showing that the tent is already put off, that the brethren have already entered the kingdom, or that the mountain voice is classed with fables would revise this sequence.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The writer tells the brethren to be even more diligent to make their call and election sure, for if they do these things they will never stumble. | attested | 2PE.1:10 | Direct |
| An entrance will be supplied to them abundantly into the everlasting kingdom of their Lord and Savior Jesus Christ. | attested | 2PE.1:11 | Direct |
| The writer will not be negligent to remind them always of these things, though they know and are established in the present truth. | attested | 2PE.1:12 | Direct |
| He thinks it right, as long as he is in this tent, to stir them up by reminding, knowing that shortly he must put off his tent just as the Lord Jesus Christ showed him. | attested | 2PE.1:13, 2PE.1:14 | Direct |
| He will be careful to ensure that they always have a reminder of these things after his decease. | attested | 2PE.1:15 | Direct |
| They did not follow cunningly devised fables when they made known the power and coming of the Lord Jesus Christ, but were eyewitnesses of His majesty. | attested | 2PE.1:16 | Direct |
| He received from God the Father honor and glory when a voice came to Him from the Excellent Glory: This is My beloved Son, in whom I am well pleased. | attested | 2PE.1:17 | Direct |
| They heard this voice which came from heaven when they were with Him on the holy mountain. | attested | 2PE.1:18 | Direct |
| They have the prophetic word confirmed, which the addressees do well to heed as a light that shines in a dark place until the day dawns and the morning star rises in their hearts. | attested | 2PE.1:19 | Direct |
