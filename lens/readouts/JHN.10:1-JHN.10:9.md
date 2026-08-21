---
schemaId: loc.lens-readout.v1
pericopeId: JHN.10:1-JHN.10:9
citation: John 10:1–9
bookCode: JHN
chapterIds: [JHN.10]
historicalArc:
  genre: Johannine discourse; sheepfold illustration, then I am the door
  actors: Jesus; a thief and robber; the shepherd; the doorkeeper; the sheep; strangers; hearers who do not understand
  sequence: he who does not enter the sheepfold by the door but climbs another way is a thief and robber; the shepherd enters by the door; the doorkeeper opens; the sheep hear his voice, he calls them by name and leads them out; they follow because they know his voice and will not follow a stranger; they do not understand the illustration; He says I am the door of the sheep; all who came before are thieves; if anyone enters by Me he will be saved and go in and out and find pasture
  norms: entry is by the door; the sheep follow a known voice and flee a stranger
  ending: entering by Him is promised as salvation and pasture; going in and out is stated; they had not understood the illustration
moves:
  - id: M1
    description: name the one who climbs another way a thief and robber, against the shepherd who enters by the door
    operator: transgress
    roles:
      formBearer: the sheepfold and the sheep
      formServer: the shepherd who enters by the door
      formDissolver: the thief who climbs another way
      law: enter by the door
    discriminators:
      telos: mark the other-way climb as theft
      boundedness: the door of the sheepfold
      trajectory: ray of the climb
      reference: thief and shepherd are distinguished
    witness: JHN.10:1-2
  - id: M2
    description: the doorkeeper opens; the shepherd calls his own by name, leads them out; they follow his voice and flee a stranger
    operator: test
    roles:
      formBearer: the sheep
      formServer: the shepherd whose voice they know
      formDissolver: none named
      law: they follow because they know his voice
    discriminators:
      telos: disclose whose voice they know
      boundedness: the voice; his own sheep by name
      trajectory: outward leading, then following
      reference: voice is known, not fused
    witness: JHN.10:3-5
  - id: M3
    description: they do not understand the illustration; He says I am the door; enter by Me, be saved, go in and out, find pasture
    operator: invert
    roles:
      formBearer: the hearers / anyone who enters
      formServer: Jesus as the door of the sheep
      formDissolver: thieves who came before
      law: I am the door of the sheep
    discriminators:
      telos: saved entry and pasture after they failed to understand the figure
      boundedness: the door; in and out
      trajectory: undecided — in and out is named, not a closed containing
      reference: He is the door; they are not the door
    witness: JHN.10:6-9
philology:
  - term: I am the door
    rootFamily: "JHN.10:7, 9"
    grammaticalWork: "identifies the speaker with the fold's lawful entry"
    translationGap: none claimed
    status: attested as spoken identity
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: No actual flock is moved. Climbing is illustration, not a narrated burglary.
  counterevidence: They go in and out. The fold does not hold them through the close. I am the door is spoken identity.
  failedScalePort: Door is not a cosmic gate by image. Thief is not a serpent by image.
  falsify: A saying that made the other-way climb the lawful entry, or that forbade going out, would revise the reading.
confidenceLedger:
  - id: c1
    claim: He who does not enter the sheepfold by the door but climbs up some other way is a thief and a robber; he who enters by the door is the shepherd of the sheep.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:1}, {grade: OSB, ref: JHN.10:2}]
    inference: null
  - id: c2
    claim: The doorkeeper opens to him; he calls his own sheep by name and leads them out; they follow him because they know his voice, and will not follow a stranger.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:3}, {grade: OSB, ref: JHN.10:4}, {grade: OSB, ref: JHN.10:5}]
    inference: null
  - id: c3
    claim: He used this illustration, but they did not understand the things He spoke to them.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:6}]
    inference: null
  - id: c4
    claim: He said, I am the door of the sheep; all who ever came before Him are thieves and robbers, but the sheep did not hear them.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:7}, {grade: OSB, ref: JHN.10:8}]
    inference: null
  - id: c5
    claim: I am the door. If anyone enters by Me, he will be saved, and will go in and out and find pasture.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.10:9}]
    inference: null
  - id: c6
    claim: The other-way climb is ranked as theft against entry by the door; going in and out is the saved use of that door, not a remaining inside.
    rating: derived
    evidence: [{grade: OSB, ref: JHN.10:1}, {grade: OSB, ref: JHN.10:9}]
    inference: "10:1 names the climb as theft; 10:9 names in-and-out pasture after entry by Him."
  - id: c7
    claim: "The sheepfold contains the flock through the span's close."
    rating: speculative
    evidence: [{grade: OSB, ref: JHN.10:1}, {grade: OSB, ref: JHN.10:9}]
    inference: They are led out and go in and out; containing through the close is not shown.
textDefects:
  []
projection:
  status: approved
  note: "Whoever does not enter the sheepfold by the door but climbs another way is a thief and a robber; the shepherd enters by the door (John 10:1–2). He calls his own sheep by name and leads them out; they follow his voice and will not follow a stranger (John 10:3–5). They did not understand the illustration (John 10:6). He said, I am the door of the sheep; if anyone enters by Him, he will be saved and will go in and out and find pasture (John 10:7–9)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [test, transgress]
  threadClaims:
    test: [c2]
    transgress: [c1]
---

# John 10:1–9 — Symbolic Lens

**Span:** JHN.10:1–JHN.10:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Johannine discourse; sheepfold illustration, then I am the door

**Actors and stated stakes:** Jesus; a thief and robber; the shepherd; the doorkeeper; the sheep; strangers; hearers who do not understand

**Narrative or argumentative sequence:**

1. he who does not enter the sheepfold by the door but climbs another way is a thief and robber.
2. the shepherd enters by the door.
3. the doorkeeper opens.
4. the sheep hear his voice, he calls them by name and leads them out.
5. they follow because they know his voice and will not follow a stranger.
6. they do not understand the illustration.
7. He says I am the door of the sheep.
8. all who came before are thieves.
9. if anyone enters by Me he will be saved and go in and out and find pasture.

**Explicit norms and causes:** entry is by the door; the sheep follow a known voice and flee a stranger

**Ending or unresolved state:** entering by Him is promised as salvation and pasture; going in and out is stated; they had not understood the illustration

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| name the one who climbs another way a thief and robber, against the shepherd who enters by the door | transgress; law = enter by the door | telos: mark the other-way climb as theft; boundedness: the door of the sheepfold; trajectory: ray of the climb; reference: thief and shepherd are distinguished | JHN.10:1-2 |
| the doorkeeper opens; the shepherd calls his own by name, leads them out; they follow his voice and flee a stranger | test; law = they follow because they know his voice | telos: disclose whose voice they know; boundedness: the voice; his own sheep by name; trajectory: outward leading, then following; reference: voice is known, not fused | JHN.10:3-5 |
| they do not understand the illustration; He says I am the door; enter by Me, be saved, go in and out, find pasture | invert; law = I am the door of the sheep | telos: saved entry and pasture after they failed to understand the figure; boundedness: the door; in and out; trajectory: undecided — in and out is named, not a closed containing; reference: He is the door; they are not the door | JHN.10:6-9 |

## Philology notes

- **Term or formula:** I am the door.
- **Root-family or textual relation:** JHN.10:7, 9.
- **Grammatical work performed:** identifies the speaker with the fold's lawful entry.
- **Translation gap and verification status:** none claimed; attested as spoken identity.

## Resistance log

- **Unexpressed detail or register:** No actual flock is moved. Climbing is illustration, not a narrated burglary.
- **Counterevidence or residue:** They go in and out. The fold does not hold them through the close. I am the door is spoken identity.
- **Failed scale port:** Door is not a cosmic gate by image. Thief is not a serpent by image.
- **What would falsify or revise the reading:** A saying that made the other-way climb the lawful entry, or that forbade going out, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He who does not enter the sheepfold by the door but climbs up some other way is a thief and a robber; he who enters by the door is the shepherd of the sheep. | attested | JHN.10:1, JHN.10:2 | Direct |
| The doorkeeper opens to him; he calls his own sheep by name and leads them out; they follow him because they know his voice, and will not follow a stranger. | attested | JHN.10:3, JHN.10:4, JHN.10:5 | Direct |
| He used this illustration, but they did not understand the things He spoke to them. | attested | JHN.10:6 | Direct |
| He said, I am the door of the sheep; all who ever came before Him are thieves and robbers, but the sheep did not hear them. | attested | JHN.10:7, JHN.10:8 | Direct |
| I am the door. If anyone enters by Me, he will be saved, and will go in and out and find pasture. | attested | JHN.10:9 | Direct |
| The other-way climb is ranked as theft against entry by the door; going in and out is the saved use of that door, not a remaining inside. | derived | JHN.10:1, JHN.10:9 | 10:1 names the climb as theft; 10:9 names in-and-out pasture after entry by Him. |
| The sheepfold contains the flock through the span's close. | speculative | JHN.10:1, JHN.10:9 | They are led out and go in and out; containing through the close is not shown. |
