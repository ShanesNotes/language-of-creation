---
schemaId: loc.lens-readout.v1
pericopeId: 1TI.6:11-1TI.6:16
citation: "1 Timothy 6:11–16"
bookCode: 1TI
chapterIds: [1TI.6]
historicalArc:
  genre: "pastoral epistle charge: commands to a man of God, then a closing ascription to the unseen Potentate"
  actors: "the addressee (O man of God), the speaker (I), God who gives life to all things, Christ Jesus, Pontius Pilate, many witnesses, the blessed and only Potentate"
  sequence: "the speaker tells the man of God to flee these things and pursue righteousness, godliness, faith, love, patience, gentleness; he is told to fight the good fight of faith and lay hold on eternal life, to which he was called and has confessed the good confession before many witnesses; the speaker urges him in the sight of God who gives life to all things, and before Christ Jesus who witnessed the good confession before Pontius Pilate; he is to keep this commandment without spot, blameless until our Lord Jesus Christ's appearing; that appearing He will manifest in His own time; the speaker names Him as the blessed and only Potentate, King of kings and Lord of lords, who alone has immortality, dwelling in unapproachable light, whom no man has seen or can see, and ascribes honor and everlasting power; Amen"
  norms: "flee these things; pursue righteousness, godliness, faith, love, patience, gentleness; fight the good fight of faith; lay hold on eternal life; keep this commandment without spot, blameless until the appearing"
  ending: "the span closes with honor and everlasting power ascribed to the unseen Potentate and Amen; the appearing is promised for His own time and is not shown; these things to be fled are not named here"
moves:
  - id: M1
    description: "tell the man of God to flee these things and pursue righteousness, godliness, faith, love, patience, gentleness"
    operator: bound-contain
    roles:
      formBearer: "the addressee addressed as man of God"
      formServer: "none named"
      formDissolver: "none named"
      law: "the pursued list of righteousness, godliness, faith, love, patience, gentleness"
    discriminators:
      telos: "that the man of God flee these things and pursue the named virtues"
      boundedness: "the address O man of God and the flee/pursue pair; these things unnamed in this span"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1TI.6:11"
  - id: M2
    description: "tell him to fight the good fight of faith and lay hold on eternal life, citing the call and the good confession before many witnesses"
    operator: bound-contain
    roles:
      formBearer: "the addressee called to eternal life"
      formServer: "none named"
      formDissolver: "none named"
      law: "the good fight of faith; the call to eternal life; the good confession already made"
    discriminators:
      telos: "that he fight the good fight of faith and lay hold on eternal life"
      boundedness: "the call to eternal life and the confession in the presence of many witnesses"
      trajectory: "undecided"
      reference: "participation; he was called to eternal life and has confessed before witnesses without becoming that life"
    witness: "1TI.6:12"
  - id: M3
    description: "urge him in the sight of God and before Christ Jesus to keep this commandment without spot, blameless until the appearing"
    operator: bound-contain
    roles:
      formBearer: "the addressee charged to keep the commandment blameless"
      formServer: "none named"
      formDissolver: "none named"
      law: "this commandment kept without spot, blameless until our Lord Jesus Christ's appearing"
    discriminators:
      telos: "that he keep this commandment without spot, blameless until the appearing"
      boundedness: "time-limit until the appearing; without spot and blameless; in the sight of God and before Christ Jesus"
      trajectory: "undecided"
      reference: "participation; the charge stands before God who gives life and before Christ Jesus who witnessed the good confession before Pontius Pilate, with persons kept distinct"
    witness: "1TI.6:13-1TI.6:14"
  - id: M4
    description: "state that He will manifest the appearing in His own time and ascribe honor and everlasting power to the only Potentate who dwells unseen in unapproachable light"
    operator: bound-contain
    roles:
      formBearer: "He who is the blessed and only Potentate"
      formServer: "none named"
      formDissolver: "none named"
      law: "He alone has immortality; He manifests in His own time; no man has seen or can see"
    discriminators:
      telos: "honor and everlasting power to the one who will manifest the appearing in His own time"
      boundedness: "His own time; unapproachable light; no man has seen or can see; immortality His alone"
      trajectory: "undecided"
      reference: "participation; honor and power are referred to Him while sight is denied to man"
    witness: "1TI.6:15-1TI.6:16"
philology:
  - term: "the good confession"
    rootFamily: "repeated English formula at 1TI.6:12 and 1TI.6:13"
    grammaticalWork: "the addressee has confessed it before many witnesses; Christ Jesus witnessed it before Pontius Pilate"
    translationGap: "English does not settle whether witnessed means gave the confession or observed it"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "This span never names the these things the man of God must flee, so the object of flight stays outside the stored verses."
  counterevidence: "The text commands flight, fight, and unspotted keeping, yet it has not shown those acts completed, and the appearing remains future at the Amen."
  failedScalePort: "Repeating the good confession at the addressee's many witnesses and at Pontius Pilate does not establish a stated second-scale mapping of the same relation."
  falsify: "Naming these things from outside this span, or showing the appearing as already manifested, would revise the flee-bound and the deferred manifestation."
confidenceLedger:
  - id: c1
    claim: "The speaker addresses the addressee as O man of God and tells him to flee these things and pursue righteousness, godliness, faith, love, patience, gentleness."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:11'}]
    inference: null
  - id: c2
    claim: "The speaker tells him to fight the good fight of faith and lay hold on eternal life, to which he was also called and has confessed the good confession in the presence of many witnesses."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:12'}]
    inference: null
  - id: c3
    claim: "The speaker urges him in the sight of God who gives life to all things, and before Christ Jesus who witnessed the good confession before Pontius Pilate."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:13'}]
    inference: null
  - id: c4
    claim: "The addressee is to keep this commandment without spot, blameless until our Lord Jesus Christ's appearing."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:14'}]
    inference: null
  - id: c5
    claim: "He will manifest that appearing in His own time, He who is the blessed and only Potentate, the King of kings and Lord of lords."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:15'}]
    inference: null
  - id: c6
    claim: "He alone has immortality, dwelling in unapproachable light, whom no man has seen or can see; to Him be honor and everlasting power."
    rating: attested
    evidence: [{grade: OSB, ref: '1TI.6:16'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The speaker addresses the addressee as O man of God and tells him to flee these things and pursue righteousness, godliness, faith, love, patience, gentleness (1 Timothy 6:11). The speaker tells him to fight the good fight of faith and lay hold on eternal life, to which he was also called and has confessed the good confession in the presence of many witnesses (1 Timothy 6:12). The speaker urges him in the sight of God who gives life to all things, and before Christ Jesus who witnessed the good confession before Pontius Pilate (1 Timothy 6:13)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# 1 Timothy 6:11–16 — Symbolic Lens

**Span:** 1TI.6:11–1TI.6:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** pastoral epistle charge: commands to a man of God, then a closing ascription to the unseen Potentate

**Actors and stated stakes:** the addressee (O man of God), the speaker (I), God who gives life to all things, Christ Jesus, Pontius Pilate, many witnesses, the blessed and only Potentate

**Narrative or argumentative sequence:**

1. the speaker tells the man of God to flee these things and pursue righteousness, godliness, faith, love, patience, gentleness.
2. he is told to fight the good fight of faith and lay hold on eternal life, to which he was called and has confessed the good confession before many witnesses.
3. the speaker urges him in the sight of God who gives life to all things, and before Christ Jesus who witnessed the good confession before Pontius Pilate.
4. he is to keep this commandment without spot, blameless until our Lord Jesus Christ's appearing.
5. that appearing He will manifest in His own time.
6. the speaker names Him as the blessed and only Potentate, King of kings and Lord of lords, who alone has immortality, dwelling in unapproachable light, whom no man has seen or can see, and ascribes honor and everlasting power.
7. Amen.

**Explicit norms and causes:** flee these things; pursue righteousness, godliness, faith, love, patience, gentleness; fight the good fight of faith; lay hold on eternal life; keep this commandment without spot, blameless until the appearing

**Ending or unresolved state:** the span closes with honor and everlasting power ascribed to the unseen Potentate and Amen; the appearing is promised for His own time and is not shown; these things to be fled are not named here

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| tell the man of God to flee these things and pursue righteousness, godliness, faith, love, patience, gentleness | bound / contain; law = the pursued list of righteousness, godliness, faith, love, patience, gentleness | telos: that the man of God flee these things and pursue the named virtues; boundedness: the address O man of God and the flee/pursue pair; these things unnamed in this span; trajectory: undecided; reference: undecided | 1TI.6:11 |
| tell him to fight the good fight of faith and lay hold on eternal life, citing the call and the good confession before many witnesses | bound / contain; law = the good fight of faith; the call to eternal life; the good confession already made | telos: that he fight the good fight of faith and lay hold on eternal life; boundedness: the call to eternal life and the confession in the presence of many witnesses; trajectory: undecided; reference: participation; he was called to eternal life and has confessed before witnesses without becoming that life | 1TI.6:12 |
| urge him in the sight of God and before Christ Jesus to keep this commandment without spot, blameless until the appearing | bound / contain; law = this commandment kept without spot, blameless until our Lord Jesus Christ's appearing | telos: that he keep this commandment without spot, blameless until the appearing; boundedness: time-limit until the appearing; without spot and blameless; in the sight of God and before Christ Jesus; trajectory: undecided; reference: participation; the charge stands before God who gives life and before Christ Jesus who witnessed the good confession before Pontius Pilate, with persons kept distinct | 1TI.6:13-1TI.6:14 |
| state that He will manifest the appearing in His own time and ascribe honor and everlasting power to the only Potentate who dwells unseen in unapproachable light | bound / contain; law = He alone has immortality; He manifests in His own time; no man has seen or can see | telos: honor and everlasting power to the one who will manifest the appearing in His own time; boundedness: His own time; unapproachable light; no man has seen or can see; immortality His alone; trajectory: undecided; reference: participation; honor and power are referred to Him while sight is denied to man | 1TI.6:15-1TI.6:16 |

## Philology notes

- **Term or formula:** the good confession.
- **Root-family or textual relation:** repeated English formula at 1TI.6:12 and 1TI.6:13.
- **Grammatical work performed:** the addressee has confessed it before many witnesses; Christ Jesus witnessed it before Pontius Pilate.
- **Translation gap and verification status:** English does not settle whether witnessed means gave the confession or observed it; attested.


## Resistance log

- **Unexpressed detail or register:** This span never names the these things the man of God must flee, so the object of flight stays outside the stored verses.
- **Counterevidence or residue:** The text commands flight, fight, and unspotted keeping, yet it has not shown those acts completed, and the appearing remains future at the Amen.
- **Failed scale port:** Repeating the good confession at the addressee's many witnesses and at Pontius Pilate does not establish a stated second-scale mapping of the same relation.
- **What would falsify or revise the reading:** Naming these things from outside this span, or showing the appearing as already manifested, would revise the flee-bound and the deferred manifestation.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker addresses the addressee as O man of God and tells him to flee these things and pursue righteousness, godliness, faith, love, patience, gentleness. | attested | 1TI.6:11 | Direct |
| The speaker tells him to fight the good fight of faith and lay hold on eternal life, to which he was also called and has confessed the good confession in the presence of many witnesses. | attested | 1TI.6:12 | Direct |
| The speaker urges him in the sight of God who gives life to all things, and before Christ Jesus who witnessed the good confession before Pontius Pilate. | attested | 1TI.6:13 | Direct |
| The addressee is to keep this commandment without spot, blameless until our Lord Jesus Christ's appearing. | attested | 1TI.6:14 | Direct |
| He will manifest that appearing in His own time, He who is the blessed and only Potentate, the King of kings and Lord of lords. | attested | 1TI.6:15 | Direct |
| He alone has immortality, dwelling in unapproachable light, whom no man has seen or can see; to Him be honor and everlasting power. | attested | 1TI.6:16 | Direct |
