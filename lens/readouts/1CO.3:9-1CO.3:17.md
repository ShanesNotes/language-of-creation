---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.3:9-1CO.3:17
citation: "1 Corinthians 3:9–17"
bookCode: 1CO
chapterIds: [1CO.3]
historicalArc:
  genre: "epistle hortatory argument: Paul instructs addressees on building on a laid foundation and on being God's temple"
  actors: "Paul, the addressees, God, another who builds, anyone who builds or defiles, the Day, the fire, the Spirit of God"
  sequence: "Paul says we are God's fellow workers and you are God's field and God's building; according to the grace given him, as a wise master builder he has laid the foundation and another builds on it; each one must take heed how he builds on it; no other foundation can anyone lay than that which is laid, which is Jesus Christ; anyone may build on this foundation with gold, silver, precious stones, wood, hay, straw; each one's work will become clear, for the Day will declare it because it will be revealed by fire, and the fire will test each one's work of what sort it is; if anyone's work which he has built on it endures, he will receive a reward; if anyone's work is burned, he will suffer loss, but he himself will be saved, yet so as through fire; Paul asks whether they know they are the temple of God and that the Spirit of God dwells in them; if anyone defiles the temple of God, God will destroy him, for the temple of God is holy, which temple they are"
  norms: "Each one must take heed how he builds; no other foundation can anyone lay than Jesus Christ; the fire will test each one's work of what sort it is; enduring work brings a reward; burned work brings loss while the person is saved through fire; the temple of God is holy; God will destroy anyone who defiles it"
  ending: "The span closes by naming the hearers as the holy temple and warning that God will destroy the one who defiles it; it does not show the Day arriving, the fire testing a named work, a reward given, a work burned, or a person destroyed"
moves:
  - id: M1
    description: "name the hearers as God's field and building and lay Jesus Christ as the only foundation for others to build on with heed"
    operator: bound-contain
    roles:
      formBearer: "God's building (the addressees)"
      formServer: "Paul as wise master builder"
      formDissolver: "none named"
      law: "no other foundation can anyone lay than that which is laid, which is Jesus Christ"
    discriminators:
      telos: "keep all building on the one foundation already laid, which is Jesus Christ"
      boundedness: "command and office: the foundation which is Jesus Christ; grace given to Paul as master builder"
      trajectory: "undecided"
      reference: "participation: they are God's field and God's building; workers remain God's fellow workers"
    witness: "1CO.3:9-1CO.3:12"
  - id: M2
    description: "have the Day and fire test each one's work, rewarding what endures and saving the builder through fire when work burns"
    operator: test
    roles:
      formBearer: "each one's work"
      formServer: "none named"
      formDissolver: "none named"
      law: "the fire will test each one's work, of what sort it is"
    discriminators:
      telos: "the Day will declare each one's work and fire will reveal of what sort it is"
      boundedness: "time and place: the Day; this foundation; fire as the revealing means"
      trajectory: "undecided"
      reference: "participation: work is built on the foundation without being named as the foundation"
    witness: "1CO.3:13-1CO.3:15"
  - id: M3
    description: "name the hearers as God's holy temple, indwelt by the Spirit, and warn that God will destroy anyone who defiles it"
    operator: bound-contain
    roles:
      formBearer: "the temple of God, which you are"
      formServer: "none named"
      formDissolver: "anyone who defiles the temple of God"
      law: "the temple of God is holy"
    discriminators:
      telos: "keep the temple holy; God will destroy the one who defiles it"
      boundedness: "place: the temple of God, with the Spirit of God dwelling in you"
      trajectory: "undecided"
      reference: "participation: you are the temple of God; the Spirit of God dwells in you"
    witness: "1CO.3:16-1CO.3:17"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The field image appears once and then drops, and the Day is named without a date or a shown occurrence."
  counterevidence: "When work burns, the builder still is saved through fire, which does not match God destroying the one who defiles the temple."
  failedScalePort: "Work tested by fire does not carry the same relation as temple holiness, because burned work leaves the person saved while defilement brings destruction of him."
  falsify: "The reading would need revision if the span identified burned work with defiling the temple, or treated fire as destroying the builder rather than testing the work."
confidenceLedger:
  - id: c1
    claim: "We are God's fellow workers; you are God's field, you are God's building."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:9'}]
    inference: null
  - id: c2
    claim: "According to the grace of God given to him, as a wise master builder Paul has laid the foundation, and another builds on it; each one must take heed how he builds on it."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:10'}]
    inference: null
  - id: c3
    claim: "No other foundation can anyone lay than that which is laid, which is Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:11'}]
    inference: null
  - id: c4
    claim: "Anyone may build on this foundation with gold, silver, precious stones, wood, hay, straw."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:12'}]
    inference: null
  - id: c5
    claim: "Each one's work will become clear; the Day will declare it, because it will be revealed by fire, and the fire will test each one's work of what sort it is."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:13'}]
    inference: null
  - id: c6
    claim: "If anyone's work built on it endures, he will receive a reward; if anyone's work is burned, he will suffer loss, but he himself will be saved, yet so as through fire."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:14'}, {grade: OSB, ref: '1CO.3:15'}]
    inference: null
  - id: c7
    claim: "The addressees are the temple of God, and the Spirit of God dwells in them."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:16'}]
    inference: null
  - id: c8
    claim: "If anyone defiles the temple of God, God will destroy him; the temple of God is holy, which temple they are."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:17'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "We are God's fellow workers; you are God's field, you are God's building (1 Corinthians 3:9). According to the grace of God given to him, as a wise master builder Paul has laid the foundation, and another builds on it; each one must take heed how he builds on it (1 Corinthians 3:10). No other foundation can anyone lay than that which is laid, which is Jesus Christ (1 Corinthians 3:11). Anyone may build on this foundation with gold, silver, precious stones, wood, hay, straw (1 Corinthians 3:12). The addressees are the temple of God, and the Spirit of God dwells in them (1 Corinthians 3:16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 3:9–17 — Symbolic Lens

**Span:** 1CO.3:9–1CO.3:17  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle hortatory argument: Paul instructs addressees on building on a laid foundation and on being God's temple

**Actors and stated stakes:** Paul, the addressees, God, another who builds, anyone who builds or defiles, the Day, the fire, the Spirit of God

**Narrative or argumentative sequence:**

1. Paul says we are God's fellow workers and you are God's field and God's building.
2. according to the grace given him, as a wise master builder he has laid the foundation and another builds on it.
3. each one must take heed how he builds on it.
4. no other foundation can anyone lay than that which is laid, which is Jesus Christ.
5. anyone may build on this foundation with gold, silver, precious stones, wood, hay, straw.
6. each one's work will become clear, for the Day will declare it because it will be revealed by fire, and the fire will test each one's work of what sort it is.
7. if anyone's work which he has built on it endures, he will receive a reward.
8. if anyone's work is burned, he will suffer loss, but he himself will be saved, yet so as through fire.
9. Paul asks whether they know they are the temple of God and that the Spirit of God dwells in them.
10. if anyone defiles the temple of God, God will destroy him, for the temple of God is holy, which temple they are.

**Explicit norms and causes:** Each one must take heed how he builds; no other foundation can anyone lay than Jesus Christ; the fire will test each one's work of what sort it is; enduring work brings a reward; burned work brings loss while the person is saved through fire; the temple of God is holy; God will destroy anyone who defiles it

**Ending or unresolved state:** The span closes by naming the hearers as the holy temple and warning that God will destroy the one who defiles it; it does not show the Day arriving, the fire testing a named work, a reward given, a work burned, or a person destroyed

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| name the hearers as God's field and building and lay Jesus Christ as the only foundation for others to build on with heed | bound / contain; law = no other foundation can anyone lay than that which is laid, which is Jesus Christ | telos: keep all building on the one foundation already laid, which is Jesus Christ; boundedness: command and office: the foundation which is Jesus Christ; grace given to Paul as master builder; trajectory: undecided; reference: participation: they are God's field and God's building; workers remain God's fellow workers | 1CO.3:9-1CO.3:12 |
| have the Day and fire test each one's work, rewarding what endures and saving the builder through fire when work burns | test; law = the fire will test each one's work, of what sort it is | telos: the Day will declare each one's work and fire will reveal of what sort it is; boundedness: time and place: the Day; this foundation; fire as the revealing means; trajectory: undecided; reference: participation: work is built on the foundation without being named as the foundation | 1CO.3:13-1CO.3:15 |
| name the hearers as God's holy temple, indwelt by the Spirit, and warn that God will destroy anyone who defiles it | bound / contain; law = the temple of God is holy | telos: keep the temple holy; God will destroy the one who defiles it; boundedness: place: the temple of God, with the Spirit of God dwelling in you; trajectory: undecided; reference: participation: you are the temple of God; the Spirit of God dwells in you | 1CO.3:16-1CO.3:17 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The field image appears once and then drops, and the Day is named without a date or a shown occurrence.
- **Counterevidence or residue:** When work burns, the builder still is saved through fire, which does not match God destroying the one who defiles the temple.
- **Failed scale port:** Work tested by fire does not carry the same relation as temple holiness, because burned work leaves the person saved while defilement brings destruction of him.
- **What would falsify or revise the reading:** The reading would need revision if the span identified burned work with defiling the temple, or treated fire as destroying the builder rather than testing the work.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| We are God's fellow workers; you are God's field, you are God's building. | attested | 1CO.3:9 | Direct |
| According to the grace of God given to him, as a wise master builder Paul has laid the foundation, and another builds on it; each one must take heed how he builds on it. | attested | 1CO.3:10 | Direct |
| No other foundation can anyone lay than that which is laid, which is Jesus Christ. | attested | 1CO.3:11 | Direct |
| Anyone may build on this foundation with gold, silver, precious stones, wood, hay, straw. | attested | 1CO.3:12 | Direct |
| Each one's work will become clear; the Day will declare it, because it will be revealed by fire, and the fire will test each one's work of what sort it is. | attested | 1CO.3:13 | Direct |
| If anyone's work built on it endures, he will receive a reward; if anyone's work is burned, he will suffer loss, but he himself will be saved, yet so as through fire. | attested | 1CO.3:14, 1CO.3:15 | Direct |
| The addressees are the temple of God, and the Spirit of God dwells in them. | attested | 1CO.3:16 | Direct |
| If anyone defiles the temple of God, God will destroy him; the temple of God is holy, which temple they are. | attested | 1CO.3:17 | Direct |
