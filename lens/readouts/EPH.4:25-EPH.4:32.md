---
schemaId: loc.lens-readout.v1
pericopeId: EPH.4:25-EPH.4:32
citation: "Ephesians 4:25–32"
bookCode: EPH
chapterIds: [EPH.4]
historicalArc:
  genre: "apostolic epistle exhortation on community speech, anger, work, and mutual treatment"
  actors: "the addressees (you, each one, we, him who stole), the neighbor, the hearers, him who has need, the devil, the Holy Spirit of God, God in Christ"
  sequence: "they are told to put away lying and have each one speak truth with his neighbor, because they are members of one another; they are told to be angry and not sin, not to let the sun go down on their wrath, and not to give place to the devil; he who stole is to steal no longer but labor with his hands what is good, so he may give to him who has need; no corrupt word is to proceed out of the mouth, but what is good for necessary edification, that it may impart grace to the hearers; they are not to grieve the Holy Spirit of God, by whom they were sealed for the day of redemption; all bitterness, wrath, anger, clamor, and evil speaking are to be put away from them, with all malice; they are to be kind, tenderhearted, and forgiving to one another, even as God in Christ forgave them"
  norms: "put away lying; speak truth with the neighbor; we are members of one another; be angry and do not sin; do not let the sun go down on wrath; do not give place to the devil; steal no longer; labor with the hands what is good; give to him who has need; let no corrupt word proceed; speak what is good for necessary edification so as to impart grace; do not grieve the Holy Spirit of God; they were sealed for the day of redemption; put away bitterness, wrath, anger, clamor, evil speaking, and malice; be kind, tenderhearted, and forgiving even as God in Christ forgave them"
  ending: "the span closes by telling them to be kind, tenderhearted, and forgiving to one another even as God in Christ forgave them; the day of redemption is named and not shown, and whether they obey is not shown"
moves:
  - id: M1
    description: "Put away lying and speak truth with the neighbor"
    operator: bound-contain
    roles:
      formBearer: "the addressees as members of one another"
      formServer: "none named"
      formDissolver: "none named"
      law: "speak truth with his neighbor; we are members of one another"
    discriminators:
      telos: "truthful speech with the neighbor because they are members of one another"
      boundedness: "the neighbor relation under the command to speak truth"
      trajectory: "undecided"
      reference: "participation"
    witness: "EPH.4:25"
  - id: M2
    description: "Keep anger from sin, from lasting past sundown, and from giving the devil a place"
    operator: bound-contain
    roles:
      formBearer: "the addressees whose wrath is in view"
      formServer: "none named"
      formDissolver: "none named"
      law: "Be angry, and do not sin; do not let the sun go down on your wrath; nor give place to the devil"
    discriminators:
      telos: "keep anger from becoming sin and from giving the devil a place"
      boundedness: "the sun's going down as a time limit; place refused to the devil"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EPH.4:26-EPH.4:27"
  - id: M3
    description: "Stop stealing and labor with the hands what is good in order to give to the needy"
    operator: bound-contain
    roles:
      formBearer: "him who stole"
      formServer: "none named"
      formDissolver: "none named"
      law: "steal no longer; labor, working with his hands what is good; give to him who has need"
    discriminators:
      telos: "that he may have something to give him who has need"
      boundedness: "the command to steal no longer; work of the hands"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EPH.4:28"
  - id: M4
    description: "Keep a corrupt word from proceeding out of the mouth and speak what is good for necessary edification"
    operator: bound-contain
    roles:
      formBearer: "the addressees whose mouth and hearers are in view"
      formServer: "none named"
      formDissolver: "none named"
      law: "let no corrupt word proceed out of your mouth; what is good for necessary edification"
    discriminators:
      telos: "impart grace to the hearers"
      boundedness: "the mouth as the place words proceed from; necessary edification as the stated purpose"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EPH.4:29"
  - id: M5
    description: "Do not grieve the Holy Spirit of God by whom they were sealed for the day of redemption"
    operator: bound-contain
    roles:
      formBearer: "the addressees who were sealed"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not grieve the Holy Spirit of God; sealed for the day of redemption"
    discriminators:
      telos: "do not grieve the Spirit who sealed them for the day of redemption"
      boundedness: "the seal; the day of redemption as named horizon"
      trajectory: "undecided"
      reference: "participation"
    witness: "EPH.4:30"
  - id: M6
    description: "Put away bitterness, wrath, anger, clamor, evil speaking, and malice, and be kind and forgiving as God in Christ forgave"
    operator: bound-contain
    roles:
      formBearer: "the addressees toward one another"
      formServer: "none named"
      formDissolver: "none named"
      law: "put away bitterness, wrath, anger, clamor, evil speaking, and malice; be kind, tenderhearted, forgiving even as God in Christ forgave you"
    discriminators:
      telos: "mutual kindness and forgiveness matching God's forgiveness in Christ"
      boundedness: "put away from you; the measure even as God in Christ forgave you"
      trajectory: "undecided"
      reference: "participation"
    witness: "EPH.4:31-EPH.4:32"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span quotes Let each one of you speak truth with his neighbor and Be angry, and do not sin without naming those lines' sources, and the opening Therefore has no in-span antecedent."
  counterevidence: "Verse 26 commands Be angry, and do not sin while verse 31 tells them to put away wrath and anger, so the span does not treat anger as a single excluded thing."
  failedScalePort: "Membership of one another in verse 25 and sealing for the day of redemption in verse 30 stay unjoined; the span never restates the member-relation at that future day."
  falsify: "A scene in which they steal in order to give, speak corrupt words as edification, or forgive without the even as God in Christ forgave you measure would break the limit-and-measure reading."
confidenceLedger:
  - id: c1
    claim: "Each one is told to put away lying and speak truth with his neighbor, for they are members of one another."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:25'}]
    inference: null
  - id: c2
    claim: "They are told to be angry and not sin, and not to let the sun go down on their wrath."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:26'}]
    inference: null
  - id: c3
    claim: "They are told not to give place to the devil."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:27'}]
    inference: null
  - id: c4
    claim: "He who stole is to steal no longer, but labor with his hands what is good, that he may give to him who has need."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:28'}]
    inference: null
  - id: c5
    claim: "No corrupt word is to proceed out of the mouth, but what is good for necessary edification, that it may impart grace to the hearers."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:29'}]
    inference: null
  - id: c6
    claim: "They are told not to grieve the Holy Spirit of God, by whom they were sealed for the day of redemption."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:30'}]
    inference: null
  - id: c7
    claim: "Bitterness, wrath, anger, clamor, evil speaking, and malice are to be put away from them."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:31'}]
    inference: null
  - id: c8
    claim: "They are to be kind to one another, tenderhearted, forgiving one another, even as God in Christ forgave them."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.4:32'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Each one is told to put away lying and speak truth with his neighbor, for they are members of one another (Ephesians 4:25). They are told to be angry and not sin, and not to let the sun go down on their wrath (Ephesians 4:26). They are told not to give place to the devil (Ephesians 4:27). He who stole is to steal no longer, but labor with his hands what is good, that he may give to him who has need (Ephesians 4:28). No corrupt word is to proceed out of the mouth, but what is good for necessary edification, that it may impart grace to the hearers (Ephesians 4:29)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Ephesians 4:25–32 — Symbolic Lens

**Span:** EPH.4:25–EPH.4:32  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic epistle exhortation on community speech, anger, work, and mutual treatment

**Actors and stated stakes:** the addressees (you, each one, we, him who stole), the neighbor, the hearers, him who has need, the devil, the Holy Spirit of God, God in Christ

**Narrative or argumentative sequence:**

1. they are told to put away lying and have each one speak truth with his neighbor, because they are members of one another.
2. they are told to be angry and not sin, not to let the sun go down on their wrath, and not to give place to the devil.
3. he who stole is to steal no longer but labor with his hands what is good, so he may give to him who has need.
4. no corrupt word is to proceed out of the mouth, but what is good for necessary edification, that it may impart grace to the hearers.
5. they are not to grieve the Holy Spirit of God, by whom they were sealed for the day of redemption.
6. all bitterness, wrath, anger, clamor, and evil speaking are to be put away from them, with all malice.
7. they are to be kind, tenderhearted, and forgiving to one another, even as God in Christ forgave them.

**Explicit norms and causes:** put away lying; speak truth with the neighbor; we are members of one another; be angry and do not sin; do not let the sun go down on wrath; do not give place to the devil; steal no longer; labor with the hands what is good; give to him who has need; let no corrupt word proceed; speak what is good for necessary edification so as to impart grace; do not grieve the Holy Spirit of God; they were sealed for the day of redemption; put away bitterness, wrath, anger, clamor, evil speaking, and malice; be kind, tenderhearted, and forgiving even as God in Christ forgave them

**Ending or unresolved state:** the span closes by telling them to be kind, tenderhearted, and forgiving to one another even as God in Christ forgave them; the day of redemption is named and not shown, and whether they obey is not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Put away lying and speak truth with the neighbor | bound / contain; law = speak truth with his neighbor; we are members of one another | telos: truthful speech with the neighbor because they are members of one another; boundedness: the neighbor relation under the command to speak truth; trajectory: undecided; reference: participation | EPH.4:25 |
| Keep anger from sin, from lasting past sundown, and from giving the devil a place | bound / contain; law = Be angry, and do not sin; do not let the sun go down on your wrath; nor give place to the devil | telos: keep anger from becoming sin and from giving the devil a place; boundedness: the sun's going down as a time limit; place refused to the devil; trajectory: undecided; reference: undecided | EPH.4:26-EPH.4:27 |
| Stop stealing and labor with the hands what is good in order to give to the needy | bound / contain; law = steal no longer; labor, working with his hands what is good; give to him who has need | telos: that he may have something to give him who has need; boundedness: the command to steal no longer; work of the hands; trajectory: undecided; reference: undecided | EPH.4:28 |
| Keep a corrupt word from proceeding out of the mouth and speak what is good for necessary edification | bound / contain; law = let no corrupt word proceed out of your mouth; what is good for necessary edification | telos: impart grace to the hearers; boundedness: the mouth as the place words proceed from; necessary edification as the stated purpose; trajectory: undecided; reference: undecided | EPH.4:29 |
| Do not grieve the Holy Spirit of God by whom they were sealed for the day of redemption | bound / contain; law = do not grieve the Holy Spirit of God; sealed for the day of redemption | telos: do not grieve the Spirit who sealed them for the day of redemption; boundedness: the seal; the day of redemption as named horizon; trajectory: undecided; reference: participation | EPH.4:30 |
| Put away bitterness, wrath, anger, clamor, evil speaking, and malice, and be kind and forgiving as God in Christ forgave | bound / contain; law = put away bitterness, wrath, anger, clamor, evil speaking, and malice; be kind, tenderhearted, forgiving even as God in Christ forgave you | telos: mutual kindness and forgiveness matching God's forgiveness in Christ; boundedness: put away from you; the measure even as God in Christ forgave you; trajectory: undecided; reference: participation | EPH.4:31-EPH.4:32 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span quotes Let each one of you speak truth with his neighbor and Be angry, and do not sin without naming those lines' sources, and the opening Therefore has no in-span antecedent.
- **Counterevidence or residue:** Verse 26 commands Be angry, and do not sin while verse 31 tells them to put away wrath and anger, so the span does not treat anger as a single excluded thing.
- **Failed scale port:** Membership of one another in verse 25 and sealing for the day of redemption in verse 30 stay unjoined; the span never restates the member-relation at that future day.
- **What would falsify or revise the reading:** A scene in which they steal in order to give, speak corrupt words as edification, or forgive without the even as God in Christ forgave you measure would break the limit-and-measure reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Each one is told to put away lying and speak truth with his neighbor, for they are members of one another. | attested | EPH.4:25 | Direct |
| They are told to be angry and not sin, and not to let the sun go down on their wrath. | attested | EPH.4:26 | Direct |
| They are told not to give place to the devil. | attested | EPH.4:27 | Direct |
| He who stole is to steal no longer, but labor with his hands what is good, that he may give to him who has need. | attested | EPH.4:28 | Direct |
| No corrupt word is to proceed out of the mouth, but what is good for necessary edification, that it may impart grace to the hearers. | attested | EPH.4:29 | Direct |
| They are told not to grieve the Holy Spirit of God, by whom they were sealed for the day of redemption. | attested | EPH.4:30 | Direct |
| Bitterness, wrath, anger, clamor, evil speaking, and malice are to be put away from them. | attested | EPH.4:31 | Direct |
| They are to be kind to one another, tenderhearted, forgiving one another, even as God in Christ forgave them. | attested | EPH.4:32 | Direct |
