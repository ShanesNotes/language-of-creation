---
schemaId: loc.lens-readout.v1
pericopeId: ACT.3:19-ACT.3:26
citation: "Acts 3:19–26"
bookCode: ACT
chapterIds: [ACT.3]
historicalArc:
  genre: "hortatory speech in Acts, citing Moses, the prophets, and Abraham's covenant"
  actors: "unnamed speaker, addressed hearers, the Lord, Jesus Christ, God, Moses, the fathers, all His holy prophets, Samuel and those who follow, Abraham, all the families of the earth, His Servant Jesus"
  sequence: "the speaker tells the hearers to repent and be converted so their sins may be blotted out; times of refreshing may come from the presence of the Lord; He may send Jesus Christ, who was preached to them before; heaven must receive him until the times of restoration of all things, which God has spoken by the mouth of all His holy prophets since the world began; Moses said to the fathers that the LORD their God will raise up a Prophet like Moses from their brethren, and they shall hear him in all things, whatever He says; every soul who will not hear that Prophet shall be utterly destroyed from among the people; all the prophets from Samuel and those who follow have also foretold these days; the hearers are sons of the prophets and of the covenant God made with the fathers; God said to Abraham that in his seed all the families of the earth shall be blessed; to the hearers first, God, having raised up His Servant Jesus, sent Him to bless them by turning every one from their iniquities"
  norms: "Repent and be converted; hear that Prophet in all things, whatever He says; every soul who will not hear that Prophet shall be utterly destroyed from among the people; the covenant word to Abraham that in his seed all the families of the earth shall be blessed; the Servant is sent to turn each from iniquities"
  ending: "The span closes with God's past sending of His raised Servant Jesus to the hearers first, to bless them by turning each from iniquities; it does not show sins blotted out, times of refreshing arrived, the future sending of Jesus completed, or the restoration of all things as having come"
moves:
  - id: M1
    description: "Command hearers to repent and be converted so their sins may be blotted out, times of refreshing may come from the Lord's presence, and He may send the previously preached Jesus Christ"
    operator: descend-return
    roles:
      formBearer: "the addressed hearers"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "Repent therefore and be converted"
    discriminators:
      telos: "that sins may be blotted out, times of refreshing may come from the presence of the Lord, and He may send Jesus Christ"
      boundedness: "the command to repent and be converted conditions blotting, refreshing, and sending; no vessel is named"
      trajectory: "undecided"
      reference: "participation — refreshing comes from the presence of the Lord, who remains source and sender of the preached Jesus"
    witness: "ACT.3:19-ACT.3:20"
  - id: M2
    description: "Require heaven to receive the preached Christ until the times of restoration of all things God has spoken by the prophets"
    operator: bound-contain
    roles:
      formBearer: "Jesus Christ"
      formServer: "none named"
      formDissolver: "none named"
      law: "heaven must receive him until the times of restoration of all things"
    discriminators:
      telos: "keep him received in heaven until the times of restoration of all things spoken by the prophets"
      boundedness: "heaven as the receiving place; until the times of restoration of all things"
      trajectory: "undecided"
      reference: "participation — heaven receives the same Jesus who was preached to them before"
    witness: "ACT.3:20-ACT.3:21"
  - id: M3
    description: "Cite Moses that the LORD will raise a Prophet like him from their brethren, whom they shall hear in all things or be utterly destroyed from among the people"
    operator: bound-contain
    roles:
      formBearer: "the people"
      formServer: "the Prophet like Moses"
      formDissolver: "none named"
      law: "Him you shall hear in all things; every soul who will not hear that Prophet shall be utterly destroyed from among the people"
    discriminators:
      telos: "hear the Prophet in all things; the non-hearer is utterly destroyed from among the people"
      boundedness: "from among the people; in all things, whatever He says to you"
      trajectory: "undecided"
      reference: "participation — a Prophet like Moses from their brethren, likeness with distinction"
    witness: "ACT.3:22-ACT.3:23"
  - id: M4
    description: "Name the hearers sons of the prophets and of the covenant, and state that God has raised His Servant Jesus and sent Him first to bless them by turning each from iniquities"
    operator: descend-return
    roles:
      formBearer: "the addressed sons of the prophets and of the covenant"
      formServer: "His Servant Jesus"
      formDissolver: "none named"
      law: "the covenant which God made with our fathers, saying to Abraham, And in your seed all the families of the earth shall be blessed"
    discriminators:
      telos: "bless the hearers, turning every one from iniquities; in Abraham's seed all the families of the earth shall be blessed"
      boundedness: "to you first; sons of the prophets and of the covenant"
      trajectory: "undecided"
      reference: "participation — sons of the prophets and of the covenant; Abraham's seed blesses the families of the earth without erasing the fathers"
    witness: "ACT.3:24-ACT.3:26"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the speaker and leaves the calendar of the times of refreshing and of restoration unspoken."
  counterevidence: "Verse 26 already has God sending the raised Servant while verse 21 still requires heaven to receive him until restoration, so the speech holds two sendings without ranking them."
  failedScalePort: "Blotting each hearer's sins and restoring all things share refreshment language, but the span does not show the same relation at two scales."
  falsify: "Naming someone other than Jesus as Moses' Prophet, or showing the heaven-receiving already ended without restoration of all things, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "The hearers are told to repent and be converted, that their sins may be blotted out, so that times of refreshing may come from the presence of the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:19'}]
    inference: null
  - id: c2
    claim: "He may send Jesus Christ, who was preached to them before."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:20'}]
    inference: null
  - id: c3
    claim: "Heaven must receive him until the times of restoration of all things, which God has spoken by the mouth of all His holy prophets since the world began."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:21'}]
    inference: null
  - id: c4
    claim: "Moses said to the fathers, the LORD their God will raise up a Prophet like Moses from their brethren, and they shall hear him in all things, whatever He says to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:22'}]
    inference: null
  - id: c5
    claim: "Every soul who will not hear that Prophet shall be utterly destroyed from among the people."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:23'}]
    inference: null
  - id: c6
    claim: "All the prophets, from Samuel and those who follow, as many as have spoken, have also foretold these days."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:24'}]
    inference: null
  - id: c7
    claim: "The hearers are sons of the prophets and of the covenant God made with the fathers, saying to Abraham, 'And in your seed all the families of the earth shall be blessed.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:25'}]
    inference: null
  - id: c8
    claim: "To the hearers first, God, having raised up His Servant Jesus, sent Him to bless them, in turning away every one of them from their iniquities."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.3:26'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The hearers are told to repent and be converted, that their sins may be blotted out, so that times of refreshing may come from the presence of the Lord (Acts 3:19). He may send Jesus Christ, who was preached to them before (Acts 3:20). Heaven must receive him until the times of restoration of all things, which God has spoken by the mouth of all His holy prophets since the world began (Acts 3:21). Moses said to the fathers, the LORD their God will raise up a Prophet like Moses from their brethren, and they shall hear him in all things, whatever He says to them (Acts 3:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Acts 3:19–26 — Symbolic Lens

**Span:** ACT.3:19–ACT.3:26  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** hortatory speech in Acts, citing Moses, the prophets, and Abraham's covenant

**Actors and stated stakes:** unnamed speaker, addressed hearers, the Lord, Jesus Christ, God, Moses, the fathers, all His holy prophets, Samuel and those who follow, Abraham, all the families of the earth, His Servant Jesus

**Narrative or argumentative sequence:**

1. the speaker tells the hearers to repent and be converted so their sins may be blotted out.
2. times of refreshing may come from the presence of the Lord.
3. He may send Jesus Christ, who was preached to them before.
4. heaven must receive him until the times of restoration of all things, which God has spoken by the mouth of all His holy prophets since the world began.
5. Moses said to the fathers that the LORD their God will raise up a Prophet like Moses from their brethren, and they shall hear him in all things, whatever He says.
6. every soul who will not hear that Prophet shall be utterly destroyed from among the people.
7. all the prophets from Samuel and those who follow have also foretold these days.
8. the hearers are sons of the prophets and of the covenant God made with the fathers.
9. God said to Abraham that in his seed all the families of the earth shall be blessed.
10. to the hearers first, God, having raised up His Servant Jesus, sent Him to bless them by turning every one from their iniquities.

**Explicit norms and causes:** Repent and be converted; hear that Prophet in all things, whatever He says; every soul who will not hear that Prophet shall be utterly destroyed from among the people; the covenant word to Abraham that in his seed all the families of the earth shall be blessed; the Servant is sent to turn each from iniquities

**Ending or unresolved state:** The span closes with God's past sending of His raised Servant Jesus to the hearers first, to bless them by turning each from iniquities; it does not show sins blotted out, times of refreshing arrived, the future sending of Jesus completed, or the restoration of all things as having come

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Command hearers to repent and be converted so their sins may be blotted out, times of refreshing may come from the Lord's presence, and He may send the previously preached Jesus Christ | descend / return; law = Repent therefore and be converted | telos: that sins may be blotted out, times of refreshing may come from the presence of the Lord, and He may send Jesus Christ; boundedness: the command to repent and be converted conditions blotting, refreshing, and sending; no vessel is named; trajectory: undecided; reference: participation — refreshing comes from the presence of the Lord, who remains source and sender of the preached Jesus | ACT.3:19-ACT.3:20 |
| Require heaven to receive the preached Christ until the times of restoration of all things God has spoken by the prophets | bound / contain; law = heaven must receive him until the times of restoration of all things | telos: keep him received in heaven until the times of restoration of all things spoken by the prophets; boundedness: heaven as the receiving place; until the times of restoration of all things; trajectory: undecided; reference: participation — heaven receives the same Jesus who was preached to them before | ACT.3:20-ACT.3:21 |
| Cite Moses that the LORD will raise a Prophet like him from their brethren, whom they shall hear in all things or be utterly destroyed from among the people | bound / contain; law = Him you shall hear in all things; every soul who will not hear that Prophet shall be utterly destroyed from among the people | telos: hear the Prophet in all things; the non-hearer is utterly destroyed from among the people; boundedness: from among the people; in all things, whatever He says to you; trajectory: undecided; reference: participation — a Prophet like Moses from their brethren, likeness with distinction | ACT.3:22-ACT.3:23 |
| Name the hearers sons of the prophets and of the covenant, and state that God has raised His Servant Jesus and sent Him first to bless them by turning each from iniquities | descend / return; law = the covenant which God made with our fathers, saying to Abraham, And in your seed all the families of the earth shall be blessed | telos: bless the hearers, turning every one from iniquities; in Abraham's seed all the families of the earth shall be blessed; boundedness: to you first; sons of the prophets and of the covenant; trajectory: undecided; reference: participation — sons of the prophets and of the covenant; Abraham's seed blesses the families of the earth without erasing the fathers | ACT.3:24-ACT.3:26 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names the speaker and leaves the calendar of the times of refreshing and of restoration unspoken.
- **Counterevidence or residue:** Verse 26 already has God sending the raised Servant while verse 21 still requires heaven to receive him until restoration, so the speech holds two sendings without ranking them.
- **Failed scale port:** Blotting each hearer's sins and restoring all things share refreshment language, but the span does not show the same relation at two scales.
- **What would falsify or revise the reading:** Naming someone other than Jesus as Moses' Prophet, or showing the heaven-receiving already ended without restoration of all things, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The hearers are told to repent and be converted, that their sins may be blotted out, so that times of refreshing may come from the presence of the Lord. | attested | ACT.3:19 | Direct |
| He may send Jesus Christ, who was preached to them before. | attested | ACT.3:20 | Direct |
| Heaven must receive him until the times of restoration of all things, which God has spoken by the mouth of all His holy prophets since the world began. | attested | ACT.3:21 | Direct |
| Moses said to the fathers, the LORD their God will raise up a Prophet like Moses from their brethren, and they shall hear him in all things, whatever He says to them. | attested | ACT.3:22 | Direct |
| Every soul who will not hear that Prophet shall be utterly destroyed from among the people. | attested | ACT.3:23 | Direct |
| All the prophets, from Samuel and those who follow, as many as have spoken, have also foretold these days. | attested | ACT.3:24 | Direct |
| The hearers are sons of the prophets and of the covenant God made with the fathers, saying to Abraham, 'And in your seed all the families of the earth shall be blessed.' | attested | ACT.3:25 | Direct |
| To the hearers first, God, having raised up His Servant Jesus, sent Him to bless them, in turning away every one of them from their iniquities. | attested | ACT.3:26 | Direct |
