---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.11:31-2CO.12:9
citation: "2 Corinthians 11:31–12:9"
bookCode: 2CO
chapterIds: [2CO.11, 2CO.12]
historicalArc:
  genre: "First-person epistolary testimony: an oath, a flight anecdote, a vision report, and a refused petition."
  actors: "the speaker, the God and Father of the Lord Jesus Christ, the governor under Aretas the king, the garrison, a man in Christ, the Lord, a messenger of Satan, Christ"
  sequence: "The speaker swears that the God and Father of the Lord Jesus Christ, who is blessed forever, knows he is not lying; in Damascus the governor under Aretas guarded the city of the Damascenes with a garrison, desiring to arrest him; he was let down in a basket through a window in the wall and escaped from the governor's hands; he says it is not profitable to boast and will come to visions and revelations of the Lord; he knows a man in Christ who fourteen years ago was caught up to the third heaven, whether in the body or out of the body he does not know, God knows; he knows such a man was caught up into Paradise and heard inexpressible words which it is not lawful for a man to utter; of such a one he will boast, yet of himself he will not boast except in his infirmities; though he might desire to boast he will not be a fool and will speak the truth, but he refrains lest anyone think of him above what he sees him to be or hears from him; lest he be exalted above measure by the abundance of the revelations, a thorn in the flesh was given to him, a messenger of Satan to buffet him, lest he be exalted above measure; he pleaded with the Lord three times that it might depart from him; the Lord said His grace is sufficient and His strength is made perfect in weakness; therefore the speaker will rather boast in his infirmities, that the power of Christ may rest upon him."
  norms: "God knows the speaker is not lying; boasting is not profitable; inexpressible words are not lawful for a man to utter; the speaker will not be a fool and will speak the truth; no one should think of him above what is seen or heard; he must not be exalted above measure; the Lord's grace is sufficient; the Lord's strength is made perfect in weakness."
  ending: "The Lord answers the three pleadings by declaring grace sufficient and strength perfected in weakness; the speaker will boast in infirmities so that Christ's power may rest on him. The span does not show the thorn departing, the inexpressible words being spoken, or an explicit naming of the man in Christ as the speaker."
moves:
  - id: M1
    description: "The speaker is let down in a basket through a window in the guarded city wall and escapes arrest."
    operator: transgress
    roles:
      formBearer: "the speaker"
      formServer: "none named"
      formDissolver: "none named"
      law: "the governor's garrison-arrest of the city of the Damascenes"
    discriminators:
      telos: "escaped from his hands"
      boundedness: "Damascus, the wall, the window, and the garrison; that guard is crossed"
      trajectory: "ray"
      reference: "undecided"
    witness: "2CO.11:32-2CO.11:33"
  - id: M2
    description: "A man in Christ is caught up to the third heaven and Paradise and hears inexpressible words it is not lawful to utter."
    operator: bound-contain
    roles:
      formBearer: "the inexpressible words"
      formServer: "none named"
      formDissolver: "none named"
      law: "it is not lawful for a man to utter them"
    discriminators:
      telos: "keep the heard words unuttered"
      boundedness: "the prohibition on utterance; third heaven and Paradise as named places"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.12:2-2CO.12:4"
  - id: M3
    description: "A thorn in the flesh, a messenger of Satan, is given to buffet the speaker lest he be exalted above measure."
    operator: bound-contain
    roles:
      formBearer: "the speaker liable to exaltation"
      formServer: "the thorn given in the flesh"
      formDissolver: "none named"
      law: "not exalted above measure"
    discriminators:
      telos: "lest I be exalted above measure by the abundance of the revelations"
      boundedness: "the flesh; above measure; the thorn is not shown removed"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.12:7"
  - id: M4
    description: "The speaker pleads three times that the thorn depart; the Lord locates sufficient grace and perfected strength in weakness, and the speaker will boast in infirmities that Christ's power may rest on him."
    operator: invert
    roles:
      formBearer: "the speaker in infirmities"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "My grace is sufficient; My strength is made perfect in weakness"
    discriminators:
      telos: "that the power of Christ may rest upon me"
      boundedness: "the Lord's saying after three pleadings; grace declared sufficient; the thorn is not shown departing"
      trajectory: "undecided"
      reference: "participation: Christ's power rests upon the speaker while the infirmities remain his"
    witness: "2CO.12:8-2CO.12:9"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span is silent on who lowered the basket and on the fourteen years between the catching-up and this letter."
  counterevidence: "The speaker is distinguishing such a one from myself even as 12:7 is tying the abundance of the revelations to the same I."
  failedScalePort: "The letting-down through a wall is not mapping onto the catching-up as the same relation, because the vision names no garrison, window, or escape."
  falsify: "Hearing the Paradise words uttered, or seeing the thorn depart, would revise the kept-speech-bound and remaining-weakness reading."
confidenceLedger:
  - id: c1
    claim: "The God and Father of the Lord Jesus Christ, who is blessed forever, knows that the speaker is not lying."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.11:31'}]
    inference: null
  - id: c2
    claim: "In Damascus the governor under Aretas the king was guarding the city of the Damascenes with a garrison, desiring to arrest the speaker."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.11:32'}]
    inference: null
  - id: c3
    claim: "The speaker was let down in a basket through a window in the wall and escaped from the governor's hands."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.11:33'}]
    inference: null
  - id: c4
    claim: "The speaker knows a man in Christ who was caught up to the third heaven; whether in the body or out of the body the speaker does not know, God knows."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:2'}]
    inference: null
  - id: c5
    claim: "That man was caught up into Paradise and heard inexpressible words which it is not lawful for a man to utter."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:4'}]
    inference: null
  - id: c6
    claim: "Of such a one the speaker will boast; yet of himself he will not boast, except in his infirmities."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:5'}]
    inference: null
  - id: c7
    claim: "He refrains lest anyone should think of him above what he sees him to be or hears from him."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:6'}]
    inference: null
  - id: c8
    claim: "A thorn in the flesh, a messenger of Satan to buffet him, was given lest he be exalted above measure by the abundance of the revelations."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:7'}]
    inference: null
  - id: c9
    claim: "Concerning this thing he pleaded with the Lord three times that it might depart from him."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:8'}]
    inference: null
  - id: c10
    claim: "The Lord said, My grace is sufficient for you, for My strength is made perfect in weakness."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:9'}]
    inference: null
  - id: c11
    claim: "Therefore the speaker will rather boast in his infirmities, that the power of Christ may rest upon him."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.12:9'}]
    inference: null
textDefects:
  - ref: 2CO.12:2
    kind: mash
    note: "hyphen glues a clause boundary (ago-whether; knows-such)"
  - ref: 2CO.12:3
    kind: mash
    note: "hyphen glues a clause boundary (man-whether) and trails after knows-"
projection:
  status: approved
  note: "The Lord said, My grace is sufficient for you, for My strength is made perfect in weakness. The God and Father of the Lord Jesus Christ, who is blessed forever, knows that the speaker is not lying (2 Corinthians 11:31). In Damascus the governor under Aretas the king was guarding the city of the Damascenes with a garrison, desiring to arrest the speaker (2 Corinthians 11:32). The speaker was let down in a basket through a window in the wall and escaped from the governor's hands (2 Corinthians 11:33)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: [invert]
  threadClaims:
    invert: [c10]
---

# 2 Corinthians 11:31–12:9 — Symbolic Lens

**Span:** 2CO.11:31–2CO.12:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** First-person epistolary testimony: an oath, a flight anecdote, a vision report, and a refused petition.

**Actors and stated stakes:** the speaker, the God and Father of the Lord Jesus Christ, the governor under Aretas the king, the garrison, a man in Christ, the Lord, a messenger of Satan, Christ

**Narrative or argumentative sequence:**

1. The speaker swears that the God and Father of the Lord Jesus Christ, who is blessed forever, knows he is not lying.
2. in Damascus the governor under Aretas guarded the city of the Damascenes with a garrison, desiring to arrest him.
3. he was let down in a basket through a window in the wall and escaped from the governor's hands.
4. he says it is not profitable to boast and will come to visions and revelations of the Lord.
5. he knows a man in Christ who fourteen years ago was caught up to the third heaven, whether in the body or out of the body he does not know, God knows.
6. he knows such a man was caught up into Paradise and heard inexpressible words which it is not lawful for a man to utter.
7. of such a one he will boast, yet of himself he will not boast except in his infirmities.
8. though he might desire to boast he will not be a fool and will speak the truth, but he refrains lest anyone think of him above what he sees him to be or hears from him.
9. lest he be exalted above measure by the abundance of the revelations, a thorn in the flesh was given to him, a messenger of Satan to buffet him, lest he be exalted above measure.
10. he pleaded with the Lord three times that it might depart from him.
11. the Lord said His grace is sufficient and His strength is made perfect in weakness.
12. therefore the speaker will rather boast in his infirmities, that the power of Christ may rest upon him.

**Explicit norms and causes:** God knows the speaker is not lying; boasting is not profitable; inexpressible words are not lawful for a man to utter; the speaker will not be a fool and will speak the truth; no one should think of him above what is seen or heard; he must not be exalted above measure; the Lord's grace is sufficient; the Lord's strength is made perfect in weakness.

**Ending or unresolved state:** The Lord answers the three pleadings by declaring grace sufficient and strength perfected in weakness; the speaker will boast in infirmities so that Christ's power may rest on him. The span does not show the thorn departing, the inexpressible words being spoken, or an explicit naming of the man in Christ as the speaker.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| The speaker is let down in a basket through a window in the guarded city wall and escapes arrest. | transgress; law = the governor's garrison-arrest of the city of the Damascenes | telos: escaped from his hands; boundedness: Damascus, the wall, the window, and the garrison; that guard is crossed; trajectory: ray; reference: undecided | 2CO.11:32-2CO.11:33 |
| A man in Christ is caught up to the third heaven and Paradise and hears inexpressible words it is not lawful to utter. | bound / contain; law = it is not lawful for a man to utter them | telos: keep the heard words unuttered; boundedness: the prohibition on utterance; third heaven and Paradise as named places; trajectory: undecided; reference: undecided | 2CO.12:2-2CO.12:4 |
| A thorn in the flesh, a messenger of Satan, is given to buffet the speaker lest he be exalted above measure. | bound / contain; law = not exalted above measure | telos: lest I be exalted above measure by the abundance of the revelations; boundedness: the flesh; above measure; the thorn is not shown removed; trajectory: undecided; reference: undecided | 2CO.12:7 |
| The speaker pleads three times that the thorn depart; the Lord locates sufficient grace and perfected strength in weakness, and the speaker will boast in infirmities that Christ's power may rest on him. | invert; law = My grace is sufficient; My strength is made perfect in weakness | telos: that the power of Christ may rest upon me; boundedness: the Lord's saying after three pleadings; grace declared sufficient; the thorn is not shown departing; trajectory: undecided; reference: participation: Christ's power rests upon the speaker while the infirmities remain his | 2CO.12:8-2CO.12:9 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span is silent on who lowered the basket and on the fourteen years between the catching-up and this letter.
- **Counterevidence or residue:** The speaker is distinguishing such a one from myself even as 12:7 is tying the abundance of the revelations to the same I.
- **Failed scale port:** The letting-down through a wall is not mapping onto the catching-up as the same relation, because the vision names no garrison, window, or escape.
- **What would falsify or revise the reading:** Hearing the Paradise words uttered, or seeing the thorn depart, would revise the kept-speech-bound and remaining-weakness reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The God and Father of the Lord Jesus Christ, who is blessed forever, knows that the speaker is not lying. | attested | 2CO.11:31 | Direct |
| In Damascus the governor under Aretas the king was guarding the city of the Damascenes with a garrison, desiring to arrest the speaker. | attested | 2CO.11:32 | Direct |
| The speaker was let down in a basket through a window in the wall and escaped from the governor's hands. | attested | 2CO.11:33 | Direct |
| The speaker knows a man in Christ who was caught up to the third heaven; whether in the body or out of the body the speaker does not know, God knows. | attested | 2CO.12:2 | Direct |
| That man was caught up into Paradise and heard inexpressible words which it is not lawful for a man to utter. | attested | 2CO.12:4 | Direct |
| Of such a one the speaker will boast; yet of himself he will not boast, except in his infirmities. | attested | 2CO.12:5 | Direct |
| He refrains lest anyone should think of him above what he sees him to be or hears from him. | attested | 2CO.12:6 | Direct |
| A thorn in the flesh, a messenger of Satan to buffet him, was given lest he be exalted above measure by the abundance of the revelations. | attested | 2CO.12:7 | Direct |
| Concerning this thing he pleaded with the Lord three times that it might depart from him. | attested | 2CO.12:8 | Direct |
| The Lord said, My grace is sufficient for you, for My strength is made perfect in weakness. | attested | 2CO.12:9 | Direct |
| Therefore the speaker will rather boast in his infirmities, that the power of Christ may rest upon him. | attested | 2CO.12:9 | Direct |
