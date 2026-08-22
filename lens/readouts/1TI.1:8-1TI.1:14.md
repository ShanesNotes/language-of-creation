---
schemaId: loc.lens-readout.v1
pericopeId: 1TI.1:8-1TI.1:14
citation: "1 Timothy 1:8–14"
bookCode: 1TI
chapterIds: [1TI.1]
historicalArc:
  genre: "epistolary teaching and thanksgiving: a rule for using the law, a catalog of those it is made for, and the speaker’s thanks for enablement, mercy, and abundant grace"
  actors: "we/the speaker, Christ Jesus our Lord, the grace of our Lord"
  sequence: "the speakers know the law is good if one uses it lawfully; they know the law is not made for a righteous person but for the lawless and insubordinate, the ungodly and sinners, the unholy and profane, murderers of fathers and of mothers, manslayers, fornicators, sodomites, kidnappers, liars, perjurers, and anything contrary to sound doctrine; this stands according to the glorious gospel of the blessed God committed to the speaker’s trust; the speaker thanks Christ Jesus our Lord who enabled him, counted him faithful, and put him into the ministry; he was formerly a blasphemer, a persecutor, and an insolent man; he obtained mercy because he did it ignorantly in unbelief; the grace of our Lord was exceedingly abundant, with faith and love which are in Christ Jesus"
  norms: "the law is good if one uses it lawfully; the law is not made for a righteous person but for the named lawless classes and anything contrary to sound doctrine; sound doctrine according to the gospel; he was counted faithful; mercy because he did it ignorantly in unbelief"
  ending: "the span closes with the Lord’s grace exceedingly abundant, with faith and love in Christ Jesus; it does not show later ministry acts, the addressee’s reply, or whom the speaker persecuted"
moves:
  - id: M1
    description: "limit the law to lawful use and name those it is made for, relative to sound doctrine and the entrusted gospel"
    operator: bound-contain
    roles:
      formBearer: "the law"
      formServer: "one who uses the law lawfully"
      formDissolver: "the lawless and insubordinate, and the named classes and anything contrary to sound doctrine"
      law: "the law is good if one uses it lawfully"
    discriminators:
      telos: "the law is good if one uses it lawfully"
      boundedness: "command"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.1:8-1TI.1:11"
  - id: M2
    description: "thank Christ Jesus for enabling the speaker, counting him faithful, and putting him into the ministry"
    operator: bound-contain
    roles:
      formBearer: "the speaker"
      formServer: "Christ Jesus our Lord"
      formDissolver: "none named"
      law: "He counted me faithful"
    discriminators:
      telos: "putting me into the ministry"
      boundedness: "office"
      trajectory: "undecided"
      reference: "participation"
    witness: "1TI.1:12"
  - id: M3
    description: "obtain mercy and abundant grace after former blasphemy, persecution, and insolence done ignorantly in unbelief"
    operator: descend-return
    roles:
      formBearer: "the speaker"
      formServer: "our Lord / Christ Jesus"
      formDissolver: "the speaker as former blasphemer, persecutor, and insolent man"
      law: "I obtained mercy because I did it ignorantly in unbelief"
    discriminators:
      telos: "I obtained mercy; the grace of our Lord was exceedingly abundant, with faith and love which are in Christ Jesus"
      boundedness: "place"
      trajectory: "loop"
      reference: "participation"
    witness: "1TI.1:13-1TI.1:14"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The opening But points back to a prior contrast this span does not include, and the text does not name whom the speaker persecuted or what the ministry then did."
  counterevidence: "The speaker who was formerly a blasphemer, a persecutor, and an insolent man is counted faithful and put into the ministry, which resists reading the law’s catalog as the last word on those it names."
  failedScalePort: "The general catalog of those the law is made for does not carry the same relation at the speaker’s personal history, because that history adds mercy and ministry the catalog never shows."
  falsify: "This reading would need revision if the speaker’s former blasphemy remained the law’s present object without mercy, or if uses it lawfully did not limit how the law is used."
confidenceLedger:
  - id: c1
    claim: "The law is good if one uses it lawfully."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:8'}]
    inference: null
  - id: c2
    claim: "The law is not made for a righteous person, but for the lawless and insubordinate, the ungodly and sinners, the unholy and profane, murderers of fathers and of mothers, manslayers, fornicators, sodomites, kidnappers, liars, perjurers, and any other thing contrary to sound doctrine."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:9'}, {grade: OSB, ref: '1TI.1:10'}]
    inference: null
  - id: c3
    claim: "This stands according to the glorious gospel of the blessed God which was committed to the speaker’s trust."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:11'}]
    inference: null
  - id: c4
    claim: "Christ Jesus our Lord enabled the speaker, counted him faithful, and put him into the ministry."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:12'}]
    inference: null
  - id: c5
    claim: "The speaker was formerly a blasphemer, a persecutor, and an insolent man."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:13'}]
    inference: null
  - id: c6
    claim: "He obtained mercy because he did it ignorantly in unbelief."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:13'}]
    inference: null
  - id: c7
    claim: "The grace of our Lord was exceedingly abundant, with faith and love which are in Christ Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.1:14'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The law is good if one uses it lawfully (1 Timothy 1:8). The law is not made for a righteous person, but for the lawless and insubordinate, the ungodly and sinners, the unholy and profane, murderers of fathers and of mothers, manslayers, fornicators, sodomites, kidnappers, liars, perjurers, and any other thing contrary to sound doctrine (1 Timothy 1:9–10). This stands according to the glorious gospel of the blessed God which was committed to the speaker’s trust (1 Timothy 1:11). Christ Jesus our Lord enabled the speaker, counted him faithful, and put him into the ministry (1 Timothy 1:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 Timothy 1:8–14 — Symbolic Lens

**Span:** 1TI.1:8–1TI.1:14  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary teaching and thanksgiving: a rule for using the law, a catalog of those it is made for, and the speaker’s thanks for enablement, mercy, and abundant grace

**Actors and stated stakes:** we/the speaker, Christ Jesus our Lord, the grace of our Lord

**Narrative or argumentative sequence:**

1. the speakers know the law is good if one uses it lawfully.
2. they know the law is not made for a righteous person but for the lawless and insubordinate, the ungodly and sinners, the unholy and profane, murderers of fathers and of mothers, manslayers, fornicators, sodomites, kidnappers, liars, perjurers, and anything contrary to sound doctrine.
3. this stands according to the glorious gospel of the blessed God committed to the speaker’s trust.
4. the speaker thanks Christ Jesus our Lord who enabled him, counted him faithful, and put him into the ministry.
5. he was formerly a blasphemer, a persecutor, and an insolent man.
6. he obtained mercy because he did it ignorantly in unbelief.
7. the grace of our Lord was exceedingly abundant, with faith and love which are in Christ Jesus.

**Explicit norms and causes:** the law is good if one uses it lawfully; the law is not made for a righteous person but for the named lawless classes and anything contrary to sound doctrine; sound doctrine according to the gospel; he was counted faithful; mercy because he did it ignorantly in unbelief

**Ending or unresolved state:** the span closes with the Lord’s grace exceedingly abundant, with faith and love in Christ Jesus; it does not show later ministry acts, the addressee’s reply, or whom the speaker persecuted

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| limit the law to lawful use and name those it is made for, relative to sound doctrine and the entrusted gospel | bound / contain; law = the law is good if one uses it lawfully | telos: the law is good if one uses it lawfully; boundedness: command; trajectory: undecided; reference: undecided | 1TI.1:8-1TI.1:11 |
| thank Christ Jesus for enabling the speaker, counting him faithful, and putting him into the ministry | bound / contain; law = He counted me faithful | telos: putting me into the ministry; boundedness: office; trajectory: undecided; reference: participation | 1TI.1:12 |
| obtain mercy and abundant grace after former blasphemy, persecution, and insolence done ignorantly in unbelief | descend / return; law = I obtained mercy because I did it ignorantly in unbelief | telos: I obtained mercy; the grace of our Lord was exceedingly abundant, with faith and love which are in Christ Jesus; boundedness: place; trajectory: loop; reference: participation | 1TI.1:13-1TI.1:14 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The opening But points back to a prior contrast this span does not include, and the text does not name whom the speaker persecuted or what the ministry then did.
- **Counterevidence or residue:** The speaker who was formerly a blasphemer, a persecutor, and an insolent man is counted faithful and put into the ministry, which resists reading the law’s catalog as the last word on those it names.
- **Failed scale port:** The general catalog of those the law is made for does not carry the same relation at the speaker’s personal history, because that history adds mercy and ministry the catalog never shows.
- **What would falsify or revise the reading:** This reading would need revision if the speaker’s former blasphemy remained the law’s present object without mercy, or if uses it lawfully did not limit how the law is used.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The law is good if one uses it lawfully. | attested | 1TI.1:8 | Direct |
| The law is not made for a righteous person, but for the lawless and insubordinate, the ungodly and sinners, the unholy and profane, murderers of fathers and of mothers, manslayers, fornicators, sodomites, kidnappers, liars, perjurers, and any other thing contrary to sound doctrine. | attested | 1TI.1:9, 1TI.1:10 | Direct |
| This stands according to the glorious gospel of the blessed God which was committed to the speaker’s trust. | attested | 1TI.1:11 | Direct |
| Christ Jesus our Lord enabled the speaker, counted him faithful, and put him into the ministry. | attested | 1TI.1:12 | Direct |
| The speaker was formerly a blasphemer, a persecutor, and an insolent man. | attested | 1TI.1:13 | Direct |
| He obtained mercy because he did it ignorantly in unbelief. | attested | 1TI.1:13 | Direct |
| The grace of our Lord was exceedingly abundant, with faith and love which are in Christ Jesus. | attested | 1TI.1:14 | Direct |
