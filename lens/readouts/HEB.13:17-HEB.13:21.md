---
schemaId: loc.lens-readout.v1
pericopeId: HEB.13:17-HEB.13:21
citation: Hebrews 13:17–21
bookCode: HEB
chapterIds: [HEB.13]
historicalArc:
  genre: epistle paraenesis closing in a blessing; rulers, prayer, God who brought up Jesus
  actors: those who rule over you; us who ask prayer; the God of peace; our Lord Jesus that great Shepherd of the sheep; Jesus Christ
  sequence: obey those who rule, be submissive, for they watch for your souls as those who must give account; let them do so with joy not grief; pray for us, we have a good conscience; urge prayer that I may be restored to you the sooner; may the God of peace who brought up our Lord Jesus from the dead, that great Shepherd of the sheep, through the blood of the everlasting covenant, make you complete in every good work to do His will, working in you what is well pleasing, through Jesus Christ, to whom be glory forever
  norms: obey rulers who watch for souls; pray; the blessing aims at doing His will
  ending: glory to Jesus Christ forever; restoration to them is asked, not shown
moves:
  - id: M1
    description: obey those who rule, who watch for your souls and must give account; let them do so with joy
    operator: test
    roles:
      formBearer: the addressees
      formServer: those who rule over you
      formDissolver: none named
      law: they watch out for your souls, as those who must give account
    discriminators:
      telos: keep the watching joyful rather than grievous
      boundedness: account; joy not grief
      trajectory: undecided
      reference: rulers watch for souls; they are not the souls
    witness: HEB.13:17
  - id: M2
    description: pray for us; I may be restored to you the sooner
    operator: test
    roles:
      formBearer: the writer asking restoration
      formServer: those asked to pray
      formDissolver: none named
      law: that I may be restored to you the sooner
    discriminators:
      telos: ask a return to them through their prayer
      boundedness: good conscience; restoration
      trajectory: open — restoration is urged, not done
      reference: restored to you, not fused with you
    witness: HEB.13:18-19
  - id: M3
    description: the God of peace who brought up Jesus from the dead, the great Shepherd, make you complete through Jesus Christ
    operator: descend-return
    roles:
      formBearer: our Lord Jesus, brought up from the dead
      formServer: the God of peace
      formDissolver: none named
      law: who brought up our Lord Jesus from the dead, that great Shepherd of the sheep
    discriminators:
      telos: ground the completing-work in the bringing-up of the Shepherd
      boundedness: the blood of the everlasting covenant
      trajectory: the bringing-up is named as done; the completing of the addressees is asked
      reference: Shepherd of the sheep; He is not the sheep
    witness: HEB.13:20-21
philology:
  []
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: Which rulers are unnamed. The blood-covenant is named, not a rite described.
  counterevidence: The bringing-up is in a blessing-clause, not a passion narrative. Restoration of the writer is future.
  failedScalePort: Shepherd is not a John-10 identity-port beyond the title given here. Forever-glory is doxology, not a map.
  falsify: A blessing that left Jesus in the dead, or that made the rulers unaccountable, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Obey those who rule over you, and be submissive, for they watch out for your souls, as those who must give account. Let them do so with joy and not with grief, for that would be unprofitable for you.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.13:17}]
    inference: null
  - id: c2
    claim: Pray for us; for we are confident that we have a good conscience, in all things desiring to live honorably. I especially urge you to do this, that I may be restored to you the sooner.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.13:18}, {grade: OSB, ref: HEB.13:19}]
    inference: null
  - id: c3
    claim: May the God of peace who brought up our Lord Jesus from the dead, that great Shepherd of the sheep, through the blood of the everlasting covenant, make you complete in every good work to do His will, working in you what is well pleasing in His sight, through Jesus Christ.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.13:20}, {grade: OSB, ref: HEB.13:21}]
    inference: null
  - id: c4
    claim: The completing asked for the addressees is grounded in God having already brought up Jesus from the dead.
    rating: derived
    evidence: [{grade: OSB, ref: HEB.13:20}, {grade: OSB, ref: HEB.13:21}]
    inference: "13:20 names the bringing-up as the God's identification; 13:21 asks that same God to make them complete."
  - id: c5
    claim: Brought up from the dead is a narrated descent-and-return scene in this span.
    rating: speculative
    evidence: [{grade: OSB, ref: HEB.13:20}]
    inference: A blessing names it as done; the scene is not told here; the operator is granted only as named ground, not as a second gospel.
textDefects:
  []
projection:
  status: approved
  note: "May the God of peace who brought up our Lord Jesus from the dead, that great Shepherd of the sheep, through the blood of the everlasting covenant, make you complete in every good work to do His will, working in you what is well pleasing in His sight, through Jesus Christ. The completing asked for the addressees is grounded in God having already brought up Jesus from the dead. Obey those who rule, who watch for your souls and must give account; let them do so with joy, not grief (Hebrews 13:17). Pray for us, that the writer may be restored the sooner (Hebrews 13:18–19)."
  claimIds: [c1, c2, c3, c4]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c3]
---

# Hebrews 13:17–21 — Symbolic Lens

**Span:** HEB.13:17–HEB.13:21  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle paraenesis closing in a blessing; rulers, prayer, God who brought up Jesus

**Actors and stated stakes:** those who rule over you; us who ask prayer; the God of peace; our Lord Jesus that great Shepherd of the sheep; Jesus Christ

**Narrative or argumentative sequence:**

1. obey those who rule, be submissive, for they watch for your souls as those who must give account.
2. let them do so with joy not grief.
3. pray for us, we have a good conscience.
4. urge prayer that I may be restored to you the sooner.
5. may the God of peace who brought up our Lord Jesus from the dead, that great Shepherd of the sheep, through the blood of the everlasting covenant, make you complete in every good work to do His will, working in you what is well pleasing, through Jesus Christ, to whom be glory forever.

**Explicit norms and causes:** obey rulers who watch for souls; pray; the blessing aims at doing His will

**Ending or unresolved state:** glory to Jesus Christ forever; restoration to them is asked, not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| obey those who rule, who watch for your souls and must give account; let them do so with joy | test; law = they watch out for your souls, as those who must give account | telos: keep the watching joyful rather than grievous; boundedness: account; joy not grief; trajectory: undecided; reference: rulers watch for souls; they are not the souls | HEB.13:17 |
| pray for us; I may be restored to you the sooner | test; law = that I may be restored to you the sooner | telos: ask a return to them through their prayer; boundedness: good conscience; restoration; trajectory: open — restoration is urged, not done; reference: restored to you, not fused with you | HEB.13:18-19 |
| the God of peace who brought up Jesus from the dead, the great Shepherd, make you complete through Jesus Christ | descend / return; law = who brought up our Lord Jesus from the dead, that great Shepherd of the sheep | telos: ground the completing-work in the bringing-up of the Shepherd; boundedness: the blood of the everlasting covenant; trajectory: the bringing-up is named as done; the completing of the addressees is asked; reference: Shepherd of the sheep; He is not the sheep | HEB.13:20-21 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Which rulers are unnamed. The blood-covenant is named, not a rite described.
- **Counterevidence or residue:** The bringing-up is in a blessing-clause, not a passion narrative. Restoration of the writer is future.
- **Failed scale port:** Shepherd is not a John-10 identity-port beyond the title given here. Forever-glory is doxology, not a map.
- **What would falsify or revise the reading:** A blessing that left Jesus in the dead, or that made the rulers unaccountable, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Obey those who rule over you, and be submissive, for they watch out for your souls, as those who must give account. Let them do so with joy and not with grief, for that would be unprofitable for you. | attested | HEB.13:17 | Direct |
| Pray for us; for we are confident that we have a good conscience, in all things desiring to live honorably. I especially urge you to do this, that I may be restored to you the sooner. | attested | HEB.13:18, HEB.13:19 | Direct |
| May the God of peace who brought up our Lord Jesus from the dead, that great Shepherd of the sheep, through the blood of the everlasting covenant, make you complete in every good work to do His will, working in you what is well pleasing in His sight, through Jesus Christ. | attested | HEB.13:20, HEB.13:21 | Direct |
| The completing asked for the addressees is grounded in God having already brought up Jesus from the dead. | derived | HEB.13:20, HEB.13:21 | 13:20 names the bringing-up as the God's identification; 13:21 asks that same God to make them complete. |
| Brought up from the dead is a narrated descent-and-return scene in this span. | speculative | HEB.13:20 | A blessing names it as done; the scene is not told here; the operator is granted only as named ground, not as a second gospel. |
