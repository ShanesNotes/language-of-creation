---
schemaId: loc.lens-readout.v1
pericopeId: 2TH.2:13-2TH.3:5
citation: "2 Thessalonians 2:13–3:5"
bookCode: 2TH
chapterIds: [2TH.2, 2TH.3]
historicalArc:
  genre: "Apostolic letter: thanksgiving for the brethren’s calling, a command to hold taught traditions, requests for prayer and comfort, and assurances that the Lord will guard them."
  actors: "the apostolic we, God, the brethren beloved by the Lord, the Spirit, our Lord Jesus Christ, our God and Father, unreasonable and wicked men, the Lord, the evil one, Christ"
  sequence: "The writers say they are bound to give thanks to God always for the brethren beloved by the Lord, because God from the beginning chose them for salvation through sanctification by the Spirit and belief in the truth; he called them by the writers’ gospel for obtaining the glory of the Lord Jesus Christ; they therefore tell the brethren to stand fast and hold the traditions taught by word or by the epistle; they ask that the Lord Jesus Christ himself and God the Father, who have loved them and given everlasting consolation and good hope by grace, comfort their hearts and establish them in every good word and work; they ask the brethren to pray that the word of the Lord may run swiftly and be glorified as it is with them, and that the writers be delivered from unreasonable and wicked men, since not all have faith; they say the Lord is faithful and will establish the brethren and guard them from the evil one; they have confidence in the Lord that the brethren do and will do the things commanded; they ask that the Lord direct the brethren’s hearts into the love of God and into the patience of Christ."
  norms: "The writers are bound to give thanks to God always; God from the beginning chose the brethren for salvation through sanctification by the Spirit and belief in the truth; they must stand fast and hold the traditions taught by word or epistle; they are to pray for the writers; not all have faith; the Lord is faithful; they do and will do the things commanded."
  ending: "The span closes with a request that the Lord direct their hearts into the love of God and into the patience of Christ; it does not show the brethren standing fast, the word running, deliverance from wicked men, or the guard against the evil one as completed events."
moves:
  - id: M1
    description: "command the brethren to stand fast and hold the traditions they were taught"
    operator: bound-contain
    roles:
      formBearer: "the brethren"
      formServer: "none named"
      formDissolver: "none named"
      law: "the traditions which you were taught, whether by word or our epistle"
    discriminators:
      telos: "stand fast and hold the traditions"
      boundedness: "the traditions taught by word or epistle"
      trajectory: "undecided"
      reference: "participation: they hold what they were taught"
    witness: "2TH.2:15"
  - id: M2
    description: "ask the Lord Jesus Christ and God the Father to comfort their hearts and establish them in every good word and work"
    operator: bound-contain
    roles:
      formBearer: "the brethren’s hearts"
      formServer: "our Lord Jesus Christ Himself, and our God and Father"
      formDissolver: "none named"
      law: "every good word and work"
    discriminators:
      telos: "comfort your hearts and establish you in every good word and work"
      boundedness: "every good word and work, given by grace"
      trajectory: "undecided"
      reference: "participation: consolation and good hope are given by Christ and the Father"
    witness: "2TH.2:16-2TH.2:17"
  - id: M3
    description: "declare that the Lord will establish the brethren and guard them from the evil one"
    operator: bound-contain
    roles:
      formBearer: "the brethren"
      formServer: "the Lord"
      formDissolver: "the evil one"
      law: "the Lord is faithful"
    discriminators:
      telos: "establish you and guard you from the evil one"
      boundedness: "the Lord’s faithfulness; a guard from the evil one"
      trajectory: "undecided"
      reference: "participation: they remain under the Lord’s guard, distinct from the evil one"
    witness: "2TH.3:3"
  - id: M4
    description: "ask the Lord to direct their hearts into the love of God and into the patience of Christ"
    operator: bound-contain
    roles:
      formBearer: "the brethren’s hearts"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "the love of God and the patience of Christ"
    discriminators:
      telos: "direct your hearts into the love of God and into the patience of Christ"
      boundedness: "into the love of God and into the patience of Christ"
      trajectory: "undecided"
      reference: "participation: hearts are directed into God’s love and Christ’s patience"
    witness: "2TH.3:5"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The petition that the word of the Lord run swiftly and be glorified, and that the writers be delivered from unreasonable and wicked men, is asked but not enacted, so those clauses have no operator."
  counterevidence: "The writers say not all have faith and ask to be delivered from unreasonable and wicked men, which leaves hostility and unbelief present rather than already held inside a limit."
  failedScalePort: "The clause “just as it is with you” compares the word’s being glorified among the addressees with its hoped-for course elsewhere, and it does not show that relation at a second scale."
  falsify: "The hold-and-guard reading would fail if the span showed the traditions being dropped or the Lord refusing to establish and guard the brethren."
confidenceLedger:
  - id: c1
    claim: "The writers are bound to give thanks to God always for the brethren, because God from the beginning chose them for salvation through sanctification by the Spirit and belief in the truth."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.2:13'}]
    inference: null
  - id: c2
    claim: "He called them by the gospel for the obtaining of the glory of our Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.2:14'}]
    inference: null
  - id: c3
    claim: "The brethren are told to stand fast and hold the traditions which they were taught, whether by word or epistle."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.2:15'}]
    inference: null
  - id: c4
    claim: "The Lord Jesus Christ and God the Father have loved them and given everlasting consolation and good hope by grace."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.2:16'}]
    inference: null
  - id: c5
    claim: "The writers ask that he comfort their hearts and establish them in every good word and work."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.2:17'}]
    inference: null
  - id: c6
    claim: "The writers ask the brethren to pray that the word of the Lord may run swiftly and be glorified, just as it is with them."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:1'}]
    inference: null
  - id: c7
    claim: "They ask to be delivered from unreasonable and wicked men, for not all have faith."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:2'}]
    inference: null
  - id: c8
    claim: "The Lord is faithful, who will establish them and guard them from the evil one."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:3'}]
    inference: null
  - id: c9
    claim: "The writers have confidence in the Lord concerning them, both that they do and will do the things commanded."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:4'}]
    inference: null
  - id: c10
    claim: "They ask that the Lord direct their hearts into the love of God and into the patience of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2TH.3:5'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The writers are bound to give thanks to God always for the brethren, because God from the beginning chose them for salvation through sanctification by the Spirit and belief in the truth (2 Thessalonians 2:13). He called them by the gospel for the obtaining of the glory of our Lord Jesus Christ (2 Thessalonians 2:14). The brethren are told to stand fast and hold the traditions which they were taught, whether by word or epistle (2 Thessalonians 2:15). The Lord Jesus Christ and God the Father have loved them and given everlasting consolation and good hope by grace (2 Thessalonians 2:16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# 2 Thessalonians 2:13–3:5 — Symbolic Lens

**Span:** 2TH.2:13–2TH.3:5  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic letter: thanksgiving for the brethren’s calling, a command to hold taught traditions, requests for prayer and comfort, and assurances that the Lord will guard them.

**Actors and stated stakes:** the apostolic we, God, the brethren beloved by the Lord, the Spirit, our Lord Jesus Christ, our God and Father, unreasonable and wicked men, the Lord, the evil one, Christ

**Narrative or argumentative sequence:**

1. The writers say they are bound to give thanks to God always for the brethren beloved by the Lord, because God from the beginning chose them for salvation through sanctification by the Spirit and belief in the truth.
2. he called them by the writers’ gospel for obtaining the glory of the Lord Jesus Christ.
3. they therefore tell the brethren to stand fast and hold the traditions taught by word or by the epistle.
4. they ask that the Lord Jesus Christ himself and God the Father, who have loved them and given everlasting consolation and good hope by grace, comfort their hearts and establish them in every good word and work.
5. they ask the brethren to pray that the word of the Lord may run swiftly and be glorified as it is with them, and that the writers be delivered from unreasonable and wicked men, since not all have faith.
6. they say the Lord is faithful and will establish the brethren and guard them from the evil one.
7. they have confidence in the Lord that the brethren do and will do the things commanded.
8. they ask that the Lord direct the brethren’s hearts into the love of God and into the patience of Christ.

**Explicit norms and causes:** The writers are bound to give thanks to God always; God from the beginning chose the brethren for salvation through sanctification by the Spirit and belief in the truth; they must stand fast and hold the traditions taught by word or epistle; they are to pray for the writers; not all have faith; the Lord is faithful; they do and will do the things commanded.

**Ending or unresolved state:** The span closes with a request that the Lord direct their hearts into the love of God and into the patience of Christ; it does not show the brethren standing fast, the word running, deliverance from wicked men, or the guard against the evil one as completed events.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the brethren to stand fast and hold the traditions they were taught | bound / contain; law = the traditions which you were taught, whether by word or our epistle | telos: stand fast and hold the traditions; boundedness: the traditions taught by word or epistle; trajectory: undecided; reference: participation: they hold what they were taught | 2TH.2:15 |
| ask the Lord Jesus Christ and God the Father to comfort their hearts and establish them in every good word and work | bound / contain; law = every good word and work | telos: comfort your hearts and establish you in every good word and work; boundedness: every good word and work, given by grace; trajectory: undecided; reference: participation: consolation and good hope are given by Christ and the Father | 2TH.2:16-2TH.2:17 |
| declare that the Lord will establish the brethren and guard them from the evil one | bound / contain; law = the Lord is faithful | telos: establish you and guard you from the evil one; boundedness: the Lord’s faithfulness; a guard from the evil one; trajectory: undecided; reference: participation: they remain under the Lord’s guard, distinct from the evil one | 2TH.3:3 |
| ask the Lord to direct their hearts into the love of God and into the patience of Christ | bound / contain; law = the love of God and the patience of Christ | telos: direct your hearts into the love of God and into the patience of Christ; boundedness: into the love of God and into the patience of Christ; trajectory: undecided; reference: participation: hearts are directed into God’s love and Christ’s patience | 2TH.3:5 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The petition that the word of the Lord run swiftly and be glorified, and that the writers be delivered from unreasonable and wicked men, is asked but not enacted, so those clauses have no operator.
- **Counterevidence or residue:** The writers say not all have faith and ask to be delivered from unreasonable and wicked men, which leaves hostility and unbelief present rather than already held inside a limit.
- **Failed scale port:** The clause “just as it is with you” compares the word’s being glorified among the addressees with its hoped-for course elsewhere, and it does not show that relation at a second scale.
- **What would falsify or revise the reading:** The hold-and-guard reading would fail if the span showed the traditions being dropped or the Lord refusing to establish and guard the brethren.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The writers are bound to give thanks to God always for the brethren, because God from the beginning chose them for salvation through sanctification by the Spirit and belief in the truth. | attested | 2TH.2:13 | Direct |
| He called them by the gospel for the obtaining of the glory of our Lord Jesus Christ. | attested | 2TH.2:14 | Direct |
| The brethren are told to stand fast and hold the traditions which they were taught, whether by word or epistle. | attested | 2TH.2:15 | Direct |
| The Lord Jesus Christ and God the Father have loved them and given everlasting consolation and good hope by grace. | attested | 2TH.2:16 | Direct |
| The writers ask that he comfort their hearts and establish them in every good word and work. | attested | 2TH.2:17 | Direct |
| The writers ask the brethren to pray that the word of the Lord may run swiftly and be glorified, just as it is with them. | attested | 2TH.3:1 | Direct |
| They ask to be delivered from unreasonable and wicked men, for not all have faith. | attested | 2TH.3:2 | Direct |
| The Lord is faithful, who will establish them and guard them from the evil one. | attested | 2TH.3:3 | Direct |
| The writers have confidence in the Lord concerning them, both that they do and will do the things commanded. | attested | 2TH.3:4 | Direct |
| They ask that the Lord direct their hearts into the love of God and into the patience of Christ. | attested | 2TH.3:5 | Direct |
