---
schemaId: loc.lens-readout.v1
pericopeId: EPH.1:16-EPH.1:23
citation: "Ephesians 1:16–23"
bookCode: EPH
chapterIds: [EPH.1]
historicalArc:
  genre: "apostolic letter-prayer: thanksgiving and a petition for knowledge, then a recital of what God already worked in Christ"
  actors: "the speaker (my prayers), the addressees (you), the God of our Lord Jesus Christ / the Father of glory, Lord Jesus Christ, us who believe, the saints, Christ, principality and power and might and dominion and every name that is named, the church"
  sequence: "the speaker does not cease giving thanks for the addressees and mentions them in his prayers; he asks that the God of our Lord Jesus Christ, the Father of glory, give them the spirit of wisdom and revelation in the knowledge of Him; he asks that the eyes of their understanding be enlightened so they may know the hope of His calling, the riches of the glory of His inheritance in the saints, and the exceeding greatness of His power toward those who believe; that power is according to the working of His mighty power which He worked in Christ when He raised Him from the dead and seated Him at His right hand in the heavenly places; that seating is far above all principality and power and might and dominion and every name that is named, not only in this age but also in that which is to come; He put all things under His feet and gave Him to be head over all things to the church; the church is His body, the fullness of Him who fills all in all"
  norms: "continual thanksgiving and prayer-mention; the petitioned gift is the spirit of wisdom and revelation in the knowledge of Him; they are to know the hope of His calling, the inheritance in the saints, and the power toward believers; that power is according to the working that raised and seated Christ; all things are put under His feet; He is given as head over all things to the church"
  ending: "the span closes by naming the church as His body and as the fullness of Him who fills all in all; it does not show the addressees receiving the spirit or answering, and it does not narrate any act of the church"
moves:
  - id: M1
    description: "thanks the addressees before God and asks that He give them the spirit of wisdom and revelation and enlighten their understanding so they may know His calling, inheritance, and power"
    operator: bound-contain
    roles:
      formBearer: "the addressees (eyes of your understanding)"
      formServer: "the Father of glory, asked to give the spirit of wisdom and revelation"
      formDissolver: "none named"
      law: "knowledge of Him; the hope of His calling"
    discriminators:
      telos: "that they may know the hope of His calling, the riches of the glory of His inheritance in the saints, and the exceeding greatness of His power toward those who believe"
      boundedness: "in the knowledge of Him; the request is made in the speaker's prayers"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EPH.1:16-EPH.1:19"
  - id: M2
    description: "works His mighty power in Christ by raising Him from the dead and seating Him at His right hand in the heavenly places far above every named power"
    operator: invert
    roles:
      formBearer: "Christ"
      formServer: "God who worked the power, raised Him, and seated Him"
      formDissolver: "none named"
      law: "the working of His mighty power; seating at His right hand"
    discriminators:
      telos: "the exceeding greatness of His power toward believers is shown in the raising of Christ from the dead and His seating far above all named powers"
      boundedness: "His right hand in the heavenly places; this age and that which is to come"
      trajectory: "ray"
      reference: "participation"
    witness: "EPH.1:20-EPH.1:21"
  - id: M3
    description: "puts all things under Christ's feet and gives Him as head over all things to the church, His body"
    operator: bound-contain
    roles:
      formBearer: "Christ"
      formServer: "the church, named as His body"
      formDissolver: "none named"
      law: "all things under His feet; head over all things to the church"
    discriminators:
      telos: "He is given to be head over all things to the church"
      boundedness: "under His feet; head over all things; the church as His body"
      trajectory: "undecided"
      reference: "participation"
    witness: "EPH.1:22-EPH.1:23"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Verse 16 opens mid-clause without naming the speaker or the addressees, and the span never shows them receiving the prayed-for spirit."
  counterevidence: "The closing line names the church as the fullness of Him who already fills all in all, which sits beside the under-feet limit and resists treating the church only as a closed vessel."
  failedScalePort: "Power toward believers is said to run according to the working in Christ, yet this span never shows the believers raised or seated, so that analogy does not enact a second-scale raising here."
  falsify: "The reading would have to change if the seating and headship were shown as temporary or contested, or if the church were shown absorbing the head rather than receiving Him."
confidenceLedger:
  - id: c1
    claim: "The speaker does not cease to give thanks for the addressees, making mention of them in his prayers."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:16'}]
    inference: null
  - id: c2
    claim: "He asks that the God of our Lord Jesus Christ, the Father of glory, give them the spirit of wisdom and revelation in the knowledge of Him, the eyes of their understanding being enlightened so they may know the hope of His calling, the riches of the glory of His inheritance in the saints, and the exceeding greatness of His power toward us who believe."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:17'}, {grade: OSB, ref: 'EPH.1:18'}, {grade: OSB, ref: 'EPH.1:19'}]
    inference: null
  - id: c3
    claim: "God worked His mighty power in Christ when He raised Him from the dead and seated Him at His right hand in the heavenly places."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:20'}]
    inference: null
  - id: c4
    claim: "That seating is far above all principality and power and might and dominion, and every name that is named, not only in this age but also in that which is to come."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:21'}]
    inference: null
  - id: c5
    claim: "He put all things under His feet and gave Him to be head over all things to the church."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:22'}]
    inference: null
  - id: c6
    claim: "The church is His body, the fullness of Him who fills all in all."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:23'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "He asks that the God of our Lord Jesus Christ, the Father of glory, give them the spirit of wisdom and revelation in the knowledge of Him, the eyes of their understanding being enlightened so they may know the hope of His calling, the riches of the glory of His inheritance in the saints, and the exceeding greatness of His power toward us who believe (Ephesians 1:17–19). He put all things under His feet and gave Him to be head over all things to the church (Ephesians 1:22). The church is His body, the fullness of Him who fills all in all (Ephesians 1:23)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Ephesians 1:16–23 — Symbolic Lens

**Span:** EPH.1:16–EPH.1:23  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic letter-prayer: thanksgiving and a petition for knowledge, then a recital of what God already worked in Christ

**Actors and stated stakes:** the speaker (my prayers), the addressees (you), the God of our Lord Jesus Christ / the Father of glory, Lord Jesus Christ, us who believe, the saints, Christ, principality and power and might and dominion and every name that is named, the church

**Narrative or argumentative sequence:**

1. the speaker does not cease giving thanks for the addressees and mentions them in his prayers.
2. he asks that the God of our Lord Jesus Christ, the Father of glory, give them the spirit of wisdom and revelation in the knowledge of Him.
3. he asks that the eyes of their understanding be enlightened so they may know the hope of His calling, the riches of the glory of His inheritance in the saints, and the exceeding greatness of His power toward those who believe.
4. that power is according to the working of His mighty power which He worked in Christ when He raised Him from the dead and seated Him at His right hand in the heavenly places.
5. that seating is far above all principality and power and might and dominion and every name that is named, not only in this age but also in that which is to come.
6. He put all things under His feet and gave Him to be head over all things to the church.
7. the church is His body, the fullness of Him who fills all in all.

**Explicit norms and causes:** continual thanksgiving and prayer-mention; the petitioned gift is the spirit of wisdom and revelation in the knowledge of Him; they are to know the hope of His calling, the inheritance in the saints, and the power toward believers; that power is according to the working that raised and seated Christ; all things are put under His feet; He is given as head over all things to the church

**Ending or unresolved state:** the span closes by naming the church as His body and as the fullness of Him who fills all in all; it does not show the addressees receiving the spirit or answering, and it does not narrate any act of the church

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| thanks the addressees before God and asks that He give them the spirit of wisdom and revelation and enlighten their understanding so they may know His calling, inheritance, and power | bound / contain; law = knowledge of Him; the hope of His calling | telos: that they may know the hope of His calling, the riches of the glory of His inheritance in the saints, and the exceeding greatness of His power toward those who believe; boundedness: in the knowledge of Him; the request is made in the speaker's prayers; trajectory: undecided; reference: undecided | EPH.1:16-EPH.1:19 |
| works His mighty power in Christ by raising Him from the dead and seating Him at His right hand in the heavenly places far above every named power | invert; law = the working of His mighty power; seating at His right hand | telos: the exceeding greatness of His power toward believers is shown in the raising of Christ from the dead and His seating far above all named powers; boundedness: His right hand in the heavenly places; this age and that which is to come; trajectory: ray; reference: participation | EPH.1:20-EPH.1:21 |
| puts all things under Christ's feet and gives Him as head over all things to the church, His body | bound / contain; law = all things under His feet; head over all things to the church | telos: He is given to be head over all things to the church; boundedness: under His feet; head over all things; the church as His body; trajectory: undecided; reference: participation | EPH.1:22-EPH.1:23 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Verse 16 opens mid-clause without naming the speaker or the addressees, and the span never shows them receiving the prayed-for spirit.
- **Counterevidence or residue:** The closing line names the church as the fullness of Him who already fills all in all, which sits beside the under-feet limit and resists treating the church only as a closed vessel.
- **Failed scale port:** Power toward believers is said to run according to the working in Christ, yet this span never shows the believers raised or seated, so that analogy does not enact a second-scale raising here.
- **What would falsify or revise the reading:** The reading would have to change if the seating and headship were shown as temporary or contested, or if the church were shown absorbing the head rather than receiving Him.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker does not cease to give thanks for the addressees, making mention of them in his prayers. | attested | EPH.1:16 | Direct |
| He asks that the God of our Lord Jesus Christ, the Father of glory, give them the spirit of wisdom and revelation in the knowledge of Him, the eyes of their understanding being enlightened so they may know the hope of His calling, the riches of the glory of His inheritance in the saints, and the exceeding greatness of His power toward us who believe. | attested | EPH.1:17, EPH.1:18, EPH.1:19 | Direct |
| God worked His mighty power in Christ when He raised Him from the dead and seated Him at His right hand in the heavenly places. | attested | EPH.1:20 | Direct |
| That seating is far above all principality and power and might and dominion, and every name that is named, not only in this age but also in that which is to come. | attested | EPH.1:21 | Direct |
| He put all things under His feet and gave Him to be head over all things to the church. | attested | EPH.1:22 | Direct |
| The church is His body, the fullness of Him who fills all in all. | attested | EPH.1:23 | Direct |
