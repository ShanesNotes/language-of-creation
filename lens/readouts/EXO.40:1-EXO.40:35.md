---
schemaId: loc.lens-readout.v1
pericopeId: EXO.40:1-EXO.40:35
citation: "Exodus 40:1–35"
bookCode: EXO
chapterIds: [EXO.40]
historicalArc:
  genre: "command-and-fulfillment narrative of the tabernacle of testimony’s first setup after the departure from Egypt"
  actors: "the Lord, Moses, Aaron and his sons, the children of Israel"
  sequence: "The Lord speaks to Moses and, on the first day of the first month, the new moon, tells him to set up the tabernacle of testimony; Moses is to put the ark of the testimony in it and cover the ark with the veil, bring in the table and its offering and the lamp-stand and its lamps, set the gold incense altar before the ark and put up the door veil, and set the burnt-offering altar before the door; he is to put a cover over the tabernacle and consecrate everything pertaining to it, then anoint the tabernacle, its utensils, and the burnt-offering altar so they are holy and the altar most holy; he is to bring Aaron and his sons to the doors, wash them with water, put the holy garments on Aaron and anoint him to minister as priest, put garments on the sons, and anoint them as their father for an everlasting priesthood throughout their generations; Moses does according to all the Lord commanded him; in the first month of the second year after their departure from Egypt, on the first day of the month, the tabernacle is set up; Moses sets up the tabernacle with capitals, bars, and posts, spreads the curtains and puts the upper veil on it, puts the testimonies into the ark and inserts its poles, brings the ark in and hangs the covering veil to partition it off, places the table on the north outside the veil with the offertory bread, the lamp-stand on the south with its lamps before the Lord, the gold altar in front of the veil with the incense compound, and the burnt-offering altar before the doors, then sets the court all around and finishes all the work; the cloud covers the tabernacle of testimony and the Lord’s glory fills it, and Moses is not able to enter because the cloud overshadowed it; whenever the cloud ascended from the tabernacle, Israel prepared to depart with their belongings, but if it did not ascend they did not prepare until it did; throughout all their journeys, before all Israel, the cloud was above the tabernacle by day and fire over it by night"
  norms: "The Lord commands the dated setup, the named placements, the anointing, and the priestly washing and vesting; Moses does according to all the Lord commanded him, and later steps repeat “as the Lord commanded Moses”; anointing consecrates the tabernacle and utensils as holy and the burnt-offering altar as most holy; Aaron’s house is anointed to minister as priests, and their anointing is an everlasting priesthood throughout their generations; Israel does not prepare to depart until the cloud ascended"
  ending: "The stored span closes with the cloud above the tabernacle by day and fire over it by night throughout Israel’s journeys, Moses still not able to enter the filled tent; verses 33–35 are not shown"
moves:
  - id: M1
    description: "command Moses to set up and anoint the tabernacle of testimony and to wash, vest, and anoint Aaron and his sons as priests"
    operator: bound-contain
    roles:
      formBearer: "the tabernacle of testimony"
      formServer: "Moses"
      formDissolver: "none named"
      law: "the Lord’s spoken command to set it up on the first day of the first month and to consecrate things and priests as spoken"
    discriminators:
      telos: "set up the tabernacle of testimony, make it holy, and appoint Aaron’s house to minister as priests"
      boundedness: "the first day of the first month, the new moon; placements in the tent, before the ark, at the door; washing at the doors of the tabernacle of testimony"
      trajectory: "undecided"
      reference: "participation: the ark is covered with the veil, not replaced by it; the sons are anointed as their father so they may minister as priests"
    witness: "EXO.40:1-EXO.40:13"
  - id: M2
    description: "erect the tabernacle, partition the ark with the covering veil, place the furnishings, and finish the work as commanded"
    operator: bound-contain
    roles:
      formBearer: "the tabernacle of testimony"
      formServer: "Moses"
      formDissolver: "none named"
      law: "according to all the Lord commanded him, marked as “as the Lord commanded Moses”"
    discriminators:
      telos: "Moses finished all the work according to the Lord’s command"
      boundedness: "the first day of the first month of the second year; the erected tent, the veil that partitions off the ark, north and south placements outside the veil, the court all around the tabernacle and the altar"
      trajectory: "undecided"
      reference: "participation: the testimonies are put into the ark; the table, lamp-stand, and gold altar stand outside or in front of the veil that partitions the ark"
    witness: "EXO.40:14-EXO.40:27"
  - id: M3
    description: "cover and fill the tabernacle with the cloud and the Lord’s glory so that Moses cannot enter"
    operator: bound-contain
    roles:
      formBearer: "the tabernacle of testimony"
      formServer: "none named"
      formDissolver: "none named"
      law: "Moses was not able to enter because the cloud overshadowed it and the glory of the Lord filled the tabernacle"
    discriminators:
      telos: "the tabernacle was filled with the Lord’s glory"
      boundedness: "the tabernacle of testimony as the place covered, overshadowed, and filled, which Moses cannot enter"
      trajectory: "undecided"
      reference: "participation: the cloud covers and overshadows the tabernacle and the glory fills it, without being named as the tabernacle itself"
    witness: "EXO.40:28-EXO.40:29"
  - id: M4
    description: "govern Israel’s departures by whether the cloud ascended, with cloud by day and fire by night over the tabernacle"
    operator: bound-contain
    roles:
      formBearer: "the children of Israel"
      formServer: "none named"
      formDissolver: "none named"
      law: "they did not prepare to depart until the cloud ascended"
    discriminators:
      telos: "Israel prepares to depart when the cloud ascended from the tabernacle and waits when it did not"
      boundedness: "the cloud’s rest or ascent from the tabernacle, throughout all their journeys, before all Israel"
      trajectory: "undecided"
      reference: "participation: the cloud and fire remain above or over the tabernacle rather than replacing it"
    witness: "EXO.40:30-EXO.40:32"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The new-moon date, the second-year count after Egypt, and the everlasting-priesthood formula remain calendar and legal registers the operators do not carry."
  counterevidence: "The Lord’s speech orders Aaron and his sons washed, vested, and anointed at the doors, yet the dated erection account never narrates those priestly acts even while verse 14 already says Moses did all that was commanded."
  failedScalePort: "The cloud that keeps Moses from entering the filled tent does not repeat the same relation when it later governs Israel’s marches, because filling blocks entry while ascent releases departure."
  falsify: "An in-span narration of Aaron’s washing and vesting, or stored wording for verses 33–35 that continues the close, would revise the claim that the work ends as a furnished, filled tent without showing the priests installed."
confidenceLedger:
  - id: c1
    claim: "On the first day of the first month, the new moon, the Lord commands Moses to set up the tabernacle of testimony."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:1'}, {grade: OSB, ref: 'EXO.40:2'}]
    inference: null
  - id: c2
    claim: "Moses is to put the ark of the testimony in the tabernacle and cover the ark with the veil."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:3'}]
    inference: null
  - id: c3
    claim: "Anointing consecrates the tabernacle and everything in it as holy, and the altar of burnt offerings as most holy."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:8'}, {grade: OSB, ref: 'EXO.40:9'}]
    inference: null
  - id: c4
    claim: "Moses is to bring Aaron and his sons to the doors, wash them with water, put the holy garments on Aaron, and anoint and consecrate him that he may minister as priest; the sons are anointed as their father, and their anointing is an everlasting priesthood throughout their generations."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:10'}, {grade: OSB, ref: 'EXO.40:11'}, {grade: OSB, ref: 'EXO.40:12'}, {grade: OSB, ref: 'EXO.40:13'}]
    inference: null
  - id: c5
    claim: "Thus Moses did; according to all the Lord commanded him, so he did."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:14'}]
    inference: null
  - id: c6
    claim: "In the first month of the second year after their departure from Egypt, on the first day of the month, the tabernacle was set up."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:15'}]
    inference: null
  - id: c7
    claim: "Moses put the testimonies into the ark, brought the ark into the tabernacle, hung up the veil of the covering, and partitioned off the ark of the testimony, as the Lord commanded Moses."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:18'}, {grade: OSB, ref: 'EXO.40:19'}]
    inference: null
  - id: c8
    claim: "He set up the court all around the tabernacle and the altar, and Moses finished all the work."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:27'}]
    inference: null
  - id: c9
    claim: "The cloud covered the tabernacle of testimony, and the tabernacle was filled with the Lord’s glory."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:28'}]
    inference: null
  - id: c10
    claim: "Moses was not able to enter the tabernacle of testimony because the cloud overshadowed it, and the glory of the Lord filled the tabernacle."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:29'}]
    inference: null
  - id: c11
    claim: "Whenever the cloud ascended from the tabernacle, the children of Israel prepared to depart with their belongings; if the cloud did not ascend, they did not prepare to depart until the cloud ascended."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:30'}, {grade: OSB, ref: 'EXO.40:31'}]
    inference: null
  - id: c12
    claim: "Before all Israel, throughout all their journeys, the cloud was above the tabernacle by day, and fire was over it by night."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.40:32'}]
    inference: null
  - id: c16
    claim: "The tabernacle of testimony is filled with the Lord's glory, and the cloud remains above that tabernacle through the span's close."
    rating: derived
    evidence: [{grade: OSB, ref: 'EXO.40:28'}, {grade: OSB, ref: 'EXO.40:32'}]
    inference: "40:28 the tabernacle is filled with the Lord's glory; 40:32 the cloud is still above the tabernacle by day, and fire over it by night."
textDefects:
  - ref: EXO.40:33
    kind: missing
    note: "verse absent from scripture.db"
  - ref: EXO.40:34
    kind: missing
    note: "verse absent from scripture.db"
  - ref: EXO.40:35
    kind: missing-end
    note: "verse absent from scripture.db"
projection:
  status: approved
  note: "The tabernacle of testimony is filled with the Lord's glory, and the cloud remains above that tabernacle through the span's close. On the first day of the first month, the new moon, the Lord commands Moses to set up the tabernacle of testimony (Exodus 40:1–2). Moses is to put the ark of the testimony in the tabernacle and cover the ark with the veil (Exodus 40:3). Anointing consecrates the tabernacle and everything in it as holy, and the altar of burnt offerings as most holy (Exodus 40:8–9). Thus Moses did; according to all the Lord commanded him, so he did (Exodus 40:14)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c16]
  threadIds: [bound-contain]
  threadClaims:
    bound-contain: [c16]
---

# Exodus 40:1–35 — Symbolic Lens

**Span:** EXO.40:1–EXO.40:35  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** command-and-fulfillment narrative of the tabernacle of testimony’s first setup after the departure from Egypt

**Actors and stated stakes:** the Lord, Moses, Aaron and his sons, the children of Israel

**Narrative or argumentative sequence:**

1. The Lord speaks to Moses and, on the first day of the first month, the new moon, tells him to set up the tabernacle of testimony.
2. Moses is to put the ark of the testimony in it and cover the ark with the veil, bring in the table and its offering and the lamp-stand and its lamps, set the gold incense altar before the ark and put up the door veil, and set the burnt-offering altar before the door.
3. he is to put a cover over the tabernacle and consecrate everything pertaining to it, then anoint the tabernacle, its utensils, and the burnt-offering altar so they are holy and the altar most holy.
4. he is to bring Aaron and his sons to the doors, wash them with water, put the holy garments on Aaron and anoint him to minister as priest, put garments on the sons, and anoint them as their father for an everlasting priesthood throughout their generations.
5. Moses does according to all the Lord commanded him.
6. in the first month of the second year after their departure from Egypt, on the first day of the month, the tabernacle is set up.
7. Moses sets up the tabernacle with capitals, bars, and posts, spreads the curtains and puts the upper veil on it, puts the testimonies into the ark and inserts its poles, brings the ark in and hangs the covering veil to partition it off, places the table on the north outside the veil with the offertory bread, the lamp-stand on the south with its lamps before the Lord, the gold altar in front of the veil with the incense compound, and the burnt-offering altar before the doors, then sets the court all around and finishes all the work.
8. the cloud covers the tabernacle of testimony and the Lord’s glory fills it, and Moses is not able to enter because the cloud overshadowed it.
9. whenever the cloud ascended from the tabernacle, Israel prepared to depart with their belongings, but if it did not ascend they did not prepare until it did.
10. throughout all their journeys, before all Israel, the cloud was above the tabernacle by day and fire over it by night.

**Explicit norms and causes:** The Lord commands the dated setup, the named placements, the anointing, and the priestly washing and vesting; Moses does according to all the Lord commanded him, and later steps repeat “as the Lord commanded Moses”; anointing consecrates the tabernacle and utensils as holy and the burnt-offering altar as most holy; Aaron’s house is anointed to minister as priests, and their anointing is an everlasting priesthood throughout their generations; Israel does not prepare to depart until the cloud ascended

**Ending or unresolved state:** The stored span closes with the cloud above the tabernacle by day and fire over it by night throughout Israel’s journeys, Moses still not able to enter the filled tent; verses 33–35 are not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command Moses to set up and anoint the tabernacle of testimony and to wash, vest, and anoint Aaron and his sons as priests | bound / contain; law = the Lord’s spoken command to set it up on the first day of the first month and to consecrate things and priests as spoken | telos: set up the tabernacle of testimony, make it holy, and appoint Aaron’s house to minister as priests; boundedness: the first day of the first month, the new moon; placements in the tent, before the ark, at the door; washing at the doors of the tabernacle of testimony; trajectory: undecided; reference: participation: the ark is covered with the veil, not replaced by it; the sons are anointed as their father so they may minister as priests | EXO.40:1-EXO.40:13 |
| erect the tabernacle, partition the ark with the covering veil, place the furnishings, and finish the work as commanded | bound / contain; law = according to all the Lord commanded him, marked as “as the Lord commanded Moses” | telos: Moses finished all the work according to the Lord’s command; boundedness: the first day of the first month of the second year; the erected tent, the veil that partitions off the ark, north and south placements outside the veil, the court all around the tabernacle and the altar; trajectory: undecided; reference: participation: the testimonies are put into the ark; the table, lamp-stand, and gold altar stand outside or in front of the veil that partitions the ark | EXO.40:14-EXO.40:27 |
| cover and fill the tabernacle with the cloud and the Lord’s glory so that Moses cannot enter | bound / contain; law = Moses was not able to enter because the cloud overshadowed it and the glory of the Lord filled the tabernacle | telos: the tabernacle was filled with the Lord’s glory; boundedness: the tabernacle of testimony as the place covered, overshadowed, and filled, which Moses cannot enter; trajectory: undecided; reference: participation: the cloud covers and overshadows the tabernacle and the glory fills it, without being named as the tabernacle itself | EXO.40:28-EXO.40:29 |
| govern Israel’s departures by whether the cloud ascended, with cloud by day and fire by night over the tabernacle | bound / contain; law = they did not prepare to depart until the cloud ascended | telos: Israel prepares to depart when the cloud ascended from the tabernacle and waits when it did not; boundedness: the cloud’s rest or ascent from the tabernacle, throughout all their journeys, before all Israel; trajectory: undecided; reference: participation: the cloud and fire remain above or over the tabernacle rather than replacing it | EXO.40:30-EXO.40:32 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The new-moon date, the second-year count after Egypt, and the everlasting-priesthood formula remain calendar and legal registers the operators do not carry.
- **Counterevidence or residue:** The Lord’s speech orders Aaron and his sons washed, vested, and anointed at the doors, yet the dated erection account never narrates those priestly acts even while verse 14 already says Moses did all that was commanded.
- **Failed scale port:** The cloud that keeps Moses from entering the filled tent does not repeat the same relation when it later governs Israel’s marches, because filling blocks entry while ascent releases departure.
- **What would falsify or revise the reading:** An in-span narration of Aaron’s washing and vesting, or stored wording for verses 33–35 that continues the close, would revise the claim that the work ends as a furnished, filled tent without showing the priests installed.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| On the first day of the first month, the new moon, the Lord commands Moses to set up the tabernacle of testimony. | attested | EXO.40:1, EXO.40:2 | Direct |
| Moses is to put the ark of the testimony in the tabernacle and cover the ark with the veil. | attested | EXO.40:3 | Direct |
| Anointing consecrates the tabernacle and everything in it as holy, and the altar of burnt offerings as most holy. | attested | EXO.40:8, EXO.40:9 | Direct |
| Moses is to bring Aaron and his sons to the doors, wash them with water, put the holy garments on Aaron, and anoint and consecrate him that he may minister as priest; the sons are anointed as their father, and their anointing is an everlasting priesthood throughout their generations. | attested | EXO.40:10, EXO.40:11, EXO.40:12, EXO.40:13 | Direct |
| Thus Moses did; according to all the Lord commanded him, so he did. | attested | EXO.40:14 | Direct |
| In the first month of the second year after their departure from Egypt, on the first day of the month, the tabernacle was set up. | attested | EXO.40:15 | Direct |
| Moses put the testimonies into the ark, brought the ark into the tabernacle, hung up the veil of the covering, and partitioned off the ark of the testimony, as the Lord commanded Moses. | attested | EXO.40:18, EXO.40:19 | Direct |
| He set up the court all around the tabernacle and the altar, and Moses finished all the work. | attested | EXO.40:27 | Direct |
| The cloud covered the tabernacle of testimony, and the tabernacle was filled with the Lord’s glory. | attested | EXO.40:28 | Direct |
| Moses was not able to enter the tabernacle of testimony because the cloud overshadowed it, and the glory of the Lord filled the tabernacle. | attested | EXO.40:29 | Direct |
| Whenever the cloud ascended from the tabernacle, the children of Israel prepared to depart with their belongings; if the cloud did not ascend, they did not prepare to depart until the cloud ascended. | attested | EXO.40:30, EXO.40:31 | Direct |
| Before all Israel, throughout all their journeys, the cloud was above the tabernacle by day, and fire was over it by night. | attested | EXO.40:32 | Direct |
| The tabernacle of testimony is filled with the Lord's glory, and the cloud remains above that tabernacle through the span's close. | derived | EXO.40:28, EXO.40:32 | 40:28 the tabernacle is filled with the Lord's glory; 40:32 the cloud is still above the tabernacle by day, and fire over it by night. |
