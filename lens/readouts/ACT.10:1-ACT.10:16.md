---
schemaId: loc.lens-readout.v1
pericopeId: ACT.10:1-ACT.10:16
citation: "Acts 10:1–16"
bookCode: ACT
chapterIds: [ACT.10]
historicalArc:
  genre: "Acts narrative: a Caesarean centurion’s angel-vision and dispatch of messengers, set beside Peter’s housetop trance and food-vision"
  actors: "Cornelius the centurion, an angel of God, Cornelius’s household, two household servants, a devout soldier, Peter, Simon the tanner, a voice, four-footed animals of the earth, wild beasts, creeping things, birds of the air"
  sequence: "A centurion of the Italian Regiment in Caesarea, named Cornelius, is devout, fears God with all his household, gives alms generously to the people, and prays to God always; about the ninth hour of the day he sees clearly in a vision an angel of God coming in and saying, Cornelius; he observes him, is afraid, and asks, What is it, lord; the speaker says his prayers and alms have come up for a memorial before God, and tells him to send men to Joppa for Simon whose surname is Peter, lodging with Simon a tanner whose house is by the sea, who will tell him what he must do; the angel departs; Cornelius calls two of his household servants and a devout soldier from those who waited on him continually, explains all these things, and sends them to Joppa; the next day, as they journey and draw near the city, Peter goes up on the housetop to pray about the sixth hour; he becomes very hungry and wants to eat; while they make ready he falls into a trance; he sees heaven opened and an object like great sheet bound at the four corners, descending to him and let down to the earth; in it are all kinds of four-footed animals of the earth, wild beasts, creeping things, and birds of the air; a voice says, Rise, Peter; kill and eat; Peter answers, Not so, Lord, for he has never eaten anything common or unclean; a voice speaks again the second time, What God has cleansed you must not call common; this is done three times; the object is taken up into heaven again"
  norms: "Cornelius fears God, gives alms, and prays always; the angel commands men sent to Joppa for Simon Peter at the tanner’s house by the sea, and says Peter will tell Cornelius what he must do; a voice commands, Rise, Peter; kill and eat; Peter names a rule of never eating anything common or unclean; a voice commands that what God has cleansed must not be called common"
  ending: "The vision-action is done three times and the object is taken up into heaven again; the messengers are still drawing near the city; the span does not show Peter meeting them, traveling to Caesarea, being told what Cornelius must do, or eating"
moves:
  - id: M1
    description: "An angel of God names Cornelius’s prayers and alms as a memorial and commands a sending for Peter; Cornelius sends household men to Joppa"
    operator: bound-contain
    roles:
      formBearer: "Cornelius"
      formServer: "an angel of God"
      formDissolver: "none named"
      law: "prayers and alms have come up for a memorial before God; send to Joppa for Simon Peter"
    discriminators:
      telos: "The sending is for Simon Peter, who will tell Cornelius what he must do"
      boundedness: "ninth hour in Caesarea; send men to Joppa; Simon Peter lodging with Simon the tanner by the sea; two household servants and a devout soldier"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.10:1-ACT.10:8"
  - id: M2
    description: "Heaven opens and a sheet bound at four corners, holding mixed animals, descends to Peter and is let down to the earth"
    operator: descend-return
    roles:
      formBearer: "Peter"
      formServer: "none named"
      formDissolver: "none named"
      law: "an object like great sheet bound at the four corners, let down to the earth"
    discriminators:
      telos: "undecided"
      boundedness: "housetop; about the sixth hour; trance; sheet bound at the four corners; let down to the earth"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.10:9-ACT.10:12"
  - id: M3
    description: "A voice commands Peter to kill and eat; he refuses as never having eaten anything common or unclean"
    operator: test
    roles:
      formBearer: "Peter"
      formServer: "none named"
      formDissolver: "none named"
      law: "I have never eaten anything common or unclean"
    discriminators:
      telos: "The voice commands killing and eating; Peter answers by keeping the common-or-unclean rule"
      boundedness: "the command Rise, Peter; kill and eat; Peter’s never-eaten common-or-unclean rule"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.10:13-ACT.10:14"
  - id: M4
    description: "A voice forbids calling common what God has cleansed; the sequence is done three times and the object is taken up into heaven again"
    operator: invert
    roles:
      formBearer: "Peter"
      formServer: "the voice"
      formDissolver: "none named"
      law: "What God has cleansed you must not call common"
    discriminators:
      telos: "What God has cleansed must not be called common"
      boundedness: "the second speech; this was done three times; the object taken up into heaven again"
      trajectory: "loop"
      reference: "undecided"
    witness: "ACT.10:15-ACT.10:16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The Italian Regiment, the tanner’s trade, the sea-house, the ninth and sixth hours, and the count of three times are kept in military, craft, place, and calendar registers without an operator."
  counterevidence: "Peter does not kill or eat, and he restates a never-eaten common-or-unclean rule, so the span never shows the food-boundary crossed."
  failedScalePort: "Heaven’s word to Cornelius and heaven’s word to Peter both arrive at hours of prayer, but one dispatches messengers and the other commands eating, so the same relation is not shown at two scales."
  falsify: "The reading would be revised if the stored English showed Peter eating from the sheet, named the animals as the men on the road, or closed without the object being taken up."
confidenceLedger:
  - id: c1
    claim: "Cornelius is a centurion of the Italian Regiment in Caesarea, a devout man who feared God with all his household, gave alms generously to the people, and prayed to God always."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:1'}, {grade: OSB, ref: 'ACT.10:2'}]
    inference: null
  - id: c2
    claim: "About the ninth hour of the day Cornelius saw clearly in a vision an angel of God coming in and saying, “Cornelius!”; when he observed him he was afraid and said, “What is it, lord?”"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:3'}, {grade: OSB, ref: 'ACT.10:4'}]
    inference: null
  - id: c3
    claim: "The speaker tells Cornelius that his prayers and alms have come up for a memorial before God, and to send men to Joppa for Simon whose surname is Peter, lodging with Simon a tanner whose house is by the sea, who will tell him what he must do."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:5'}, {grade: OSB, ref: 'ACT.10:6'}]
    inference: null
  - id: c4
    claim: "When the angel had departed, Cornelius called two household servants and a devout soldier from those who waited on him continually, explained all these things, and sent them to Joppa."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:7'}, {grade: OSB, ref: 'ACT.10:8'}]
    inference: null
  - id: c5
    claim: "The next day, as they drew near the city, Peter went up on the housetop to pray about the sixth hour, became very hungry and wanted to eat, and while they made ready fell into a trance."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:9'}, {grade: OSB, ref: 'ACT.10:10'}]
    inference: null
  - id: c6
    claim: "Peter saw heaven opened and an object like great sheet bound at the four corners, descending to him and let down to the earth, with all kinds of four-footed animals of the earth, wild beasts, creeping things, and birds of the air in it."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:11'}, {grade: OSB, ref: 'ACT.10:12'}]
    inference: null
  - id: c7
    claim: "A voice said, “Rise, Peter; kill and eat.” Peter said, “Not so, Lord! For I have never eaten anything common or unclean.”"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:13'}, {grade: OSB, ref: 'ACT.10:14'}]
    inference: null
  - id: c8
    claim: "A voice spoke again the second time, “What God has cleansed you must not call common.”"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:15'}]
    inference: null
  - id: c9
    claim: "This was done three times, and the object was taken up into heaven again."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:16'}]
    inference: null
  - id: c12
    claim: "Peter's rule that he has never eaten anything common or unclean is reversed by the voice: what God has cleansed you must not call common."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.10:14'}, {grade: OSB, ref: 'ACT.10:15'}]
    inference: "10:14 names the never-eaten common-or-unclean ranking; 10:15 forbids calling common what God has cleansed."
textDefects:
  []
projection:
  status: approved
  note: "Peter's rule that he has never eaten anything common or unclean is reversed by the voice: what God has cleansed you must not call common. Cornelius is a centurion of the Italian Regiment in Caesarea, a devout man who feared God with all his household, gave alms generously to the people, and prayed to God always (Acts 10:1–2). About the ninth hour of the day Cornelius saw clearly in a vision an angel of God coming in and saying, “Cornelius!”; when he observed him he was afraid and said, “What is it, lord?” (Acts 10:3–4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c12]
  threadIds: [invert]
  threadClaims:
    invert: [c12]
---

# Acts 10:1–16 — Symbolic Lens

**Span:** ACT.10:1–ACT.10:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: a Caesarean centurion’s angel-vision and dispatch of messengers, set beside Peter’s housetop trance and food-vision

**Actors and stated stakes:** Cornelius the centurion, an angel of God, Cornelius’s household, two household servants, a devout soldier, Peter, Simon the tanner, a voice, four-footed animals of the earth, wild beasts, creeping things, birds of the air

**Narrative or argumentative sequence:**

1. A centurion of the Italian Regiment in Caesarea, named Cornelius, is devout, fears God with all his household, gives alms generously to the people, and prays to God always.
2. about the ninth hour of the day he sees clearly in a vision an angel of God coming in and saying, Cornelius.
3. he observes him, is afraid, and asks, What is it, lord.
4. the speaker says his prayers and alms have come up for a memorial before God, and tells him to send men to Joppa for Simon whose surname is Peter, lodging with Simon a tanner whose house is by the sea, who will tell him what he must do.
5. the angel departs.
6. Cornelius calls two of his household servants and a devout soldier from those who waited on him continually, explains all these things, and sends them to Joppa.
7. the next day, as they journey and draw near the city, Peter goes up on the housetop to pray about the sixth hour.
8. he becomes very hungry and wants to eat.
9. while they make ready he falls into a trance.
10. he sees heaven opened and an object like great sheet bound at the four corners, descending to him and let down to the earth.
11. in it are all kinds of four-footed animals of the earth, wild beasts, creeping things, and birds of the air.
12. a voice says, Rise, Peter.
13. kill and eat.
14. Peter answers, Not so, Lord, for he has never eaten anything common or unclean.
15. a voice speaks again the second time, What God has cleansed you must not call common.
16. this is done three times.
17. the object is taken up into heaven again.

**Explicit norms and causes:** Cornelius fears God, gives alms, and prays always; the angel commands men sent to Joppa for Simon Peter at the tanner’s house by the sea, and says Peter will tell Cornelius what he must do; a voice commands, Rise, Peter; kill and eat; Peter names a rule of never eating anything common or unclean; a voice commands that what God has cleansed must not be called common

**Ending or unresolved state:** The vision-action is done three times and the object is taken up into heaven again; the messengers are still drawing near the city; the span does not show Peter meeting them, traveling to Caesarea, being told what Cornelius must do, or eating

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| An angel of God names Cornelius’s prayers and alms as a memorial and commands a sending for Peter; Cornelius sends household men to Joppa | bound / contain; law = prayers and alms have come up for a memorial before God; send to Joppa for Simon Peter | telos: The sending is for Simon Peter, who will tell Cornelius what he must do; boundedness: ninth hour in Caesarea; send men to Joppa; Simon Peter lodging with Simon the tanner by the sea; two household servants and a devout soldier; trajectory: ray; reference: undecided | ACT.10:1-ACT.10:8 |
| Heaven opens and a sheet bound at four corners, holding mixed animals, descends to Peter and is let down to the earth | descend / return; law = an object like great sheet bound at the four corners, let down to the earth | telos: undecided; boundedness: housetop; about the sixth hour; trance; sheet bound at the four corners; let down to the earth; trajectory: ray; reference: undecided | ACT.10:9-ACT.10:12 |
| A voice commands Peter to kill and eat; he refuses as never having eaten anything common or unclean | test; law = I have never eaten anything common or unclean | telos: The voice commands killing and eating; Peter answers by keeping the common-or-unclean rule; boundedness: the command Rise, Peter; kill and eat; Peter’s never-eaten common-or-unclean rule; trajectory: undecided; reference: undecided | ACT.10:13-ACT.10:14 |
| A voice forbids calling common what God has cleansed; the sequence is done three times and the object is taken up into heaven again | invert; law = What God has cleansed you must not call common | telos: What God has cleansed must not be called common; boundedness: the second speech; this was done three times; the object taken up into heaven again; trajectory: loop; reference: undecided | ACT.10:15-ACT.10:16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The Italian Regiment, the tanner’s trade, the sea-house, the ninth and sixth hours, and the count of three times are kept in military, craft, place, and calendar registers without an operator.
- **Counterevidence or residue:** Peter does not kill or eat, and he restates a never-eaten common-or-unclean rule, so the span never shows the food-boundary crossed.
- **Failed scale port:** Heaven’s word to Cornelius and heaven’s word to Peter both arrive at hours of prayer, but one dispatches messengers and the other commands eating, so the same relation is not shown at two scales.
- **What would falsify or revise the reading:** The reading would be revised if the stored English showed Peter eating from the sheet, named the animals as the men on the road, or closed without the object being taken up.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Cornelius is a centurion of the Italian Regiment in Caesarea, a devout man who feared God with all his household, gave alms generously to the people, and prayed to God always. | attested | ACT.10:1, ACT.10:2 | Direct |
| About the ninth hour of the day Cornelius saw clearly in a vision an angel of God coming in and saying, “Cornelius!”; when he observed him he was afraid and said, “What is it, lord?” | attested | ACT.10:3, ACT.10:4 | Direct |
| The speaker tells Cornelius that his prayers and alms have come up for a memorial before God, and to send men to Joppa for Simon whose surname is Peter, lodging with Simon a tanner whose house is by the sea, who will tell him what he must do. | attested | ACT.10:5, ACT.10:6 | Direct |
| When the angel had departed, Cornelius called two household servants and a devout soldier from those who waited on him continually, explained all these things, and sent them to Joppa. | attested | ACT.10:7, ACT.10:8 | Direct |
| The next day, as they drew near the city, Peter went up on the housetop to pray about the sixth hour, became very hungry and wanted to eat, and while they made ready fell into a trance. | attested | ACT.10:9, ACT.10:10 | Direct |
| Peter saw heaven opened and an object like great sheet bound at the four corners, descending to him and let down to the earth, with all kinds of four-footed animals of the earth, wild beasts, creeping things, and birds of the air in it. | attested | ACT.10:11, ACT.10:12 | Direct |
| A voice said, “Rise, Peter; kill and eat.” Peter said, “Not so, Lord! For I have never eaten anything common or unclean.” | attested | ACT.10:13, ACT.10:14 | Direct |
| A voice spoke again the second time, “What God has cleansed you must not call common.” | attested | ACT.10:15 | Direct |
| This was done three times, and the object was taken up into heaven again. | attested | ACT.10:16 | Direct |
| Peter's rule that he has never eaten anything common or unclean is reversed by the voice: what God has cleansed you must not call common. | derived | ACT.10:14, ACT.10:15 | 10:14 names the never-eaten common-or-unclean ranking; 10:15 forbids calling common what God has cleansed. |
