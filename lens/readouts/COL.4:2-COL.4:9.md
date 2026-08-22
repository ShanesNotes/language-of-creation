---
schemaId: loc.lens-readout.v1
pericopeId: COL.4:2-COL.4:9
citation: "Colossians 4:2–9"
bookCode: COL
chapterIds: [COL.4]
historicalArc:
  genre: "epistle close: prayer and speech commands, then notice of two messengers"
  actors: "the addressees, the writer, God, the writer's companions, Tychicus, Onesimus, those who are outside"
  sequence: "the addressees are told to continue earnestly in prayer, being vigilant in it with thanksgiving; they are to pray also for the writer and his companions that God would open a door for the word, to speak the mystery of Christ, for which the writer is also in chains; the aim is that he may make it manifest as he ought to speak; they are told to walk in wisdom toward those who are outside, redeeming the time; their speech is always to be with grace, seasoned with salt, so they may know how they ought to answer each one; Tychicus, a beloved brother, faithful minister, and fellow servant in the Lord, will tell all the news about the writer; the writer sends him for this purpose, that he may know their circumstances and comfort their hearts; Onesimus, a faithful and beloved brother who is one of them, goes with him; they will make known all things happening here"
  norms: "continue earnestly in prayer, being vigilant in it with thanksgiving; pray also for us that God would open a door for the word; make the mystery manifest as I ought to speak; walk in wisdom toward those who are outside; redeem the time; let speech always be with grace, seasoned with salt; know how you ought to answer each one; Tychicus is sent for this very purpose"
  ending: "the span closes with Tychicus and Onesimus to make known all things happening here; it does not show the door opened, the mystery spoken, the addressees walking or answering, or the messengers arriving and comforting"
moves:
  - id: M1
    description: "direct continued vigilant thanksgiving prayer, including petition that God open a door for the word so the chained writer may make the mystery of Christ manifest as he ought to speak"
    operator: bound-contain
    roles:
      formBearer: "the mystery of Christ, to be spoken and made manifest"
      formServer: "the addressees at prayer"
      formDissolver: "none named"
      law: "continue earnestly in prayer, being vigilant in it with thanksgiving; make it manifest as I ought to speak"
    discriminators:
      telos: "that God would open a door for the word, to speak the mystery of Christ, and that the writer may make it manifest as he ought to speak"
      boundedness: "command to continue and keep prayer; the writer remains in chains; the requested opening is a door for the word, not shown as given"
      trajectory: "undecided"
      reference: "participation: the writer is to speak and make manifest the mystery of Christ without the wording equating speaker and mystery"
    witness: "COL.4:2-COL.4:4"
  - id: M2
    description: "command a wisdom-walk toward those outside, redeeming the time, and speech always with grace, seasoned with salt, so they know how they ought to answer each one"
    operator: bound-contain
    roles:
      formBearer: "the addressees' walk and speech"
      formServer: "the addressees"
      formDissolver: "none named"
      law: "walk in wisdom toward those who are outside; redeem the time; let speech always be with grace, seasoned with salt; know how you ought to answer each one"
    discriminators:
      telos: "that you may know how you ought to answer each one"
      boundedness: "those who are outside names a group-boundary; speech is to stay with grace and salt; time is to be redeemed"
      trajectory: "undecided"
      reference: "undecided"
    witness: "COL.4:5-COL.4:6"
  - id: M3
    description: "send Tychicus with Onesimus to tell the news, know the addressees' circumstances, comfort their hearts, and make known all things happening here"
    operator: bound-contain
    roles:
      formBearer: "the addressees' hearts and knowledge of the writer's circumstances"
      formServer: "Tychicus and Onesimus"
      formDissolver: "none named"
      law: "I am sending him to you for this very purpose, that he may know your circumstances and comfort your hearts; they will make known all things which are happening here"
    discriminators:
      telos: "that he may know your circumstances and comfort your hearts, and that they make known all things happening here"
      boundedness: "the sending is for this very purpose; Onesimus is named as one of you"
      trajectory: "undecided"
      reference: "participation: Tychicus and Onesimus report news and circumstances while remaining named persons distinct from the events they make known"
    witness: "COL.4:7-COL.4:9"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Petition, paraenesis, and messenger-dispatch have no native operator here, so each move is kept under bound-contain because prayer is continued, speech is seasoned, and the sending is purpose-limited."
  counterevidence: "The writer is still in chains and the door for the word is only requested, which blocks any claim that this span already opens access or returns him from imprisonment."
  failedScalePort: "The doubled ought of the writer's speaking and the addressees' answering does not port one relation across scales, because one is manifestation of a mystery under chains and the other is seasoned reply to those outside."
  falsify: "A shown opening of the door, a release from chains, or the messengers' arrival and completed comfort would revise this reading of unfulfilled petition plus deputy report."
confidenceLedger:
  - id: c1
    claim: "The addressees are told to continue earnestly in prayer, being vigilant in it with thanksgiving."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:2'}]
    inference: null
  - id: c2
    claim: "They are to pray also that God would open a door for the word, to speak the mystery of Christ, for which the writer is also in chains."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:3'}]
    inference: null
  - id: c3
    claim: "The writer asks that he may make it manifest, as he ought to speak."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:4'}]
    inference: null
  - id: c4
    claim: "The addressees are told to walk in wisdom toward those who are outside, redeeming the time."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:5'}]
    inference: null
  - id: c5
    claim: "Their speech is always to be with grace, seasoned with salt, that they may know how they ought to answer each one."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:6'}]
    inference: null
  - id: c6
    claim: "Tychicus, a beloved brother, faithful minister, and fellow servant in the Lord, will tell all the news about the writer."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:7'}]
    inference: null
  - id: c7
    claim: "The writer is sending Tychicus for this very purpose, that he may know their circumstances and comfort their hearts."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:8'}]
    inference: null
  - id: c8
    claim: "Onesimus, a faithful and beloved brother who is one of them, goes with Tychicus; they will make known all things happening here."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:9'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The addressees are told to continue earnestly in prayer, being vigilant in it with thanksgiving (Colossians 4:2). They are to pray also that God would open a door for the word, to speak the mystery of Christ, for which the writer is also in chains (Colossians 4:3). The writer asks that he may make it manifest, as he ought to speak (Colossians 4:4). The addressees are told to walk in wisdom toward those who are outside, redeeming the time (Colossians 4:5). Their speech is always to be with grace, seasoned with salt, that they may know how they ought to answer each one (Colossians 4:6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Colossians 4:2–9 — Symbolic Lens

**Span:** COL.4:2–COL.4:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle close: prayer and speech commands, then notice of two messengers

**Actors and stated stakes:** the addressees, the writer, God, the writer's companions, Tychicus, Onesimus, those who are outside

**Narrative or argumentative sequence:**

1. the addressees are told to continue earnestly in prayer, being vigilant in it with thanksgiving.
2. they are to pray also for the writer and his companions that God would open a door for the word, to speak the mystery of Christ, for which the writer is also in chains.
3. the aim is that he may make it manifest as he ought to speak.
4. they are told to walk in wisdom toward those who are outside, redeeming the time.
5. their speech is always to be with grace, seasoned with salt, so they may know how they ought to answer each one.
6. Tychicus, a beloved brother, faithful minister, and fellow servant in the Lord, will tell all the news about the writer.
7. the writer sends him for this purpose, that he may know their circumstances and comfort their hearts.
8. Onesimus, a faithful and beloved brother who is one of them, goes with him.
9. they will make known all things happening here.

**Explicit norms and causes:** continue earnestly in prayer, being vigilant in it with thanksgiving; pray also for us that God would open a door for the word; make the mystery manifest as I ought to speak; walk in wisdom toward those who are outside; redeem the time; let speech always be with grace, seasoned with salt; know how you ought to answer each one; Tychicus is sent for this very purpose

**Ending or unresolved state:** the span closes with Tychicus and Onesimus to make known all things happening here; it does not show the door opened, the mystery spoken, the addressees walking or answering, or the messengers arriving and comforting

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| direct continued vigilant thanksgiving prayer, including petition that God open a door for the word so the chained writer may make the mystery of Christ manifest as he ought to speak | bound / contain; law = continue earnestly in prayer, being vigilant in it with thanksgiving; make it manifest as I ought to speak | telos: that God would open a door for the word, to speak the mystery of Christ, and that the writer may make it manifest as he ought to speak; boundedness: command to continue and keep prayer; the writer remains in chains; the requested opening is a door for the word, not shown as given; trajectory: undecided; reference: participation: the writer is to speak and make manifest the mystery of Christ without the wording equating speaker and mystery | COL.4:2-COL.4:4 |
| command a wisdom-walk toward those outside, redeeming the time, and speech always with grace, seasoned with salt, so they know how they ought to answer each one | bound / contain; law = walk in wisdom toward those who are outside; redeem the time; let speech always be with grace, seasoned with salt; know how you ought to answer each one | telos: that you may know how you ought to answer each one; boundedness: those who are outside names a group-boundary; speech is to stay with grace and salt; time is to be redeemed; trajectory: undecided; reference: undecided | COL.4:5-COL.4:6 |
| send Tychicus with Onesimus to tell the news, know the addressees' circumstances, comfort their hearts, and make known all things happening here | bound / contain; law = I am sending him to you for this very purpose, that he may know your circumstances and comfort your hearts; they will make known all things which are happening here | telos: that he may know your circumstances and comfort your hearts, and that they make known all things happening here; boundedness: the sending is for this very purpose; Onesimus is named as one of you; trajectory: undecided; reference: participation: Tychicus and Onesimus report news and circumstances while remaining named persons distinct from the events they make known | COL.4:7-COL.4:9 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Petition, paraenesis, and messenger-dispatch have no native operator here, so each move is kept under bound-contain because prayer is continued, speech is seasoned, and the sending is purpose-limited.
- **Counterevidence or residue:** The writer is still in chains and the door for the word is only requested, which blocks any claim that this span already opens access or returns him from imprisonment.
- **Failed scale port:** The doubled ought of the writer's speaking and the addressees' answering does not port one relation across scales, because one is manifestation of a mystery under chains and the other is seasoned reply to those outside.
- **What would falsify or revise the reading:** A shown opening of the door, a release from chains, or the messengers' arrival and completed comfort would revise this reading of unfulfilled petition plus deputy report.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees are told to continue earnestly in prayer, being vigilant in it with thanksgiving. | attested | COL.4:2 | Direct |
| They are to pray also that God would open a door for the word, to speak the mystery of Christ, for which the writer is also in chains. | attested | COL.4:3 | Direct |
| The writer asks that he may make it manifest, as he ought to speak. | attested | COL.4:4 | Direct |
| The addressees are told to walk in wisdom toward those who are outside, redeeming the time. | attested | COL.4:5 | Direct |
| Their speech is always to be with grace, seasoned with salt, that they may know how they ought to answer each one. | attested | COL.4:6 | Direct |
| Tychicus, a beloved brother, faithful minister, and fellow servant in the Lord, will tell all the news about the writer. | attested | COL.4:7 | Direct |
| The writer is sending Tychicus for this very purpose, that he may know their circumstances and comfort their hearts. | attested | COL.4:8 | Direct |
| Onesimus, a faithful and beloved brother who is one of them, goes with Tychicus; they will make known all things happening here. | attested | COL.4:9 | Direct |
