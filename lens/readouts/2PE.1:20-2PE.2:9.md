---
schemaId: loc.lens-readout.v1
pericopeId: 2PE.1:20-2PE.2:9
citation: "2 Peter 1:20–2:9"
bookCode: 2PE
chapterIds: [2PE.1, 2PE.2]
historicalArc:
  genre: "Apostolic letter: a rule on prophecy’s source, a warning about coming false teachers, and past judgments and deliverances given as proof"
  actors: "holy men of God, the Holy Spirit, false prophets among the people, false teachers among you, the Lord who bought them, many who follow, you (those exploited), God, the angels who sinned, Noah (one of eight, a preacher of righteousness), the ancient world of the ungodly, the cities of Sodom and Gomorrah, righteous Lot, the wicked, the Lord, the godly, the unjust"
  sequence: "It is to be known first that no prophecy of Scripture is of any private interpretation; prophecy never came by the will of man, but holy men of God spoke as they were moved by the Holy Spirit; there were also false prophets among the people, and there will be false teachers among the addressees, who will secretly bring in destructive heresies, even denying the Lord who bought them, and bring swift destruction on themselves; many will follow their destructive ways, and the way of truth will be blasphemed; by covetousness they will exploit the addressees with deceptive words, while their judgment has not been idle and their destruction does not slumber; God did not spare the angels who sinned, but cast them down to hell and delivered them into chains of darkness to be reserved for judgment; God did not spare the ancient world, but saved Noah, one of eight people, a preacher of righteousness, bringing in the flood on the world of the ungodly; God turned the cities of Sodom and Gomorrah into ashes, condemned them to destruction, and made them an example to those who afterward would live ungodly; God delivered righteous Lot, who was oppressed by the filthy conduct of the wicked; that righteous man, dwelling among them, tormented his righteous soul from day to day by seeing and hearing their lawless deeds; then the Lord knows how to deliver the godly out of temptations and to reserve the unjust under punishment for the day of judgment"
  norms: "No prophecy of Scripture is of any private interpretation; prophecy never came by the will of man; holy men spoke as they were moved by the Holy Spirit; denying the Lord who bought them is named with destructive heresies; the way of truth stands against destructive ways; covetousness and deceptive words are how they exploit; angels who sinned, the ungodly world, and Sodom and Gomorrah are judged; Noah is a preacher of righteousness and Lot is righteous; the Lord delivers the godly out of temptations and reserves the unjust under punishment for the day of judgment"
  ending: "The span closes by saying the Lord knows how to deliver the godly out of temptations and to reserve the unjust under punishment for the day of judgment; it does not show that day, the false teachers’ work finished, or the godly already delivered"
moves:
  - id: M1
    description: "State that no prophecy of Scripture is of private interpretation and that holy men spoke as the Holy Spirit moved them"
    operator: bound-contain
    roles:
      formBearer: "prophecy of Scripture"
      formServer: "holy men of God"
      formDissolver: "none named"
      law: "no prophecy of Scripture is of any private interpretation; prophecy never came by the will of man"
    discriminators:
      telos: "keep prophecy as speech of holy men moved by the Holy Spirit, not as private interpretation or the will of man"
      boundedness: "the first-knowledge rule that prophecy of Scripture is not of private interpretation and never came by the will of man"
      trajectory: "undecided"
      reference: "participation"
    witness: "2PE.1:20-2PE.1:21"
  - id: M2
    description: "Place false prophets among the people and false teachers among the addressees, who secretly bring in destructive heresies, deny the Lord who bought them, and exploit with deceptive words"
    operator: transgress
    roles:
      formBearer: "the Lord who bought them, and the way of truth"
      formServer: "none named"
      formDissolver: "false prophets and false teachers"
      law: "the Lord who bought them; the way of truth"
    discriminators:
      telos: "secretly bring in destructive heresies, deny the Lord who bought them, exploit by covetousness, and bring swift destruction on themselves"
      boundedness: "they cross the Lord who bought them and the way of truth; their judgment has not been idle, and their destruction does not slumber"
      trajectory: "ray"
      reference: "undecided"
    witness: "2PE.2:1-2PE.2:3"
  - id: M3
    description: "Cast the angels who sinned down to hell and deliver them into chains of darkness reserved for judgment"
    operator: bound-contain
    roles:
      formBearer: "the angels who sinned"
      formServer: "God"
      formDissolver: "none named"
      law: "reserved for judgment"
    discriminators:
      telos: "reserve the angels who sinned for judgment"
      boundedness: "hell, chains of darkness, and reservation for judgment"
      trajectory: "ray"
      reference: "undecided"
    witness: "2PE.2:4"
  - id: M4
    description: "Save Noah from the flood on the ungodly world, turn Sodom and Gomorrah into ashes as an example, and deliver oppressed Lot from among the wicked"
    operator: descend-return
    roles:
      formBearer: "Noah, a preacher of righteousness, and righteous Lot"
      formServer: "God"
      formDissolver: "the ungodly world and the wicked"
      law: "righteousness, against ungodly lives and lawless deeds"
    discriminators:
      telos: "save Noah the preacher of righteousness and deliver righteous Lot; bring the flood on the ungodly and turn the cities into ashes as an example to those who afterward would live ungodly"
      boundedness: "Noah as one of eight people; Lot remaining a righteous man while dwelling among the wicked; the cities made an example"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2PE.2:5-2PE.2:8"
  - id: M5
    description: "Deliver the godly out of temptations and reserve the unjust under punishment for the day of judgment"
    operator: bound-contain
    roles:
      formBearer: "the godly and the unjust"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "deliverance of the godly out of temptations; the unjust reserved under punishment for the day of judgment"
    discriminators:
      telos: "deliver the godly out of temptations and reserve the unjust under punishment for the day of judgment"
      boundedness: "temptations from which the godly are delivered; punishment under which the unjust are reserved until the day of judgment"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2PE.2:9"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the ark, the angels’ specific sin, or how the Lord bought those who now deny him."
  counterevidence: "Stored English uses “delivered” both for chaining the angels and for saving Lot, so one operator cannot ride that verb alone."
  failedScalePort: "The angels who sinned have no saved companion in this span, so the deliver-the-righteous half of the closing claim does not port through the angelic example."
  falsify: "Drop the closing then of 2PE.2:9, or show the false teachers copying a named prophetic formula, and the bound-and-deliver pairing or the withheld parody tag would have to change."
confidenceLedger:
  - id: c1
    claim: "No prophecy of Scripture is of any private interpretation."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:20'}]
    inference: null
  - id: c2
    claim: "Prophecy never came by the will of man, but holy men of God spoke as they were moved by the Holy Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.1:21'}]
    inference: null
  - id: c3
    claim: "False teachers will secretly bring in destructive heresies, even denying the Lord who bought them, and bring on themselves swift destruction."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.2:1'}]
    inference: null
  - id: c4
    claim: "Many will follow their destructive ways, because of whom the way of truth will be blasphemed."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.2:2'}]
    inference: null
  - id: c5
    claim: "By covetousness they will exploit you with deceptive words; their judgment has not been idle, and their destruction does not slumber."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.2:3'}]
    inference: null
  - id: c6
    claim: "God did not spare the angels who sinned, but cast them down to hell and delivered them into chains of darkness, to be reserved for judgment."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.2:4'}]
    inference: null
  - id: c7
    claim: "God did not spare the ancient world, but saved Noah, one of eight people, a preacher of righteousness, bringing in the flood on the world of the ungodly."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.2:5'}]
    inference: null
  - id: c8
    claim: "God turned the cities of Sodom and Gomorrah into ashes, condemned them to destruction as an example, and delivered righteous Lot, who dwelling among the wicked tormented his righteous soul by seeing and hearing their lawless deeds."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.2:6'}, {grade: OSB, ref: '2PE.2:7'}, {grade: OSB, ref: '2PE.2:8'}]
    inference: null
  - id: c9
    claim: "The Lord knows how to deliver the godly out of temptations and to reserve the unjust under punishment for the day of judgment."
    rating: attested
    evidence: [{grade: OSB, ref: '2PE.2:9'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "No prophecy of Scripture is of any private interpretation (2 Peter 1:20). Prophecy never came by the will of man, but holy men of God spoke as they were moved by the Holy Spirit (2 Peter 1:21). False teachers will secretly bring in destructive heresies, even denying the Lord who bought them, and bring on themselves swift destruction (2 Peter 2:1). Many will follow their destructive ways, because of whom the way of truth will be blasphemed (2 Peter 2:2). The Lord knows how to deliver the godly out of temptations and to reserve the unjust under punishment for the day of judgment (2 Peter 2:9)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 2 Peter 1:20–2:9 — Symbolic Lens

**Span:** 2PE.1:20–2PE.2:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic letter: a rule on prophecy’s source, a warning about coming false teachers, and past judgments and deliverances given as proof

**Actors and stated stakes:** holy men of God, the Holy Spirit, false prophets among the people, false teachers among you, the Lord who bought them, many who follow, you (those exploited), God, the angels who sinned, Noah (one of eight, a preacher of righteousness), the ancient world of the ungodly, the cities of Sodom and Gomorrah, righteous Lot, the wicked, the Lord, the godly, the unjust

**Narrative or argumentative sequence:**

1. It is to be known first that no prophecy of Scripture is of any private interpretation.
2. prophecy never came by the will of man, but holy men of God spoke as they were moved by the Holy Spirit.
3. there were also false prophets among the people, and there will be false teachers among the addressees, who will secretly bring in destructive heresies, even denying the Lord who bought them, and bring swift destruction on themselves.
4. many will follow their destructive ways, and the way of truth will be blasphemed.
5. by covetousness they will exploit the addressees with deceptive words, while their judgment has not been idle and their destruction does not slumber.
6. God did not spare the angels who sinned, but cast them down to hell and delivered them into chains of darkness to be reserved for judgment.
7. God did not spare the ancient world, but saved Noah, one of eight people, a preacher of righteousness, bringing in the flood on the world of the ungodly.
8. God turned the cities of Sodom and Gomorrah into ashes, condemned them to destruction, and made them an example to those who afterward would live ungodly.
9. God delivered righteous Lot, who was oppressed by the filthy conduct of the wicked.
10. that righteous man, dwelling among them, tormented his righteous soul from day to day by seeing and hearing their lawless deeds.
11. then the Lord knows how to deliver the godly out of temptations and to reserve the unjust under punishment for the day of judgment.

**Explicit norms and causes:** No prophecy of Scripture is of any private interpretation; prophecy never came by the will of man; holy men spoke as they were moved by the Holy Spirit; denying the Lord who bought them is named with destructive heresies; the way of truth stands against destructive ways; covetousness and deceptive words are how they exploit; angels who sinned, the ungodly world, and Sodom and Gomorrah are judged; Noah is a preacher of righteousness and Lot is righteous; the Lord delivers the godly out of temptations and reserves the unjust under punishment for the day of judgment

**Ending or unresolved state:** The span closes by saying the Lord knows how to deliver the godly out of temptations and to reserve the unjust under punishment for the day of judgment; it does not show that day, the false teachers’ work finished, or the godly already delivered

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| State that no prophecy of Scripture is of private interpretation and that holy men spoke as the Holy Spirit moved them | bound / contain; law = no prophecy of Scripture is of any private interpretation; prophecy never came by the will of man | telos: keep prophecy as speech of holy men moved by the Holy Spirit, not as private interpretation or the will of man; boundedness: the first-knowledge rule that prophecy of Scripture is not of private interpretation and never came by the will of man; trajectory: undecided; reference: participation | 2PE.1:20-2PE.1:21 |
| Place false prophets among the people and false teachers among the addressees, who secretly bring in destructive heresies, deny the Lord who bought them, and exploit with deceptive words | transgress; law = the Lord who bought them; the way of truth | telos: secretly bring in destructive heresies, deny the Lord who bought them, exploit by covetousness, and bring swift destruction on themselves; boundedness: they cross the Lord who bought them and the way of truth; their judgment has not been idle, and their destruction does not slumber; trajectory: ray; reference: undecided | 2PE.2:1-2PE.2:3 |
| Cast the angels who sinned down to hell and deliver them into chains of darkness reserved for judgment | bound / contain; law = reserved for judgment | telos: reserve the angels who sinned for judgment; boundedness: hell, chains of darkness, and reservation for judgment; trajectory: ray; reference: undecided | 2PE.2:4 |
| Save Noah from the flood on the ungodly world, turn Sodom and Gomorrah into ashes as an example, and deliver oppressed Lot from among the wicked | descend / return; law = righteousness, against ungodly lives and lawless deeds | telos: save Noah the preacher of righteousness and deliver righteous Lot; bring the flood on the ungodly and turn the cities into ashes as an example to those who afterward would live ungodly; boundedness: Noah as one of eight people; Lot remaining a righteous man while dwelling among the wicked; the cities made an example; trajectory: undecided; reference: undecided | 2PE.2:5-2PE.2:8 |
| Deliver the godly out of temptations and reserve the unjust under punishment for the day of judgment | bound / contain; law = deliverance of the godly out of temptations; the unjust reserved under punishment for the day of judgment | telos: deliver the godly out of temptations and reserve the unjust under punishment for the day of judgment; boundedness: temptations from which the godly are delivered; punishment under which the unjust are reserved until the day of judgment; trajectory: undecided; reference: undecided | 2PE.2:9 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name the ark, the angels’ specific sin, or how the Lord bought those who now deny him.
- **Counterevidence or residue:** Stored English uses “delivered” both for chaining the angels and for saving Lot, so one operator cannot ride that verb alone.
- **Failed scale port:** The angels who sinned have no saved companion in this span, so the deliver-the-righteous half of the closing claim does not port through the angelic example.
- **What would falsify or revise the reading:** Drop the closing then of 2PE.2:9, or show the false teachers copying a named prophetic formula, and the bound-and-deliver pairing or the withheld parody tag would have to change.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| No prophecy of Scripture is of any private interpretation. | attested | 2PE.1:20 | Direct |
| Prophecy never came by the will of man, but holy men of God spoke as they were moved by the Holy Spirit. | attested | 2PE.1:21 | Direct |
| False teachers will secretly bring in destructive heresies, even denying the Lord who bought them, and bring on themselves swift destruction. | attested | 2PE.2:1 | Direct |
| Many will follow their destructive ways, because of whom the way of truth will be blasphemed. | attested | 2PE.2:2 | Direct |
| By covetousness they will exploit you with deceptive words; their judgment has not been idle, and their destruction does not slumber. | attested | 2PE.2:3 | Direct |
| God did not spare the angels who sinned, but cast them down to hell and delivered them into chains of darkness, to be reserved for judgment. | attested | 2PE.2:4 | Direct |
| God did not spare the ancient world, but saved Noah, one of eight people, a preacher of righteousness, bringing in the flood on the world of the ungodly. | attested | 2PE.2:5 | Direct |
| God turned the cities of Sodom and Gomorrah into ashes, condemned them to destruction as an example, and delivered righteous Lot, who dwelling among the wicked tormented his righteous soul by seeing and hearing their lawless deeds. | attested | 2PE.2:6, 2PE.2:7, 2PE.2:8 | Direct |
| The Lord knows how to deliver the godly out of temptations and to reserve the unjust under punishment for the day of judgment. | attested | 2PE.2:9 | Direct |
