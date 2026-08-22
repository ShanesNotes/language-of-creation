---
schemaId: loc.lens-readout.v1
pericopeId: EXO.12:1-EXO.12:11
citation: "Exodus 12:1–11"
bookCode: EXO
chapterIds: [EXO.12]
historicalArc:
  genre: "divine speech of calendar and ritual command to Moses and Aaron in Egypt, not an enacted night"
  actors: "the Lord, Moses, Aaron, the congregation of the children of Israel, every man, family households, a neighbor next to the house, the whole assembly of the congregation of Israel"
  sequence: "the Lord speaks to Moses and Aaron in the land of Egypt; this month is to be their beginning of months and the first month of the year; they are to tell all the congregation that on the tenth day every man takes a lamb for his home; if a household is too few, he and his nearest neighbor take one according to the number of souls and each one's needs; the lamb is to be an unblemished male of the first year from the sheep or the kids; they keep it until the fourteenth day, and the whole assembly kills it at twilight; they put some of the blood on the two doorposts and the lintel of the houses where they eat it; they eat the flesh that night, roasted in fire, with unleavened bread and bitter herbs; they are not to eat it raw or boiled with water, but roasted, head with legs and entrails; none of it is to remain until morning, they are not to break a bone of it, and what remains until morning they burn with fire; they eat it with belt, sandals, and staff, in haste; it is the Lord's Pascha"
  norms: "this month is the beginning of months and first of the year; take a lamb on the tenth for each home; if too few, share with the neighbor by souls and needs; lamb without blemish, male of the first year, from sheep or kids; keep until the fourteenth; the whole assembly kills it at twilight; blood on the two doorposts and lintel of the houses where they eat; eat the flesh that night roasted with unleavened bread and bitter herbs; not raw, not boiled with water; roasted head with legs and entrails; none remain until morning; do not break a bone; burn what remains; eat with belt, sandals, staff, in haste; it is the Lord's Pascha"
  ending: "the speech closes by naming the hasty, travel-dressed eating as the Lord's Pascha; it does not show anyone taking, killing, marking, or eating, and it does not show a departure or any effect of the blood"
moves:
  - id: M1
    description: "take a specified lamb for each household on the tenth day, sharing with a neighbor if the house is too few"
    operator: bound-contain
    roles:
      formBearer: "the family household / home that is to have a lamb"
      formServer: "every man who takes a lamb, and the neighbor who shares it"
      formDissolver: "none named"
      law: "on the tenth day a lamb for each home, counted by souls and needs; without blemish, a male of the first year, from the sheep or the kids"
    discriminators:
      telos: "each home is to have a lamb matched to household, souls, and need"
      boundedness: "the tenth day of this month; family households and the neighbor next to the house; number of souls and each one's needs"
      trajectory: "undecided"
      reference: "participation: two neighboring houses may share one lamb by soul-count without becoming one household"
    witness: "EXO.12:3-EXO.12:5"
  - id: M2
    description: "keep the lamb until the fourteenth day and kill it at twilight as a whole assembly"
    operator: bound-contain
    roles:
      formBearer: "the kept lamb"
      formServer: "the whole assembly of the congregation of Israel"
      formDissolver: "none named"
      law: "keep it until the fourteenth day of the same month; the whole assembly shall kill it at twilight"
    discriminators:
      telos: "the kept lamb is killed at twilight by the whole assembly"
      boundedness: "the fourteenth day of the same month; twilight; the whole assembly of the congregation of Israel"
      trajectory: "ray"
      reference: "participation: the whole assembly kills together under one date and hour"
    witness: "EXO.12:6"
  - id: M3
    description: "put some of the blood on the two doorposts and on the lintel of the houses where they eat it"
    operator: bound-contain
    roles:
      formBearer: "the houses where they eat it"
      formServer: "those who put the blood on the openings"
      formDissolver: "none named"
      law: "blood on the two doorposts and on the lintel of the houses where they eat it"
    discriminators:
      telos: "blood is placed on the doorposts and lintel of the houses where they eat the lamb"
      boundedness: "two doorposts and lintel; the houses where they eat it"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EXO.12:7"
  - id: M4
    description: "eat the flesh that night roasted whole with unleavened bread and bitter herbs, leave none until morning, and eat it in haste as the Lord's Pascha"
    operator: bound-contain
    roles:
      formBearer: "the lamb as eaten flesh, head, legs, entrails, and unbroken bone"
      formServer: "those who roast, eat, and burn what remains"
      formDissolver: "none named"
      law: "eat that night roasted in fire with unleavened bread and bitter herbs; not raw or boiled with water; none remain until morning; do not break a bone; burn the remainder; eat belted, sandaled, staffed, in haste; it is the Lord's Pascha"
    discriminators:
      telos: "they eat the flesh that night as the Lord's Pascha, roasted, with unleavened bread and bitter herbs, in haste"
      boundedness: "that night and the morning cutoff; fire not water; head with legs and entrails; unbroken bone; belt, sandals, staff, and haste"
      trajectory: "ray"
      reference: "participation: eaters share one roasted lamb with bread and herbs while the bone is not broken"
    witness: "EXO.12:8-EXO.12:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show the meal enacted, a going out, or a purpose for the blood on the door."
  counterevidence: "The tenth-day and fourteenth-day counts are calendar dating, and the lamb may come from the sheep or the kids without one species ruling the command."
  failedScalePort: "Household taking and assembly killing are successive stages of one command, not the same relation shown at two scales."
  falsify: "An in-span verse that showed the eating done, named a strike on the house, or sent the people out would revise this from command-only limits to a completed night."
confidenceLedger:
  - id: c1
    claim: "The Lord spoke to Moses and Aaron in the land of Egypt."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:1'}]
    inference: null
  - id: c2
    claim: "This month shall be their beginning of months and the first month of the year to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:2'}]
    inference: null
  - id: c3
    claim: "On the tenth day of this month every man shall take a lamb according to the family households, a lamb for each home."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:3'}]
    inference: null
  - id: c4
    claim: "If a household is too few, he and his neighbor next to his house take it according to the number of souls and each one's needs."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:4'}]
    inference: null
  - id: c5
    claim: "The lamb shall be without blemish, a male of the first year, taken from the sheep or the kids."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:5'}]
    inference: null
  - id: c6
    claim: "They shall keep it until the fourteenth day of the same month, and the whole assembly of the congregation of Israel shall kill it at twilight."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:6'}]
    inference: null
  - id: c7
    claim: "They shall take some of the blood and put it on the two doorposts and on the lintel of the houses where they eat it."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:7'}]
    inference: null
  - id: c8
    claim: "They shall eat the flesh on that night, roasted in fire, with unleavened bread and bitter herbs."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:8'}]
    inference: null
  - id: c9
    claim: "They shall not eat it raw or boiled with water, but roasted in fire, its head with its legs and its entrails."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:9'}]
    inference: null
  - id: c10
    claim: "None of it shall remain until morning; they shall not break a bone of it; what remains until morning they shall burn with fire."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:10'}]
    inference: null
  - id: c11
    claim: "They shall eat it with a belt on the waist, sandals on the feet, and a staff in the hand, in haste; it is the Lord's Pascha."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.12:11'}]
    inference: null
textDefects:
  - ref: EXO.12:1
    kind: mash
    note: "verse 1 includes the month speech that verse 2 repeats in full"
  - ref: EXO.12:2
    kind: mash
    note: "leading extra single quote on the repeated month speech"
  - ref: EXO.12:9
    kind: mash
    note: "hyphen glues fire to its"
projection:
  status: approved
  note: "The Lord spoke to Moses and Aaron in the land of Egypt (Exodus 12:1). This month shall be their beginning of months and the first month of the year to them (Exodus 12:2). On the tenth day of this month every man shall take a lamb according to the family households, a lamb for each home (Exodus 12:3). If a household is too few, he and his neighbor next to his house take it according to the number of souls and each one's needs (Exodus 12:4). The lamb shall be without blemish, a male of the first year, taken from the sheep or the kids (Exodus 12:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# Exodus 12:1–11 — Symbolic Lens

**Span:** EXO.12:1–EXO.12:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** divine speech of calendar and ritual command to Moses and Aaron in Egypt, not an enacted night

**Actors and stated stakes:** the Lord, Moses, Aaron, the congregation of the children of Israel, every man, family households, a neighbor next to the house, the whole assembly of the congregation of Israel

**Narrative or argumentative sequence:**

1. the Lord speaks to Moses and Aaron in the land of Egypt.
2. this month is to be their beginning of months and the first month of the year.
3. they are to tell all the congregation that on the tenth day every man takes a lamb for his home.
4. if a household is too few, he and his nearest neighbor take one according to the number of souls and each one's needs.
5. the lamb is to be an unblemished male of the first year from the sheep or the kids.
6. they keep it until the fourteenth day, and the whole assembly kills it at twilight.
7. they put some of the blood on the two doorposts and the lintel of the houses where they eat it.
8. they eat the flesh that night, roasted in fire, with unleavened bread and bitter herbs.
9. they are not to eat it raw or boiled with water, but roasted, head with legs and entrails.
10. none of it is to remain until morning, they are not to break a bone of it, and what remains until morning they burn with fire.
11. they eat it with belt, sandals, and staff, in haste.
12. it is the Lord's Pascha.

**Explicit norms and causes:** this month is the beginning of months and first of the year; take a lamb on the tenth for each home; if too few, share with the neighbor by souls and needs; lamb without blemish, male of the first year, from sheep or kids; keep until the fourteenth; the whole assembly kills it at twilight; blood on the two doorposts and lintel of the houses where they eat; eat the flesh that night roasted with unleavened bread and bitter herbs; not raw, not boiled with water; roasted head with legs and entrails; none remain until morning; do not break a bone; burn what remains; eat with belt, sandals, staff, in haste; it is the Lord's Pascha

**Ending or unresolved state:** the speech closes by naming the hasty, travel-dressed eating as the Lord's Pascha; it does not show anyone taking, killing, marking, or eating, and it does not show a departure or any effect of the blood

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| take a specified lamb for each household on the tenth day, sharing with a neighbor if the house is too few | bound / contain; law = on the tenth day a lamb for each home, counted by souls and needs; without blemish, a male of the first year, from the sheep or the kids | telos: each home is to have a lamb matched to household, souls, and need; boundedness: the tenth day of this month; family households and the neighbor next to the house; number of souls and each one's needs; trajectory: undecided; reference: participation: two neighboring houses may share one lamb by soul-count without becoming one household | EXO.12:3-EXO.12:5 |
| keep the lamb until the fourteenth day and kill it at twilight as a whole assembly | bound / contain; law = keep it until the fourteenth day of the same month; the whole assembly shall kill it at twilight | telos: the kept lamb is killed at twilight by the whole assembly; boundedness: the fourteenth day of the same month; twilight; the whole assembly of the congregation of Israel; trajectory: ray; reference: participation: the whole assembly kills together under one date and hour | EXO.12:6 |
| put some of the blood on the two doorposts and on the lintel of the houses where they eat it | bound / contain; law = blood on the two doorposts and on the lintel of the houses where they eat it | telos: blood is placed on the doorposts and lintel of the houses where they eat the lamb; boundedness: two doorposts and lintel; the houses where they eat it; trajectory: undecided; reference: undecided | EXO.12:7 |
| eat the flesh that night roasted whole with unleavened bread and bitter herbs, leave none until morning, and eat it in haste as the Lord's Pascha | bound / contain; law = eat that night roasted in fire with unleavened bread and bitter herbs; not raw or boiled with water; none remain until morning; do not break a bone; burn the remainder; eat belted, sandaled, staffed, in haste; it is the Lord's Pascha | telos: they eat the flesh that night as the Lord's Pascha, roasted, with unleavened bread and bitter herbs, in haste; boundedness: that night and the morning cutoff; fire not water; head with legs and entrails; unbroken bone; belt, sandals, staff, and haste; trajectory: ray; reference: participation: eaters share one roasted lamb with bread and herbs while the bone is not broken | EXO.12:8-EXO.12:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show the meal enacted, a going out, or a purpose for the blood on the door.
- **Counterevidence or residue:** The tenth-day and fourteenth-day counts are calendar dating, and the lamb may come from the sheep or the kids without one species ruling the command.
- **Failed scale port:** Household taking and assembly killing are successive stages of one command, not the same relation shown at two scales.
- **What would falsify or revise the reading:** An in-span verse that showed the eating done, named a strike on the house, or sent the people out would revise this from command-only limits to a completed night.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Lord spoke to Moses and Aaron in the land of Egypt. | attested | EXO.12:1 | Direct |
| This month shall be their beginning of months and the first month of the year to them. | attested | EXO.12:2 | Direct |
| On the tenth day of this month every man shall take a lamb according to the family households, a lamb for each home. | attested | EXO.12:3 | Direct |
| If a household is too few, he and his neighbor next to his house take it according to the number of souls and each one's needs. | attested | EXO.12:4 | Direct |
| The lamb shall be without blemish, a male of the first year, taken from the sheep or the kids. | attested | EXO.12:5 | Direct |
| They shall keep it until the fourteenth day of the same month, and the whole assembly of the congregation of Israel shall kill it at twilight. | attested | EXO.12:6 | Direct |
| They shall take some of the blood and put it on the two doorposts and on the lintel of the houses where they eat it. | attested | EXO.12:7 | Direct |
| They shall eat the flesh on that night, roasted in fire, with unleavened bread and bitter herbs. | attested | EXO.12:8 | Direct |
| They shall not eat it raw or boiled with water, but roasted in fire, its head with its legs and its entrails. | attested | EXO.12:9 | Direct |
| None of it shall remain until morning; they shall not break a bone of it; what remains until morning they shall burn with fire. | attested | EXO.12:10 | Direct |
| They shall eat it with a belt on the waist, sandals on the feet, and a staff in the hand, in haste; it is the Lord's Pascha. | attested | EXO.12:11 | Direct |
