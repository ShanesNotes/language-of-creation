---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.6:1-2CO.6:10
citation: "2 Corinthians 6:1–10"
bookCode: 2CO
chapterIds: [2CO.6]
historicalArc:
  genre: "Epistle exhortation and apostolic self-commendation: a plea about receiving grace, then a catalogue of how the speakers commend themselves as ministers of God."
  actors: "We (workers together with Him; ministers of God), Him/God (who says the quoted line and gives grace, help, the Holy Spirit, and power), you (the addressees), unnamed sources of honor, dishonor, and reports"
  sequence: "Workers together with Him plead that the addressees not receive the grace of God in vain; He is quoted as having heard them in an acceptable time and helped them in the day of salvation, and the speakers declare that now is the accepted time and the day of salvation; they give no offense in anything so that their ministry may not be blamed; they commend themselves as ministers of God in much patience and in tribulations, needs, distresses, stripes, imprisonments, tumults, labors, sleeplessness, and fastings; they add purity, knowledge, longsuffering, kindness, the Holy Spirit, sincere love, the word of truth, the power of God, and the armor of righteousness on the right hand and on the left; they then pair honor with dishonor and evil report with good report, and they describe themselves as deceivers yet true, unknown yet well known, dying yet living, chastened yet not killed, sorrowful yet always rejoicing, poor yet making many rich, having nothing yet possessing all things."
  norms: "Do not receive the grace of God in vain; now is the accepted time and the day of salvation; give no offense in anything so that the ministry may not be blamed; commend as ministers of God; remain true."
  ending: "The catalogue closes on as having nothing, and yet possessing all things. Whether the addressees receive the grace of God in vain is not shown."
moves:
  - id: M1
    description: "plead with the addressees not to receive the grace of God in vain, and declare that now is the accepted time and the day of salvation"
    operator: bound-contain
    roles:
      formBearer: "the addressees' reception of the grace of God"
      formServer: "we, workers together with Him"
      formDissolver: "none named"
      law: "not to receive the grace of God in vain; now is the accepted time and the day of salvation"
    discriminators:
      telos: "that the addressees not receive the grace of God in vain; He has heard and helped in the day of salvation"
      boundedness: "the acceptable time and day of salvation named as now"
      trajectory: "undecided"
      reference: "workers together with Him share the work while remaining distinct from Him"
    witness: "2CO.6:1-2CO.6:2"
  - id: M2
    description: "give no offense so the ministry may not be blamed, and commend themselves as ministers of God in listed hardships and by virtues, the Holy Spirit, the word of truth, the power of God, and the armor of righteousness on both hands"
    operator: bound-contain
    roles:
      formBearer: "the ministry / ministers of God"
      formServer: "we who give no offense and commend ourselves"
      formDissolver: "none named"
      law: "give no offense so the ministry may not be blamed; armor of righteousness on the right hand and on the left"
    discriminators:
      telos: "that our ministry may not be blamed; we commend ourselves as ministers of God"
      boundedness: "the ministry as the office kept unblamed; armor of righteousness on the right hand and on the left"
      trajectory: "undecided"
      reference: "ministers of God, by the Holy Spirit and the power of God, without being named as God"
    witness: "2CO.6:3-2CO.6:7"
  - id: M3
    description: "undergo honor and dishonor, contrary reports, dying, chastening, sorrow, poverty, and having-nothing, while remaining true, well known, alive, not killed, rejoicing, making many rich, and possessing all things"
    operator: descend-return
    roles:
      formBearer: "we, the ministers who remain true and live"
      formServer: "none named"
      formDissolver: "none named"
      law: "yet true"
    discriminators:
      telos: "they live, are not killed, always rejoice, make many rich, and possess all things"
      boundedness: "undecided"
      trajectory: "undecided"
      reference: "as deceivers and yet true: the deceiver-name is not taken as their identity"
    witness: "2CO.6:8-2CO.6:10"
philology:
  - term: "acceptable time / accepted time; day of salvation"
    rootFamily: "The stored English repeats the quoted pair; acceptable in the citation becomes accepted in the now-declaration."
    grammaticalWork: "Behold and now apply the cited hearing and help to the present."
    translationGap: "Why acceptable becomes accepted is not explained in this English; no source-language check."
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the agents of the stripes and imprisonments, does not date the day of salvation, and does not show whether the addressees heed the plea."
  counterevidence: "The honor-dishonor and as-yet pairs are standing as epistle couplets, and imprisonments and fastings are appearing in a commendation list rather than as a test that discloses a heart."
  failedScalePort: "The worker-together-with-Him relation does not appear at a second civic or cosmic scale in this span."
  falsify: "The reading would need revising if the accepted time and the armor of righteousness are functioning only as slogans, or if dying and living are remaining paired contrasts without an entered lower state."
confidenceLedger:
  - id: c1
    claim: "Workers together with Him plead with the addressees not to receive the grace of God in vain."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:1'}]
    inference: null
  - id: c2
    claim: "He says, In an acceptable time I have heard you, and in the day of salvation I have helped you; the speakers then say, now is the accepted time, now is the day of salvation."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:2'}]
    inference: null
  - id: c3
    claim: "They give no offense in anything, that their ministry may not be blamed."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:3'}]
    inference: null
  - id: c4
    claim: "In all things they commend themselves as ministers of God in much patience, tribulations, needs, distresses, stripes, imprisonments, tumults, labors, sleeplessness, and fastings."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:4'}, {grade: OSB, ref: '2CO.6:5'}]
    inference: null
  - id: c5
    claim: "They commend by purity, knowledge, longsuffering, kindness, the Holy Spirit, sincere love, the word of truth, the power of God, and the armor of righteousness on the right hand and on the left."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:6'}, {grade: OSB, ref: '2CO.6:7'}]
    inference: null
  - id: c6
    claim: "They continue by honor and dishonor, by evil report and good report, as deceivers, and yet true."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:8'}]
    inference: null
  - id: c7
    claim: "They describe themselves as unknown and yet well known, as dying and behold they live, as chastened and yet not killed."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:9'}]
    inference: null
  - id: c8
    claim: "They describe themselves as sorrowful yet always rejoicing, as poor yet making many rich, as having nothing and yet possessing all things."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.6:10'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Workers together with Him plead with the addressees not to receive the grace of God in vain (2 Corinthians 6:1). He says, In an acceptable time I have heard you, and in the day of salvation I have helped you; the speakers then say, now is the accepted time, now is the day of salvation (2 Corinthians 6:2). They give no offense in anything, that their ministry may not be blamed (2 Corinthians 6:3). In all things they commend themselves as ministers of God in much patience, tribulations, needs, distresses, stripes, imprisonments, tumults, labors, sleeplessness, and fastings (2 Corinthians 6:4–5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 6:1–10 — Symbolic Lens

**Span:** 2CO.6:1–2CO.6:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistle exhortation and apostolic self-commendation: a plea about receiving grace, then a catalogue of how the speakers commend themselves as ministers of God.

**Actors and stated stakes:** We (workers together with Him; ministers of God), Him/God (who says the quoted line and gives grace, help, the Holy Spirit, and power), you (the addressees), unnamed sources of honor, dishonor, and reports

**Narrative or argumentative sequence:**

1. Workers together with Him plead that the addressees not receive the grace of God in vain.
2. He is quoted as having heard them in an acceptable time and helped them in the day of salvation, and the speakers declare that now is the accepted time and the day of salvation.
3. they give no offense in anything so that their ministry may not be blamed.
4. they commend themselves as ministers of God in much patience and in tribulations, needs, distresses, stripes, imprisonments, tumults, labors, sleeplessness, and fastings.
5. they add purity, knowledge, longsuffering, kindness, the Holy Spirit, sincere love, the word of truth, the power of God, and the armor of righteousness on the right hand and on the left.
6. they then pair honor with dishonor and evil report with good report, and they describe themselves as deceivers yet true, unknown yet well known, dying yet living, chastened yet not killed, sorrowful yet always rejoicing, poor yet making many rich, having nothing yet possessing all things.

**Explicit norms and causes:** Do not receive the grace of God in vain; now is the accepted time and the day of salvation; give no offense in anything so that the ministry may not be blamed; commend as ministers of God; remain true.

**Ending or unresolved state:** The catalogue closes on as having nothing, and yet possessing all things. Whether the addressees receive the grace of God in vain is not shown.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| plead with the addressees not to receive the grace of God in vain, and declare that now is the accepted time and the day of salvation | bound / contain; law = not to receive the grace of God in vain; now is the accepted time and the day of salvation | telos: that the addressees not receive the grace of God in vain; He has heard and helped in the day of salvation; boundedness: the acceptable time and day of salvation named as now; trajectory: undecided; reference: workers together with Him share the work while remaining distinct from Him | 2CO.6:1-2CO.6:2 |
| give no offense so the ministry may not be blamed, and commend themselves as ministers of God in listed hardships and by virtues, the Holy Spirit, the word of truth, the power of God, and the armor of righteousness on both hands | bound / contain; law = give no offense so the ministry may not be blamed; armor of righteousness on the right hand and on the left | telos: that our ministry may not be blamed; we commend ourselves as ministers of God; boundedness: the ministry as the office kept unblamed; armor of righteousness on the right hand and on the left; trajectory: undecided; reference: ministers of God, by the Holy Spirit and the power of God, without being named as God | 2CO.6:3-2CO.6:7 |
| undergo honor and dishonor, contrary reports, dying, chastening, sorrow, poverty, and having-nothing, while remaining true, well known, alive, not killed, rejoicing, making many rich, and possessing all things | descend / return; law = yet true | telos: they live, are not killed, always rejoice, make many rich, and possess all things; boundedness: undecided; trajectory: undecided; reference: as deceivers and yet true: the deceiver-name is not taken as their identity | 2CO.6:8-2CO.6:10 |

## Philology notes

- **Term or formula:** acceptable time / accepted time; day of salvation.
- **Root-family or textual relation:** The stored English repeats the quoted pair; acceptable in the citation becomes accepted in the now-declaration..
- **Grammatical work performed:** Behold and now apply the cited hearing and help to the present..
- **Translation gap and verification status:** Why acceptable becomes accepted is not explained in this English; no source-language check.; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not name the agents of the stripes and imprisonments, does not date the day of salvation, and does not show whether the addressees heed the plea.
- **Counterevidence or residue:** The honor-dishonor and as-yet pairs are standing as epistle couplets, and imprisonments and fastings are appearing in a commendation list rather than as a test that discloses a heart.
- **Failed scale port:** The worker-together-with-Him relation does not appear at a second civic or cosmic scale in this span.
- **What would falsify or revise the reading:** The reading would need revising if the accepted time and the armor of righteousness are functioning only as slogans, or if dying and living are remaining paired contrasts without an entered lower state.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Workers together with Him plead with the addressees not to receive the grace of God in vain. | attested | 2CO.6:1 | Direct |
| He says, In an acceptable time I have heard you, and in the day of salvation I have helped you; the speakers then say, now is the accepted time, now is the day of salvation. | attested | 2CO.6:2 | Direct |
| They give no offense in anything, that their ministry may not be blamed. | attested | 2CO.6:3 | Direct |
| In all things they commend themselves as ministers of God in much patience, tribulations, needs, distresses, stripes, imprisonments, tumults, labors, sleeplessness, and fastings. | attested | 2CO.6:4, 2CO.6:5 | Direct |
| They commend by purity, knowledge, longsuffering, kindness, the Holy Spirit, sincere love, the word of truth, the power of God, and the armor of righteousness on the right hand and on the left. | attested | 2CO.6:6, 2CO.6:7 | Direct |
| They continue by honor and dishonor, by evil report and good report, as deceivers, and yet true. | attested | 2CO.6:8 | Direct |
| They describe themselves as unknown and yet well known, as dying and behold they live, as chastened and yet not killed. | attested | 2CO.6:9 | Direct |
| They describe themselves as sorrowful yet always rejoicing, as poor yet making many rich, as having nothing and yet possessing all things. | attested | 2CO.6:10 | Direct |
