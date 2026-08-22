---
schemaId: loc.lens-readout.v1
pericopeId: HEB.3:5-HEB.3:19
citation: "Hebrews 3:5–19"
bookCode: HEB
chapterIds: [HEB.3]
historicalArc:
  genre: "epistolary exhortation that ranks Moses and Christ in a house, then applies a quoted wilderness warning to the addressees"
  actors: "Moses, Christ, the Holy Spirit, we/the house, the brethren, the wilderness fathers, God, those who came out of Egypt, those who sinned, the deceitfulness of sin"
  sequence: "Moses was faithful in all His house as a servant for a testimony of things later spoken; Christ is as a Son over His own house; we are that house if we hold fast the confidence and the rejoicing of the hope firm to the end; therefore the Holy Spirit says, Today if you hear His voice do not harden your hearts as in the rebellion, in the day of trial in the wilderness; there the fathers tested and tried God and saw His works forty years; God was angry with that generation, who always go astray in their heart and have not known His ways; He swore in His wrath; the writer warns the brethren lest there be an evil heart of unbelief in departing from the living God; they are to exhort one another daily while it is called Today, lest any be hardened through the deceitfulness of sin; we have become partakers of Christ if we hold the beginning of our confidence steadfast to the end; the Today-hearing saying is repeated; who heard and rebelled? all who came out of Egypt led by Moses; with whom was He angry forty years? those who sinned, whose corpses fell in the wilderness; to whom did He swear they would not enter His rest? those who did not obey; they could not enter in because of unbelief"
  norms: "Moses faithful as a servant in the house; Christ as a Son over His own house; hold fast the confidence and the rejoicing of the hope firm to the end; hear His voice today; do not harden hearts as in the rebellion; beware an evil heart of unbelief in departing from the living God; exhort one another daily while it is called Today; hold the beginning of confidence steadfast to the end; He swore the disobedient would not enter His rest; unbelief bars entry"
  ending: "The span closes by saying they could not enter in because of unbelief; it does not show whether the present brethren hold fast, remain unhardened, or enter His rest"
moves:
  - id: M1
    description: "Rank Moses as a faithful servant in the house and Christ as a Son over His own house, and condition being that house on holding confidence and hope firm to the end"
    operator: bound-contain
    roles:
      formBearer: "His house, whose belonging is at issue for we"
      formServer: "Moses as a servant in all His house"
      formDissolver: "none named"
      law: "Christ as a Son over His own house; hold fast the confidence and the rejoicing of the hope firm to the end"
    discriminators:
      telos: "keep house-belonging under the Son by holding confidence and the rejoicing of the hope firm to the end"
      boundedness: "His house; firm to the end"
      trajectory: "undecided"
      reference: "participation: servant remains distinct from Son, and we are the house only if we hold"
    witness: "HEB.3:5-HEB.3:6"
  - id: M2
    description: "Quote the Holy Spirit forbidding hearers to harden their hearts as in the wilderness rebellion, where the fathers tested and tried God forty years and He was angry and swore in wrath"
    operator: test
    roles:
      formBearer: "that generation, whose heart and knowledge of His ways the trial discloses"
      formServer: "none named"
      formDissolver: "the fathers who tested and tried God and always go astray in their heart"
      law: "His voice; His ways; do not harden your hearts as in the rebellion"
    discriminators:
      telos: "the fathers' testing does not yield knowing His ways; it yields anger and a sworn wrath"
      boundedness: "the wilderness; the day of trial; forty years"
      trajectory: "ray"
      reference: "undecided"
    witness: "HEB.3:7-HEB.3:11"
  - id: M3
    description: "Warn the brethren against an evil heart of unbelief departing from the living God, command daily exhortation while it is called Today, and condition partaking of Christ on holding the beginning of confidence steadfast to the end"
    operator: bound-contain
    roles:
      formBearer: "the brethren who may be partakers of Christ"
      formServer: "those who exhort one another daily"
      formDissolver: "an evil heart of unbelief; the deceitfulness of sin"
      law: "while it is called Today; hold the beginning of our confidence steadfast to the end; do not harden your hearts as in the rebellion"
    discriminators:
      telos: "prevent departing from the living God and prevent hardening through the deceitfulness of sin"
      boundedness: "while it is called Today; steadfast to the end"
      trajectory: "undecided"
      reference: "participation: partakers of Christ if they hold the beginning of their confidence"
    witness: "HEB.3:12-HEB.3:15"
  - id: M4
    description: "Identify the rebels as all who came out of Egypt led by Moses, those under forty years' anger as the sinners whose corpses fell in the wilderness, and those sworn off His rest as the disobedient, concluding they could not enter because of unbelief"
    operator: transgress
    roles:
      formBearer: "those led by Moses, named as candidates who did not enter His rest"
      formServer: "none named"
      formDissolver: "those who rebelled, sinned, did not obey; unbelief"
      law: "His rest, which He swore the disobedient would not enter"
    discriminators:
      telos: "unbelief and disobedience keep them from His rest; their corpses fall in the wilderness"
      boundedness: "His rest they would not enter; the wilderness where corpses fell; forty years"
      trajectory: "ray"
      reference: "undecided"
    witness: "HEB.3:16-HEB.3:19"
philology:
  - term: "Today"
    rootFamily: "repeated with hear His voice and do not harden your hearts as in the rebellion"
    grammaticalWork: "names the still-open interval in which hearing is commanded and daily exhortation is to continue"
    translationGap: "none claimed from this English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The stored English of HEB.3:11 is cut after He swore in His wrath and does not name rest in that verse."
  counterevidence: "Moses was faithful as a servant in the house even though all who came out of Egypt led by Moses rebelled."
  failedScalePort: "The servant-and-Son house ranking does not reappear when the argument turns to corpses in the wilderness and exclusion from rest."
  falsify: "The reading would collapse if the span showed that generation entering His rest, or named some other cause than unbelief for the failed entry, or closed the hold-fast conditions as already complete."
confidenceLedger:
  - id: c1
    claim: "Moses was faithful in all His house as a servant, for a testimony of those things which would be spoken afterward."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:5'}]
    inference: null
  - id: c2
    claim: "Christ is as a Son over His own house, whose house we are if we hold fast the confidence and the rejoicing of the hope firm to the end."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:6'}]
    inference: null
  - id: c3
    claim: "The Holy Spirit says: Today, if you will hear His voice, do not harden your hearts as in the rebellion, in the day of trial in the wilderness."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:7'}, {grade: OSB, ref: 'HEB.3:8'}]
    inference: null
  - id: c4
    claim: "The fathers tested and tried God and saw His works forty years."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:9'}]
    inference: null
  - id: c5
    claim: "God was angry with that generation and said they always go astray in their heart and have not known His ways."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:10'}]
    inference: null
  - id: c6
    claim: "He swore in His wrath."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:11'}]
    inference: null
  - id: c7
    claim: "The brethren are warned lest there be in any of them an evil heart of unbelief in departing from the living God."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:12'}]
    inference: null
  - id: c8
    claim: "They are to exhort one another daily while it is called Today, lest any of them be hardened through the deceitfulness of sin."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:13'}]
    inference: null
  - id: c9
    claim: "We have become partakers of Christ if we hold the beginning of our confidence steadfast to the end."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:14'}]
    inference: null
  - id: c10
    claim: "It is said again: Today, if you will hear His voice, do not harden your hearts as in the rebellion."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:15'}]
    inference: null
  - id: c11
    claim: "Those who heard and rebelled were all who came out of Egypt, led by Moses."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:16'}]
    inference: null
  - id: c12
    claim: "He was angry forty years with those who sinned, whose corpses fell in the wilderness."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:17'}]
    inference: null
  - id: c13
    claim: "He swore that they would not enter His rest to those who did not obey."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:18'}]
    inference: null
  - id: c14
    claim: "They could not enter in because of unbelief."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.3:19'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Christ is as a Son over His own house, whose house we are if we hold fast the confidence and the rejoicing of the hope firm to the end (Hebrews 3:6). The Holy Spirit says: Today, if you will hear His voice, do not harden your hearts as in the rebellion, in the day of trial in the wilderness (Hebrews 3:7–8). The fathers tested and tried God and saw His works forty years (Hebrews 3:9). He swore in His wrath (Hebrews 3:11). They could not enter in because of unbelief (Hebrews 3:19)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14]
  threadIds: []
  threadClaims: {}
---

# Hebrews 3:5–19 — Symbolic Lens

**Span:** HEB.3:5–HEB.3:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary exhortation that ranks Moses and Christ in a house, then applies a quoted wilderness warning to the addressees

**Actors and stated stakes:** Moses, Christ, the Holy Spirit, we/the house, the brethren, the wilderness fathers, God, those who came out of Egypt, those who sinned, the deceitfulness of sin

**Narrative or argumentative sequence:**

1. Moses was faithful in all His house as a servant for a testimony of things later spoken.
2. Christ is as a Son over His own house.
3. we are that house if we hold fast the confidence and the rejoicing of the hope firm to the end.
4. therefore the Holy Spirit says, Today if you hear His voice do not harden your hearts as in the rebellion, in the day of trial in the wilderness.
5. there the fathers tested and tried God and saw His works forty years.
6. God was angry with that generation, who always go astray in their heart and have not known His ways.
7. He swore in His wrath.
8. the writer warns the brethren lest there be an evil heart of unbelief in departing from the living God.
9. they are to exhort one another daily while it is called Today, lest any be hardened through the deceitfulness of sin.
10. we have become partakers of Christ if we hold the beginning of our confidence steadfast to the end.
11. the Today-hearing saying is repeated.
12. who heard and rebelled? all who came out of Egypt led by Moses.
13. with whom was He angry forty years? those who sinned, whose corpses fell in the wilderness.
14. to whom did He swear they would not enter His rest? those who did not obey.
15. they could not enter in because of unbelief.

**Explicit norms and causes:** Moses faithful as a servant in the house; Christ as a Son over His own house; hold fast the confidence and the rejoicing of the hope firm to the end; hear His voice today; do not harden hearts as in the rebellion; beware an evil heart of unbelief in departing from the living God; exhort one another daily while it is called Today; hold the beginning of confidence steadfast to the end; He swore the disobedient would not enter His rest; unbelief bars entry

**Ending or unresolved state:** The span closes by saying they could not enter in because of unbelief; it does not show whether the present brethren hold fast, remain unhardened, or enter His rest

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Rank Moses as a faithful servant in the house and Christ as a Son over His own house, and condition being that house on holding confidence and hope firm to the end | bound / contain; law = Christ as a Son over His own house; hold fast the confidence and the rejoicing of the hope firm to the end | telos: keep house-belonging under the Son by holding confidence and the rejoicing of the hope firm to the end; boundedness: His house; firm to the end; trajectory: undecided; reference: participation: servant remains distinct from Son, and we are the house only if we hold | HEB.3:5-HEB.3:6 |
| Quote the Holy Spirit forbidding hearers to harden their hearts as in the wilderness rebellion, where the fathers tested and tried God forty years and He was angry and swore in wrath | test; law = His voice; His ways; do not harden your hearts as in the rebellion | telos: the fathers' testing does not yield knowing His ways; it yields anger and a sworn wrath; boundedness: the wilderness; the day of trial; forty years; trajectory: ray; reference: undecided | HEB.3:7-HEB.3:11 |
| Warn the brethren against an evil heart of unbelief departing from the living God, command daily exhortation while it is called Today, and condition partaking of Christ on holding the beginning of confidence steadfast to the end | bound / contain; law = while it is called Today; hold the beginning of our confidence steadfast to the end; do not harden your hearts as in the rebellion | telos: prevent departing from the living God and prevent hardening through the deceitfulness of sin; boundedness: while it is called Today; steadfast to the end; trajectory: undecided; reference: participation: partakers of Christ if they hold the beginning of their confidence | HEB.3:12-HEB.3:15 |
| Identify the rebels as all who came out of Egypt led by Moses, those under forty years' anger as the sinners whose corpses fell in the wilderness, and those sworn off His rest as the disobedient, concluding they could not enter because of unbelief | transgress; law = His rest, which He swore the disobedient would not enter | telos: unbelief and disobedience keep them from His rest; their corpses fall in the wilderness; boundedness: His rest they would not enter; the wilderness where corpses fell; forty years; trajectory: ray; reference: undecided | HEB.3:16-HEB.3:19 |

## Philology notes

- **Term or formula:** Today.
- **Root-family or textual relation:** repeated with hear His voice and do not harden your hearts as in the rebellion.
- **Grammatical work performed:** names the still-open interval in which hearing is commanded and daily exhortation is to continue.
- **Translation gap and verification status:** none claimed from this English; attested.


## Resistance log

- **Unexpressed detail or register:** The stored English of HEB.3:11 is cut after He swore in His wrath and does not name rest in that verse.
- **Counterevidence or residue:** Moses was faithful as a servant in the house even though all who came out of Egypt led by Moses rebelled.
- **Failed scale port:** The servant-and-Son house ranking does not reappear when the argument turns to corpses in the wilderness and exclusion from rest.
- **What would falsify or revise the reading:** The reading would collapse if the span showed that generation entering His rest, or named some other cause than unbelief for the failed entry, or closed the hold-fast conditions as already complete.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Moses was faithful in all His house as a servant, for a testimony of those things which would be spoken afterward. | attested | HEB.3:5 | Direct |
| Christ is as a Son over His own house, whose house we are if we hold fast the confidence and the rejoicing of the hope firm to the end. | attested | HEB.3:6 | Direct |
| The Holy Spirit says: Today, if you will hear His voice, do not harden your hearts as in the rebellion, in the day of trial in the wilderness. | attested | HEB.3:7, HEB.3:8 | Direct |
| The fathers tested and tried God and saw His works forty years. | attested | HEB.3:9 | Direct |
| God was angry with that generation and said they always go astray in their heart and have not known His ways. | attested | HEB.3:10 | Direct |
| He swore in His wrath. | attested | HEB.3:11 | Direct |
| The brethren are warned lest there be in any of them an evil heart of unbelief in departing from the living God. | attested | HEB.3:12 | Direct |
| They are to exhort one another daily while it is called Today, lest any of them be hardened through the deceitfulness of sin. | attested | HEB.3:13 | Direct |
| We have become partakers of Christ if we hold the beginning of our confidence steadfast to the end. | attested | HEB.3:14 | Direct |
| It is said again: Today, if you will hear His voice, do not harden your hearts as in the rebellion. | attested | HEB.3:15 | Direct |
| Those who heard and rebelled were all who came out of Egypt, led by Moses. | attested | HEB.3:16 | Direct |
| He was angry forty years with those who sinned, whose corpses fell in the wilderness. | attested | HEB.3:17 | Direct |
| He swore that they would not enter His rest to those who did not obey. | attested | HEB.3:18 | Direct |
| They could not enter in because of unbelief. | attested | HEB.3:19 | Direct |
