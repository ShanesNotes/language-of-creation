---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.3:18-1CO.3:23
citation: "1 Corinthians 3:18–23"
bookCode: 1CO
chapterIds: [1CO.3]
historicalArc:
  genre: "hortatory epistle paragraph forbidding self-deception and boasting in men"
  actors: "the addressees, anyone among them who seems wise in this age, God, the LORD, the wise, Paul, Apollos, Cephas, Christ"
  sequence: "no one is to deceive himself; anyone among them who seems to be wise in this age is told to become a fool that he may become wise; the wisdom of this world is called foolishness with God; a writing is quoted, He catches the wise in their own craftiness; another writing is quoted, the LORD knows the thoughts of the wise, that they are futile; therefore no one is to boast in men, for all things are theirs; Paul or Apollos or Cephas, the world or life or death, things present or things to come, are listed as theirs; the addressees are Christ's, and Christ is God's"
  norms: "let no one deceive himself; become a fool that he may become wise; the wisdom of this world is foolishness with God; let no one boast in men; 'it is written' is cited as authority; all things are yours; you are Christ's, and Christ is God's"
  ending: "the paragraph closes by saying the addressees are Christ's and Christ is God's; it does not show anyone becoming a fool or becoming wise, and it does not show a boast actually stopping"
moves:
  - id: M1
    description: "forbids self-deception and commands anyone who seems wise in this age to become a fool in order to become wise, calling this world's wisdom foolishness with God and citing writings that he catches the wise in their craftiness and that the LORD knows their thoughts as futile"
    operator: invert
    roles:
      formBearer: "anyone among you who seems to be wise in this age"
      formServer: "none named"
      formDissolver: "self-deception"
      law: "let no one deceive himself; become a fool that he may become wise; the wisdom of this world is foolishness with God"
    discriminators:
      telos: "that he may become wise"
      boundedness: "the command is aimed at anyone among you who seems wise in this age"
      trajectory: "undecided"
      reference: "the command distinguishes seeming wise in this age from becoming wise"
    witness: "1CO.3:18-1CO.3:20"
  - id: M2
    description: "forbids boasting in men and locates all things as the addressees' while locating the addressees as Christ's and Christ as God's"
    operator: bound-contain
    roles:
      formBearer: "the addressees"
      formServer: "none named"
      formDissolver: "none named"
      law: "let no one boast in men; you are Christ's, and Christ is God's"
    discriminators:
      telos: "let no one boast in men"
      boundedness: "all things are yours; you are Christ's; Christ is God's"
      trajectory: "undecided"
      reference: "Paul, Apollos, and Cephas remain distinct named men among all things, and the addressees remain Christ's rather than identified with God"
    witness: "1CO.3:21-1CO.3:23"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the books behind the two 'it is written' quotations and does not show the catching of the wise happening among the addressees."
  counterevidence: "World, life, death, and things to come are listed as the addressees' own, which presses against a tight limit until the last sentence places the addressees as Christ's."
  failedScalePort: "The personal seeming-wise command and the world's-wisdom verdict share one wisdom/folly contrast and do not show the belonging-chain at a second scale."
  falsify: "A following line that called this-age wisdom wisdom with God, or that restored boasting in Paul or Apollos or Cephas as heads, would revise both the folly-path and the no-boast belonging reading."
confidenceLedger:
  - id: c1
    claim: "Let no one deceive himself."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:18'}]
    inference: null
  - id: c2
    claim: "If anyone among you seems to be wise in this age, let him become a fool that he may become wise."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:18'}]
    inference: null
  - id: c3
    claim: "The wisdom of this world is foolishness with God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:19'}]
    inference: null
  - id: c4
    claim: "It is written, 'He catches the wise in their own craftiness'."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:19'}]
    inference: null
  - id: c5
    claim: "The LORD knows the thoughts of the wise, that they are futile."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:20'}]
    inference: null
  - id: c6
    claim: "Therefore let no one boast in men, for all things are yours."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:21'}]
    inference: null
  - id: c7
    claim: "Whether Paul or Apollos or Cephas, or the world or life or death, or things present or things to come, all are yours."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:22'}]
    inference: null
  - id: c8
    claim: "You are Christ's, and Christ is God's."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.3:23'}]
    inference: null
textDefects:
  - ref: 1CO.3:22
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "If anyone among you seems to be wise in this age, let him become a fool that he may become wise. Let no one deceive himself (1 Corinthians 3:18). The wisdom of this world is foolishness with God (1 Corinthians 3:19). It is written, 'He catches the wise in their own craftiness' (1 Corinthians 3:19). The LORD knows the thoughts of the wise, that they are futile (1 Corinthians 3:20). Therefore let no one boast in men, for all things are yours (1 Corinthians 3:21). You are Christ's, and Christ is God's (1 Corinthians 3:23)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: [invert]
  threadClaims:
    invert: [c2]
---

# 1 Corinthians 3:18–23 — Symbolic Lens

**Span:** 1CO.3:18–1CO.3:23  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** hortatory epistle paragraph forbidding self-deception and boasting in men

**Actors and stated stakes:** the addressees, anyone among them who seems wise in this age, God, the LORD, the wise, Paul, Apollos, Cephas, Christ

**Narrative or argumentative sequence:**

1. no one is to deceive himself.
2. anyone among them who seems to be wise in this age is told to become a fool that he may become wise.
3. the wisdom of this world is called foolishness with God.
4. a writing is quoted, He catches the wise in their own craftiness.
5. another writing is quoted, the LORD knows the thoughts of the wise, that they are futile.
6. therefore no one is to boast in men, for all things are theirs.
7. Paul or Apollos or Cephas, the world or life or death, things present or things to come, are listed as theirs.
8. the addressees are Christ's, and Christ is God's.

**Explicit norms and causes:** let no one deceive himself; become a fool that he may become wise; the wisdom of this world is foolishness with God; let no one boast in men; 'it is written' is cited as authority; all things are yours; you are Christ's, and Christ is God's

**Ending or unresolved state:** the paragraph closes by saying the addressees are Christ's and Christ is God's; it does not show anyone becoming a fool or becoming wise, and it does not show a boast actually stopping

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| forbids self-deception and commands anyone who seems wise in this age to become a fool in order to become wise, calling this world's wisdom foolishness with God and citing writings that he catches the wise in their craftiness and that the LORD knows their thoughts as futile | invert; law = let no one deceive himself; become a fool that he may become wise; the wisdom of this world is foolishness with God | telos: that he may become wise; boundedness: the command is aimed at anyone among you who seems wise in this age; trajectory: undecided; reference: the command distinguishes seeming wise in this age from becoming wise | 1CO.3:18-1CO.3:20 |
| forbids boasting in men and locates all things as the addressees' while locating the addressees as Christ's and Christ as God's | bound / contain; law = let no one boast in men; you are Christ's, and Christ is God's | telos: let no one boast in men; boundedness: all things are yours; you are Christ's; Christ is God's; trajectory: undecided; reference: Paul, Apollos, and Cephas remain distinct named men among all things, and the addressees remain Christ's rather than identified with God | 1CO.3:21-1CO.3:23 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name the books behind the two 'it is written' quotations and does not show the catching of the wise happening among the addressees.
- **Counterevidence or residue:** World, life, death, and things to come are listed as the addressees' own, which presses against a tight limit until the last sentence places the addressees as Christ's.
- **Failed scale port:** The personal seeming-wise command and the world's-wisdom verdict share one wisdom/folly contrast and do not show the belonging-chain at a second scale.
- **What would falsify or revise the reading:** A following line that called this-age wisdom wisdom with God, or that restored boasting in Paul or Apollos or Cephas as heads, would revise both the folly-path and the no-boast belonging reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Let no one deceive himself. | attested | 1CO.3:18 | Direct |
| If anyone among you seems to be wise in this age, let him become a fool that he may become wise. | attested | 1CO.3:18 | Direct |
| The wisdom of this world is foolishness with God. | attested | 1CO.3:19 | Direct |
| It is written, 'He catches the wise in their own craftiness'. | attested | 1CO.3:19 | Direct |
| The LORD knows the thoughts of the wise, that they are futile. | attested | 1CO.3:20 | Direct |
| Therefore let no one boast in men, for all things are yours. | attested | 1CO.3:21 | Direct |
| Whether Paul or Apollos or Cephas, or the world or life or death, or things present or things to come, all are yours. | attested | 1CO.3:22 | Direct |
| You are Christ's, and Christ is God's. | attested | 1CO.3:23 | Direct |
