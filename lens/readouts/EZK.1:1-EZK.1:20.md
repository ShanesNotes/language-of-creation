---
schemaId: loc.lens-readout.v1
pericopeId: EZK.1:1-EZK.1:20
citation: "Ezekiel 1:1–20"
bookCode: EZK
chapterIds: [EZK.1]
historicalArc:
  genre: "Dated first-person prophetic vision: a priest in captivity reports opened heavens, then describes a north wind, four living creatures, and wheels."
  actors: "Ezekiel the priest, son of Buzi (I/me); the Lord (word and hand); King Jehoiachin (date only); a sweeping wind; a great cloud; four living creatures; the spirit / spirit of life; wheels"
  sequence: "On a dated day Ezekiel is in the midst of the captivity by the River Chebar when the heavens are opened and he sees visions of God; the fifth year of King Jehoiachin's captivity is named; the word of the Lord comes to Ezekiel the priest, son of Buzi, in the land of the Chaldeans by the Chebar, and the hand of the Lord is upon him; he looks and a sweeping wind comes from the north with a great cloud, surrounding brightness, and fire flashing forth, and in its midst something like amber in the middle of the fire; in the midst there is as it were the likeness of four living creatures, with the likeness of a man upon them; each has four faces and four wings, straight legs, winged feet, sparks like gleaming brass, light wings, and a man's hand under the wings on four sides; the faces of the four do not turn as they proceed, each face opposite the other; the faces are a man, a lion on the right of the foursome, an ox on the left, and an eagle; two wings join and two cover their bodies; each goes straight wherever the spirit is going and does not turn back; among them are burning coals, lamps turning, brightness of fire, and lightning coming out of the fire; he looks and there is one wheel on the earth next to each living creature with its four faces; the wheels look like beryl, the four have one likeness, and their work is as a wheel within a wheel; they go on four sides and do not turn; their backs do not turn, they are high, and the backs of all four are full of eyes all around; when the living creatures go or lift up from the earth, the wheels go beside them or are lifted; wherever the cloud happens to be, the spirit is ready to go, and the wheels go with the living creatures because the spirit of life is in the wheels; when the living creatures go, stop, or are lifted from the earth, the wheels do the same, for the spirit of life is in the wheels."
  norms: "The word of the Lord comes and the Lord's hand is upon the seer; the living creatures go straight wherever the spirit is going and do not turn back; the wheels go, stop, and lift with the living creatures because the spirit of life is in the wheels."
  ending: "The span closes with the living creatures and the wheels going, stopping, and lifting from the earth together, for the spirit of life was in the wheels; it does not show a throne, a figure above them, a destination, or an interpretation of the vision."
moves:
  - id: M1
    description: "A sweeping wind from the north brings a great cloud that holds surrounding brightness and flashing fire, with an amber-like appearance in the middle of the fire."
    operator: bound-contain
    roles:
      formBearer: "the fire and amber-like appearance in the cloud"
      formServer: "the great cloud with surrounding brightness"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided"
      boundedness: "the cloud's midst and the middle of the fire hold the amber-like appearance, while fire also flashes forth from the cloud"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EZK.1:4"
  - id: M2
    description: "Four living creatures appear in the midst with a man's likeness, four faces, and four wings; two wings cover their bodies; fire and turning lamps are among them; each goes straight wherever the spirit is going and does not turn back."
    operator: bound-contain
    roles:
      formBearer: "the four living creatures"
      formServer: "none named"
      formDissolver: "none named"
      law: "each went straight forward wherever the spirit was going, and did not turn back"
    discriminators:
      telos: "they proceed wherever the spirit is going without turning back"
      boundedness: "four faces and four wings; two wings covering their bodies; the spirit's going"
      trajectory: "undecided"
      reference: "participation: likeness of living creatures, of a man upon them, and of four faces, without treating the likeness as the source"
    witness: "EZK.1:5-EZK.1:13"
  - id: M3
    description: "A wheel stands on the earth next to each living creature; the four wheels share one likeness as a wheel within a wheel, go on four sides without turning, and their high backs are full of eyes."
    operator: bound-contain
    roles:
      formBearer: "the wheels"
      formServer: "none named"
      formDissolver: "none named"
      law: "they went on their four sides, and did not turn when they went"
    discriminators:
      telos: "they go on four sides and do not turn when they go"
      boundedness: "one wheel on the earth next to each living creature; a wheel within a wheel; four sides"
      trajectory: "undecided"
      reference: "participation: each of the four had one likeness"
    witness: "EZK.1:14-EZK.1:17"
  - id: M4
    description: "The wheels go, stop, and lift from the earth with the living creatures, because the spirit of life is in the wheels."
    operator: bound-contain
    roles:
      formBearer: "the wheels"
      formServer: "the spirit of life in the wheels"
      formDissolver: "none named"
      law: "the spirit of life was in the wheels"
    discriminators:
      telos: "the wheels remain with the living creatures in going, stopping, and lifting from the earth"
      boundedness: "the spirit of life in the wheels; wherever the cloud happens to be, the spirit is ready to go"
      trajectory: "undecided"
      reference: "participation: wheels share the creatures' motion through the spirit of life while remaining beside them"
    witness: "EZK.1:18-EZK.1:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The dated captivity header and the unused visual inventory of winged feet, gleaming-brass sparks, turning lamps, lightning, and eyes on high backs sit in chronological and descriptive registers the moves do not convert."
  counterevidence: "Fire flashing forth from the cloud and lightning coming forth from the fire show issuance beyond the midst, and the span never returns the lifted creatures and wheels to the earth."
  failedScalePort: "The four-faced creatures and four-sided wheels repeat not-turning motion inside one vision and do not display that relation at a second scale such as a city, a nation, or a later deed."
  falsify: "A line that made the creatures turn as they went, or that moved the wheels without the spirit of life, would revise the bound-contain account of their joined course."
confidenceLedger:
  - id: c1
    claim: "Ezekiel is in the midst of the captivity by the River Chebar when the heavens are opened and he sees visions of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.1:1'}]
    inference: null
  - id: c2
    claim: "The word of the Lord comes to Ezekiel the priest, the son of Buzi, in the land of the Chaldeans by the River Chebar, and the hand of the Lord is upon him."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.1:3'}]
    inference: null
  - id: c3
    claim: "A sweeping wind comes from the north with a great cloud, surrounding brightness, and fire flashing forth from it; in its midst is something like the appearance of amber in the middle of the fire."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.1:4'}]
    inference: null
  - id: c4
    claim: "In the midst there is as it were the likeness of four living creatures, with the likeness of a man upon them; each has four faces and four wings."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.1:5'}, {grade: OSB, ref: 'EZK.1:6'}]
    inference: null
  - id: c5
    claim: "The faces of the four do not turn as they proceed, and each goes straight forward wherever the spirit is going and does not turn back."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.1:9'}, {grade: OSB, ref: 'EZK.1:12'}]
    inference: null
  - id: c6
    claim: "The likeness of their faces is the face of a man, the face of a lion on the right side of the foursome, the face of an ox on the left, and the face of an eagle."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.1:10'}]
    inference: null
  - id: c7
    claim: "There is one wheel on the earth next to each living creature; the four have one likeness, and their work is as a wheel within a wheel; they go on their four sides and do not turn when they go."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.1:14'}, {grade: OSB, ref: 'EZK.1:15'}, {grade: OSB, ref: 'EZK.1:16'}]
    inference: null
  - id: c8
    claim: "When the living creatures go, stop, or are lifted from the earth, the wheels do the same, for the spirit of life is in the wheels."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.1:18'}, {grade: OSB, ref: 'EZK.1:20'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Ezekiel is in the midst of the captivity by the River Chebar when the heavens are opened and he sees visions of God (Ezekiel 1:1). The word of the Lord comes to Ezekiel the priest, the son of Buzi, in the land of the Chaldeans by the River Chebar, and the hand of the Lord is upon him (Ezekiel 1:3). A sweeping wind comes from the north with a great cloud, surrounding brightness, and fire flashing forth from it; in its midst is something like the appearance of amber in the middle of the fire (Ezekiel 1:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Ezekiel 1:1–20 — Symbolic Lens

**Span:** EZK.1:1–EZK.1:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Dated first-person prophetic vision: a priest in captivity reports opened heavens, then describes a north wind, four living creatures, and wheels.

**Actors and stated stakes:** Ezekiel the priest, son of Buzi (I/me); the Lord (word and hand); King Jehoiachin (date only); a sweeping wind; a great cloud; four living creatures; the spirit / spirit of life; wheels

**Narrative or argumentative sequence:**

1. On a dated day Ezekiel is in the midst of the captivity by the River Chebar when the heavens are opened and he sees visions of God.
2. the fifth year of King Jehoiachin's captivity is named.
3. the word of the Lord comes to Ezekiel the priest, son of Buzi, in the land of the Chaldeans by the Chebar, and the hand of the Lord is upon him.
4. he looks and a sweeping wind comes from the north with a great cloud, surrounding brightness, and fire flashing forth, and in its midst something like amber in the middle of the fire.
5. in the midst there is as it were the likeness of four living creatures, with the likeness of a man upon them.
6. each has four faces and four wings, straight legs, winged feet, sparks like gleaming brass, light wings, and a man's hand under the wings on four sides.
7. the faces of the four do not turn as they proceed, each face opposite the other.
8. the faces are a man, a lion on the right of the foursome, an ox on the left, and an eagle.
9. two wings join and two cover their bodies.
10. each goes straight wherever the spirit is going and does not turn back.
11. among them are burning coals, lamps turning, brightness of fire, and lightning coming out of the fire.
12. he looks and there is one wheel on the earth next to each living creature with its four faces.
13. the wheels look like beryl, the four have one likeness, and their work is as a wheel within a wheel.
14. they go on four sides and do not turn.
15. their backs do not turn, they are high, and the backs of all four are full of eyes all around.
16. when the living creatures go or lift up from the earth, the wheels go beside them or are lifted.
17. wherever the cloud happens to be, the spirit is ready to go, and the wheels go with the living creatures because the spirit of life is in the wheels.
18. when the living creatures go, stop, or are lifted from the earth, the wheels do the same, for the spirit of life is in the wheels.

**Explicit norms and causes:** The word of the Lord comes and the Lord's hand is upon the seer; the living creatures go straight wherever the spirit is going and do not turn back; the wheels go, stop, and lift with the living creatures because the spirit of life is in the wheels.

**Ending or unresolved state:** The span closes with the living creatures and the wheels going, stopping, and lifting from the earth together, for the spirit of life was in the wheels; it does not show a throne, a figure above them, a destination, or an interpretation of the vision.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| A sweeping wind from the north brings a great cloud that holds surrounding brightness and flashing fire, with an amber-like appearance in the middle of the fire. | bound / contain; law = none named | telos: undecided; boundedness: the cloud's midst and the middle of the fire hold the amber-like appearance, while fire also flashes forth from the cloud; trajectory: undecided; reference: undecided | EZK.1:4 |
| Four living creatures appear in the midst with a man's likeness, four faces, and four wings; two wings cover their bodies; fire and turning lamps are among them; each goes straight wherever the spirit is going and does not turn back. | bound / contain; law = each went straight forward wherever the spirit was going, and did not turn back | telos: they proceed wherever the spirit is going without turning back; boundedness: four faces and four wings; two wings covering their bodies; the spirit's going; trajectory: undecided; reference: participation: likeness of living creatures, of a man upon them, and of four faces, without treating the likeness as the source | EZK.1:5-EZK.1:13 |
| A wheel stands on the earth next to each living creature; the four wheels share one likeness as a wheel within a wheel, go on four sides without turning, and their high backs are full of eyes. | bound / contain; law = they went on their four sides, and did not turn when they went | telos: they go on four sides and do not turn when they go; boundedness: one wheel on the earth next to each living creature; a wheel within a wheel; four sides; trajectory: undecided; reference: participation: each of the four had one likeness | EZK.1:14-EZK.1:17 |
| The wheels go, stop, and lift from the earth with the living creatures, because the spirit of life is in the wheels. | bound / contain; law = the spirit of life was in the wheels | telos: the wheels remain with the living creatures in going, stopping, and lifting from the earth; boundedness: the spirit of life in the wheels; wherever the cloud happens to be, the spirit is ready to go; trajectory: undecided; reference: participation: wheels share the creatures' motion through the spirit of life while remaining beside them | EZK.1:18-EZK.1:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The dated captivity header and the unused visual inventory of winged feet, gleaming-brass sparks, turning lamps, lightning, and eyes on high backs sit in chronological and descriptive registers the moves do not convert.
- **Counterevidence or residue:** Fire flashing forth from the cloud and lightning coming forth from the fire show issuance beyond the midst, and the span never returns the lifted creatures and wheels to the earth.
- **Failed scale port:** The four-faced creatures and four-sided wheels repeat not-turning motion inside one vision and do not display that relation at a second scale such as a city, a nation, or a later deed.
- **What would falsify or revise the reading:** A line that made the creatures turn as they went, or that moved the wheels without the spirit of life, would revise the bound-contain account of their joined course.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Ezekiel is in the midst of the captivity by the River Chebar when the heavens are opened and he sees visions of God. | attested | EZK.1:1 | Direct |
| The word of the Lord comes to Ezekiel the priest, the son of Buzi, in the land of the Chaldeans by the River Chebar, and the hand of the Lord is upon him. | attested | EZK.1:3 | Direct |
| A sweeping wind comes from the north with a great cloud, surrounding brightness, and fire flashing forth from it; in its midst is something like the appearance of amber in the middle of the fire. | attested | EZK.1:4 | Direct |
| In the midst there is as it were the likeness of four living creatures, with the likeness of a man upon them; each has four faces and four wings. | attested | EZK.1:5, EZK.1:6 | Direct |
| The faces of the four do not turn as they proceed, and each goes straight forward wherever the spirit is going and does not turn back. | attested | EZK.1:9, EZK.1:12 | Direct |
| The likeness of their faces is the face of a man, the face of a lion on the right side of the foursome, the face of an ox on the left, and the face of an eagle. | attested | EZK.1:10 | Direct |
| There is one wheel on the earth next to each living creature; the four have one likeness, and their work is as a wheel within a wheel; they go on their four sides and do not turn when they go. | attested | EZK.1:14, EZK.1:15, EZK.1:16 | Direct |
| When the living creatures go, stop, or are lifted from the earth, the wheels do the same, for the spirit of life is in the wheels. | attested | EZK.1:18, EZK.1:20 | Direct |
