---
schemaId: loc.lens-readout.v1
pericopeId: 1TI.1:18-1TI.2:15
citation: "1 Timothy 1:18–2:15"
bookCode: 1TI
chapterIds: [1TI.1, 1TI.2]
historicalArc:
  genre: "Pastoral epistle: a charge to Timothy, a named disciplinary hand-over, then commands for public prayer and for men's and women's conduct."
  actors: "the writer (I), Timothy (called son), some who rejected faith and a good conscience, Hymenaeus, Alexander, Satan, all men, kings and all who are in authority, we, God our Savior, one God, the one Mediator (the Man Christ Jesus), the men, the women, a woman, a man, Adam, Eve, she and they in the closing condition"
  sequence: "the writer commits a charge to Timothy according to prophecies previously made concerning him, that by them he may wage the good warfare, having faith and a good conscience; some, having rejected these, have suffered shipwreck concerning the faith; of that group are Hymenaeus and Alexander, whom the writer delivered to Satan that they may learn not to blaspheme; therefore the writer exhorts first of all that supplications, prayers, intercessions, and giving of thanks be made for all men, for kings and all who are in authority, that we may lead a quiet and peaceable life in all godliness and reverence; this is called good and acceptable in the sight of God our Savior, who desires all men to be saved and to come to the knowledge of the truth; there is one God and one Mediator between God and men, the Man Christ Jesus, who gave Himself a ransom for all, to be testified in due time; for this the writer was appointed a preacher and an apostle, a teacher of the Gentiles in faith and truth; he desires that the men pray everywhere, lifting up holy hands, without wrath and doubting, and that the women adorn themselves in modest apparel with propriety and moderation, not with braided hair or gold or pearls or costly clothing, but with good works; a woman is to learn in silence with all submission, and is not permitted to teach or to have authority over a man, but to be in silence; Adam was formed first, then Eve; Adam was not deceived, but the woman being deceived fell into transgression; nevertheless she will be saved in childbearing if they continue in faith, love, and holiness, with self-control"
  norms: "wage the good warfare having faith and a good conscience; those who rejected these suffered shipwreck concerning the faith; the delivered men are to learn not to blaspheme; make prayers for all men and for kings and authorities; a quiet and peaceable life in godliness and reverence is good and acceptable to God our Savior; God desires all men to be saved and to come to the knowledge of the truth; one God and one Mediator; men pray everywhere without wrath and doubting; women adorn themselves modestly with good works, not with gold, pearls, or costly clothing; a woman learns in silence with all submission and is not to teach or have authority over a man; Adam was formed first, then Eve; she will be saved in childbearing if they continue in faith, love, and holiness, with self-control"
  ending: "the span closes on the conditional promise that she will be saved in childbearing if they continue in faith, love, and holiness, with self-control; it does not show Timothy keeping the charge, the named men learning, the prayers being made, or the assembly keeping the silence and adornment rules"
moves:
  - id: M1
    description: "Commit a prophecy-backed charge to Timothy to wage the good warfare with faith and a good conscience"
    operator: bound-contain
    roles:
      formBearer: "Timothy"
      formServer: "the writer, by the prophecies previously made concerning Timothy"
      formDissolver: "none named"
      law: "the charge; wage the good warfare having faith and a good conscience"
    discriminators:
      telos: "that by the prophecies Timothy may wage the good warfare"
      boundedness: "the committed charge and the prior prophecies; faith and a good conscience"
      trajectory: "undecided"
      reference: "participation"
    witness: "1TI.1:18-1TI.1:19"
  - id: M2
    description: "Reject faith and a good conscience and suffer shipwreck concerning the faith"
    operator: transgress
    roles:
      formBearer: "the faith"
      formServer: "none named"
      formDissolver: "some who have rejected faith and a good conscience"
      law: "faith and a good conscience"
    discriminators:
      telos: "rejection ends in shipwreck concerning the faith"
      boundedness: "faith and a good conscience, which they rejected"
      trajectory: "ray"
      reference: "undecided"
    witness: "1TI.1:19"
  - id: M3
    description: "Deliver Hymenaeus and Alexander to Satan that they may learn not to blaspheme"
    operator: test
    roles:
      formBearer: "Hymenaeus and Alexander"
      formServer: "the writer"
      formDissolver: "none named"
      law: "that they may learn not to blaspheme"
    discriminators:
      telos: "that they may learn not to blaspheme"
      boundedness: "delivery to Satan; the intended lesson is not to blaspheme"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.1:20"
  - id: M4
    description: "Exhort prayers for all men and for kings toward a quiet godly life, naming one God, one Mediator who gave Himself a ransom, and the writer's appointment"
    operator: bound-contain
    roles:
      formBearer: "all men"
      formServer: "the Man Christ Jesus as Mediator, with prayers made for all men"
      formDissolver: "none named"
      law: "one God and one Mediator between God and men; God desires all men to be saved and to come to the knowledge of the truth"
    discriminators:
      telos: "a quiet and peaceable life in all godliness and reverence; all men saved and come to the knowledge of the truth"
      boundedness: "prayer for all men and for kings and all who are in authority; one Mediator between God and men"
      trajectory: "undecided"
      reference: "participation"
    witness: "1TI.2:1-1TI.2:7"
  - id: M5
    description: "Direct the men to pray everywhere with holy hands and the women to modest adornment with good works"
    operator: bound-contain
    roles:
      formBearer: "the men at prayer and the women professing godliness"
      formServer: "none named"
      formDissolver: "none named"
      law: "pray without wrath and doubting; modest apparel with good works, not braided hair or gold or pearls or costly clothing"
    discriminators:
      telos: "holy hands without wrath and doubting; adornment proper for women professing godliness"
      boundedness: "everywhere as the place of the men's prayer; modest apparel and good works as the women's limit"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.2:8-1TI.2:10"
  - id: M6
    description: "Forbid a woman to teach or to have authority over a man, citing Adam formed first and the woman's deception, and condition her salvation in childbearing on continuance in faith, love, and holiness with self-control"
    operator: bound-contain
    roles:
      formBearer: "a woman"
      formServer: "none named"
      formDissolver: "none named"
      law: "learn in silence with all submission; a woman is not to teach or to have authority over a man; Adam was formed first, then Eve"
    discriminators:
      telos: "a woman learns in silence; she will be saved in childbearing if they continue in faith, love, and holiness, with self-control"
      boundedness: "silence, submission, and the ban on teaching or authority over a man; formation-order of Adam then Eve; childbearing with continuance"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.2:11-1TI.2:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not specify the charge's contents beyond the good warfare, faith, and a good conscience, and it does not name who they are in the childbearing condition."
  counterevidence: "Adam was not deceived, yet the named in-span wreckers of the faith are the men Hymenaeus and Alexander, and a woman is told to learn even while she is not permitted to teach."
  failedScalePort: "Prayers for all men and the one Mediator between God and men do not prove the same relation at two scales, because the prayers are offered for human beings while the Mediator stands between God and men as the one ransom."
  falsify: "The reading would change if this span showed Hymenaeus and Alexander restored, equated childbearing with the ransom, or treated the silence rule as a temporary test rather than a standing limit."
confidenceLedger:
  - id: c1
    claim: "The writer commits a charge to Timothy, called son, according to prophecies previously made concerning him, that by them he may wage the good warfare."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:18'}]
    inference: null
  - id: c2
    claim: "That charge is to be kept having faith and a good conscience, which some having rejected have suffered shipwreck concerning the faith."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:19'}]
    inference: null
  - id: c3
    claim: "The writer delivered Hymenaeus and Alexander to Satan that they may learn not to blaspheme."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:20'}]
    inference: null
  - id: c4
    claim: "The writer exhorts first of all that supplications, prayers, intercessions, and giving of thanks be made for all men, for kings and all who are in authority, that we may lead a quiet and peaceable life in all godliness and reverence."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:1'}, {grade: OSB, ref: '1TI.2:2'}]
    inference: null
  - id: c5
    claim: "God our Savior desires all men to be saved and to come to the knowledge of the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:4'}]
    inference: null
  - id: c6
    claim: "There is one God and one Mediator between God and men, the Man Christ Jesus, who gave Himself a ransom for all, to be testified in due time."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:5'}, {grade: OSB, ref: '1TI.2:6'}]
    inference: null
  - id: c7
    claim: "The writer was appointed a preacher and an apostle, a teacher of the Gentiles in faith and truth."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:7'}]
    inference: null
  - id: c8
    claim: "The writer desires that the men pray everywhere, lifting up holy hands, without wrath and doubting."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:8'}]
    inference: null
  - id: c9
    claim: "The women are to adorn themselves in modest apparel, with propriety and moderation, not with braided hair or gold or pearls or costly clothing, but with good works, which is proper for women professing godliness."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:9'}, {grade: OSB, ref: '1TI.2:10'}]
    inference: null
  - id: c10
    claim: "A woman is to learn in silence with all submission."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:11'}]
    inference: null
  - id: c11
    claim: "The writer does not permit a woman to teach or to have authority over a man, but to be in silence."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:12'}]
    inference: null
  - id: c12
    claim: "Adam was formed first, then Eve."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:13'}]
    inference: null
  - id: c13
    claim: "Adam was not deceived, but the woman being deceived fell into transgression."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:14'}]
    inference: null
  - id: c14
    claim: "Nevertheless she will be saved in childbearing if they continue in faith, love, and holiness, with self-control."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.2:15'}]
    inference: null
textDefects:
  - ref: 1TI.2:7
    kind: mash
    note: "hyphen glues apostle-I and lying-a across a parenthetical clause"
projection:
  status: approved
  note: "The writer commits a charge to Timothy, called son, according to prophecies previously made concerning him, that by them he may wage the good warfare (1 Timothy 1:18). That charge is to be kept having faith and a good conscience, which some having rejected have suffered shipwreck concerning the faith (1 Timothy 1:19). The writer delivered Hymenaeus and Alexander to Satan that they may learn not to blaspheme (1 Timothy 1:20). God our Savior desires all men to be saved and to come to the knowledge of the truth (1 Timothy 2:4). A woman is to learn in silence with all submission (1 Timothy 2:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14]
  threadIds: []
  threadClaims: {}
---

# 1 Timothy 1:18–2:15 — Symbolic Lens

**Span:** 1TI.1:18–1TI.2:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pastoral epistle: a charge to Timothy, a named disciplinary hand-over, then commands for public prayer and for men's and women's conduct.

**Actors and stated stakes:** the writer (I), Timothy (called son), some who rejected faith and a good conscience, Hymenaeus, Alexander, Satan, all men, kings and all who are in authority, we, God our Savior, one God, the one Mediator (the Man Christ Jesus), the men, the women, a woman, a man, Adam, Eve, she and they in the closing condition

**Narrative or argumentative sequence:**

1. the writer commits a charge to Timothy according to prophecies previously made concerning him, that by them he may wage the good warfare, having faith and a good conscience.
2. some, having rejected these, have suffered shipwreck concerning the faith.
3. of that group are Hymenaeus and Alexander, whom the writer delivered to Satan that they may learn not to blaspheme.
4. therefore the writer exhorts first of all that supplications, prayers, intercessions, and giving of thanks be made for all men, for kings and all who are in authority, that we may lead a quiet and peaceable life in all godliness and reverence.
5. this is called good and acceptable in the sight of God our Savior, who desires all men to be saved and to come to the knowledge of the truth.
6. there is one God and one Mediator between God and men, the Man Christ Jesus, who gave Himself a ransom for all, to be testified in due time.
7. for this the writer was appointed a preacher and an apostle, a teacher of the Gentiles in faith and truth.
8. he desires that the men pray everywhere, lifting up holy hands, without wrath and doubting, and that the women adorn themselves in modest apparel with propriety and moderation, not with braided hair or gold or pearls or costly clothing, but with good works.
9. a woman is to learn in silence with all submission, and is not permitted to teach or to have authority over a man, but to be in silence.
10. Adam was formed first, then Eve.
11. Adam was not deceived, but the woman being deceived fell into transgression.
12. nevertheless she will be saved in childbearing if they continue in faith, love, and holiness, with self-control.

**Explicit norms and causes:** wage the good warfare having faith and a good conscience; those who rejected these suffered shipwreck concerning the faith; the delivered men are to learn not to blaspheme; make prayers for all men and for kings and authorities; a quiet and peaceable life in godliness and reverence is good and acceptable to God our Savior; God desires all men to be saved and to come to the knowledge of the truth; one God and one Mediator; men pray everywhere without wrath and doubting; women adorn themselves modestly with good works, not with gold, pearls, or costly clothing; a woman learns in silence with all submission and is not to teach or have authority over a man; Adam was formed first, then Eve; she will be saved in childbearing if they continue in faith, love, and holiness, with self-control

**Ending or unresolved state:** the span closes on the conditional promise that she will be saved in childbearing if they continue in faith, love, and holiness, with self-control; it does not show Timothy keeping the charge, the named men learning, the prayers being made, or the assembly keeping the silence and adornment rules

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Commit a prophecy-backed charge to Timothy to wage the good warfare with faith and a good conscience | bound / contain; law = the charge; wage the good warfare having faith and a good conscience | telos: that by the prophecies Timothy may wage the good warfare; boundedness: the committed charge and the prior prophecies; faith and a good conscience; trajectory: undecided; reference: participation | 1TI.1:18-1TI.1:19 |
| Reject faith and a good conscience and suffer shipwreck concerning the faith | transgress; law = faith and a good conscience | telos: rejection ends in shipwreck concerning the faith; boundedness: faith and a good conscience, which they rejected; trajectory: ray; reference: undecided | 1TI.1:19 |
| Deliver Hymenaeus and Alexander to Satan that they may learn not to blaspheme | test; law = that they may learn not to blaspheme | telos: that they may learn not to blaspheme; boundedness: delivery to Satan; the intended lesson is not to blaspheme; trajectory: undecided; reference: undecided | 1TI.1:20 |
| Exhort prayers for all men and for kings toward a quiet godly life, naming one God, one Mediator who gave Himself a ransom, and the writer's appointment | bound / contain; law = one God and one Mediator between God and men; God desires all men to be saved and to come to the knowledge of the truth | telos: a quiet and peaceable life in all godliness and reverence; all men saved and come to the knowledge of the truth; boundedness: prayer for all men and for kings and all who are in authority; one Mediator between God and men; trajectory: undecided; reference: participation | 1TI.2:1-1TI.2:7 |
| Direct the men to pray everywhere with holy hands and the women to modest adornment with good works | bound / contain; law = pray without wrath and doubting; modest apparel with good works, not braided hair or gold or pearls or costly clothing | telos: holy hands without wrath and doubting; adornment proper for women professing godliness; boundedness: everywhere as the place of the men's prayer; modest apparel and good works as the women's limit; trajectory: undecided; reference: undecided | 1TI.2:8-1TI.2:10 |
| Forbid a woman to teach or to have authority over a man, citing Adam formed first and the woman's deception, and condition her salvation in childbearing on continuance in faith, love, and holiness with self-control | bound / contain; law = learn in silence with all submission; a woman is not to teach or to have authority over a man; Adam was formed first, then Eve | telos: a woman learns in silence; she will be saved in childbearing if they continue in faith, love, and holiness, with self-control; boundedness: silence, submission, and the ban on teaching or authority over a man; formation-order of Adam then Eve; childbearing with continuance; trajectory: undecided; reference: undecided | 1TI.2:11-1TI.2:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not specify the charge's contents beyond the good warfare, faith, and a good conscience, and it does not name who they are in the childbearing condition.
- **Counterevidence or residue:** Adam was not deceived, yet the named in-span wreckers of the faith are the men Hymenaeus and Alexander, and a woman is told to learn even while she is not permitted to teach.
- **Failed scale port:** Prayers for all men and the one Mediator between God and men do not prove the same relation at two scales, because the prayers are offered for human beings while the Mediator stands between God and men as the one ransom.
- **What would falsify or revise the reading:** The reading would change if this span showed Hymenaeus and Alexander restored, equated childbearing with the ransom, or treated the silence rule as a temporary test rather than a standing limit.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The writer commits a charge to Timothy, called son, according to prophecies previously made concerning him, that by them he may wage the good warfare. | attested | 1TI.1:18 | Direct |
| That charge is to be kept having faith and a good conscience, which some having rejected have suffered shipwreck concerning the faith. | attested | 1TI.1:19 | Direct |
| The writer delivered Hymenaeus and Alexander to Satan that they may learn not to blaspheme. | attested | 1TI.1:20 | Direct |
| The writer exhorts first of all that supplications, prayers, intercessions, and giving of thanks be made for all men, for kings and all who are in authority, that we may lead a quiet and peaceable life in all godliness and reverence. | attested | 1TI.2:1, 1TI.2:2 | Direct |
| God our Savior desires all men to be saved and to come to the knowledge of the truth. | attested | 1TI.2:4 | Direct |
| There is one God and one Mediator between God and men, the Man Christ Jesus, who gave Himself a ransom for all, to be testified in due time. | attested | 1TI.2:5, 1TI.2:6 | Direct |
| The writer was appointed a preacher and an apostle, a teacher of the Gentiles in faith and truth. | attested | 1TI.2:7 | Direct |
| The writer desires that the men pray everywhere, lifting up holy hands, without wrath and doubting. | attested | 1TI.2:8 | Direct |
| The women are to adorn themselves in modest apparel, with propriety and moderation, not with braided hair or gold or pearls or costly clothing, but with good works, which is proper for women professing godliness. | attested | 1TI.2:9, 1TI.2:10 | Direct |
| A woman is to learn in silence with all submission. | attested | 1TI.2:11 | Direct |
| The writer does not permit a woman to teach or to have authority over a man, but to be in silence. | attested | 1TI.2:12 | Direct |
| Adam was formed first, then Eve. | attested | 1TI.2:13 | Direct |
| Adam was not deceived, but the woman being deceived fell into transgression. | attested | 1TI.2:14 | Direct |
| Nevertheless she will be saved in childbearing if they continue in faith, love, and holiness, with self-control. | attested | 1TI.2:15 | Direct |
