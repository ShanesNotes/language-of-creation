---
schemaId: loc.lens-readout.v1
pericopeId: MAT.10:16-MAT.10:22
citation: "Matthew 10:16–22"
bookCode: MAT
chapterIds: [MAT.10]
historicalArc:
  genre: "Jesus' sending-speech forecasting what men, courts, kin, and all will do to those he sends"
  actors: "Jesus, the sent you, men, councils, synagogues, governors, kings, the Gentiles, the Spirit of the Father, brother, father, child, parents, all who hate, he who endures"
  sequence: "Jesus sends them out as sheep in the midst of wolves and tells them to be wise as serpents and harmless as doves; he tells them to beware of men, who will deliver them up to councils and scourge them in their synagogues; they will be brought before governors and kings for his sake as a testimony to them and to the Gentiles; when they are delivered up they are not to worry about how or what they should speak, because it will be given in that hour, and it is not they who speak but the Spirit of their Father who speaks in them; brother will deliver up brother to death, a father his child, and children will rise up against parents and cause them to be put to death; they will be hated by all for his name's sake, but he who endures to the end will be saved"
  norms: "Be wise as serpents and harmless as doves; beware of men; do not worry about how or what you should speak; he who endures to the end will be saved"
  ending: "The span closes with hatred by all for his name and a promise that the one who endures to the end will be saved; it does not show the sending completed, any council or royal hearing, the given speech, a death, or anyone saved"
moves:
  - id: M1
    description: "Send them out as sheep among wolves and warn that men will deliver them to councils, scourge them in synagogues, and bring them before governors and kings as testimony"
    operator: descend-return
    roles:
      formBearer: "the sent you"
      formServer: "none named"
      formDissolver: "men who deliver and scourge"
      law: "be wise as serpents and harmless as doves"
    discriminators:
      telos: "they are brought before governors and kings for his sake as a testimony to them and to the Gentiles"
      boundedness: "undecided"
      trajectory: "ray"
      reference: "participation — they are sent as sheep, as serpents, and as doves without becoming those animals"
    witness: "MAT.10:16-MAT.10:18"
  - id: M2
    description: "Forbid worry over how or what to speak at delivery and have the Spirit of the Father speak in them rather than they themselves"
    operator: invert
    roles:
      formBearer: "the sent you as speakers"
      formServer: "the Spirit of your Father"
      formDissolver: "none named"
      law: "do not worry about how or what you should speak; it will be given in that hour"
    discriminators:
      telos: "they are given what they should speak"
      boundedness: "in that hour; the Spirit speaks in you"
      trajectory: "undecided"
      reference: "participation — it is not you who speak, but the Spirit of your Father who speaks in you"
    witness: "MAT.10:19-MAT.10:20"
  - id: M3
    description: "Have brother, father, and children deliver kin to death, with children rising up against parents"
    operator: invert
    roles:
      formBearer: "brother, child, and parents who are delivered to death"
      formServer: "none named"
      formDissolver: "brother, father, and children who deliver kin to death"
      law: "none named"
    discriminators:
      telos: "kin are delivered up and put to death"
      boundedness: "undecided"
      trajectory: "ray"
      reference: "undecided"
    witness: "MAT.10:21"
  - id: M4
    description: "Forecast hatred by all for his name and condition being saved on endurance to the end"
    operator: test
    roles:
      formBearer: "he who endures"
      formServer: "none named"
      formDissolver: "all who hate"
      law: "endure to the end; hated for My name's sake"
    discriminators:
      telos: "he who endures to the end will be saved"
      boundedness: "to the end"
      trajectory: "undecided"
      reference: "participation — hated for My name's sake without the hated becoming the name"
    witness: "MAT.10:22"
philology:
  []
scalePorts:
  - relation: "insiders deliver the sent or kin up toward harm"
    otherScale: "councils and synagogues; household brother, father, and children"
    status: "in-span at MAT.10:17 and MAT.10:21"
resistanceLog:
  unexpressed: "The span does not specify what the end is, and it does not give the procedure or verdicts of the named councils, synagogues, governors, and kings."
  counterevidence: "The serpent is only a wisdom simile for the sent ones and is never named as the one who delivers, scourges, or hates."
  failedScalePort: "The sheep, wolf, serpent, and dove similes stay in the sending address and are not restated at council, throne, or household scale."
  falsify: "A scene in which the sent ones prepared their own defense, or in which endurance to the end ended without being saved, would revise the speaker invert and the endurance test."
confidenceLedger:
  - id: c1
    claim: "Jesus sends them out as sheep in the midst of wolves."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:16'}]
    inference: null
  - id: c2
    claim: "They are told to be wise as serpents and harmless as doves."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:16'}]
    inference: null
  - id: c3
    claim: "They are to beware of men, who will deliver them up to councils and scourge them in their synagogues."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:17'}]
    inference: null
  - id: c4
    claim: "They will be brought before governors and kings for his sake as a testimony to them and to the Gentiles."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:18'}]
    inference: null
  - id: c5
    claim: "When they are delivered up they are not to worry about how or what they should speak, for it will be given to them in that hour."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:19'}]
    inference: null
  - id: c6
    claim: "It is not they who speak, but the Spirit of their Father who speaks in them."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:20'}]
    inference: null
  - id: c7
    claim: "Brother will deliver up brother to death, and a father his child; children will rise up against parents and cause them to be put to death."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:21'}]
    inference: null
  - id: c8
    claim: "They will be hated by all for his name's sake."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:22'}]
    inference: null
  - id: c9
    claim: "He who endures to the end will be saved."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:22'}]
    inference: null
textDefects:
  - ref: MAT.10:16
    kind: mash
    note: "verse opens with a leftover single quote before Behold"
  - ref: MAT.10:21
    kind: mash
    note: "verse opens with a leftover single quote before Now"
projection:
  status: approved
  note: "Jesus sends them out as sheep in the midst of wolves (Matthew 10:16). They are told to be wise as serpents and harmless as doves (Matthew 10:16). They are to beware of men, who will deliver them up to councils and scourge them in their synagogues (Matthew 10:17). They will be brought before governors and kings for his sake as a testimony to them and to the Gentiles (Matthew 10:18). When they are delivered up they are not to worry about how or what they should speak, for it will be given to them in that hour (Matthew 10:19). He who endures to the end will be saved (Matthew 10:22)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Matthew 10:16–22 — Symbolic Lens

**Span:** MAT.10:16–MAT.10:22  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Jesus' sending-speech forecasting what men, courts, kin, and all will do to those he sends

**Actors and stated stakes:** Jesus, the sent you, men, councils, synagogues, governors, kings, the Gentiles, the Spirit of the Father, brother, father, child, parents, all who hate, he who endures

**Narrative or argumentative sequence:**

1. Jesus sends them out as sheep in the midst of wolves and tells them to be wise as serpents and harmless as doves.
2. he tells them to beware of men, who will deliver them up to councils and scourge them in their synagogues.
3. they will be brought before governors and kings for his sake as a testimony to them and to the Gentiles.
4. when they are delivered up they are not to worry about how or what they should speak, because it will be given in that hour, and it is not they who speak but the Spirit of their Father who speaks in them.
5. brother will deliver up brother to death, a father his child, and children will rise up against parents and cause them to be put to death.
6. they will be hated by all for his name's sake, but he who endures to the end will be saved.

**Explicit norms and causes:** Be wise as serpents and harmless as doves; beware of men; do not worry about how or what you should speak; he who endures to the end will be saved

**Ending or unresolved state:** The span closes with hatred by all for his name and a promise that the one who endures to the end will be saved; it does not show the sending completed, any council or royal hearing, the given speech, a death, or anyone saved

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Send them out as sheep among wolves and warn that men will deliver them to councils, scourge them in synagogues, and bring them before governors and kings as testimony | descend / return; law = be wise as serpents and harmless as doves | telos: they are brought before governors and kings for his sake as a testimony to them and to the Gentiles; boundedness: undecided; trajectory: ray; reference: participation — they are sent as sheep, as serpents, and as doves without becoming those animals | MAT.10:16-MAT.10:18 |
| Forbid worry over how or what to speak at delivery and have the Spirit of the Father speak in them rather than they themselves | invert; law = do not worry about how or what you should speak; it will be given in that hour | telos: they are given what they should speak; boundedness: in that hour; the Spirit speaks in you; trajectory: undecided; reference: participation — it is not you who speak, but the Spirit of your Father who speaks in you | MAT.10:19-MAT.10:20 |
| Have brother, father, and children deliver kin to death, with children rising up against parents | invert; law = none named | telos: kin are delivered up and put to death; boundedness: undecided; trajectory: ray; reference: undecided | MAT.10:21 |
| Forecast hatred by all for his name and condition being saved on endurance to the end | test; law = endure to the end; hated for My name's sake | telos: he who endures to the end will be saved; boundedness: to the end; trajectory: undecided; reference: participation — hated for My name's sake without the hated becoming the name | MAT.10:22 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not specify what the end is, and it does not give the procedure or verdicts of the named councils, synagogues, governors, and kings.
- **Counterevidence or residue:** The serpent is only a wisdom simile for the sent ones and is never named as the one who delivers, scourges, or hates.
- **Failed scale port:** The sheep, wolf, serpent, and dove similes stay in the sending address and are not restated at council, throne, or household scale.
- **What would falsify or revise the reading:** A scene in which the sent ones prepared their own defense, or in which endurance to the end ended without being saved, would revise the speaker invert and the endurance test.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus sends them out as sheep in the midst of wolves. | attested | MAT.10:16 | Direct |
| They are told to be wise as serpents and harmless as doves. | attested | MAT.10:16 | Direct |
| They are to beware of men, who will deliver them up to councils and scourge them in their synagogues. | attested | MAT.10:17 | Direct |
| They will be brought before governors and kings for his sake as a testimony to them and to the Gentiles. | attested | MAT.10:18 | Direct |
| When they are delivered up they are not to worry about how or what they should speak, for it will be given to them in that hour. | attested | MAT.10:19 | Direct |
| It is not they who speak, but the Spirit of their Father who speaks in them. | attested | MAT.10:20 | Direct |
| Brother will deliver up brother to death, and a father his child; children will rise up against parents and cause them to be put to death. | attested | MAT.10:21 | Direct |
| They will be hated by all for his name's sake. | attested | MAT.10:22 | Direct |
| He who endures to the end will be saved. | attested | MAT.10:22 | Direct |
