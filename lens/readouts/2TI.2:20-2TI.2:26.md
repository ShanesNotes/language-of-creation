---
schemaId: loc.lens-readout.v1
pericopeId: 2TI.2:20-2TI.2:26
citation: "2 Timothy 2:20–26"
bookCode: 2TI
chapterIds: [2TI.2]
historicalArc:
  genre: "pastoral epistle exhortation that compares household vessels, then commands a servant of the Lord"
  actors: "anyone who cleanses himself, the Master, those who call on the Lord out of a pure heart, a servant of the Lord, those in opposition, God, the devil"
  sequence: "a great house holds vessels of gold and silver and of wood and clay, some for honor and some for dishonor; if anyone cleanses himself from the latter he will be a vessel for honor, sanctified and useful for the Master, prepared for every good work; the addressee is told to flee youthful lusts and to pursue righteousness, faith, love, and peace with those who call on the Lord out of a pure heart; foolish and ignorant disputes are to be avoided because they generate strife; a servant of the Lord must not quarrel but be gentle to all, able to teach, and patient; he is to correct those in opposition in humility, if God perhaps will grant them repentance so that they may know the truth; they may come to their senses and escape the snare of the devil, having been taken captive by him to do his will"
  norms: "cleanse oneself from the latter; flee youthful lusts; pursue righteousness, faith, love, peace with those who call on the Lord out of a pure heart; avoid foolish and ignorant disputes; a servant of the Lord must not quarrel; be gentle to all, able to teach, patient; correct those in opposition in humility"
  ending: "the span closes on a possible coming to senses and escape from the devil's snare; it does not show God granting repentance or anyone already become the honorable vessel"
moves:
  - id: M1
    description: "Distinguishes gold, silver, wood, and clay vessels in a great house and conditions a vessel for honor on cleansing from the latter"
    operator: bound-contain
    roles:
      formBearer: "anyone who would be a vessel"
      formServer: "anyone who cleanses himself from the latter"
      formDissolver: "none named"
      law: "if anyone cleanses himself from the latter, he will be a vessel for honor, sanctified and useful for the Master"
    discriminators:
      telos: "a vessel for honor, sanctified and useful for the Master, prepared for every good work"
      boundedness: "the great house; cleansing from the latter"
      trajectory: "undecided"
      reference: "participation"
    witness: "2TI.2:20-2TI.2:21"
  - id: M2
    description: "Commands flight from youthful lusts and from strife-generating disputes, and pursuit of righteousness, faith, love, and peace with those who call on the Lord out of a pure heart"
    operator: bound-contain
    roles:
      formBearer: "the addressee's heart and conduct"
      formServer: "those who call on the Lord out of a pure heart"
      formDissolver: "foolish and ignorant disputes"
      law: "flee youthful lusts; pursue righteousness, faith, love, peace with those who call on the Lord out of a pure heart; avoid foolish and ignorant disputes, knowing that they generate strife"
    discriminators:
      telos: "righteousness, faith, love, peace with those who call on the Lord out of a pure heart"
      boundedness: "commands to flee, pursue, and avoid; company of those who call on the Lord out of a pure heart"
      trajectory: "undecided"
      reference: "participation"
    witness: "2TI.2:22-2TI.2:23"
  - id: M3
    description: "Requires a servant of the Lord not to quarrel but to be gentle, able to teach, and patient, correcting opponents in humility so God may grant repentance and knowledge of the truth"
    operator: bound-contain
    roles:
      formBearer: "a servant of the Lord"
      formServer: "a servant of the Lord who is gentle, able to teach, patient, and correcting in humility"
      formDissolver: "none named"
      law: "a servant of the Lord must not quarrel but be gentle to all, able to teach, patient, in humility correcting those who are in opposition"
    discriminators:
      telos: "if God perhaps will grant them repentance, so that they may know the truth"
      boundedness: "the servant's office: must not quarrel; gentleness, patience, humility"
      trajectory: "undecided"
      reference: "participation"
    witness: "2TI.2:24-2TI.2:25"
  - id: M4
    description: "Names a possible coming to senses and escape from the devil's snare after being taken captive by him to do his will"
    operator: descend-return
    roles:
      formBearer: "those who are in opposition"
      formServer: "none named"
      formDissolver: "the devil"
      law: "they may come to their senses and escape the snare of the devil"
    discriminators:
      telos: "come to their senses and escape the snare of the devil"
      boundedness: "the snare of the devil"
      trajectory: "undecided"
      reference: "conflation"
    witness: "2TI.2:26"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not identify the gold, silver, wood, and clay vessels as named persons, and it does not settle whether the latter means the wood-and-clay set or the dishonor set."
  counterevidence: "Honor and dishonor already share one great house, and no clause orders the dishonorable vessels out of the house, so cleansing is self-separation rather than a purge of the household."
  failedScalePort: "The house-and-vessels comparison is not shown operating at a civic, cosmic, or second household scale inside this span."
  falsify: "A sentence that made honor automatic without cleansing, or that required the Lord's servant to quarrel, would revise the reading that honor follows cleansing and that opponents may escape the snare."
confidenceLedger:
  - id: c1
    claim: "In a great house there are vessels of gold and silver and of wood and clay, some for honor and some for dishonor."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:20'}]
    inference: null
  - id: c2
    claim: "If anyone cleanses himself from the latter, he will be a vessel for honor, sanctified and useful for the Master, prepared for every good work."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:21'}]
    inference: null
  - id: c3
    claim: "The addressee is told to flee youthful lusts and to pursue righteousness, faith, love, and peace with those who call on the Lord out of a pure heart."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:22'}]
    inference: null
  - id: c4
    claim: "Foolish and ignorant disputes are to be avoided because they generate strife."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:23'}]
    inference: null
  - id: c5
    claim: "A servant of the Lord must not quarrel but be gentle to all, able to teach, and patient."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:24'}]
    inference: null
  - id: c6
    claim: "Those in opposition are to be corrected in humility, if God perhaps will grant them repentance, so that they may know the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:25'}]
    inference: null
  - id: c7
    claim: "They may come to their senses and escape the snare of the devil, having been taken captive by him to do his will."
    rating: attested
    evidence: [{grade: OSB, ref: '2TI.2:26'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "If anyone cleanses himself from the latter, he will be a vessel for honor, sanctified and useful for the Master, prepared for every good work (2 Timothy 2:21). The addressee is told to flee youthful lusts and to pursue righteousness, faith, love, and peace with those who call on the Lord out of a pure heart (2 Timothy 2:22). Foolish and ignorant disputes are to be avoided because they generate strife (2 Timothy 2:23). They may come to their senses and escape the snare of the devil, having been taken captive by him to do his will (2 Timothy 2:26)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 2 Timothy 2:20–26 — Symbolic Lens

**Span:** 2TI.2:20–2TI.2:26  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** pastoral epistle exhortation that compares household vessels, then commands a servant of the Lord

**Actors and stated stakes:** anyone who cleanses himself, the Master, those who call on the Lord out of a pure heart, a servant of the Lord, those in opposition, God, the devil

**Narrative or argumentative sequence:**

1. a great house holds vessels of gold and silver and of wood and clay, some for honor and some for dishonor.
2. if anyone cleanses himself from the latter he will be a vessel for honor, sanctified and useful for the Master, prepared for every good work.
3. the addressee is told to flee youthful lusts and to pursue righteousness, faith, love, and peace with those who call on the Lord out of a pure heart.
4. foolish and ignorant disputes are to be avoided because they generate strife.
5. a servant of the Lord must not quarrel but be gentle to all, able to teach, and patient.
6. he is to correct those in opposition in humility, if God perhaps will grant them repentance so that they may know the truth.
7. they may come to their senses and escape the snare of the devil, having been taken captive by him to do his will.

**Explicit norms and causes:** cleanse oneself from the latter; flee youthful lusts; pursue righteousness, faith, love, peace with those who call on the Lord out of a pure heart; avoid foolish and ignorant disputes; a servant of the Lord must not quarrel; be gentle to all, able to teach, patient; correct those in opposition in humility

**Ending or unresolved state:** the span closes on a possible coming to senses and escape from the devil's snare; it does not show God granting repentance or anyone already become the honorable vessel

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Distinguishes gold, silver, wood, and clay vessels in a great house and conditions a vessel for honor on cleansing from the latter | bound / contain; law = if anyone cleanses himself from the latter, he will be a vessel for honor, sanctified and useful for the Master | telos: a vessel for honor, sanctified and useful for the Master, prepared for every good work; boundedness: the great house; cleansing from the latter; trajectory: undecided; reference: participation | 2TI.2:20-2TI.2:21 |
| Commands flight from youthful lusts and from strife-generating disputes, and pursuit of righteousness, faith, love, and peace with those who call on the Lord out of a pure heart | bound / contain; law = flee youthful lusts; pursue righteousness, faith, love, peace with those who call on the Lord out of a pure heart; avoid foolish and ignorant disputes, knowing that they generate strife | telos: righteousness, faith, love, peace with those who call on the Lord out of a pure heart; boundedness: commands to flee, pursue, and avoid; company of those who call on the Lord out of a pure heart; trajectory: undecided; reference: participation | 2TI.2:22-2TI.2:23 |
| Requires a servant of the Lord not to quarrel but to be gentle, able to teach, and patient, correcting opponents in humility so God may grant repentance and knowledge of the truth | bound / contain; law = a servant of the Lord must not quarrel but be gentle to all, able to teach, patient, in humility correcting those who are in opposition | telos: if God perhaps will grant them repentance, so that they may know the truth; boundedness: the servant's office: must not quarrel; gentleness, patience, humility; trajectory: undecided; reference: participation | 2TI.2:24-2TI.2:25 |
| Names a possible coming to senses and escape from the devil's snare after being taken captive by him to do his will | descend / return; law = they may come to their senses and escape the snare of the devil | telos: come to their senses and escape the snare of the devil; boundedness: the snare of the devil; trajectory: undecided; reference: conflation | 2TI.2:26 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not identify the gold, silver, wood, and clay vessels as named persons, and it does not settle whether the latter means the wood-and-clay set or the dishonor set.
- **Counterevidence or residue:** Honor and dishonor already share one great house, and no clause orders the dishonorable vessels out of the house, so cleansing is self-separation rather than a purge of the household.
- **Failed scale port:** The house-and-vessels comparison is not shown operating at a civic, cosmic, or second household scale inside this span.
- **What would falsify or revise the reading:** A sentence that made honor automatic without cleansing, or that required the Lord's servant to quarrel, would revise the reading that honor follows cleansing and that opponents may escape the snare.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| In a great house there are vessels of gold and silver and of wood and clay, some for honor and some for dishonor. | attested | 2TI.2:20 | Direct |
| If anyone cleanses himself from the latter, he will be a vessel for honor, sanctified and useful for the Master, prepared for every good work. | attested | 2TI.2:21 | Direct |
| The addressee is told to flee youthful lusts and to pursue righteousness, faith, love, and peace with those who call on the Lord out of a pure heart. | attested | 2TI.2:22 | Direct |
| Foolish and ignorant disputes are to be avoided because they generate strife. | attested | 2TI.2:23 | Direct |
| A servant of the Lord must not quarrel but be gentle to all, able to teach, and patient. | attested | 2TI.2:24 | Direct |
| Those in opposition are to be corrected in humility, if God perhaps will grant them repentance, so that they may know the truth. | attested | 2TI.2:25 | Direct |
| They may come to their senses and escape the snare of the devil, having been taken captive by him to do his will. | attested | 2TI.2:26 | Direct |
