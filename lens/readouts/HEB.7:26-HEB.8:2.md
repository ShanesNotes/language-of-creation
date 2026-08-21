---
schemaId: loc.lens-readout.v1
pericopeId: HEB.7:26-HEB.8:2
citation: Hebrews 7:26–8:2
bookCode: HEB
chapterIds: [HEB.7, HEB.8]
historicalArc:
  genre: epistle argument; high priest compared, then seated in the heavens
  actors: us; such a High Priest / the Son; those high priests; the law; the word of the oath; the Majesty in the heavens
  sequence: "such a High Priest is fitting, holy, harmless, undefiled, separate from sinners, become higher than the heavens; He does not need daily sacrifices, first for His own sins then for the people's, for He offered Himself once for all; the law appoints men who have weakness, the oath after the law appoints the Son perfected forever; the main point: we have such a High Priest seated at the right hand of the throne of the Majesty in the heavens, a minister of the sanctuary and of the true tabernacle which the Lord erected, not man"
  norms: once for all versus daily; oath after the law; Lord-erected tabernacle versus man
  ending: He is seated as minister of the true tabernacle; the earthly service is not described here
moves:
  - id: M1
    description: name a High Priest fitting, separate from sinners, become higher than the heavens, who offered Himself once for all rather than daily
    operator: descend-return
    roles:
      formBearer: the High Priest who offered Himself
      formServer: none named
      formDissolver: none named
      law: this He did once for all when He offered up Himself
    discriminators:
      telos: complete the offering and be higher than the heavens
      boundedness: once for all; higher than the heavens
      trajectory: loop of offering Himself then being seated (stated in the next move)
      reference: He offered Himself; He is not fused with those high priests
    witness: HEB.7:26-27
  - id: M2
    description: the law appoints weak men; the later oath appoints the Son perfected forever
    operator: invert
    roles:
      formBearer: the Son appointed by oath
      formServer: none named
      formDissolver: none named
      law: the word of the oath, which came after the law, appoints the Son who has been perfected forever
    discriminators:
      telos: replace weak daily priests with the perfected Son
      boundedness: the oath after the law
      trajectory: undecided
      reference: Son and the weak appointees remain distinct
    witness: HEB.7:28
  - id: M3
    description: we have such a High Priest seated at the right hand; minister of the sanctuary and of the true tabernacle the Lord erected, not man
    operator: bound-contain
    roles:
      formBearer: the High Priest we have
      formServer: none named
      formDissolver: none named
      law: the true tabernacle which the Lord erected, and not man
    discriminators:
      telos: seat Him as minister of the Lord-erected sanctuary
      boundedness: right hand of the throne; the true tabernacle
      trajectory: he remains seated through the close of the main point
      reference: minister of the tabernacle, not identified as the tabernacle
    witness: HEB.8:1-2
philology:
  - term: true tabernacle which the Lord erected, and not man
    rootFamily: "HEB.8:2"
    grammaticalWork: names the sanctuary as Lord-made against man-made
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: "The earthly tent's furniture is not listed. Once-for-all is not a calendar."
  counterevidence: The tabernacle is named; He is minister of it, seated at a throne — spoken office as well as place. Thread membership takes the seated-in-heavens place, not the title alone.
  failedScalePort: Higher than the heavens is not a sky-map. Weakness is not flesh-as-earth by image.
  falsify: A close that returned Him to daily offerings for His own sins, or that made the tabernacle man-erected, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Such a High Priest was fitting for us, holy, harmless, undefiled, separate from sinners, and has become higher than the heavens.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.7:26}]
    inference: null
  - id: c2
    claim: "He does not need daily, as those high priests, to offer up sacrifices, first for His own sins and then for the people's, for this He did once for all when He offered up Himself."
    rating: attested
    evidence: [{grade: OSB, ref: HEB.7:27}]
    inference: null
  - id: c3
    claim: The law appoints as high priests men who have weakness, but the word of the oath, which came after the law, appoints the Son who has been perfected forever.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.7:28}]
    inference: null
  - id: c4
    claim: We have such a High Priest, who is seated at the right hand of the throne of the Majesty in the heavens, a Minister of the sanctuary and of the true tabernacle which the Lord erected, and not man.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.8:1}, {grade: OSB, ref: HEB.8:2}]
    inference: null
  - id: c5
    claim: The same one who offered Himself once is the one seated as minister of the Lord-erected tabernacle; the daily weak appointment is not the last word.
    rating: derived
    evidence: [{grade: OSB, ref: HEB.7:27}, {grade: OSB, ref: HEB.7:28}, {grade: OSB, ref: HEB.8:1}]
    inference: "7:27 names the once offering; 8:1 seats that High Priest; 7:28 sets the oath against weak appointees."
  - id: c6
    claim: The true tabernacle is a named vessel containing Him as cargo through the close.
    rating: speculative
    evidence: [{grade: OSB, ref: HEB.8:2}]
    inference: He is minister of it, seated at a throne; cargo-containing is not the wording; capped as thread-tightening caution.
textDefects:
  []
projection:
  status: approved
  note: "Such a High Priest is fitting for us, holy, undefiled, separate from sinners, become higher than the heavens (Hebrews 7:26). He offered Himself once for all, not daily first for His own sins (Hebrews 7:27). The law appoints weak men; the later oath appoints the Son perfected forever (Hebrews 7:28). We have such a High Priest seated at the right hand of the Majesty in the heavens, minister of the true tabernacle which the Lord erected, not man (Hebrews 8:1–2)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: [invert]
  threadClaims:
    invert: [c5]
---

# Hebrews 7:26–8:2 — Symbolic Lens

**Span:** HEB.7:26–HEB.8:2  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument; high priest compared, then seated in the heavens

**Actors and stated stakes:** us; such a High Priest / the Son; those high priests; the law; the word of the oath; the Majesty in the heavens

**Narrative or argumentative sequence:**

1. such a High Priest is fitting, holy, harmless, undefiled, separate from sinners, become higher than the heavens.
2. He does not need daily sacrifices, first for His own sins then for the people's, for He offered Himself once for all.
3. the law appoints men who have weakness, the oath after the law appoints the Son perfected forever.
4. the main point: we have such a High Priest seated at the right hand of the throne of the Majesty in the heavens, a minister of the sanctuary and of the true tabernacle which the Lord erected, not man.

**Explicit norms and causes:** once for all versus daily; oath after the law; Lord-erected tabernacle versus man

**Ending or unresolved state:** He is seated as minister of the true tabernacle; the earthly service is not described here

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| name a High Priest fitting, separate from sinners, become higher than the heavens, who offered Himself once for all rather than daily | descend / return; law = this He did once for all when He offered up Himself | telos: complete the offering and be higher than the heavens; boundedness: once for all; higher than the heavens; trajectory: loop of offering Himself then being seated (stated in the next move); reference: He offered Himself; He is not fused with those high priests | HEB.7:26-27 |
| the law appoints weak men; the later oath appoints the Son perfected forever | invert; law = the word of the oath, which came after the law, appoints the Son who has been perfected forever | telos: replace weak daily priests with the perfected Son; boundedness: the oath after the law; trajectory: undecided; reference: Son and the weak appointees remain distinct | HEB.7:28 |
| we have such a High Priest seated at the right hand; minister of the sanctuary and of the true tabernacle the Lord erected, not man | bound / contain; law = the true tabernacle which the Lord erected, and not man | telos: seat Him as minister of the Lord-erected sanctuary; boundedness: right hand of the throne; the true tabernacle; trajectory: he remains seated through the close of the main point; reference: minister of the tabernacle, not identified as the tabernacle | HEB.8:1-2 |

## Philology notes

- **Term or formula:** true tabernacle which the Lord erected, and not man.
- **Root-family or textual relation:** HEB.8:2.
- **Grammatical work performed:** names the sanctuary as Lord-made against man-made.
- **Translation gap and verification status:** none claimed; attested.

## Resistance log

- **Unexpressed detail or register:** The earthly tent's furniture is not listed. Once-for-all is not a calendar.
- **Counterevidence or residue:** The tabernacle is named; He is minister of it, seated at a throne — spoken office as well as place. Thread membership takes the seated-in-heavens place, not the title alone.
- **Failed scale port:** Higher than the heavens is not a sky-map. Weakness is not flesh-as-earth by image.
- **What would falsify or revise the reading:** A close that returned Him to daily offerings for His own sins, or that made the tabernacle man-erected, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Such a High Priest was fitting for us, holy, harmless, undefiled, separate from sinners, and has become higher than the heavens. | attested | HEB.7:26 | Direct |
| He does not need daily, as those high priests, to offer up sacrifices, first for His own sins and then for the people's, for this He did once for all when He offered up Himself. | attested | HEB.7:27 | Direct |
| The law appoints as high priests men who have weakness, but the word of the oath, which came after the law, appoints the Son who has been perfected forever. | attested | HEB.7:28 | Direct |
| We have such a High Priest, who is seated at the right hand of the throne of the Majesty in the heavens, a Minister of the sanctuary and of the true tabernacle which the Lord erected, and not man. | attested | HEB.8:1, HEB.8:2 | Direct |
| The same one who offered Himself once is the one seated as minister of the Lord-erected tabernacle; the daily weak appointment is not the last word. | derived | HEB.7:27, HEB.7:28, HEB.8:1 | 7:27 names the once offering; 8:1 seats that High Priest; 7:28 sets the oath against weak appointees. |
| The true tabernacle is a named vessel containing Him as cargo through the close. | speculative | HEB.8:2 | He is minister of it, seated at a throne; cargo-containing is not the wording; capped as thread-tightening caution. |
