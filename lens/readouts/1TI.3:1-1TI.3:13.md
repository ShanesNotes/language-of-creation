---
schemaId: loc.lens-readout.v1
pericopeId: 1TI.3:1-1TI.3:13
citation: "1 Timothy 3:1–13"
bookCode: 1TI
chapterIds: [1TI.3]
historicalArc:
  genre: "epistle instruction listing qualifications for a bishop and for deacons"
  actors: "the instructor; a man who desires the position of a bishop; a bishop; his children and house; the church of God; those who are outside; the devil; deacons; their wives; Christ Jesus"
  sequence: "A faithful saying treats desire for a bishop's position as desire for a good work; a bishop must be blameless, the husband of one wife, temperate, soberminded, of good behavior, hospitable, and able to teach; he must not be given to wine, violent, greedy for money, quarrelsome, or covetous, but gentle; he must rule his own house well, having his children in submission with all reverence; the instructor asks how a man who does not know how to rule his own house will take care of the church of God; he must not be a novice, lest being puffed up with pride he fall into the same condemnation as the devil; he must have a good testimony among those who are outside, lest he fall into reproach and the snare of the devil; likewise deacons must be reverent, not double-tongued, not given to much wine, not greedy for money; they must hold the mystery of the faith with a pure conscience; they must first be tested, then serve as deacons if found blameless; likewise their wives must be reverent, not slanderers, temperate, faithful in all things; deacons must be the husbands of one wife, ruling their children and their own houses well; those who have served well as deacons obtain a good standing and great boldness in the faith which is in Christ Jesus"
  norms: "A bishop must be blameless, the husband of one wife, and marked by the listed virtues without the listed vices; he must rule his own house well; he must not be a novice; he must have a good testimony among those outside; deacons must meet the likewise list, hold the mystery of the faith with a pure conscience, first be tested then serve if blameless, and be husbands of one wife ruling their houses well; their wives must be reverent, not slanderers, temperate, and faithful in all things"
  ending: "The span closes by saying that those who have served well as deacons obtain for themselves a good standing and great boldness in the faith which is in Christ Jesus; it does not show an appointment, a named bishop or deacon, or anyone falling into the devil's snare"
moves:
  - id: M1
    description: "require the bishop to be blameless in named virtues and to rule his own house well as the condition for taking care of the church of God"
    operator: bound-contain
    roles:
      formBearer: "the bishop"
      formServer: "none named"
      formDissolver: "none named"
      law: "a bishop must be blameless, the husband of one wife, and one who rules his own house well"
    discriminators:
      telos: "take care of the church of God"
      boundedness: "the bishop's office; his own house and children; the listed musts and must-nots"
      trajectory: "undecided"
      reference: "participation: household rule and care of the church of God share the work of ruling while remaining two named charges"
    witness: "1TI.3:2-1TI.3:5"
  - id: M2
    description: "bar the novice and require good testimony among those outside lest pride, the devil's condemnation, reproach, and the snare of the devil"
    operator: bound-contain
    roles:
      formBearer: "the bishop"
      formServer: "none named"
      formDissolver: "none named"
      law: "a bishop must not be a novice and must have a good testimony among those who are outside"
    discriminators:
      telos: "lest being puffed up with pride he fall into the same condemnation as the devil; lest he fall into reproach and the snare of the devil"
      boundedness: "maturity (not a novice); testimony among those who are outside"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.3:6-1TI.3:7"
  - id: M3
    description: "require deacons to be reverent, not double-tongued, not given to much wine, not greedy for money, and to hold the mystery of the faith with a pure conscience"
    operator: bound-contain
    roles:
      formBearer: "deacons"
      formServer: "none named"
      formDissolver: "none named"
      law: "deacons must be reverent, not double-tongued, not given to much wine, not greedy for money, holding the mystery of the faith with a pure conscience"
    discriminators:
      telos: "holding the mystery of the faith with a pure conscience"
      boundedness: "the deacon's office; tongue, wine, money, and conscience"
      trajectory: "undecided"
      reference: "participation: they hold the mystery of the faith without the text conflating holder and mystery"
    witness: "1TI.3:8-1TI.3:9"
  - id: M4
    description: "require that these first be tested, then serve as deacons if found blameless"
    operator: test
    roles:
      formBearer: "deacons"
      formServer: "none named"
      formDissolver: "none named"
      law: "let these also first be tested; then let them serve as deacons, being found blameless"
    discriminators:
      telos: "then let them serve as deacons, being found blameless"
      boundedness: "a prior test as the gate before service"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.3:10"
  - id: M5
    description: "require their wives' reverence and the deacons' one-wife household rule"
    operator: bound-contain
    roles:
      formBearer: "deacons and their wives"
      formServer: "none named"
      formDissolver: "none named"
      law: "wives must be reverent, not slanderers, temperate, faithful in all things; deacons must be husbands of one wife, ruling their children and their own houses well"
    discriminators:
      telos: "wives faithful in all things; deacons ruling their children and their own houses well"
      boundedness: "the wives' conduct; one wife; children and houses"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.3:11-1TI.3:12"
philology:
  []
scalePorts:
  - relation: "ability to rule one's own house is used as the measure of ability to take care of the church of God"
    otherScale: "household and church of God"
    status: "shown in-span at 1TI.3:4-5; not claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names who conducts the deacons' test, how a bishop is appointed, or what civil or calendar procedure governs either office."
  counterevidence: "No bishop or deacon in this span actually falls, serves, or receives standing; the devil's condemnation and snare remain warned, not enacted."
  failedScalePort: "Deacon household rule repeats the house requirement without restating the church-of-God question, so the house-to-church measure does not port onto the deacon list by itself."
  falsify: "A sentence in this span that installed a novice, or that denied any link between household rule and care of the church of God, would revise the bound-contain reading."
confidenceLedger:
  - id: c1
    claim: "If a man desires the position of a bishop, he desires a good work."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:1'}]
    inference: null
  - id: c2
    claim: "A bishop must be blameless, the husband of one wife, temperate, soberminded, of good behavior, hospitable, able to teach."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:2'}]
    inference: null
  - id: c3
    claim: "A bishop must not be given to wine, not violent, not greedy for money, but gentle, not quarrelsome, not covetous."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:3'}]
    inference: null
  - id: c4
    claim: "A bishop must be one who rules his own house well, having his children in submission with all reverence."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:4'}]
    inference: null
  - id: c5
    claim: "If a man does not know how to rule his own house, how will he take care of the church of God?"
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:5'}]
    inference: null
  - id: c6
    claim: "A bishop must not be a novice, lest being puffed up with pride he fall into the same condemnation as the devil."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:6'}]
    inference: null
  - id: c7
    claim: "He must have a good testimony among those who are outside, lest he fall into reproach and the snare of the devil."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:7'}]
    inference: null
  - id: c8
    claim: "Deacons must be reverent, not double-tongued, not given to much wine, not greedy for money."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:8'}]
    inference: null
  - id: c9
    claim: "Deacons must hold the mystery of the faith with a pure conscience."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:9'}]
    inference: null
  - id: c10
    claim: "These must first be tested; then let them serve as deacons, being found blameless."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:10'}]
    inference: null
  - id: c11
    claim: "Their wives must be reverent, not slanderers, temperate, faithful in all things."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:11'}]
    inference: null
  - id: c12
    claim: "Deacons must be the husbands of one wife, ruling their children and their own houses well."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:12'}]
    inference: null
  - id: c13
    claim: "Those who have served well as deacons obtain for themselves a good standing and great boldness in the faith which is in Christ Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.3:13'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "If a man desires the position of a bishop, he desires a good work (1 Timothy 3:1). A bishop must be blameless, the husband of one wife, temperate, soberminded, of good behavior, hospitable, able to teach (1 Timothy 3:2). A bishop must not be given to wine, not violent, not greedy for money, but gentle, not quarrelsome, not covetous (1 Timothy 3:3). A bishop must be one who rules his own house well, having his children in submission with all reverence (1 Timothy 3:4). If a man does not know how to rule his own house, how will he take care of the church of God? (1 Timothy 3:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]
  threadIds: []
  threadClaims: {}
---

# 1 Timothy 3:1–13 — Symbolic Lens

**Span:** 1TI.3:1–1TI.3:13  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle instruction listing qualifications for a bishop and for deacons

**Actors and stated stakes:** the instructor; a man who desires the position of a bishop; a bishop; his children and house; the church of God; those who are outside; the devil; deacons; their wives; Christ Jesus

**Narrative or argumentative sequence:**

1. A faithful saying treats desire for a bishop's position as desire for a good work.
2. a bishop must be blameless, the husband of one wife, temperate, soberminded, of good behavior, hospitable, and able to teach.
3. he must not be given to wine, violent, greedy for money, quarrelsome, or covetous, but gentle.
4. he must rule his own house well, having his children in submission with all reverence.
5. the instructor asks how a man who does not know how to rule his own house will take care of the church of God.
6. he must not be a novice, lest being puffed up with pride he fall into the same condemnation as the devil.
7. he must have a good testimony among those who are outside, lest he fall into reproach and the snare of the devil.
8. likewise deacons must be reverent, not double-tongued, not given to much wine, not greedy for money.
9. they must hold the mystery of the faith with a pure conscience.
10. they must first be tested, then serve as deacons if found blameless.
11. likewise their wives must be reverent, not slanderers, temperate, faithful in all things.
12. deacons must be the husbands of one wife, ruling their children and their own houses well.
13. those who have served well as deacons obtain a good standing and great boldness in the faith which is in Christ Jesus.

**Explicit norms and causes:** A bishop must be blameless, the husband of one wife, and marked by the listed virtues without the listed vices; he must rule his own house well; he must not be a novice; he must have a good testimony among those outside; deacons must meet the likewise list, hold the mystery of the faith with a pure conscience, first be tested then serve if blameless, and be husbands of one wife ruling their houses well; their wives must be reverent, not slanderers, temperate, and faithful in all things

**Ending or unresolved state:** The span closes by saying that those who have served well as deacons obtain for themselves a good standing and great boldness in the faith which is in Christ Jesus; it does not show an appointment, a named bishop or deacon, or anyone falling into the devil's snare

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| require the bishop to be blameless in named virtues and to rule his own house well as the condition for taking care of the church of God | bound / contain; law = a bishop must be blameless, the husband of one wife, and one who rules his own house well | telos: take care of the church of God; boundedness: the bishop's office; his own house and children; the listed musts and must-nots; trajectory: undecided; reference: participation: household rule and care of the church of God share the work of ruling while remaining two named charges | 1TI.3:2-1TI.3:5 |
| bar the novice and require good testimony among those outside lest pride, the devil's condemnation, reproach, and the snare of the devil | bound / contain; law = a bishop must not be a novice and must have a good testimony among those who are outside | telos: lest being puffed up with pride he fall into the same condemnation as the devil; lest he fall into reproach and the snare of the devil; boundedness: maturity (not a novice); testimony among those who are outside; trajectory: undecided; reference: undecided | 1TI.3:6-1TI.3:7 |
| require deacons to be reverent, not double-tongued, not given to much wine, not greedy for money, and to hold the mystery of the faith with a pure conscience | bound / contain; law = deacons must be reverent, not double-tongued, not given to much wine, not greedy for money, holding the mystery of the faith with a pure conscience | telos: holding the mystery of the faith with a pure conscience; boundedness: the deacon's office; tongue, wine, money, and conscience; trajectory: undecided; reference: participation: they hold the mystery of the faith without the text conflating holder and mystery | 1TI.3:8-1TI.3:9 |
| require that these first be tested, then serve as deacons if found blameless | test; law = let these also first be tested; then let them serve as deacons, being found blameless | telos: then let them serve as deacons, being found blameless; boundedness: a prior test as the gate before service; trajectory: undecided; reference: undecided | 1TI.3:10 |
| require their wives' reverence and the deacons' one-wife household rule | bound / contain; law = wives must be reverent, not slanderers, temperate, faithful in all things; deacons must be husbands of one wife, ruling their children and their own houses well | telos: wives faithful in all things; deacons ruling their children and their own houses well; boundedness: the wives' conduct; one wife; children and houses; trajectory: undecided; reference: undecided | 1TI.3:11-1TI.3:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names who conducts the deacons' test, how a bishop is appointed, or what civil or calendar procedure governs either office.
- **Counterevidence or residue:** No bishop or deacon in this span actually falls, serves, or receives standing; the devil's condemnation and snare remain warned, not enacted.
- **Failed scale port:** Deacon household rule repeats the house requirement without restating the church-of-God question, so the house-to-church measure does not port onto the deacon list by itself.
- **What would falsify or revise the reading:** A sentence in this span that installed a novice, or that denied any link between household rule and care of the church of God, would revise the bound-contain reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If a man desires the position of a bishop, he desires a good work. | attested | 1TI.3:1 | Direct |
| A bishop must be blameless, the husband of one wife, temperate, soberminded, of good behavior, hospitable, able to teach. | attested | 1TI.3:2 | Direct |
| A bishop must not be given to wine, not violent, not greedy for money, but gentle, not quarrelsome, not covetous. | attested | 1TI.3:3 | Direct |
| A bishop must be one who rules his own house well, having his children in submission with all reverence. | attested | 1TI.3:4 | Direct |
| If a man does not know how to rule his own house, how will he take care of the church of God? | attested | 1TI.3:5 | Direct |
| A bishop must not be a novice, lest being puffed up with pride he fall into the same condemnation as the devil. | attested | 1TI.3:6 | Direct |
| He must have a good testimony among those who are outside, lest he fall into reproach and the snare of the devil. | attested | 1TI.3:7 | Direct |
| Deacons must be reverent, not double-tongued, not given to much wine, not greedy for money. | attested | 1TI.3:8 | Direct |
| Deacons must hold the mystery of the faith with a pure conscience. | attested | 1TI.3:9 | Direct |
| These must first be tested; then let them serve as deacons, being found blameless. | attested | 1TI.3:10 | Direct |
| Their wives must be reverent, not slanderers, temperate, faithful in all things. | attested | 1TI.3:11 | Direct |
| Deacons must be the husbands of one wife, ruling their children and their own houses well. | attested | 1TI.3:12 | Direct |
| Those who have served well as deacons obtain for themselves a good standing and great boldness in the faith which is in Christ Jesus. | attested | 1TI.3:13 | Direct |
