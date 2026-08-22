---
schemaId: loc.lens-readout.v1
pericopeId: 1TI.5:1-1TI.5:10
citation: "1 Timothy 5:1–10"
bookCode: 1TI
chapterIds: [1TI.5]
historicalArc:
  genre: "Pastoral epistle commands on how to address people by age and sex, on widow honor and household care, and on who may be taken into the widows' number."
  actors: "unnamed addressee, an older man, younger men, older women, younger women, widows, a widow's children or grandchildren, she who is really a widow and left alone, she who lives in pleasure, anyone who does not provide for his own, a widow considered for the number"
  sequence: "the addressee is told not to rebuke an older man but to exhort him as a father, younger men as brothers, older women as mothers, and younger women as sisters with all purity; widows who are really widows are to be honored; if a widow has children or grandchildren, they first learn to show piety at home and repay their parents, which is good and acceptable before God; she who is really a widow and left alone trusts in God and continues in supplications and prayers night and day; she who lives in pleasure is dead while she lives; these things are commanded so that they may be blameless; anyone who does not provide for his own, especially his household, has denied the faith and is worse than an unbeliever; a widow under sixty years old is not to be taken into the number unless she has been the wife of one man and is well reported for listed good works"
  norms: "Do not rebuke an older man, but exhort him as a father; younger men as brothers, older women as mothers, younger women as sisters, with all purity; honor widows who are really widows; children or grandchildren first show piety at home and repay their parents, for this is good and acceptable before God; command these things that they may be blameless; provide for his own and especially those of his household, or else deny the faith and be worse than an unbeliever; do not let a widow under sixty years old be taken into the number, and not unless she has been the wife of one man and well reported for bringing up children, lodging strangers, washing the saints' feet, relieving the afflicted, and diligently following every good work"
  ending: "The span closes on the good-works list required before a widow is taken into the number; it does not show anyone enrolled, honor paid, or the commanded people becoming blameless."
moves:
  - id: M1
    description: "Forbid rebuking an older man and require exhortation of older and younger men and women as father, brothers, mothers, and sisters with all purity"
    operator: bound-contain
    roles:
      formBearer: "older man and the addressed men and women"
      formServer: "addressee who exhorts as kin rather than rebuking"
      formDissolver: "none named"
      law: "do not rebuke an older man; exhort as father, brothers, mothers, sisters with all purity"
    discriminators:
      telos: "exhortation as family with all purity instead of rebuke of an older man"
      boundedness: "commanded manner of address; purity named with younger women"
      trajectory: "undecided"
      reference: "participation: they are addressed as father, brothers, mothers, and sisters without being made those persons"
    witness: "1TI.5:1-1TI.5:2"
  - id: M2
    description: "Honor widows who are really widows, and require children or grandchildren to show piety at home and repay their parents"
    operator: bound-contain
    roles:
      formBearer: "widow who is really a widow"
      formServer: "children or grandchildren who show piety at home and repay parents"
      formDissolver: "none named"
      law: "honor widows who are really widows; piety at home and repayment of parents is good and acceptable before God"
    discriminators:
      telos: "honor those who are really widows; household piety first, which is good and acceptable before God"
      boundedness: "really widows; children or grandchildren; home as the first place of piety"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.5:3-1TI.5:4"
  - id: M3
    description: "Identify the real widow left alone as trusting God in night-and-day prayer, and name the woman who lives in pleasure dead while she lives"
    operator: bound-contain
    roles:
      formBearer: "she who is really a widow and left alone"
      formServer: "none named"
      formDissolver: "none named"
      law: "the real widow is left alone, trusts in God, and continues in supplications and prayers night and day; she who lives in pleasure is dead while she lives"
    discriminators:
      telos: "the real widow trusts in God in continuing prayer; living in pleasure is judged as death while she lives"
      boundedness: "left alone; night and day; trust in God against living in pleasure"
      trajectory: "undecided"
      reference: "the real widow trusts in God; the pleasure-living woman is named dead while she lives without a copy of a source shown"
    witness: "1TI.5:5-1TI.5:6"
  - id: M4
    description: "Command these things so they may be blameless, and name failure to provide for one's own household as denying the faith"
    operator: bound-contain
    roles:
      formBearer: "his own, especially those of his household"
      formServer: "none named"
      formDissolver: "anyone who does not provide for his own"
      law: "command these things that they may be blameless; provide for his own and especially the household or deny the faith"
    discriminators:
      telos: "that they may be blameless; providing keeps one from denying the faith"
      boundedness: "the command; his own and especially those of his household"
      trajectory: "undecided"
      reference: "non-provision is named as having denied the faith, not as replacing it with a copy"
    witness: "1TI.5:7-1TI.5:8"
  - id: M5
    description: "Keep a widow under sixty out of the number unless she has been the wife of one man and is well reported for listed good works"
    operator: bound-contain
    roles:
      formBearer: "widow taken into the number"
      formServer: "addressee who does not let an unqualified widow be taken"
      formDissolver: "none named"
      law: "no widow under sixty years old; wife of one man; well reported for the listed good works"
    discriminators:
      telos: "only a widow meeting age, marriage, and works marks is taken into the number"
      boundedness: "sixty years; wife of one man; good-works report of children, strangers, saints' feet, the afflicted, every good work"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.5:9-1TI.5:10"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name who pays widow-honor, what membership in the number confers, or who is speaking and being addressed."
  counterevidence: "The span calls her dead while she lives without stating a law she crossed, so the widow-honor pattern does not explain that verdict from an in-span boundary."
  failedScalePort: "The text does not state that enrollment into the number repeats household repayment at another scale."
  falsify: "A wording that honored the pleasure-living woman as a real widow, or that took widows under sixty into the number, would revise the honor and enrollment gates."
confidenceLedger:
  - id: c1
    claim: "The addressee is told not to rebuke an older man but to exhort him as a father, and younger men as brothers."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:1'}]
    inference: null
  - id: c2
    claim: "Older women are to be exhorted as mothers and younger women as sisters, with all purity."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:2'}]
    inference: null
  - id: c3
    claim: "Widows who are really widows are to be honored."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:3'}]
    inference: null
  - id: c4
    claim: "If a widow has children or grandchildren, they first learn to show piety at home and to repay their parents, for this is good and acceptable before God."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:4'}]
    inference: null
  - id: c5
    claim: "She who is really a widow, and left alone, trusts in God and continues in supplications and prayers night and day."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:5'}]
    inference: null
  - id: c6
    claim: "She who lives in pleasure is dead while she lives."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:6'}]
    inference: null
  - id: c7
    claim: "These things are commanded so that they may be blameless."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:7'}]
    inference: null
  - id: c8
    claim: "Anyone who does not provide for his own, and especially for those of his household, has denied the faith and is worse than an unbeliever."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:8'}]
    inference: null
  - id: c9
    claim: "A widow under sixty years old is not to be taken into the number, and not unless she has been the wife of one man."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:9'}]
    inference: null
  - id: c10
    claim: "She must be well reported for good works: if she has brought up children, lodged strangers, washed the saints' feet, relieved the afflicted, and diligently followed every good work."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.5:10'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The addressee is told not to rebuke an older man but to exhort him as a father, and younger men as brothers (1 Timothy 5:1). Older women are to be exhorted as mothers and younger women as sisters, with all purity (1 Timothy 5:2). Widows who are really widows are to be honored (1 Timothy 5:3). If a widow has children or grandchildren, they first learn to show piety at home and to repay their parents, for this is good and acceptable before God (1 Timothy 5:4). She who is really a widow, and left alone, trusts in God and continues in supplications and prayers night and day (1 Timothy 5:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# 1 Timothy 5:1–10 — Symbolic Lens

**Span:** 1TI.5:1–1TI.5:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pastoral epistle commands on how to address people by age and sex, on widow honor and household care, and on who may be taken into the widows' number.

**Actors and stated stakes:** unnamed addressee, an older man, younger men, older women, younger women, widows, a widow's children or grandchildren, she who is really a widow and left alone, she who lives in pleasure, anyone who does not provide for his own, a widow considered for the number

**Narrative or argumentative sequence:**

1. the addressee is told not to rebuke an older man but to exhort him as a father, younger men as brothers, older women as mothers, and younger women as sisters with all purity.
2. widows who are really widows are to be honored.
3. if a widow has children or grandchildren, they first learn to show piety at home and repay their parents, which is good and acceptable before God.
4. she who is really a widow and left alone trusts in God and continues in supplications and prayers night and day.
5. she who lives in pleasure is dead while she lives.
6. these things are commanded so that they may be blameless.
7. anyone who does not provide for his own, especially his household, has denied the faith and is worse than an unbeliever.
8. a widow under sixty years old is not to be taken into the number unless she has been the wife of one man and is well reported for listed good works.

**Explicit norms and causes:** Do not rebuke an older man, but exhort him as a father; younger men as brothers, older women as mothers, younger women as sisters, with all purity; honor widows who are really widows; children or grandchildren first show piety at home and repay their parents, for this is good and acceptable before God; command these things that they may be blameless; provide for his own and especially those of his household, or else deny the faith and be worse than an unbeliever; do not let a widow under sixty years old be taken into the number, and not unless she has been the wife of one man and well reported for bringing up children, lodging strangers, washing the saints' feet, relieving the afflicted, and diligently following every good work

**Ending or unresolved state:** The span closes on the good-works list required before a widow is taken into the number; it does not show anyone enrolled, honor paid, or the commanded people becoming blameless.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Forbid rebuking an older man and require exhortation of older and younger men and women as father, brothers, mothers, and sisters with all purity | bound / contain; law = do not rebuke an older man; exhort as father, brothers, mothers, sisters with all purity | telos: exhortation as family with all purity instead of rebuke of an older man; boundedness: commanded manner of address; purity named with younger women; trajectory: undecided; reference: participation: they are addressed as father, brothers, mothers, and sisters without being made those persons | 1TI.5:1-1TI.5:2 |
| Honor widows who are really widows, and require children or grandchildren to show piety at home and repay their parents | bound / contain; law = honor widows who are really widows; piety at home and repayment of parents is good and acceptable before God | telos: honor those who are really widows; household piety first, which is good and acceptable before God; boundedness: really widows; children or grandchildren; home as the first place of piety; trajectory: undecided; reference: undecided | 1TI.5:3-1TI.5:4 |
| Identify the real widow left alone as trusting God in night-and-day prayer, and name the woman who lives in pleasure dead while she lives | bound / contain; law = the real widow is left alone, trusts in God, and continues in supplications and prayers night and day; she who lives in pleasure is dead while she lives | telos: the real widow trusts in God in continuing prayer; living in pleasure is judged as death while she lives; boundedness: left alone; night and day; trust in God against living in pleasure; trajectory: undecided; reference: the real widow trusts in God; the pleasure-living woman is named dead while she lives without a copy of a source shown | 1TI.5:5-1TI.5:6 |
| Command these things so they may be blameless, and name failure to provide for one's own household as denying the faith | bound / contain; law = command these things that they may be blameless; provide for his own and especially the household or deny the faith | telos: that they may be blameless; providing keeps one from denying the faith; boundedness: the command; his own and especially those of his household; trajectory: undecided; reference: non-provision is named as having denied the faith, not as replacing it with a copy | 1TI.5:7-1TI.5:8 |
| Keep a widow under sixty out of the number unless she has been the wife of one man and is well reported for listed good works | bound / contain; law = no widow under sixty years old; wife of one man; well reported for the listed good works | telos: only a widow meeting age, marriage, and works marks is taken into the number; boundedness: sixty years; wife of one man; good-works report of children, strangers, saints' feet, the afflicted, every good work; trajectory: undecided; reference: undecided | 1TI.5:9-1TI.5:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name who pays widow-honor, what membership in the number confers, or who is speaking and being addressed.
- **Counterevidence or residue:** The span calls her dead while she lives without stating a law she crossed, so the widow-honor pattern does not explain that verdict from an in-span boundary.
- **Failed scale port:** The text does not state that enrollment into the number repeats household repayment at another scale.
- **What would falsify or revise the reading:** A wording that honored the pleasure-living woman as a real widow, or that took widows under sixty into the number, would revise the honor and enrollment gates.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressee is told not to rebuke an older man but to exhort him as a father, and younger men as brothers. | attested | 1TI.5:1 | Direct |
| Older women are to be exhorted as mothers and younger women as sisters, with all purity. | attested | 1TI.5:2 | Direct |
| Widows who are really widows are to be honored. | attested | 1TI.5:3 | Direct |
| If a widow has children or grandchildren, they first learn to show piety at home and to repay their parents, for this is good and acceptable before God. | attested | 1TI.5:4 | Direct |
| She who is really a widow, and left alone, trusts in God and continues in supplications and prayers night and day. | attested | 1TI.5:5 | Direct |
| She who lives in pleasure is dead while she lives. | attested | 1TI.5:6 | Direct |
| These things are commanded so that they may be blameless. | attested | 1TI.5:7 | Direct |
| Anyone who does not provide for his own, and especially for those of his household, has denied the faith and is worse than an unbeliever. | attested | 1TI.5:8 | Direct |
| A widow under sixty years old is not to be taken into the number, and not unless she has been the wife of one man. | attested | 1TI.5:9 | Direct |
| She must be well reported for good works: if she has brought up children, lodged strangers, washed the saints' feet, relieved the afflicted, and diligently followed every good work. | attested | 1TI.5:10 | Direct |
