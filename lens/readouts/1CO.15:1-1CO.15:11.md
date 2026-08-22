---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.15:1-1CO.15:11
citation: "1 Corinthians 15:1–11"
bookCode: 1CO
chapterIds: [1CO.15]
historicalArc:
  genre: "epistolary reminder of a gospel already preached, reciting a received death-burial-rising formula and a named list of those who saw him"
  actors: "Paul, the brethren addressed, Christ, Cephas, the twelve, over five hundred brethren, James, all the apostles, the church of God, the grace of God"
  sequence: "Paul declares to the brethren the gospel he preached, which they received and in which they stand; they are saved by it if they hold fast that word, unless they believed in vain; he delivered first of all what he also received: that Christ died for our sins according to the Scriptures; He was buried and rose again the third day according to the Scriptures; He was seen by Cephas, then by the twelve, then by over five hundred brethren at once of whom the greater part remain while some have fallen asleep, then by James, then by all the apostles, then last of all by Paul as by one born out of due time; Paul is the least of the apostles and not worthy to be called an apostle because he persecuted the church of God; by the grace of God he is what he is, that grace was not in vain, he labored more abundantly than they all yet not he but the grace of God which was with him; therefore whether it was he or they, so they preach and so the addressees believed"
  norms: "hold fast the word preached; salvation by that gospel unless they believed in vain; deliver what was received; Christ died for our sins and rose the third day according to the Scriptures; grace toward Paul was not in vain"
  ending: "The span closes by equating Paul's preaching with the others' and stating that the addressees believed that same preaching; it does not show whether they held fast, does not narrate how those who have fallen asleep died, and does not argue what follows for the dead."
moves:
  - id: M1
    description: "Paul declares the gospel already preached, received, and stood in, naming salvation as holding that word unless they believed in vain"
    operator: bound-contain
    roles:
      formBearer: "the gospel / that word which he preached"
      formServer: "the brethren who received it, stand in it, and must hold it fast"
      formDissolver: "none named"
      law: "hold fast that word which I preached to you"
    discriminators:
      telos: "you are saved by this gospel if you hold fast that word"
      boundedness: "the preached gospel in which they stand; the hold-fast condition"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.15:1-1CO.15:2"
  - id: M2
    description: "Paul delivers what he also received: Christ died for sins, was buried, rose the third day according to the Scriptures, and was seen by named witnesses, last by Paul"
    operator: descend-return
    roles:
      formBearer: "Christ"
      formServer: "none named"
      formDissolver: "none named"
      law: "according to the Scriptures; Christ died for our sins"
    discriminators:
      telos: "Christ died for our sins and rose again the third day according to the Scriptures"
      boundedness: "the third day; according to the Scriptures; last of all among the seers"
      trajectory: "loop"
      reference: "participation"
    witness: "1CO.15:3-1CO.15:8"
  - id: M3
    description: "Paul names himself least and unworthy because he persecuted the church, then credits grace with making him what he is and with his more abundant labor"
    operator: bound-contain
    roles:
      formBearer: "Paul as apostle"
      formServer: "the grace of God"
      formDissolver: "none named"
      law: "His grace toward me was not in vain"
    discriminators:
      telos: "grace toward him was not in vain; he is what he is by that grace"
      boundedness: "the grace of God which was with him; the apostolic name he says he is not worthy of"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.15:9-1CO.15:10"
  - id: M4
    description: "Paul equalizes himself and the others as preachers of the same content the addressees believed"
    operator: bound-contain
    roles:
      formBearer: "the preaching they share"
      formServer: "we (I or they) who preach"
      formDissolver: "none named"
      law: "so we preach and so you believed"
    discriminators:
      telos: "one preached and believed gospel whether the preacher was Paul or they"
      boundedness: "the identity of the preaching across I or they"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.15:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The named seers stand as a witness-archive, a list-register this reading does not recast as nested vessels or offices of containment."
  counterevidence: "Paul's claim that he labored more abundantly than they all sits beside least of the apostles and resists flattening the close into simple self-erasure."
  failedScalePort: "The addressees' unless you believed in vain and Paul's grace toward me was not in vain share a word but do not show the same relation at two scales in this span."
  falsify: "The descend-return reading would be revised if the one who rose and was seen were a different subject from the one who died and was buried, or if He was seen were narrated as a copy displacing that subject."
confidenceLedger:
  - id: c1
    claim: "Paul declares to the brethren the gospel he preached, which they received and in which they stand."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:1'}]
    inference: null
  - id: c2
    claim: "They are saved by that gospel if they hold fast the word he preached to them, unless they believed in vain."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:2'}]
    inference: null
  - id: c3
    claim: "He delivered first of all what he also received: that Christ died for our sins according to the Scriptures, was buried, and rose again the third day according to the Scriptures."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:3'}, {grade: OSB, ref: '1CO.15:4'}]
    inference: null
  - id: c4
    claim: "He was seen by Cephas, then by the twelve, then by over five hundred brethren at once of whom the greater part remain while some have fallen asleep, then by James, then by all the apostles, and last of all by Paul as by one born out of due time."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:5'}, {grade: OSB, ref: '1CO.15:6'}, {grade: OSB, ref: '1CO.15:7'}, {grade: OSB, ref: '1CO.15:8'}]
    inference: null
  - id: c5
    claim: "Paul is the least of the apostles, not worthy to be called an apostle, because he persecuted the church of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:9'}]
    inference: null
  - id: c6
    claim: "By the grace of God he is what he is; that grace toward him was not in vain; he labored more abundantly than they all, yet not he but the grace of God which was with him."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:10'}]
    inference: null
  - id: c7
    claim: "Whether it was he or they, so they preach and so the addressees believed."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:11'}]
    inference: null
textDefects:
  - ref: 1CO.15:2
    kind: mash
    note: "glued punctuation in stored English: 'you-unless' joins the preached-to-you clause to the vain-belief exception"
projection:
  status: approved
  note: "They are saved by that gospel if they hold fast the word he preached to them, unless they believed in vain (1 Corinthians 15:2). He delivered first of all what he also received: that Christ died for our sins according to the Scriptures, was buried, and rose again the third day according to the Scriptures (1 Corinthians 15:3–4). Paul is the least of the apostles, not worthy to be called an apostle, because he persecuted the church of God (1 Corinthians 15:9). Whether it was he or they, so they preach and so the addressees believed (1 Corinthians 15:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 15:1–11 — Symbolic Lens

**Span:** 1CO.15:1–1CO.15:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary reminder of a gospel already preached, reciting a received death-burial-rising formula and a named list of those who saw him

**Actors and stated stakes:** Paul, the brethren addressed, Christ, Cephas, the twelve, over five hundred brethren, James, all the apostles, the church of God, the grace of God

**Narrative or argumentative sequence:**

1. Paul declares to the brethren the gospel he preached, which they received and in which they stand.
2. they are saved by it if they hold fast that word, unless they believed in vain.
3. he delivered first of all what he also received: that Christ died for our sins according to the Scriptures.
4. He was buried and rose again the third day according to the Scriptures.
5. He was seen by Cephas, then by the twelve, then by over five hundred brethren at once of whom the greater part remain while some have fallen asleep, then by James, then by all the apostles, then last of all by Paul as by one born out of due time.
6. Paul is the least of the apostles and not worthy to be called an apostle because he persecuted the church of God.
7. by the grace of God he is what he is, that grace was not in vain, he labored more abundantly than they all yet not he but the grace of God which was with him.
8. therefore whether it was he or they, so they preach and so the addressees believed.

**Explicit norms and causes:** hold fast the word preached; salvation by that gospel unless they believed in vain; deliver what was received; Christ died for our sins and rose the third day according to the Scriptures; grace toward Paul was not in vain

**Ending or unresolved state:** The span closes by equating Paul's preaching with the others' and stating that the addressees believed that same preaching; it does not show whether they held fast, does not narrate how those who have fallen asleep died, and does not argue what follows for the dead.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Paul declares the gospel already preached, received, and stood in, naming salvation as holding that word unless they believed in vain | bound / contain; law = hold fast that word which I preached to you | telos: you are saved by this gospel if you hold fast that word; boundedness: the preached gospel in which they stand; the hold-fast condition; trajectory: undecided; reference: participation | 1CO.15:1-1CO.15:2 |
| Paul delivers what he also received: Christ died for sins, was buried, rose the third day according to the Scriptures, and was seen by named witnesses, last by Paul | descend / return; law = according to the Scriptures; Christ died for our sins | telos: Christ died for our sins and rose again the third day according to the Scriptures; boundedness: the third day; according to the Scriptures; last of all among the seers; trajectory: loop; reference: participation | 1CO.15:3-1CO.15:8 |
| Paul names himself least and unworthy because he persecuted the church, then credits grace with making him what he is and with his more abundant labor | bound / contain; law = His grace toward me was not in vain | telos: grace toward him was not in vain; he is what he is by that grace; boundedness: the grace of God which was with him; the apostolic name he says he is not worthy of; trajectory: undecided; reference: participation | 1CO.15:9-1CO.15:10 |
| Paul equalizes himself and the others as preachers of the same content the addressees believed | bound / contain; law = so we preach and so you believed | telos: one preached and believed gospel whether the preacher was Paul or they; boundedness: the identity of the preaching across I or they; trajectory: undecided; reference: participation | 1CO.15:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The named seers stand as a witness-archive, a list-register this reading does not recast as nested vessels or offices of containment.
- **Counterevidence or residue:** Paul's claim that he labored more abundantly than they all sits beside least of the apostles and resists flattening the close into simple self-erasure.
- **Failed scale port:** The addressees' unless you believed in vain and Paul's grace toward me was not in vain share a word but do not show the same relation at two scales in this span.
- **What would falsify or revise the reading:** The descend-return reading would be revised if the one who rose and was seen were a different subject from the one who died and was buried, or if He was seen were narrated as a copy displacing that subject.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul declares to the brethren the gospel he preached, which they received and in which they stand. | attested | 1CO.15:1 | Direct |
| They are saved by that gospel if they hold fast the word he preached to them, unless they believed in vain. | attested | 1CO.15:2 | Direct |
| He delivered first of all what he also received: that Christ died for our sins according to the Scriptures, was buried, and rose again the third day according to the Scriptures. | attested | 1CO.15:3, 1CO.15:4 | Direct |
| He was seen by Cephas, then by the twelve, then by over five hundred brethren at once of whom the greater part remain while some have fallen asleep, then by James, then by all the apostles, and last of all by Paul as by one born out of due time. | attested | 1CO.15:5, 1CO.15:6, 1CO.15:7, 1CO.15:8 | Direct |
| Paul is the least of the apostles, not worthy to be called an apostle, because he persecuted the church of God. | attested | 1CO.15:9 | Direct |
| By the grace of God he is what he is; that grace toward him was not in vain; he labored more abundantly than they all, yet not he but the grace of God which was with him. | attested | 1CO.15:10 | Direct |
| Whether it was he or they, so they preach and so the addressees believed. | attested | 1CO.15:11 | Direct |
