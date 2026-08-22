---
schemaId: loc.lens-readout.v1
pericopeId: HEB.10:1-HEB.10:18
citation: "Hebrews 10:1–18"
bookCode: HEB
chapterIds: [HEB.10]
historicalArc:
  genre: "Epistle argument comparing the law’s continual sacrifices with one offering of the body of Jesus Christ"
  actors: "the law, those who offer sacrifices, those who approach, the worshipers, God, the quoted I/Me, Jesus Christ, we, every priest, this Man, His enemies, those who are being sanctified, the Holy Spirit, the LORD, them of the covenant"
  sequence: "the law has a shadow of the good things to come and not the very image of the things, and with the same sacrifices offered year by year can never make those who approach perfect; if those sacrifices purified, they would have ceased, because worshipers once purified would have no more consciousness of sins; instead those sacrifices remind of sins every year, and the blood of bulls and goats cannot take away sins; a quotation says God did not desire sacrifice and offering but prepared a body, had no pleasure in burnt offerings and sacrifices for sin, and the speaker comes, as written in the volume of the book, to do God’s will; after naming the law’s offerings, He said He came to do God’s will, and He takes away the first that He may establish the second; by that will we have been sanctified through the offering of the body of Jesus Christ once for all; every priest stands daily offering repeatedly the same sacrifices, which can never take away sins; this Man offered one sacrifice for sins forever, sat down at the right hand of God, and from that time waits till His enemies are made His footstool; by one offering He has perfected forever those who are being sanctified; the Holy Spirit also witnesses, citing a covenant in which the LORD puts laws into hearts and writes them in minds, then adding that He will remember sins and lawless deeds no more; where there is remission of these, there is no longer an offering for sin"
  norms: "the law’s same yearly sacrifices cannot make those who approach perfect; the blood of bulls and goats cannot take away sins; God did not desire sacrifice and offering and had no pleasure in burnt offerings and sacrifices for sin; the speaker comes to do God’s will as written in the volume of the book; He takes away the first that He may establish the second; sanctification is through the offering of the body of Jesus Christ once for all; priests’ repeated sacrifices never take away sins; one offering perfects forever those being sanctified; the covenant puts laws into hearts and minds and remembers sins no more; where there is remission of these, there is no longer an offering for sin"
  ending: "the span closes by stating that where there is remission of sins and lawless deeds, there is no longer an offering for sin; it does not show the enemies made a footstool or the daily priests ceasing to stand"
moves:
  - id: M1
    description: "Ask whether the law’s same yearly sacrifices would have ceased if they purified, and find they remind of sins and cannot take away sins"
    operator: test
    roles:
      formBearer: "those who approach / the worshipers"
      formServer: "none named"
      formDissolver: "none named"
      law: "the law, having a shadow of the good things to come, and not the very image of the things"
    discriminators:
      telos: "show that the same yearly sacrifices cannot make those who approach perfect or take away sins"
      boundedness: "sacrifices offered continually year by year, with a reminder of sins every year"
      trajectory: "undecided"
      reference: "undecided"
    witness: "HEB.10:1-HEB.10:4"
  - id: M2
    description: "Take away the first (sacrifices offered according to the law) and establish the second (coming to do God’s will in a prepared body), sanctifying through the once-for-all offering of the body of Jesus Christ"
    operator: bound-contain
    roles:
      formBearer: "we who have been sanctified / the body of Jesus Christ"
      formServer: "He who takes away the first and establishes the second"
      formDissolver: "none named"
      law: "God’s will; the second established in place of the first"
    discriminators:
      telos: "establish the second and sanctify through the offering of the body of Jesus Christ once for all"
      boundedness: "once for all; the offering of the body of Jesus Christ; that will"
      trajectory: "ray"
      reference: "participation: sanctified through His body’s offering; first taken away rather than equated with the second"
    witness: "HEB.10:5-HEB.10:10"
  - id: M3
    description: "Offer one sacrifice for sins forever, sit down at the right hand of God, and perfect forever those being sanctified, while every priest stands daily offering the same sacrifices that never take away sins"
    operator: bound-contain
    roles:
      formBearer: "those who are being sanctified"
      formServer: "this Man, after one sacrifice, seated at God’s right hand"
      formDissolver: "none named"
      law: "one sacrifice for sins forever"
    discriminators:
      telos: "take away sins and perfect forever those who are being sanctified"
      boundedness: "one sacrifice forever; the right hand of God; waiting till His enemies are made His footstool"
      trajectory: "undecided"
      reference: "participation: those being sanctified are perfected by His one offering and are not identified with this Man"
    witness: "HEB.10:11-HEB.10:14"
  - id: M4
    description: "Witness a covenant that puts laws into hearts and minds, remembers sins no more, and leaves no offering for sin"
    operator: bound-contain
    roles:
      formBearer: "them whose hearts and minds receive the laws"
      formServer: "the Holy Spirit who witnesses; the LORD who makes the covenant"
      formDissolver: "none named"
      law: "the covenant: I will put My laws into their hearts, and in their minds I will write them"
    discriminators:
      telos: "put laws into hearts and minds, remember sins no more, and leave no offering for sin"
      boundedness: "the covenant after those days; hearts and minds as the writing-place; remission of sins and lawless deeds"
      trajectory: "ray"
      reference: "participation: the LORD’s laws written in their hearts and minds, not treated as self-grounding copies"
    witness: "HEB.10:15-HEB.10:18"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The year-by-year, daily, and after-those-days time-markers stay in a liturgical-legal register and do not become a cosmic cycle in this span."
  counterevidence: "Those who are being sanctified remain in an unfinished present beside perfected forever and we have been sanctified, and His enemies are still only waited for as a footstool."
  failedScalePort: "The once-for-all offering versus the yearly reminder does not reappear at a second scale such as cosmic or political inside this span."
  falsify: "A showing that the law’s sacrifices already perfect those who approach, or that a sin-offering still remains after remission, would overturn the failure-and-cessation sequence."
confidenceLedger:
  - id: c1
    claim: "The law, having a shadow of the good things to come and not the very image of the things, can never with the same sacrifices offered year by year make those who approach perfect."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:1'}]
    inference: null
  - id: c2
    claim: "If those sacrifices had purified the worshipers, they would have ceased to be offered, and the worshipers would have had no more consciousness of sins."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:2'}]
    inference: null
  - id: c3
    claim: "In those sacrifices there is a reminder of sins every year."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:3'}]
    inference: null
  - id: c4
    claim: "It is not possible that the blood of bulls and goats could take away sins."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:4'}]
    inference: null
  - id: c5
    claim: "Sacrifice and offering God did not desire, but a body He prepared."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:5'}]
    inference: null
  - id: c6
    claim: "He takes away the first that He may establish the second."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:9'}]
    inference: null
  - id: c7
    claim: "By that will we have been sanctified through the offering of the body of Jesus Christ once for all."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:10'}]
    inference: null
  - id: c8
    claim: "Every priest stands ministering daily and offering repeatedly the same sacrifices, which can never take away sins."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:11'}]
    inference: null
  - id: c9
    claim: "This Man, after He had offered one sacrifice for sins forever, sat down at the right hand of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:12'}]
    inference: null
  - id: c10
    claim: "From that time He waits till His enemies are made His footstool."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:13'}]
    inference: null
  - id: c11
    claim: "By one offering He has perfected forever those who are being sanctified."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:14'}]
    inference: null
  - id: c12
    claim: "The LORD will put His laws into their hearts, and in their minds He will write them."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:16'}]
    inference: null
  - id: c13
    claim: "He adds that their sins and their lawless deeds He will remember no more."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:17'}]
    inference: null
  - id: c14
    claim: "Where there is remission of these, there is no longer an offering for sin."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.10:18'}]
    inference: null
textDefects:
  - ref: HEB.10:7
    kind: split
    note: "split hyphenation"
projection:
  status: approved
  note: "If those sacrifices had purified the worshipers, they would have ceased to be offered, and the worshipers would have had no more consciousness of sins (Hebrews 10:2). In those sacrifices there is a reminder of sins every year (Hebrews 10:3). It is not possible that the blood of bulls and goats could take away sins (Hebrews 10:4). Where there is remission of these, there is no longer an offering for sin (Hebrews 10:18)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14]
  threadIds: []
  threadClaims: {}
---

# Hebrews 10:1–18 — Symbolic Lens

**Span:** HEB.10:1–HEB.10:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistle argument comparing the law’s continual sacrifices with one offering of the body of Jesus Christ

**Actors and stated stakes:** the law, those who offer sacrifices, those who approach, the worshipers, God, the quoted I/Me, Jesus Christ, we, every priest, this Man, His enemies, those who are being sanctified, the Holy Spirit, the LORD, them of the covenant

**Narrative or argumentative sequence:**

1. the law has a shadow of the good things to come and not the very image of the things, and with the same sacrifices offered year by year can never make those who approach perfect.
2. if those sacrifices purified, they would have ceased, because worshipers once purified would have no more consciousness of sins.
3. instead those sacrifices remind of sins every year, and the blood of bulls and goats cannot take away sins.
4. a quotation says God did not desire sacrifice and offering but prepared a body, had no pleasure in burnt offerings and sacrifices for sin, and the speaker comes, as written in the volume of the book, to do God’s will.
5. after naming the law’s offerings, He said He came to do God’s will, and He takes away the first that He may establish the second.
6. by that will we have been sanctified through the offering of the body of Jesus Christ once for all.
7. every priest stands daily offering repeatedly the same sacrifices, which can never take away sins.
8. this Man offered one sacrifice for sins forever, sat down at the right hand of God, and from that time waits till His enemies are made His footstool.
9. by one offering He has perfected forever those who are being sanctified.
10. the Holy Spirit also witnesses, citing a covenant in which the LORD puts laws into hearts and writes them in minds, then adding that He will remember sins and lawless deeds no more.
11. where there is remission of these, there is no longer an offering for sin.

**Explicit norms and causes:** the law’s same yearly sacrifices cannot make those who approach perfect; the blood of bulls and goats cannot take away sins; God did not desire sacrifice and offering and had no pleasure in burnt offerings and sacrifices for sin; the speaker comes to do God’s will as written in the volume of the book; He takes away the first that He may establish the second; sanctification is through the offering of the body of Jesus Christ once for all; priests’ repeated sacrifices never take away sins; one offering perfects forever those being sanctified; the covenant puts laws into hearts and minds and remembers sins no more; where there is remission of these, there is no longer an offering for sin

**Ending or unresolved state:** the span closes by stating that where there is remission of sins and lawless deeds, there is no longer an offering for sin; it does not show the enemies made a footstool or the daily priests ceasing to stand

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Ask whether the law’s same yearly sacrifices would have ceased if they purified, and find they remind of sins and cannot take away sins | test; law = the law, having a shadow of the good things to come, and not the very image of the things | telos: show that the same yearly sacrifices cannot make those who approach perfect or take away sins; boundedness: sacrifices offered continually year by year, with a reminder of sins every year; trajectory: undecided; reference: undecided | HEB.10:1-HEB.10:4 |
| Take away the first (sacrifices offered according to the law) and establish the second (coming to do God’s will in a prepared body), sanctifying through the once-for-all offering of the body of Jesus Christ | bound / contain; law = God’s will; the second established in place of the first | telos: establish the second and sanctify through the offering of the body of Jesus Christ once for all; boundedness: once for all; the offering of the body of Jesus Christ; that will; trajectory: ray; reference: participation: sanctified through His body’s offering; first taken away rather than equated with the second | HEB.10:5-HEB.10:10 |
| Offer one sacrifice for sins forever, sit down at the right hand of God, and perfect forever those being sanctified, while every priest stands daily offering the same sacrifices that never take away sins | bound / contain; law = one sacrifice for sins forever | telos: take away sins and perfect forever those who are being sanctified; boundedness: one sacrifice forever; the right hand of God; waiting till His enemies are made His footstool; trajectory: undecided; reference: participation: those being sanctified are perfected by His one offering and are not identified with this Man | HEB.10:11-HEB.10:14 |
| Witness a covenant that puts laws into hearts and minds, remembers sins no more, and leaves no offering for sin | bound / contain; law = the covenant: I will put My laws into their hearts, and in their minds I will write them | telos: put laws into hearts and minds, remember sins no more, and leave no offering for sin; boundedness: the covenant after those days; hearts and minds as the writing-place; remission of sins and lawless deeds; trajectory: ray; reference: participation: the LORD’s laws written in their hearts and minds, not treated as self-grounding copies | HEB.10:15-HEB.10:18 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The year-by-year, daily, and after-those-days time-markers stay in a liturgical-legal register and do not become a cosmic cycle in this span.
- **Counterevidence or residue:** Those who are being sanctified remain in an unfinished present beside perfected forever and we have been sanctified, and His enemies are still only waited for as a footstool.
- **Failed scale port:** The once-for-all offering versus the yearly reminder does not reappear at a second scale such as cosmic or political inside this span.
- **What would falsify or revise the reading:** A showing that the law’s sacrifices already perfect those who approach, or that a sin-offering still remains after remission, would overturn the failure-and-cessation sequence.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The law, having a shadow of the good things to come and not the very image of the things, can never with the same sacrifices offered year by year make those who approach perfect. | attested | HEB.10:1 | Direct |
| If those sacrifices had purified the worshipers, they would have ceased to be offered, and the worshipers would have had no more consciousness of sins. | attested | HEB.10:2 | Direct |
| In those sacrifices there is a reminder of sins every year. | attested | HEB.10:3 | Direct |
| It is not possible that the blood of bulls and goats could take away sins. | attested | HEB.10:4 | Direct |
| Sacrifice and offering God did not desire, but a body He prepared. | attested | HEB.10:5 | Direct |
| He takes away the first that He may establish the second. | attested | HEB.10:9 | Direct |
| By that will we have been sanctified through the offering of the body of Jesus Christ once for all. | attested | HEB.10:10 | Direct |
| Every priest stands ministering daily and offering repeatedly the same sacrifices, which can never take away sins. | attested | HEB.10:11 | Direct |
| This Man, after He had offered one sacrifice for sins forever, sat down at the right hand of God. | attested | HEB.10:12 | Direct |
| From that time He waits till His enemies are made His footstool. | attested | HEB.10:13 | Direct |
| By one offering He has perfected forever those who are being sanctified. | attested | HEB.10:14 | Direct |
| The LORD will put His laws into their hearts, and in their minds He will write them. | attested | HEB.10:16 | Direct |
| He adds that their sins and their lawless deeds He will remember no more. | attested | HEB.10:17 | Direct |
| Where there is remission of these, there is no longer an offering for sin. | attested | HEB.10:18 | Direct |
