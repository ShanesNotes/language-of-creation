---
schemaId: loc.lens-readout.v1
pericopeId: 1KI.18:30-1KI.18:39
citation: "1 Kings 18:30–39"
bookCode: 1KI
chapterIds: [1KI.18]
historicalArc:
  genre: "prophetic narrative: a watered whole burnt offering answered by fire, a public confession, a slaughter at a brook, and an unfinished watch for rain"
  actors: "Elijah, those who pour the water, the Lord, all the people, the prophets of Baal, Ahab, Elijah's servant"
  sequence: "Elijah has four pots of water poured on the whole burnt offering and the unlit firewood, then a second time and a third time; the water runs all about the altar and fills the furrow; Elijah cries out to heaven to the Lord God of Abraham, Isaac, and Israel, asking to be answered this day with fire so the people know He is the God of Israel and Elijah His servant, and so their heart turns back; fire falls from the Lord out of the heaven and consumes the offering, the firewood, and the water in the furrow, and licks up the stones and the soil; all the people fall on their faces and say the Lord is God; Elijah has the prophets of Baal seized so none escape, brings them down to the Brook Kishon, and slaughters them; he tells Ahab to go up, eat, and drink, because there is a sound of rain; Ahab goes up to eat and drink; Elijah goes up to the top of Carmel, bows on the ground, and puts his face between his knees; he sends his servant up to look toward the sea; the servant looks and says there is nothing; Elijah tells him to go again seven times and return seven times"
  norms: "Pour the water on the offering and firewood, and do it a second and third time; the Lord God of Abraham, Isaac, and Israel is asked to answer this day with fire; the people are to know He is the God of Israel and the Lord God; Elijah names himself servant and says he does these works for the Lord's sake; their heart is to turn back; seize the prophets of Baal and let not one escape; Ahab is to go up, eat, and drink, for there is a sound of rain; the servant is to go up and look toward the sea, then go again seven times and return seven times"
  ending: "The span closes on the servant's report that there is nothing and on the command to go and return seven times; rain is named as a sound but is not shown falling, and the seven looks are not carried out here"
moves:
  - id: M1
    description: "Have water poured three times on the whole burnt offering and unlit firewood until it runs about the altar and fills the furrow"
    operator: bound-contain
    roles:
      formBearer: "the whole burnt offering and unlit firewood"
      formServer: "Elijah, and those who pour"
      formDissolver: "none named"
      law: "the command to bring four pots and pour, then a second time, then a third time"
    discriminators:
      telos: "pour the water on the whole burnt offering and on the unlit firewood"
      boundedness: "the offering, the firewood, the altar, and the furrow that becomes filled"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1KI.18:30-1KI.18:31"
  - id: M2
    description: "Cry for fire so this people know the Lord and turn back; fire consumes the offering, wood, water, stones, and soil; the people fall and confess"
    operator: test
    roles:
      formBearer: "this people, as those who are to know the Lord God"
      formServer: "Elijah, who names himself servant"
      formDissolver: "none named"
      law: "the Lord God of Abraham, Isaac, and Israel is to answer this day with fire"
    discriminators:
      telos: "let this people know You are the God of Israel and the Lord God, and turn the heart of this people back"
      boundedness: "this day; fire as the requested answer; Elijah's servant-work"
      trajectory: "undecided"
      reference: "participation"
    witness: "1KI.18:32-1KI.18:35"
  - id: M3
    description: "Seize the prophets of Baal so none escape, bring them down to the Brook Kishon, and slaughter them"
    operator: bound-contain
    roles:
      formBearer: "the prophets of Baal"
      formServer: "the people who seize them, and Elijah"
      formDissolver: "none named"
      law: "Let not one of them escape"
    discriminators:
      telos: "seize the prophets of Baal; let not one of them escape"
      boundedness: "seizure; the Brook Kishon as the place they are brought down"
      trajectory: "ray"
      reference: "undecided"
    witness: "1KI.18:36"
  - id: M4
    description: "Send Ahab up to eat and drink at a sound of rain; go up Carmel; send a servant seaward, who reports nothing, then command seven go-and-returns"
    operator: test
    roles:
      formBearer: "Elijah's word that there is a sound of rain"
      formServer: "the servant"
      formDissolver: "none named"
      law: "go up and look toward the sea; go again seven times and return seven times"
    discriminators:
      telos: "Ahab is to eat and drink because there is a sound of rain; the servant is to look toward the sea"
      boundedness: "the top of Carmel; toward the sea; seven times as a commanded count"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1KI.18:37-1KI.18:39"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never says who built the altar or cut the furrow, and it never shows rain actually falling."
  counterevidence: "The fire licks stones and soil beyond the watered offering, and the first seaward look finds nothing after Elijah names a sound of rain."
  failedScalePort: "The fire's consumption of a local offering and furrow does not reappear as the same relation in Ahab's meal or in the servant's empty look toward the sea."
  falsify: "Fire that did not fall, or a people who did not name the Lord as God, would undo the test-and-confession move; seven completed returns with rain shown would close the watch this span leaves open."
confidenceLedger:
  - id: c1
    claim: "Elijah has four pots of water poured on the whole burnt offering and the unlit firewood, then a second time and a third time."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.18:30'}]
    inference: null
  - id: c2
    claim: "The water ran all about the altar, and the furrow became filled with water."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.18:31'}]
    inference: null
  - id: c3
    claim: "Elijah asks the Lord God of Abraham, Isaac, and Israel to answer this day with fire, so this people know He is the God of Israel and Elijah His servant, and so their heart turns back."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.18:32'}, {grade: OSB, ref: '1KI.18:33'}]
    inference: null
  - id: c4
    claim: "Fire fell from the Lord out of the heaven and consumed the whole burnt offering, the firewood, and the water in the furrow, and licked up the stones and the soil."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.18:34'}]
    inference: null
  - id: c5
    claim: "All the people fell on their faces and said, 'Truly, the Lord is God; He is God.'"
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.18:35'}]
    inference: null
  - id: c6
    claim: "The people seized the prophets of Baal; Elijah brought them down to the Brook Kishon and slaughtered them."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.18:36'}]
    inference: null
  - id: c7
    claim: "Elijah tells Ahab to go up, eat and drink, for there is a sound of rain; Ahab goes up to eat and drink, and Elijah goes up to the top of Carmel and bows with his face between his knees."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.18:37'}, {grade: OSB, ref: '1KI.18:38'}]
    inference: null
  - id: c8
    claim: "The servant looked toward the sea and said, 'There is nothing'; Elijah said, 'Go again seven times, and return to me seven times.'"
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.18:39'}]
    inference: null
  - id: c11
    claim: "Elijah asks the Lord to answer this day with fire so the people know He is God; fire consumes the offering and they say, Truly the Lord is God."
    rating: derived
    evidence: [{grade: OSB, ref: '1KI.18:32'}, {grade: OSB, ref: '1KI.18:33'}, {grade: OSB, ref: '1KI.18:34'}, {grade: OSB, ref: '1KI.18:35'}]
    inference: "18:32–33 ask for a fire-answer so the people know; 18:34–35 the fire falls and they confess He is God."
textDefects:
  []
projection:
  status: approved
  note: "Elijah asks the Lord to answer this day with fire so the people know He is God; fire consumes the offering and they say, Truly the Lord is God. Elijah has four pots of water poured on the whole burnt offering and the unlit firewood, then a second time and a third time (1 Kings 18:30). The water ran all about the altar, and the furrow became filled with water (1 Kings 18:31). The people seized the prophets of Baal; Elijah brought them down to the Brook Kishon and slaughtered them (1 Kings 18:36)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c11]
  threadIds: [test]
  threadClaims:
    test: [c11]
---

# 1 Kings 18:30–39 — Symbolic Lens

**Span:** 1KI.18:30–1KI.18:39  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** prophetic narrative: a watered whole burnt offering answered by fire, a public confession, a slaughter at a brook, and an unfinished watch for rain

**Actors and stated stakes:** Elijah, those who pour the water, the Lord, all the people, the prophets of Baal, Ahab, Elijah's servant

**Narrative or argumentative sequence:**

1. Elijah has four pots of water poured on the whole burnt offering and the unlit firewood, then a second time and a third time.
2. the water runs all about the altar and fills the furrow.
3. Elijah cries out to heaven to the Lord God of Abraham, Isaac, and Israel, asking to be answered this day with fire so the people know He is the God of Israel and Elijah His servant, and so their heart turns back.
4. fire falls from the Lord out of the heaven and consumes the offering, the firewood, and the water in the furrow, and licks up the stones and the soil.
5. all the people fall on their faces and say the Lord is God.
6. Elijah has the prophets of Baal seized so none escape, brings them down to the Brook Kishon, and slaughters them.
7. he tells Ahab to go up, eat, and drink, because there is a sound of rain.
8. Ahab goes up to eat and drink.
9. Elijah goes up to the top of Carmel, bows on the ground, and puts his face between his knees.
10. he sends his servant up to look toward the sea.
11. the servant looks and says there is nothing.
12. Elijah tells him to go again seven times and return seven times.

**Explicit norms and causes:** Pour the water on the offering and firewood, and do it a second and third time; the Lord God of Abraham, Isaac, and Israel is asked to answer this day with fire; the people are to know He is the God of Israel and the Lord God; Elijah names himself servant and says he does these works for the Lord's sake; their heart is to turn back; seize the prophets of Baal and let not one escape; Ahab is to go up, eat, and drink, for there is a sound of rain; the servant is to go up and look toward the sea, then go again seven times and return seven times

**Ending or unresolved state:** The span closes on the servant's report that there is nothing and on the command to go and return seven times; rain is named as a sound but is not shown falling, and the seven looks are not carried out here

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Have water poured three times on the whole burnt offering and unlit firewood until it runs about the altar and fills the furrow | bound / contain; law = the command to bring four pots and pour, then a second time, then a third time | telos: pour the water on the whole burnt offering and on the unlit firewood; boundedness: the offering, the firewood, the altar, and the furrow that becomes filled; trajectory: undecided; reference: undecided | 1KI.18:30-1KI.18:31 |
| Cry for fire so this people know the Lord and turn back; fire consumes the offering, wood, water, stones, and soil; the people fall and confess | test; law = the Lord God of Abraham, Isaac, and Israel is to answer this day with fire | telos: let this people know You are the God of Israel and the Lord God, and turn the heart of this people back; boundedness: this day; fire as the requested answer; Elijah's servant-work; trajectory: undecided; reference: participation | 1KI.18:32-1KI.18:35 |
| Seize the prophets of Baal so none escape, bring them down to the Brook Kishon, and slaughter them | bound / contain; law = Let not one of them escape | telos: seize the prophets of Baal; let not one of them escape; boundedness: seizure; the Brook Kishon as the place they are brought down; trajectory: ray; reference: undecided | 1KI.18:36 |
| Send Ahab up to eat and drink at a sound of rain; go up Carmel; send a servant seaward, who reports nothing, then command seven go-and-returns | test; law = go up and look toward the sea; go again seven times and return seven times | telos: Ahab is to eat and drink because there is a sound of rain; the servant is to look toward the sea; boundedness: the top of Carmel; toward the sea; seven times as a commanded count; trajectory: undecided; reference: undecided | 1KI.18:37-1KI.18:39 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never says who built the altar or cut the furrow, and it never shows rain actually falling.
- **Counterevidence or residue:** The fire licks stones and soil beyond the watered offering, and the first seaward look finds nothing after Elijah names a sound of rain.
- **Failed scale port:** The fire's consumption of a local offering and furrow does not reappear as the same relation in Ahab's meal or in the servant's empty look toward the sea.
- **What would falsify or revise the reading:** Fire that did not fall, or a people who did not name the Lord as God, would undo the test-and-confession move; seven completed returns with rain shown would close the watch this span leaves open.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Elijah has four pots of water poured on the whole burnt offering and the unlit firewood, then a second time and a third time. | attested | 1KI.18:30 | Direct |
| The water ran all about the altar, and the furrow became filled with water. | attested | 1KI.18:31 | Direct |
| Elijah asks the Lord God of Abraham, Isaac, and Israel to answer this day with fire, so this people know He is the God of Israel and Elijah His servant, and so their heart turns back. | attested | 1KI.18:32, 1KI.18:33 | Direct |
| Fire fell from the Lord out of the heaven and consumed the whole burnt offering, the firewood, and the water in the furrow, and licked up the stones and the soil. | attested | 1KI.18:34 | Direct |
| All the people fell on their faces and said, 'Truly, the Lord is God; He is God.' | attested | 1KI.18:35 | Direct |
| The people seized the prophets of Baal; Elijah brought them down to the Brook Kishon and slaughtered them. | attested | 1KI.18:36 | Direct |
| Elijah tells Ahab to go up, eat and drink, for there is a sound of rain; Ahab goes up to eat and drink, and Elijah goes up to the top of Carmel and bows with his face between his knees. | attested | 1KI.18:37, 1KI.18:38 | Direct |
| The servant looked toward the sea and said, 'There is nothing'; Elijah said, 'Go again seven times, and return to me seven times.' | attested | 1KI.18:39 | Direct |
| Elijah asks the Lord to answer this day with fire so the people know He is God; fire consumes the offering and they say, Truly the Lord is God. | derived | 1KI.18:32, 1KI.18:33, 1KI.18:34, 1KI.18:35 | 18:32–33 ask for a fire-answer so the people know; 18:34–35 the fire falls and they confess He is God. |
