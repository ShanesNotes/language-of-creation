---
schemaId: loc.lens-readout.v1
pericopeId: 2KI.2:1-2KI.2:14
citation: "2 Kings 2:1–14"
bookCode: 2KI
chapterIds: [2KI.2]
historicalArc:
  genre: "Historical narrative of the Lord’s taking Elijah into heaven and of Elisha going with him as far as the Jordan crossing and back."
  actors: "the Lord, Elijah, Elisha, the sons of the prophets at Bethel, the sons of the prophets in Jericho, fifty men of the sons of the prophets, a chariot of fire with horses of fire"
  sequence: "The time comes for the Lord to take up Elijah into heaven by a whirlwind, and Elijah and Elisha go from Gilgal; Elijah tells Elisha to stay because the Lord sent him to Bethel, but Elisha swears he will not leave, and they go to Bethel; the sons of the prophets at Bethel tell Elisha the Lord will take away his master from over his head this day, and Elisha says he knows and tells them to be silent; Elijah tells him to stay because the Lord sent him to Jericho, Elisha swears again, and they go to Jericho; the sons of the prophets in Jericho say the same, and Elisha answers the same; Elijah tells him to stay because the Lord sent him on to the Jordan, Elisha swears again, and both go on; fifty sons of the prophets stand facing them at a distance while the two stand by the Jordan; Elijah rolls his mantle, strikes the water, the water divides this way and that, and they cross on dry ground; while they cross, Elijah tells Elisha to ask what he may do for him before he is taken, and Elisha asks a double portion of Elijah’s spirit; Elijah calls it a hard thing and says it shall be so only if Elisha sees him taken up; as they walk and talk, a chariot of fire with horses of fire appears, the fire separates them, and Elijah is taken up into heaven by a whirlwind; Elisha sees it, cries “Father, O father, the chariot of Israel and its horsemen,” sees Elijah no more, and tears his own clothes into two pieces; he raises Elijah’s mantle, which fell from Elijah upon him, returns, and stands on the bank of the Jordan; he strikes the water and it does not divide, then asks where the Lord God of Elijah himself is, strikes again, the water divides this way and that, and Elisha crosses over"
  norms: "The Lord is taking Elijah into heaven by a whirlwind; Elijah is sent by the Lord to Bethel, then Jericho, then the Jordan; Elisha’s standing reply is “As the Lord lives, and as your soul lives, I will not leave you!”; the sons of the prophets name this day as the taking of Elisha’s master from over his head; the double portion is conditioned on Elisha seeing the taking up; Elisha names “the Lord God of Elijah himself” when the first strike does not divide the water."
  ending: "Elisha crosses the Jordan after the second strike divides the water; the span does not show the fifty men after they take their stand, does not restate that the double portion was given, and does not continue past the crossing."
moves:
  - id: M1
    description: "Elisha refuses Elijah’s three stay-here requests and goes with him from Gilgal through Bethel and Jericho to the Jordan"
    operator: test
    roles:
      formBearer: "Elisha’s remaining with Elijah"
      formServer: "Elisha, who will not leave him"
      formDissolver: "none named"
      law: "As the Lord lives, and as your soul lives, I will not leave you"
    discriminators:
      telos: "Elisha will not leave Elijah, and they go on together as the Lord sends Elijah toward the taking"
      boundedness: "the Lord’s sending to Bethel, Jericho, and the Jordan; Elisha’s oath; this day as the taking"
      trajectory: "ray"
      reference: "participation"
    witness: "2KI.2:1-2KI.2:7"
  - id: M2
    description: "Elijah strikes the Jordan with his rolled mantle and the two cross on dry ground"
    operator: bound-contain
    roles:
      formBearer: "the two who must cross the Jordan"
      formServer: "Elijah with the rolled mantle"
      formDissolver: "none named"
      law: "the water divided this way and that, and they crossed on dry ground"
    discriminators:
      telos: "the two of them crossed on dry ground"
      boundedness: "the rolled mantle; the Jordan; water divided this way and that; dry ground"
      trajectory: "ray"
      reference: "undecided"
    witness: "2KI.2:8"
  - id: M3
    description: "Elisha asks a double portion of Elijah’s spirit and Elijah conditions it on Elisha seeing the taking up"
    operator: test
    roles:
      formBearer: "Elisha as the one who would receive the spirit"
      formServer: "Elijah, who names the seeing-condition"
      formDissolver: "none named"
      law: "If you see me when I am taken up from you, it shall be so for you; and if not, it shall not be so"
    discriminators:
      telos: "grant or withhold a double portion of Elijah’s spirit"
      boundedness: "before Elijah is taken away from Elisha; the seeing-condition; named a hard thing"
      trajectory: "undecided"
      reference: "participation"
    witness: "2KI.2:9-2KI.2:10"
  - id: M4
    description: "Fire separates Elijah from Elisha and a whirlwind takes Elijah into heaven while Elisha sees and tears his clothes"
    operator: bound-contain
    roles:
      formBearer: "Elijah, whose taking is accomplished"
      formServer: "none named"
      formDissolver: "none named"
      law: "the Lord takes up Elijah into heaven by a whirlwind"
    discriminators:
      telos: "the fire separates them one from the other, and Elijah is taken up into heaven"
      boundedness: "the fire that separated them; taking into heaven by a whirlwind; this day as already named"
      trajectory: "ray"
      reference: "undecided"
    witness: "2KI.2:11-2KI.2:12"
  - id: M5
    description: "Elisha takes the fallen mantle, returns to the Jordan, and after a failed strike asks for Elijah’s God, then divides the water and crosses"
    operator: test
    roles:
      formBearer: "Elisha, who must cross with the fallen mantle"
      formServer: "the Lord God of Elijah, named in the question"
      formDissolver: "none named"
      law: "Where is the Lord God of Elijah himself?"
    discriminators:
      telos: "Elisha crosses over after asking for the Lord God of Elijah"
      boundedness: "the bank of the River Jordan; the mantle that had fallen upon Elisha; the name of the Lord God of Elijah"
      trajectory: "undecided"
      reference: "participation"
    witness: "2KI.2:13-2KI.2:14"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names Gilgal, Bethel, Jericho, and the Jordan as the Lord’s sending-route but never explains why those places are required."
  counterevidence: "Elisha’s first strike with the fallen mantle leaves the water undivided, so the garment does not by itself repeat Elijah’s crossing."
  failedScalePort: "Elisha’s cry names the fiery sight the chariot of Israel, but this span never shows Israel as a people saved or mustered by that chariot."
  falsify: "A following notice that Elisha had not seen the taking, or that left the Jordan closed after the invocation, would undo the condition-and-crossing reading."
confidenceLedger:
  - id: c1
    claim: "As the time came to be for the Lord to take up Elijah into heaven by a whirlwind, Elijah and Elisha went from Gilgal."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:1'}]
    inference: null
  - id: c2
    claim: "Elisha answers Elijah’s stay-here requests with “As the Lord lives, and as your soul lives, I will not leave you!” and they go on to Bethel, Jericho, and the Jordan."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:2'}, {grade: OSB, ref: '2KI.2:4'}, {grade: OSB, ref: '2KI.2:6'}]
    inference: null
  - id: c3
    claim: "The sons of the prophets at Bethel and in Jericho tell Elisha that this day the Lord will take away his master from over his head, and he says he knows and tells them to be silent."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:3'}, {grade: OSB, ref: '2KI.2:5'}]
    inference: null
  - id: c4
    claim: "Fifty men of the sons of the prophets stand facing them at a distance while the two stand by the Jordan."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:7'}]
    inference: null
  - id: c5
    claim: "Elijah takes his mantle, rolls it up, and strikes the water; the water divides this way and that, and the two of them cross on dry ground."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:8'}]
    inference: null
  - id: c6
    claim: "Elisha asks, “Please let a double portion of your spirit be upon me.”"
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:9'}]
    inference: null
  - id: c7
    claim: "Elijah calls the request a hard thing and says it shall be so only if Elisha sees him when he is taken up from him."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:10'}]
    inference: null
  - id: c8
    claim: "A chariot of fire appears with horses of fire; the fire separates them one from the other; and Elijah is taken up into heaven by a whirlwind."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:11'}]
    inference: null
  - id: c9
    claim: "Elisha sees it and cries, “Father, O father, the chariot of Israel and its horsemen!”; he sees Elijah no more and tears his own clothes into two pieces."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:12'}]
    inference: null
  - id: c10
    claim: "Elisha raises Elijah’s mantle, which fell from Elijah and upon Elisha, and Elisha returns and stands on the bank of the River Jordan."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:13'}]
    inference: null
  - id: c11
    claim: "Elisha strikes the water and it does not divide; he asks, “Where is the Lord God of Elijah himself?”; he strikes again, the water divides this way and that, and Elisha crosses over."
    rating: attested
    evidence: [{grade: OSB, ref: '2KI.2:14'}]
    inference: null
  - id: c12
    claim: "Elisha meets Elijah’s stated seeing-condition for the double portion, though the narrator never restates that the portion was given."
    rating: derived
    evidence: [{grade: OSB, ref: '2KI.2:10'}, {grade: OSB, ref: '2KI.2:12'}]
    inference: "Elijah made the hard request depend on Elisha seeing him taken up, and Elisha saw the taking and cried out."
textDefects:
  []
projection:
  status: approved
  note: "Elisha meets Elijah’s stated seeing-condition for the double portion, though the narrator never restates that the portion was given. As the time came to be for the Lord to take up Elijah into heaven by a whirlwind, Elijah and Elisha went from Gilgal (2 Kings 2:1). Elisha answers Elijah’s stay-here requests with “As the Lord lives, and as your soul lives, I will not leave you!” and they go on to Bethel, Jericho, and the Jordan (2 Kings 2:2–6). Fifty men of the sons of the prophets stand facing them at a distance while the two stand by the Jordan (2 Kings 2:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
  threadIds: [test]
  threadClaims:
    test: [c12]
---

# 2 Kings 2:1–14 — Symbolic Lens

**Span:** 2KI.2:1–2KI.2:14  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Historical narrative of the Lord’s taking Elijah into heaven and of Elisha going with him as far as the Jordan crossing and back.

**Actors and stated stakes:** the Lord, Elijah, Elisha, the sons of the prophets at Bethel, the sons of the prophets in Jericho, fifty men of the sons of the prophets, a chariot of fire with horses of fire

**Narrative or argumentative sequence:**

1. The time comes for the Lord to take up Elijah into heaven by a whirlwind, and Elijah and Elisha go from Gilgal.
2. Elijah tells Elisha to stay because the Lord sent him to Bethel, but Elisha swears he will not leave, and they go to Bethel.
3. the sons of the prophets at Bethel tell Elisha the Lord will take away his master from over his head this day, and Elisha says he knows and tells them to be silent.
4. Elijah tells him to stay because the Lord sent him to Jericho, Elisha swears again, and they go to Jericho.
5. the sons of the prophets in Jericho say the same, and Elisha answers the same.
6. Elijah tells him to stay because the Lord sent him on to the Jordan, Elisha swears again, and both go on.
7. fifty sons of the prophets stand facing them at a distance while the two stand by the Jordan.
8. Elijah rolls his mantle, strikes the water, the water divides this way and that, and they cross on dry ground.
9. while they cross, Elijah tells Elisha to ask what he may do for him before he is taken, and Elisha asks a double portion of Elijah’s spirit.
10. Elijah calls it a hard thing and says it shall be so only if Elisha sees him taken up.
11. as they walk and talk, a chariot of fire with horses of fire appears, the fire separates them, and Elijah is taken up into heaven by a whirlwind.
12. Elisha sees it, cries “Father, O father, the chariot of Israel and its horsemen,” sees Elijah no more, and tears his own clothes into two pieces.
13. he raises Elijah’s mantle, which fell from Elijah upon him, returns, and stands on the bank of the Jordan.
14. he strikes the water and it does not divide, then asks where the Lord God of Elijah himself is, strikes again, the water divides this way and that, and Elisha crosses over.

**Explicit norms and causes:** The Lord is taking Elijah into heaven by a whirlwind; Elijah is sent by the Lord to Bethel, then Jericho, then the Jordan; Elisha’s standing reply is “As the Lord lives, and as your soul lives, I will not leave you!”; the sons of the prophets name this day as the taking of Elisha’s master from over his head; the double portion is conditioned on Elisha seeing the taking up; Elisha names “the Lord God of Elijah himself” when the first strike does not divide the water.

**Ending or unresolved state:** Elisha crosses the Jordan after the second strike divides the water; the span does not show the fifty men after they take their stand, does not restate that the double portion was given, and does not continue past the crossing.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Elisha refuses Elijah’s three stay-here requests and goes with him from Gilgal through Bethel and Jericho to the Jordan | test; law = As the Lord lives, and as your soul lives, I will not leave you | telos: Elisha will not leave Elijah, and they go on together as the Lord sends Elijah toward the taking; boundedness: the Lord’s sending to Bethel, Jericho, and the Jordan; Elisha’s oath; this day as the taking; trajectory: ray; reference: participation | 2KI.2:1-2KI.2:7 |
| Elijah strikes the Jordan with his rolled mantle and the two cross on dry ground | bound / contain; law = the water divided this way and that, and they crossed on dry ground | telos: the two of them crossed on dry ground; boundedness: the rolled mantle; the Jordan; water divided this way and that; dry ground; trajectory: ray; reference: undecided | 2KI.2:8 |
| Elisha asks a double portion of Elijah’s spirit and Elijah conditions it on Elisha seeing the taking up | test; law = If you see me when I am taken up from you, it shall be so for you; and if not, it shall not be so | telos: grant or withhold a double portion of Elijah’s spirit; boundedness: before Elijah is taken away from Elisha; the seeing-condition; named a hard thing; trajectory: undecided; reference: participation | 2KI.2:9-2KI.2:10 |
| Fire separates Elijah from Elisha and a whirlwind takes Elijah into heaven while Elisha sees and tears his clothes | bound / contain; law = the Lord takes up Elijah into heaven by a whirlwind | telos: the fire separates them one from the other, and Elijah is taken up into heaven; boundedness: the fire that separated them; taking into heaven by a whirlwind; this day as already named; trajectory: ray; reference: undecided | 2KI.2:11-2KI.2:12 |
| Elisha takes the fallen mantle, returns to the Jordan, and after a failed strike asks for Elijah’s God, then divides the water and crosses | test; law = Where is the Lord God of Elijah himself? | telos: Elisha crosses over after asking for the Lord God of Elijah; boundedness: the bank of the River Jordan; the mantle that had fallen upon Elisha; the name of the Lord God of Elijah; trajectory: undecided; reference: participation | 2KI.2:13-2KI.2:14 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names Gilgal, Bethel, Jericho, and the Jordan as the Lord’s sending-route but never explains why those places are required.
- **Counterevidence or residue:** Elisha’s first strike with the fallen mantle leaves the water undivided, so the garment does not by itself repeat Elijah’s crossing.
- **Failed scale port:** Elisha’s cry names the fiery sight the chariot of Israel, but this span never shows Israel as a people saved or mustered by that chariot.
- **What would falsify or revise the reading:** A following notice that Elisha had not seen the taking, or that left the Jordan closed after the invocation, would undo the condition-and-crossing reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| As the time came to be for the Lord to take up Elijah into heaven by a whirlwind, Elijah and Elisha went from Gilgal. | attested | 2KI.2:1 | Direct |
| Elisha answers Elijah’s stay-here requests with “As the Lord lives, and as your soul lives, I will not leave you!” and they go on to Bethel, Jericho, and the Jordan. | attested | 2KI.2:2, 2KI.2:4, 2KI.2:6 | Direct |
| The sons of the prophets at Bethel and in Jericho tell Elisha that this day the Lord will take away his master from over his head, and he says he knows and tells them to be silent. | attested | 2KI.2:3, 2KI.2:5 | Direct |
| Fifty men of the sons of the prophets stand facing them at a distance while the two stand by the Jordan. | attested | 2KI.2:7 | Direct |
| Elijah takes his mantle, rolls it up, and strikes the water; the water divides this way and that, and the two of them cross on dry ground. | attested | 2KI.2:8 | Direct |
| Elisha asks, “Please let a double portion of your spirit be upon me.” | attested | 2KI.2:9 | Direct |
| Elijah calls the request a hard thing and says it shall be so only if Elisha sees him when he is taken up from him. | attested | 2KI.2:10 | Direct |
| A chariot of fire appears with horses of fire; the fire separates them one from the other; and Elijah is taken up into heaven by a whirlwind. | attested | 2KI.2:11 | Direct |
| Elisha sees it and cries, “Father, O father, the chariot of Israel and its horsemen!”; he sees Elijah no more and tears his own clothes into two pieces. | attested | 2KI.2:12 | Direct |
| Elisha raises Elijah’s mantle, which fell from Elijah and upon Elisha, and Elisha returns and stands on the bank of the River Jordan. | attested | 2KI.2:13 | Direct |
| Elisha strikes the water and it does not divide; he asks, “Where is the Lord God of Elijah himself?”; he strikes again, the water divides this way and that, and Elisha crosses over. | attested | 2KI.2:14 | Direct |
| Elisha meets Elijah’s stated seeing-condition for the double portion, though the narrator never restates that the portion was given. | derived | 2KI.2:10, 2KI.2:12 | Elijah made the hard request depend on Elisha seeing him taken up, and Elisha saw the taking and cried out. |
