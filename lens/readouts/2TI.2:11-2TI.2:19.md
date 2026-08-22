---
schemaId: loc.lens-readout.v1
pericopeId: 2TI.2:11-2TI.2:19
citation: "2 Timothy 2:11–19"
bookCode: 2TI
chapterIds: [2TI.2]
historicalArc:
  genre: "Epistle instruction: a conditional saying, charges about speech and a worker, two named opponents, then a standing sealed foundation."
  actors: "the speaker, the addressee (yourself), them / the hearers, Him / the Lord / God / Christ, Hymenaeus and Philetus, some whose faith is overthrown"
  sequence: "a saying joins dying with Him to living with Him; it joins endurance to reigning with Him; it joins denying Him to His denying us, and states that He cannot deny Himself; the addressee is to remind them of these things and charge them before the Lord not to strive about words to no profit, to the ruin of the hearers; the addressee is to present himself approved to God as a worker who does not need to be ashamed, rightly dividing the word of truth; he is to shun profane and idle babblings, which will increase to more ungodliness; their message will spread like cancer, and Hymenaeus and Philetus are of this sort; those two have strayed concerning the truth, saying that the resurrection is already past, and they overthrow the faith of some; nevertheless the solid foundation of God stands, having a seal that the Lord knows those who are His and that everyone who names the name of Christ must depart from iniquity"
  norms: "if we died with Him we shall also live with Him; if we endure we shall also reign with Him; if we deny Him He also will deny us; He cannot deny Himself; do not strive about words to no profit, to the ruin of the hearers; present yourself approved to God and rightly divide the word of truth; shun profane and idle babblings; the Lord knows those who are His; everyone who names the name of Christ must depart from iniquity"
  ending: "God's solid foundation still stands with that two-part seal; the span does not show the addressee's compliance, the hearers' response, or any recovery of those whose faith was overthrown."
moves:
  - id: M1
    description: "state that those who died with Him shall also live with Him"
    operator: descend-return
    roles:
      formBearer: "we who died with Him"
      formServer: "none named"
      formDissolver: "none named"
      law: "if we died with Him, we shall also live with Him"
    discriminators:
      telos: "those who died with Him shall also live with Him"
      boundedness: "the dying and the living are named as with Him"
      trajectory: "loop"
      reference: "participation"
    witness: "2TI.2:11"
  - id: M2
    description: "join endurance to reigning with Him, join denying Him to His denying us, and state that He cannot deny Himself"
    operator: bound-contain
    roles:
      formBearer: "Him, who cannot deny Himself"
      formServer: "none named"
      formDissolver: "none named"
      law: "He cannot deny Himself"
    discriminators:
      telos: "endurance is joined to reigning with Him; denial of Him is answered by His denial; His own identity is not denied"
      boundedness: "He cannot deny Himself"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2TI.2:12-2TI.2:13"
  - id: M3
    description: "charge them not to strive about words, require an unashamed worker who divides the word of truth, and command shunning of idle babblings"
    operator: bound-contain
    roles:
      formBearer: "the hearers"
      formServer: "the addressee as worker"
      formDissolver: "profane and idle babblings"
      law: "the word of truth"
    discriminators:
      telos: "keep hearers from ruin, present a worker approved to God, and stop babblings that increase ungodliness"
      boundedness: "the charge before the Lord, right division of the word of truth, and the command to shun idle babblings"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2TI.2:14-2TI.2:16"
  - id: M4
    description: "identify Hymenaeus and Philetus as having strayed by saying the resurrection is already past and as overthrowing the faith of some"
    operator: transgress
    roles:
      formBearer: "the faith of some"
      formServer: "none named"
      formDissolver: "Hymenaeus and Philetus"
      law: "the truth"
    discriminators:
      telos: "their message spreads like cancer and they overthrow the faith of some"
      boundedness: "they have strayed concerning the truth, and no limit is shown holding their message"
      trajectory: "ray"
      reference: "undecided"
    witness: "2TI.2:17-2TI.2:18"
  - id: M5
    description: "assert that the solid foundation of God stands with a two-part seal"
    operator: bound-contain
    roles:
      formBearer: "the solid foundation of God"
      formServer: "everyone who names the name of Christ"
      formDissolver: "none named"
      law: "the Lord knows those who are His; let everyone who names the name of Christ depart from iniquity"
    discriminators:
      telos: "the foundation stands; the Lord knows those who are His; those who name Christ must depart from iniquity"
      boundedness: "the solid foundation of God having this seal"
      trajectory: "undecided"
      reference: "participation"
    witness: "2TI.2:19"
philology:
  - term: "deny Him / deny us / deny Himself"
    rootFamily: ""
    grammaticalWork: "the verb names our denial of Him, His denial of us, and the limit that He cannot deny Himself"
    translationGap: "whether one source verb underlies all three is not verified in this English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the letter's writer or recipient and never shows anyone actually dying, reigning, denying, or being denied."
  counterevidence: "Hymenaeus and Philetus overthrow the faith of some, yet the solid foundation of God still stands, so ruin of some and a standing foundation coexist in the close."
  failedScalePort: "The we-with-Him conditions and the two men's error stay at the scale of this group's speech and faith and do not replay as a civic or cosmic map."
  falsify: "A line in which the speaker himself said the resurrection is already past, or in which Hymenaeus and Philetus returned and restored the overthrown faith, would revise the transgression reading of their claim."
confidenceLedger:
  - id: c1
    claim: "If we died with Him, we shall also live with Him."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:11'}]
    inference: null
  - id: c2
    claim: "If we endure, we shall also reign with Him; if we deny Him, He also will deny us."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:12'}]
    inference: null
  - id: c3
    claim: "He cannot deny Himself."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:13'}]
    inference: null
  - id: c4
    claim: "The addressee is to remind them of these things, charging them before the Lord not to strive about words to no profit, to the ruin of the hearers."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:14'}]
    inference: null
  - id: c5
    claim: "The addressee is to present himself approved to God, a worker who does not need to be ashamed, rightly dividing the word of truth."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:15'}]
    inference: null
  - id: c6
    claim: "Profane and idle babblings will increase to more ungodliness, and their message will spread like cancer; Hymenaeus and Philetus are of this sort."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:16'}, {grade: OSB, ref: '2TI.2:17'}]
    inference: null
  - id: c7
    claim: "Hymenaeus and Philetus have strayed concerning the truth, saying that the resurrection is already past, and they overthrow the faith of some."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:18'}]
    inference: null
  - id: c8
    claim: "The solid foundation of God stands, having this seal: the Lord knows those who are His, and everyone who names the name of Christ must depart from iniquity."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:19'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "If we died with Him, we shall also live with Him (2 Timothy 2:11). If we endure, we shall also reign with Him; if we deny Him, He also will deny us (2 Timothy 2:12). He cannot deny Himself (2 Timothy 2:13). The addressee is to remind them of these things, charging them before the Lord not to strive about words to no profit, to the ruin of the hearers (2 Timothy 2:14). The addressee is to present himself approved to God, a worker who does not need to be ashamed, rightly dividing the word of truth (2 Timothy 2:15)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 2 Timothy 2:11–19 — Symbolic Lens

**Span:** 2TI.2:11–2TI.2:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistle instruction: a conditional saying, charges about speech and a worker, two named opponents, then a standing sealed foundation.

**Actors and stated stakes:** the speaker, the addressee (yourself), them / the hearers, Him / the Lord / God / Christ, Hymenaeus and Philetus, some whose faith is overthrown

**Narrative or argumentative sequence:**

1. a saying joins dying with Him to living with Him.
2. it joins endurance to reigning with Him.
3. it joins denying Him to His denying us, and states that He cannot deny Himself.
4. the addressee is to remind them of these things and charge them before the Lord not to strive about words to no profit, to the ruin of the hearers.
5. the addressee is to present himself approved to God as a worker who does not need to be ashamed, rightly dividing the word of truth.
6. he is to shun profane and idle babblings, which will increase to more ungodliness.
7. their message will spread like cancer, and Hymenaeus and Philetus are of this sort.
8. those two have strayed concerning the truth, saying that the resurrection is already past, and they overthrow the faith of some.
9. nevertheless the solid foundation of God stands, having a seal that the Lord knows those who are His and that everyone who names the name of Christ must depart from iniquity.

**Explicit norms and causes:** if we died with Him we shall also live with Him; if we endure we shall also reign with Him; if we deny Him He also will deny us; He cannot deny Himself; do not strive about words to no profit, to the ruin of the hearers; present yourself approved to God and rightly divide the word of truth; shun profane and idle babblings; the Lord knows those who are His; everyone who names the name of Christ must depart from iniquity

**Ending or unresolved state:** God's solid foundation still stands with that two-part seal; the span does not show the addressee's compliance, the hearers' response, or any recovery of those whose faith was overthrown.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| state that those who died with Him shall also live with Him | descend / return; law = if we died with Him, we shall also live with Him | telos: those who died with Him shall also live with Him; boundedness: the dying and the living are named as with Him; trajectory: loop; reference: participation | 2TI.2:11 |
| join endurance to reigning with Him, join denying Him to His denying us, and state that He cannot deny Himself | bound / contain; law = He cannot deny Himself | telos: endurance is joined to reigning with Him; denial of Him is answered by His denial; His own identity is not denied; boundedness: He cannot deny Himself; trajectory: undecided; reference: undecided | 2TI.2:12-2TI.2:13 |
| charge them not to strive about words, require an unashamed worker who divides the word of truth, and command shunning of idle babblings | bound / contain; law = the word of truth | telos: keep hearers from ruin, present a worker approved to God, and stop babblings that increase ungodliness; boundedness: the charge before the Lord, right division of the word of truth, and the command to shun idle babblings; trajectory: undecided; reference: undecided | 2TI.2:14-2TI.2:16 |
| identify Hymenaeus and Philetus as having strayed by saying the resurrection is already past and as overthrowing the faith of some | transgress; law = the truth | telos: their message spreads like cancer and they overthrow the faith of some; boundedness: they have strayed concerning the truth, and no limit is shown holding their message; trajectory: ray; reference: undecided | 2TI.2:17-2TI.2:18 |
| assert that the solid foundation of God stands with a two-part seal | bound / contain; law = the Lord knows those who are His; let everyone who names the name of Christ depart from iniquity | telos: the foundation stands; the Lord knows those who are His; those who name Christ must depart from iniquity; boundedness: the solid foundation of God having this seal; trajectory: undecided; reference: participation | 2TI.2:19 |

## Philology notes

- **Term or formula:** deny Him / deny us / deny Himself.
- **Root-family or textual relation:** .
- **Grammatical work performed:** the verb names our denial of Him, His denial of us, and the limit that He cannot deny Himself.
- **Translation gap and verification status:** whether one source verb underlies all three is not verified in this English; attested.


## Resistance log

- **Unexpressed detail or register:** The span never names the letter's writer or recipient and never shows anyone actually dying, reigning, denying, or being denied.
- **Counterevidence or residue:** Hymenaeus and Philetus overthrow the faith of some, yet the solid foundation of God still stands, so ruin of some and a standing foundation coexist in the close.
- **Failed scale port:** The we-with-Him conditions and the two men's error stay at the scale of this group's speech and faith and do not replay as a civic or cosmic map.
- **What would falsify or revise the reading:** A line in which the speaker himself said the resurrection is already past, or in which Hymenaeus and Philetus returned and restored the overthrown faith, would revise the transgression reading of their claim.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If we died with Him, we shall also live with Him. | attested | 2TI.2:11 | Direct |
| If we endure, we shall also reign with Him; if we deny Him, He also will deny us. | attested | 2TI.2:12 | Direct |
| He cannot deny Himself. | attested | 2TI.2:13 | Direct |
| The addressee is to remind them of these things, charging them before the Lord not to strive about words to no profit, to the ruin of the hearers. | attested | 2TI.2:14 | Direct |
| The addressee is to present himself approved to God, a worker who does not need to be ashamed, rightly dividing the word of truth. | attested | 2TI.2:15 | Direct |
| Profane and idle babblings will increase to more ungodliness, and their message will spread like cancer; Hymenaeus and Philetus are of this sort. | attested | 2TI.2:16, 2TI.2:17 | Direct |
| Hymenaeus and Philetus have strayed concerning the truth, saying that the resurrection is already past, and they overthrow the faith of some. | attested | 2TI.2:18 | Direct |
| The solid foundation of God stands, having this seal: the Lord knows those who are His, and everyone who names the name of Christ must depart from iniquity. | attested | 2TI.2:19 | Direct |
