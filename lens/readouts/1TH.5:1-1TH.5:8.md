---
schemaId: loc.lens-readout.v1
pericopeId: 1TH.5:1-1TH.5:8
citation: "1 Thessalonians 5:1–8"
bookCode: 1TH
chapterIds: [1TH.5]
historicalArc:
  genre: "epistle exhortation on the day of the Lord’s coming and on remaining awake and sober"
  actors: "the writer; the brethren (you, we); they who say ‘Peace and safety!’; others who sleep and get drunk; the day of the Lord"
  sequence: "the writer tells the brethren they have no need that he write concerning the times and the seasons; they themselves know perfectly that the day of the Lord comes as a thief in the night; when they say ‘Peace and safety!’ sudden destruction comes upon them as labor pains upon a pregnant woman, and they shall not escape; the brethren are not in darkness, so that this Day should overtake them as a thief; they are all sons of light and sons of the day, and we are not of the night nor of darkness; therefore they are not to sleep as others do, but to watch and be sober; those who sleep sleep at night, and those who get drunk are drunk at night; those who are of the day are to be sober, putting on the breastplate of faith and love and, as a helmet, the hope of salvation"
  norms: "they have no need that he write concerning the times and the seasons; the day of the Lord comes as a thief in the night; those who say peace and safety shall not escape sudden destruction; the brethren are not in darkness; they are sons of light and sons of the day, not of the night nor of darkness; let us not sleep as others do, but watch and be sober; let us who are of the day be sober, putting on the breastplate of faith and love and as a helmet the hope of salvation"
  ending: "the span closes by telling those of the day to be sober and to put on the breastplate and helmet; it does not show the Day arriving, the destruction falling, or the armor in use"
moves:
  - id: M1
    description: "comes upon those who say ‘Peace and safety!’ with sudden destruction they shall not escape"
    operator: invert
    roles:
      formBearer: "they who say, ‘Peace and safety!’"
      formServer: "none named"
      formDissolver: "none named"
      law: "the day of the Lord so comes as a thief in the night; they shall not escape"
    discriminators:
      telos: "sudden destruction comes upon them, and they shall not escape"
      boundedness: "times and the seasons; the day of the Lord coming as a thief in the night"
      trajectory: "ray"
      reference: "undecided"
    witness: "1TH.5:2-1TH.5:3"
  - id: M2
    description: "places the brethren outside darkness as sons of light and of the day so this Day should not overtake them as a thief"
    operator: bound-contain
    roles:
      formBearer: "the brethren"
      formServer: "none named"
      formDissolver: "none named"
      law: "you are not in darkness, so that this Day should overtake you as a thief; you are all sons of light and sons of the day"
    discriminators:
      telos: "this Day should not overtake the brethren as a thief"
      boundedness: "not in darkness; sons of light and sons of the day"
      trajectory: "undecided"
      reference: "participation"
    witness: "1TH.5:4-1TH.5:5"
  - id: M3
    description: "tells them not to sleep as others do but to watch and be sober, because sleep and drunkenness belong to night"
    operator: bound-contain
    roles:
      formBearer: "us (who are not to sleep as others do)"
      formServer: "none named"
      formDissolver: "none named"
      law: "let us not sleep, as others do, but let us watch and be sober"
    discriminators:
      telos: "watch and be sober rather than sleep as others do"
      boundedness: "night as the time of sleep and drunkenness; the command to watch and be sober"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TH.5:6-1TH.5:7"
  - id: M4
    description: "tells those of the day to be sober, putting on the breastplate of faith and love and as a helmet the hope of salvation"
    operator: bound-contain
    roles:
      formBearer: "us who are of the day"
      formServer: "none named"
      formDissolver: "none named"
      law: "let us who are of the day be sober, putting on the breastplate of faith and love, and as a helmet the hope of salvation"
    discriminators:
      telos: "be sober, with the hope of salvation named as the helmet"
      boundedness: "commanded covering of breastplate and helmet; of the day"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TH.5:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names times and the seasons as a subject but never lists those times or shows the Day arriving."
  counterevidence: "The brethren already know the thief-manner perfectly, so the thief comparison does not arrive as a new disclosure to them."
  failedScalePort: "Night as the thief’s hour and night as the hour of sleep and drunkenness share an image and do not display one relation at two scales."
  falsify: "If the brethren were shown overtaken as a thief, or if those who said peace escaped, the identity-limit and the inescapable-destruction claims would need revision."
confidenceLedger:
  - id: c1
    claim: "The brethren have no need that the writer should write to them concerning the times and the seasons."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.5:1'}]
    inference: null
  - id: c2
    claim: "They themselves know perfectly that the day of the Lord so comes as a thief in the night."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.5:2'}]
    inference: null
  - id: c3
    claim: "When they say ‘Peace and safety!’ sudden destruction comes upon them as labor pains upon a pregnant woman, and they shall not escape."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.5:3'}]
    inference: null
  - id: c4
    claim: "The brethren are not in darkness, so that this Day should overtake them as a thief."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.5:4'}]
    inference: null
  - id: c5
    claim: "They are all sons of light and sons of the day; we are not of the night nor of darkness."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.5:5'}]
    inference: null
  - id: c6
    claim: "They are told not to sleep as others do, but to watch and be sober."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.5:6'}]
    inference: null
  - id: c7
    claim: "Those who sleep, sleep at night, and those who get drunk are drunk at night."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.5:7'}]
    inference: null
  - id: c8
    claim: "Those of the day are told to be sober, putting on the breastplate of faith and love, and as a helmet the hope of salvation."
    rating: attested
    evidence: [{grade: OSB, ref: '1TH.5:8'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The brethren have no need that the writer should write to them concerning the times and the seasons (1 Thessalonians 5:1). They themselves know perfectly that the day of the Lord so comes as a thief in the night (1 Thessalonians 5:2). When they say ‘Peace and safety!’ sudden destruction comes upon them as labor pains upon a pregnant woman, and they shall not escape (1 Thessalonians 5:3). The brethren are not in darkness, so that this Day should overtake them as a thief (1 Thessalonians 5:4). They are told not to sleep as others do, but to watch and be sober (1 Thessalonians 5:6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 1 Thessalonians 5:1–8 — Symbolic Lens

**Span:** 1TH.5:1–1TH.5:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation on the day of the Lord’s coming and on remaining awake and sober

**Actors and stated stakes:** the writer; the brethren (you, we); they who say ‘Peace and safety!’; others who sleep and get drunk; the day of the Lord

**Narrative or argumentative sequence:**

1. the writer tells the brethren they have no need that he write concerning the times and the seasons.
2. they themselves know perfectly that the day of the Lord comes as a thief in the night.
3. when they say ‘Peace and safety!’ sudden destruction comes upon them as labor pains upon a pregnant woman, and they shall not escape.
4. the brethren are not in darkness, so that this Day should overtake them as a thief.
5. they are all sons of light and sons of the day, and we are not of the night nor of darkness.
6. therefore they are not to sleep as others do, but to watch and be sober.
7. those who sleep sleep at night, and those who get drunk are drunk at night.
8. those who are of the day are to be sober, putting on the breastplate of faith and love and, as a helmet, the hope of salvation.

**Explicit norms and causes:** they have no need that he write concerning the times and the seasons; the day of the Lord comes as a thief in the night; those who say peace and safety shall not escape sudden destruction; the brethren are not in darkness; they are sons of light and sons of the day, not of the night nor of darkness; let us not sleep as others do, but watch and be sober; let us who are of the day be sober, putting on the breastplate of faith and love and as a helmet the hope of salvation

**Ending or unresolved state:** the span closes by telling those of the day to be sober and to put on the breastplate and helmet; it does not show the Day arriving, the destruction falling, or the armor in use

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| comes upon those who say ‘Peace and safety!’ with sudden destruction they shall not escape | invert; law = the day of the Lord so comes as a thief in the night; they shall not escape | telos: sudden destruction comes upon them, and they shall not escape; boundedness: times and the seasons; the day of the Lord coming as a thief in the night; trajectory: ray; reference: undecided | 1TH.5:2-1TH.5:3 |
| places the brethren outside darkness as sons of light and of the day so this Day should not overtake them as a thief | bound / contain; law = you are not in darkness, so that this Day should overtake you as a thief; you are all sons of light and sons of the day | telos: this Day should not overtake the brethren as a thief; boundedness: not in darkness; sons of light and sons of the day; trajectory: undecided; reference: participation | 1TH.5:4-1TH.5:5 |
| tells them not to sleep as others do but to watch and be sober, because sleep and drunkenness belong to night | bound / contain; law = let us not sleep, as others do, but let us watch and be sober | telos: watch and be sober rather than sleep as others do; boundedness: night as the time of sleep and drunkenness; the command to watch and be sober; trajectory: undecided; reference: undecided | 1TH.5:6-1TH.5:7 |
| tells those of the day to be sober, putting on the breastplate of faith and love and as a helmet the hope of salvation | bound / contain; law = let us who are of the day be sober, putting on the breastplate of faith and love, and as a helmet the hope of salvation | telos: be sober, with the hope of salvation named as the helmet; boundedness: commanded covering of breastplate and helmet; of the day; trajectory: undecided; reference: undecided | 1TH.5:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names times and the seasons as a subject but never lists those times or shows the Day arriving.
- **Counterevidence or residue:** The brethren already know the thief-manner perfectly, so the thief comparison does not arrive as a new disclosure to them.
- **Failed scale port:** Night as the thief’s hour and night as the hour of sleep and drunkenness share an image and do not display one relation at two scales.
- **What would falsify or revise the reading:** If the brethren were shown overtaken as a thief, or if those who said peace escaped, the identity-limit and the inescapable-destruction claims would need revision.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The brethren have no need that the writer should write to them concerning the times and the seasons. | attested | 1TH.5:1 | Direct |
| They themselves know perfectly that the day of the Lord so comes as a thief in the night. | attested | 1TH.5:2 | Direct |
| When they say ‘Peace and safety!’ sudden destruction comes upon them as labor pains upon a pregnant woman, and they shall not escape. | attested | 1TH.5:3 | Direct |
| The brethren are not in darkness, so that this Day should overtake them as a thief. | attested | 1TH.5:4 | Direct |
| They are all sons of light and sons of the day; we are not of the night nor of darkness. | attested | 1TH.5:5 | Direct |
| They are told not to sleep as others do, but to watch and be sober. | attested | 1TH.5:6 | Direct |
| Those who sleep, sleep at night, and those who get drunk are drunk at night. | attested | 1TH.5:7 | Direct |
| Those of the day are told to be sober, putting on the breastplate of faith and love, and as a helmet the hope of salvation. | attested | 1TH.5:8 | Direct |
