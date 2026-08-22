---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.9:13-1CO.9:18
citation: "1 Corinthians 9:13–18"
bookCode: 1CO
chapterIds: [1CO.9]
historicalArc:
  genre: "epistle argument on ministerial support and unpaid preaching"
  actors: "Paul, the speaking we, those who minister the holy things, those who serve at the altar, those who preach the gospel, the Lord, anyone who might make the boasting void"
  sequence: "the speakers have not used this right and endure all things lest they hinder the gospel of Christ; they ask whether those who minister the holy things eat of the temple and those who serve at the altar partake of the altar offerings; even so the Lord has commanded that those who preach the gospel should live from the gospel; Paul has used none of these things and has not written them so that they should be done so to him, preferring death to anyone making his boasting void; if he preaches he has nothing to boast of because necessity is laid upon him, and woe is him if he does not preach; if he does this willingly he has a reward, but if against his will he has been entrusted with a stewardship; he names his reward as presenting the gospel of Christ without charge so that he may not abuse his authority in the gospel"
  norms: "temple ministers eat of the temple; altar servants partake of the altar offerings; the Lord has commanded that gospel preachers live from the gospel; necessity is laid on Paul to preach; woe if he does not; willing work has a reward; unwilling work is a stewardship; he must not abuse his authority in the gospel; the gospel must not be hindered"
  ending: "the span closes with Paul's reward defined as preaching the gospel of Christ without charge so as not to abuse his authority in the gospel; it does not show a payment received or refused on the ground, or anyone making the boasting void"
moves:
  - id: M1
    description: "name temple-minister and altar-servant eating, and the Lord's command that gospel preachers live from the gospel"
    operator: bound-contain
    roles:
      formBearer: "those who preach the gospel, with those who minister the holy things and serve at the altar"
      formServer: "none named"
      formDissolver: "none named"
      law: "the Lord has commanded that those who preach the gospel should live from the gospel"
    discriminators:
      telos: "that those who preach the gospel should live from the gospel, as temple ministers eat of the temple"
      boundedness: "the temple, the altar, and the Lord's command"
      trajectory: "undecided"
      reference: "participation: even so analogizes temple-altar eating to gospel livelihood without making the offices the same"
    witness: "1CO.9:13-1CO.9:14"
  - id: M2
    description: "refuse the named right, endure all things, and reject writing to obtain it, lest the gospel be hindered or the boasting made void"
    operator: bound-contain
    roles:
      formBearer: "the gospel of Christ"
      formServer: "Paul and the speakers who do not use the right"
      formDissolver: "none named"
      law: "do not hinder the gospel of Christ; do not make the boasting void"
    discriminators:
      telos: "lest we hinder the gospel of Christ; that anyone should not make the boasting void"
      boundedness: "the unused right and the refusal to write that support be done to him"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.9:13-1CO.9:15"
  - id: M3
    description: "place preaching under necessity and woe, and split willing work as reward from unwilling work as stewardship"
    operator: bound-contain
    roles:
      formBearer: "Paul as preacher"
      formServer: "none named"
      formDissolver: "none named"
      law: "necessity is laid upon him; if against his will he has been entrusted with a stewardship"
    discriminators:
      telos: "preach the gospel under necessity; reward if willing; stewardship if unwilling"
      boundedness: "necessity laid upon him and an entrusted stewardship"
      trajectory: "undecided"
      reference: "participation: stewardship is entrusted rather than self-grounded"
    witness: "1CO.9:16-1CO.9:17"
  - id: M4
    description: "name the reward as presenting the gospel of Christ without charge so as not to abuse authority in the gospel"
    operator: invert
    roles:
      formBearer: "the gospel of Christ and authority in the gospel"
      formServer: "Paul presenting the gospel without charge"
      formDissolver: "none named"
      law: "present the gospel of Christ without charge; do not abuse authority in the gospel"
    discriminators:
      telos: "present the gospel of Christ without charge; not abuse authority in the gospel"
      boundedness: "without charge as the limit on how the gospel is presented"
      trajectory: "undecided"
      reference: "participation: the gospel of Christ is presented while charge is refused, keeping gospel and payment distinct"
    witness: "1CO.9:18"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span leaves the earlier grounds of this right unnamed until the temple question, and it never shows a payment changing hands."
  counterevidence: "The Lord commands that preachers live from the gospel, which stands against treating unpaid preaching as the only permitted pattern."
  failedScalePort: "Temple-altar eating and gospel livelihood share an in-span analogy but do not show the same live-from-the-work relation at a bodily or cosmic scale."
  falsify: "A close in which Paul takes a charge as his reward, or denies the Lord's live-from-the-gospel command, would revise the unused-right and unpaid-reward reading."
confidenceLedger:
  - id: c1
    claim: "The speakers have not used this right, but endure all things lest they hinder the gospel of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:13'}]
    inference: null
  - id: c2
    claim: "Those who minister the holy things eat of the things of the temple, and those who serve at the altar partake of the offerings of the altar."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:13'}]
    inference: null
  - id: c3
    claim: "The Lord has commanded that those who preach the gospel should live from the gospel."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:14'}]
    inference: null
  - id: c4
    claim: "Paul has used none of these things and has not written them that it should be done so to him; it would be better for him to die than that anyone should make his boasting void."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:15'}]
    inference: null
  - id: c5
    claim: "If Paul preaches the gospel he has nothing to boast of, for necessity is laid upon him; woe is him if he does not preach the gospel."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:16'}]
    inference: null
  - id: c6
    claim: "If he does this willingly he has a reward; if against his will he has been entrusted with a stewardship."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:17'}]
    inference: null
  - id: c7
    claim: "His reward is that when he preaches the gospel he may present the gospel of Christ without charge, that he may not abuse his authority in the gospel."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:18'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The speakers have not used this right, but endure all things lest they hinder the gospel of Christ (1 Corinthians 9:13). Those who minister the holy things eat of the things of the temple, and those who serve at the altar partake of the offerings of the altar (1 Corinthians 9:13). The Lord has commanded that those who preach the gospel should live from the gospel (1 Corinthians 9:14). Paul has used none of these things and has not written them that it should be done so to him; it would be better for him to die than that anyone should make his boasting void (1 Corinthians 9:15)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 9:13–18 — Symbolic Lens

**Span:** 1CO.9:13–1CO.9:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument on ministerial support and unpaid preaching

**Actors and stated stakes:** Paul, the speaking we, those who minister the holy things, those who serve at the altar, those who preach the gospel, the Lord, anyone who might make the boasting void

**Narrative or argumentative sequence:**

1. the speakers have not used this right and endure all things lest they hinder the gospel of Christ.
2. they ask whether those who minister the holy things eat of the temple and those who serve at the altar partake of the altar offerings.
3. even so the Lord has commanded that those who preach the gospel should live from the gospel.
4. Paul has used none of these things and has not written them so that they should be done so to him, preferring death to anyone making his boasting void.
5. if he preaches he has nothing to boast of because necessity is laid upon him, and woe is him if he does not preach.
6. if he does this willingly he has a reward, but if against his will he has been entrusted with a stewardship.
7. he names his reward as presenting the gospel of Christ without charge so that he may not abuse his authority in the gospel.

**Explicit norms and causes:** temple ministers eat of the temple; altar servants partake of the altar offerings; the Lord has commanded that gospel preachers live from the gospel; necessity is laid on Paul to preach; woe if he does not; willing work has a reward; unwilling work is a stewardship; he must not abuse his authority in the gospel; the gospel must not be hindered

**Ending or unresolved state:** the span closes with Paul's reward defined as preaching the gospel of Christ without charge so as not to abuse his authority in the gospel; it does not show a payment received or refused on the ground, or anyone making the boasting void

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| name temple-minister and altar-servant eating, and the Lord's command that gospel preachers live from the gospel | bound / contain; law = the Lord has commanded that those who preach the gospel should live from the gospel | telos: that those who preach the gospel should live from the gospel, as temple ministers eat of the temple; boundedness: the temple, the altar, and the Lord's command; trajectory: undecided; reference: participation: even so analogizes temple-altar eating to gospel livelihood without making the offices the same | 1CO.9:13-1CO.9:14 |
| refuse the named right, endure all things, and reject writing to obtain it, lest the gospel be hindered or the boasting made void | bound / contain; law = do not hinder the gospel of Christ; do not make the boasting void | telos: lest we hinder the gospel of Christ; that anyone should not make the boasting void; boundedness: the unused right and the refusal to write that support be done to him; trajectory: undecided; reference: undecided | 1CO.9:13-1CO.9:15 |
| place preaching under necessity and woe, and split willing work as reward from unwilling work as stewardship | bound / contain; law = necessity is laid upon him; if against his will he has been entrusted with a stewardship | telos: preach the gospel under necessity; reward if willing; stewardship if unwilling; boundedness: necessity laid upon him and an entrusted stewardship; trajectory: undecided; reference: participation: stewardship is entrusted rather than self-grounded | 1CO.9:16-1CO.9:17 |
| name the reward as presenting the gospel of Christ without charge so as not to abuse authority in the gospel | invert; law = present the gospel of Christ without charge; do not abuse authority in the gospel | telos: present the gospel of Christ without charge; not abuse authority in the gospel; boundedness: without charge as the limit on how the gospel is presented; trajectory: undecided; reference: participation: the gospel of Christ is presented while charge is refused, keeping gospel and payment distinct | 1CO.9:18 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span leaves the earlier grounds of this right unnamed until the temple question, and it never shows a payment changing hands.
- **Counterevidence or residue:** The Lord commands that preachers live from the gospel, which stands against treating unpaid preaching as the only permitted pattern.
- **Failed scale port:** Temple-altar eating and gospel livelihood share an in-span analogy but do not show the same live-from-the-work relation at a bodily or cosmic scale.
- **What would falsify or revise the reading:** A close in which Paul takes a charge as his reward, or denies the Lord's live-from-the-gospel command, would revise the unused-right and unpaid-reward reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speakers have not used this right, but endure all things lest they hinder the gospel of Christ. | attested | 1CO.9:13 | Direct |
| Those who minister the holy things eat of the things of the temple, and those who serve at the altar partake of the offerings of the altar. | attested | 1CO.9:13 | Direct |
| The Lord has commanded that those who preach the gospel should live from the gospel. | attested | 1CO.9:14 | Direct |
| Paul has used none of these things and has not written them that it should be done so to him; it would be better for him to die than that anyone should make his boasting void. | attested | 1CO.9:15 | Direct |
| If Paul preaches the gospel he has nothing to boast of, for necessity is laid upon him; woe is him if he does not preach the gospel. | attested | 1CO.9:16 | Direct |
| If he does this willingly he has a reward; if against his will he has been entrusted with a stewardship. | attested | 1CO.9:17 | Direct |
| His reward is that when he preaches the gospel he may present the gospel of Christ without charge, that he may not abuse his authority in the gospel. | attested | 1CO.9:18 | Direct |
