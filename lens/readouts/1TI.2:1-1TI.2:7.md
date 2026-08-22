---
schemaId: loc.lens-readout.v1
pericopeId: 1TI.2:1-1TI.2:7
citation: "1 Timothy 2:1–7"
bookCode: 1TI
chapterIds: [1TI.2]
historicalArc:
  genre: "Pastoral epistle exhortation: a command to pray for all people and rulers, then a warrant in God's saving desire, the one Mediator, and the speaker's appointment."
  actors: "the speaker (I), we who would lead a quiet life, all men, kings and all who are in authority, God our Savior, the Man Christ Jesus, the Gentiles"
  sequence: "The speaker exhorts first of all that supplications, prayers, intercessions, and giving of thanks be made for all men; those prayers are to be made for kings and all who are in authority, so that we may lead a quiet and peaceable life in all godliness and reverence; he says this is good and acceptable in the sight of God our Savior; that God desires all men to be saved and to come to the knowledge of the truth; he states there is one God and one Mediator between God and men, the Man Christ Jesus; that Man gave Himself a ransom for all, to be testified in due time; for this the speaker was appointed a preacher and an apostle and a teacher of the Gentiles in faith and truth, saying he is speaking the truth in Christ and not lying."
  norms: "Supplications, prayers, intercessions, and giving of thanks are to be made for all men, including kings and all who are in authority, so that we may lead a quiet and peaceable life in all godliness and reverence; this is good and acceptable in the sight of God our Savior; God desires all men to be saved and to come to the knowledge of the truth; there is one God and one Mediator between God and men; the ransom is for all and is to be testified in due time; the speaker speaks the truth in Christ and is not lying."
  ending: "The span closes on the speaker's appointment as preacher, apostle, and teacher of the Gentiles in faith and truth, with a denial that he is lying. It does not show the prayers being offered, kings answering, anyone being saved, or the Gentiles being taught."
moves:
  - id: M1
    description: "exhort that supplications, prayers, intercessions, and giving of thanks be made for all men and for kings and those in authority, and call this good before God the Savior who desires all men to be saved and to know the truth"
    operator: bound-contain
    roles:
      formBearer: "we who would lead a quiet and peaceable life in all godliness and reverence"
      formServer: "those who would make the four prayers for all men and for kings and all in authority"
      formDissolver: "none named"
      law: "supplications, prayers, intercessions, and giving of thanks are to be made for all men, for kings and all who are in authority; this is good and acceptable in the sight of God our Savior"
    discriminators:
      telos: "that we may lead a quiet and peaceable life in all godliness and reverence; God our Savior desires all men to be saved and to come to the knowledge of the truth"
      boundedness: "the named prayer-field is all men, including kings and all who are in authority; the purpose is a quiet and peaceable life in godliness and reverence"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.2:1-1TI.2:4"
  - id: M2
    description: "name one God and one Mediator between God and men, the Man Christ Jesus, who gave Himself a ransom for all to be testified in due time"
    operator: bound-contain
    roles:
      formBearer: "men, as the pole named with God in the Mediator's between"
      formServer: "the Man Christ Jesus, one Mediator, who gave Himself a ransom for all"
      formDissolver: "none named"
      law: "there is one God and one Mediator between God and men; the ransom is for all, to be testified in due time"
    discriminators:
      telos: "He gave Himself a ransom for all, to be testified in due time"
      boundedness: "one God, one Mediator; the office stands between God and men; testimony is timed to due time"
      trajectory: "undecided"
      reference: "participation; the Mediator is named between God and men, and as a Man, so the two poles stay distinct"
    witness: "1TI.2:5-1TI.2:6"
  - id: M3
    description: "claim appointment as preacher, apostle, and teacher of the Gentiles in faith and truth, speaking the truth in Christ and not lying"
    operator: bound-contain
    roles:
      formBearer: "the Gentiles named as those taught in faith and truth"
      formServer: "the speaker appointed preacher, apostle, and teacher"
      formDissolver: "none named"
      law: "appointment as preacher and apostle and teacher of the Gentiles in faith and truth; speaking the truth in Christ and not lying"
    discriminators:
      telos: "teacher of the Gentiles in faith and truth, for the testimony of the ransom"
      boundedness: "appointed offices of preacher, apostle, and teacher; the hearers are the Gentiles; speech is the truth in Christ and not lying"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.2:7"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show the prayers being offered, kings answering, anyone being saved, or the Gentiles being taught."
  counterevidence: "The quiet and peaceable life is named only as a purpose of prayer, not as a vessel still shown holding at the close, and God our Savior remains a different named party from the Man who is Mediator."
  failedScalePort: "Civic prayer for kings and the ransom for all share the word all without showing the same relation at two scales in this span."
  falsify: "A text that forbade prayer for kings, named many mediators, or limited the ransom to some men would revise the inclusive-field reading."
confidenceLedger:
  - id: c1
    claim: "The speaker exhorts first of all that supplications, prayers, intercessions, and giving of thanks be made for all men."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:1'}]
    inference: null
  - id: c2
    claim: "Those prayers are to be made for kings and all who are in authority, that we may lead a quiet and peaceable life in all godliness and reverence."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:2'}]
    inference: null
  - id: c3
    claim: "This is good and acceptable in the sight of God our Savior, who desires all men to be saved and to come to the knowledge of the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:3'}, {grade: OSB, ref: '1TI.2:4'}]
    inference: null
  - id: c4
    claim: "There is one God and one Mediator between God and men, the Man Christ Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:5'}]
    inference: null
  - id: c5
    claim: "Christ Jesus gave Himself a ransom for all, to be testified in due time."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:6'}]
    inference: null
  - id: c6
    claim: "For this the speaker was appointed a preacher and an apostle and a teacher of the Gentiles in faith and truth, speaking the truth in Christ and not lying."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:7'}]
    inference: null
textDefects:
  - ref: 1TI.2:7
    kind: mash
    note: "apostle-I and lying-a hyphen-glue the parenthetical into the clause"
projection:
  status: approved
  note: "The speaker exhorts first of all that supplications, prayers, intercessions, and giving of thanks be made for all men (1 Timothy 2:1). Those prayers are to be made for kings and all who are in authority, that we may lead a quiet and peaceable life in all godliness and reverence (1 Timothy 2:2). This is good and acceptable in the sight of God our Savior, who desires all men to be saved and to come to the knowledge of the truth (1 Timothy 2:3–4). There is one God and one Mediator between God and men, the Man Christ Jesus (1 Timothy 2:5)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# 1 Timothy 2:1–7 — Symbolic Lens

**Span:** 1TI.2:1–1TI.2:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pastoral epistle exhortation: a command to pray for all people and rulers, then a warrant in God's saving desire, the one Mediator, and the speaker's appointment.

**Actors and stated stakes:** the speaker (I), we who would lead a quiet life, all men, kings and all who are in authority, God our Savior, the Man Christ Jesus, the Gentiles

**Narrative or argumentative sequence:**

1. The speaker exhorts first of all that supplications, prayers, intercessions, and giving of thanks be made for all men.
2. those prayers are to be made for kings and all who are in authority, so that we may lead a quiet and peaceable life in all godliness and reverence.
3. he says this is good and acceptable in the sight of God our Savior.
4. that God desires all men to be saved and to come to the knowledge of the truth.
5. he states there is one God and one Mediator between God and men, the Man Christ Jesus.
6. that Man gave Himself a ransom for all, to be testified in due time.
7. for this the speaker was appointed a preacher and an apostle and a teacher of the Gentiles in faith and truth, saying he is speaking the truth in Christ and not lying.

**Explicit norms and causes:** Supplications, prayers, intercessions, and giving of thanks are to be made for all men, including kings and all who are in authority, so that we may lead a quiet and peaceable life in all godliness and reverence; this is good and acceptable in the sight of God our Savior; God desires all men to be saved and to come to the knowledge of the truth; there is one God and one Mediator between God and men; the ransom is for all and is to be testified in due time; the speaker speaks the truth in Christ and is not lying.

**Ending or unresolved state:** The span closes on the speaker's appointment as preacher, apostle, and teacher of the Gentiles in faith and truth, with a denial that he is lying. It does not show the prayers being offered, kings answering, anyone being saved, or the Gentiles being taught.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| exhort that supplications, prayers, intercessions, and giving of thanks be made for all men and for kings and those in authority, and call this good before God the Savior who desires all men to be saved and to know the truth | bound / contain; law = supplications, prayers, intercessions, and giving of thanks are to be made for all men, for kings and all who are in authority; this is good and acceptable in the sight of God our Savior | telos: that we may lead a quiet and peaceable life in all godliness and reverence; God our Savior desires all men to be saved and to come to the knowledge of the truth; boundedness: the named prayer-field is all men, including kings and all who are in authority; the purpose is a quiet and peaceable life in godliness and reverence; trajectory: undecided; reference: undecided | 1TI.2:1-1TI.2:4 |
| name one God and one Mediator between God and men, the Man Christ Jesus, who gave Himself a ransom for all to be testified in due time | bound / contain; law = there is one God and one Mediator between God and men; the ransom is for all, to be testified in due time | telos: He gave Himself a ransom for all, to be testified in due time; boundedness: one God, one Mediator; the office stands between God and men; testimony is timed to due time; trajectory: undecided; reference: participation; the Mediator is named between God and men, and as a Man, so the two poles stay distinct | 1TI.2:5-1TI.2:6 |
| claim appointment as preacher, apostle, and teacher of the Gentiles in faith and truth, speaking the truth in Christ and not lying | bound / contain; law = appointment as preacher and apostle and teacher of the Gentiles in faith and truth; speaking the truth in Christ and not lying | telos: teacher of the Gentiles in faith and truth, for the testimony of the ransom; boundedness: appointed offices of preacher, apostle, and teacher; the hearers are the Gentiles; speech is the truth in Christ and not lying; trajectory: undecided; reference: undecided | 1TI.2:7 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show the prayers being offered, kings answering, anyone being saved, or the Gentiles being taught.
- **Counterevidence or residue:** The quiet and peaceable life is named only as a purpose of prayer, not as a vessel still shown holding at the close, and God our Savior remains a different named party from the Man who is Mediator.
- **Failed scale port:** Civic prayer for kings and the ransom for all share the word all without showing the same relation at two scales in this span.
- **What would falsify or revise the reading:** A text that forbade prayer for kings, named many mediators, or limited the ransom to some men would revise the inclusive-field reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker exhorts first of all that supplications, prayers, intercessions, and giving of thanks be made for all men. | attested | 1TI.2:1 | Direct |
| Those prayers are to be made for kings and all who are in authority, that we may lead a quiet and peaceable life in all godliness and reverence. | attested | 1TI.2:2 | Direct |
| This is good and acceptable in the sight of God our Savior, who desires all men to be saved and to come to the knowledge of the truth. | attested | 1TI.2:3, 1TI.2:4 | Direct |
| There is one God and one Mediator between God and men, the Man Christ Jesus. | attested | 1TI.2:5 | Direct |
| Christ Jesus gave Himself a ransom for all, to be testified in due time. | attested | 1TI.2:6 | Direct |
| For this the speaker was appointed a preacher and an apostle and a teacher of the Gentiles in faith and truth, speaking the truth in Christ and not lying. | attested | 1TI.2:7 | Direct |
