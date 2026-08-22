---
schemaId: loc.lens-readout.v1
pericopeId: 2TI.3:10-2TI.3:15
citation: "2 Timothy 3:10–15"
bookCode: 2TI
chapterIds: [2TI.3]
historicalArc:
  genre: "epistle exhortation: a speaker reminds the addressee of having followed the speaker's teaching and sufferings, then commands continuance in what was learned"
  actors: "the speaker (I), the addressee (you), the Lord, all who desire to live godly in Christ Jesus, evil men and impostors, those from whom the addressee learned"
  sequence: "the addressee has carefully followed the speaker's doctrine, manner of life, purpose, faith, longsuffering, love, and perseverance; the following also includes persecutions and afflictions that happened to the speaker at Antioch, at Iconium, at Lystra; the speaker endured those persecutions, and the Lord delivered him out of them all; all who desire to live godly in Christ Jesus will suffer persecution; evil men and impostors will grow worse and worse, deceiving and being deceived; the addressee must continue in the things learned and been assured of, knowing from whom they were learned; from childhood the addressee has known the Holy Scriptures, which are able to make him wise for salvation through faith which is in Christ Jesus"
  norms: "the addressee must continue in the things learned and been assured of; the Holy Scriptures are able to make him wise for salvation through faith which is in Christ Jesus; all who desire to live godly in Christ Jesus will suffer persecution"
  ending: "the span closes on the Holy Scriptures' ability to make the addressee wise for salvation through faith which is in Christ Jesus; it does not show the addressee continuing, any halt to the impostors' worsening, or a further deliverance"
moves:
  - id: M1
    description: "follow the speaker's doctrine, manner of life, persecutions, and afflictions"
    operator: bound-contain
    roles:
      formBearer: "the speaker's doctrine and manner of life"
      formServer: "the addressee, carefully following"
      formDissolver: "none named"
      law: "the speaker's doctrine, manner of life, purpose, faith, longsuffering, love, and perseverance"
    discriminators:
      telos: "the addressee has carefully followed the named teaching and life"
      boundedness: "the listed doctrine, manner of life, purpose, faith, longsuffering, love, perseverance, persecutions, and afflictions"
      trajectory: "undecided"
      reference: "participation: the addressee follows the speaker's doctrine without becoming the speaker"
    witness: "2TI.3:10-2TI.3:11"
  - id: M2
    description: "endure persecutions at Antioch, Iconium, and Lystra, and be delivered out of them all by the Lord"
    operator: descend-return
    roles:
      formBearer: "the speaker, to whom the persecutions happened"
      formServer: "the Lord, delivering"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "out of them all the Lord delivered the speaker"
      boundedness: "the named places Antioch, Iconium, and Lystra, and the whole set of those persecutions"
      trajectory: "loop"
      reference: "undecided"
    witness: "2TI.3:11"
  - id: M3
    description: "continue in the things learned and assured of, with the childhood Holy Scriptures able to make wise for salvation"
    operator: bound-contain
    roles:
      formBearer: "the addressee, whose continuance in the learned things is commanded"
      formServer: "those from whom the addressee learned, and the Holy Scriptures"
      formDissolver: "none named"
      law: "the things learned and been assured of; faith which is in Christ Jesus"
    discriminators:
      telos: "the Holy Scriptures are able to make the addressee wise for salvation through faith which is in Christ Jesus"
      boundedness: "the things learned and been assured of; from whom they were learned; from childhood; the Holy Scriptures; faith which is in Christ Jesus"
      trajectory: "undecided"
      reference: "participation: the Scriptures make wise through faith which is in Christ Jesus without replacing that faith"
    witness: "2TI.3:14-2TI.3:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span leaves unnamed the people from whom the addressee learned and does not narrate what happened at Antioch, Iconium, and Lystra."
  counterevidence: "All who desire to live godly in Christ Jesus will suffer persecution, yet that sentence does not deliver them as the Lord delivered the speaker."
  failedScalePort: "Deliverance out of all persecutions stays with the speaker and does not return for all who desire to live godly in Christ Jesus."
  falsify: "A showing that the addressee left the learned things, or that the Holy Scriptures failed to make wise for salvation, would revise the continuance reading."
confidenceLedger:
  - id: c1
    claim: "The addressee has carefully followed the speaker's doctrine, manner of life, purpose, faith, longsuffering, love, and perseverance."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.3:10'}]
    inference: null
  - id: c2
    claim: "Persecutions and afflictions happened to the speaker at Antioch, at Iconium, and at Lystra, and he endured those persecutions."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.3:11'}]
    inference: null
  - id: c3
    claim: "Out of them all the Lord delivered the speaker."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.3:11'}]
    inference: null
  - id: c4
    claim: "All who desire to live godly in Christ Jesus will suffer persecution."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.3:12'}]
    inference: null
  - id: c5
    claim: "Evil men and impostors will grow worse and worse, deceiving and being deceived."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.3:13'}]
    inference: null
  - id: c6
    claim: "The addressee must continue in the things which he has learned and been assured of, knowing from whom he has learned them."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.3:14'}]
    inference: null
  - id: c7
    claim: "From childhood the addressee has known the Holy Scriptures, which are able to make him wise for salvation through faith which is in Christ Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.3:15'}]
    inference: null
textDefects:
  - ref: 2TI.3:11
    kind: mash
    note: "hyphen glues a clause boundary in 'Lystra-what'"
projection:
  status: approved
  note: "The addressee has carefully followed the speaker's doctrine, manner of life, purpose, faith, longsuffering, love, and perseverance (2 Timothy 3:10). Persecutions and afflictions happened to the speaker at Antioch, at Iconium, and at Lystra, and he endured those persecutions (2 Timothy 3:11). Out of them all the Lord delivered the speaker (2 Timothy 3:11). All who desire to live godly in Christ Jesus will suffer persecution (2 Timothy 3:12). Evil men and impostors will grow worse and worse, deceiving and being deceived (2 Timothy 3:13)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 2 Timothy 3:10–15 — Symbolic Lens

**Span:** 2TI.3:10–2TI.3:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation: a speaker reminds the addressee of having followed the speaker's teaching and sufferings, then commands continuance in what was learned

**Actors and stated stakes:** the speaker (I), the addressee (you), the Lord, all who desire to live godly in Christ Jesus, evil men and impostors, those from whom the addressee learned

**Narrative or argumentative sequence:**

1. the addressee has carefully followed the speaker's doctrine, manner of life, purpose, faith, longsuffering, love, and perseverance.
2. the following also includes persecutions and afflictions that happened to the speaker at Antioch, at Iconium, at Lystra.
3. the speaker endured those persecutions, and the Lord delivered him out of them all.
4. all who desire to live godly in Christ Jesus will suffer persecution.
5. evil men and impostors will grow worse and worse, deceiving and being deceived.
6. the addressee must continue in the things learned and been assured of, knowing from whom they were learned.
7. from childhood the addressee has known the Holy Scriptures, which are able to make him wise for salvation through faith which is in Christ Jesus.

**Explicit norms and causes:** the addressee must continue in the things learned and been assured of; the Holy Scriptures are able to make him wise for salvation through faith which is in Christ Jesus; all who desire to live godly in Christ Jesus will suffer persecution

**Ending or unresolved state:** the span closes on the Holy Scriptures' ability to make the addressee wise for salvation through faith which is in Christ Jesus; it does not show the addressee continuing, any halt to the impostors' worsening, or a further deliverance

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| follow the speaker's doctrine, manner of life, persecutions, and afflictions | bound / contain; law = the speaker's doctrine, manner of life, purpose, faith, longsuffering, love, and perseverance | telos: the addressee has carefully followed the named teaching and life; boundedness: the listed doctrine, manner of life, purpose, faith, longsuffering, love, perseverance, persecutions, and afflictions; trajectory: undecided; reference: participation: the addressee follows the speaker's doctrine without becoming the speaker | 2TI.3:10-2TI.3:11 |
| endure persecutions at Antioch, Iconium, and Lystra, and be delivered out of them all by the Lord | descend / return; law = none named | telos: out of them all the Lord delivered the speaker; boundedness: the named places Antioch, Iconium, and Lystra, and the whole set of those persecutions; trajectory: loop; reference: undecided | 2TI.3:11 |
| continue in the things learned and assured of, with the childhood Holy Scriptures able to make wise for salvation | bound / contain; law = the things learned and been assured of; faith which is in Christ Jesus | telos: the Holy Scriptures are able to make the addressee wise for salvation through faith which is in Christ Jesus; boundedness: the things learned and been assured of; from whom they were learned; from childhood; the Holy Scriptures; faith which is in Christ Jesus; trajectory: undecided; reference: participation: the Scriptures make wise through faith which is in Christ Jesus without replacing that faith | 2TI.3:14-2TI.3:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span leaves unnamed the people from whom the addressee learned and does not narrate what happened at Antioch, Iconium, and Lystra.
- **Counterevidence or residue:** All who desire to live godly in Christ Jesus will suffer persecution, yet that sentence does not deliver them as the Lord delivered the speaker.
- **Failed scale port:** Deliverance out of all persecutions stays with the speaker and does not return for all who desire to live godly in Christ Jesus.
- **What would falsify or revise the reading:** A showing that the addressee left the learned things, or that the Holy Scriptures failed to make wise for salvation, would revise the continuance reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressee has carefully followed the speaker's doctrine, manner of life, purpose, faith, longsuffering, love, and perseverance. | attested | 2TI.3:10 | Direct |
| Persecutions and afflictions happened to the speaker at Antioch, at Iconium, and at Lystra, and he endured those persecutions. | attested | 2TI.3:11 | Direct |
| Out of them all the Lord delivered the speaker. | attested | 2TI.3:11 | Direct |
| All who desire to live godly in Christ Jesus will suffer persecution. | attested | 2TI.3:12 | Direct |
| Evil men and impostors will grow worse and worse, deceiving and being deceived. | attested | 2TI.3:13 | Direct |
| The addressee must continue in the things which he has learned and been assured of, knowing from whom he has learned them. | attested | 2TI.3:14 | Direct |
| From childhood the addressee has known the Holy Scriptures, which are able to make him wise for salvation through faith which is in Christ Jesus. | attested | 2TI.3:15 | Direct |
