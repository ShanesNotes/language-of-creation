---
schemaId: loc.lens-readout.v1
pericopeId: LUK.16:10-LUK.16:15
citation: "Luke 16:10–15"
bookCode: LUK
chapterIds: [LUK.16]
historicalArc:
  genre: "Instructional sayings on faithfulness with money and exclusive service, then a hearer reaction and a reply"
  actors: "He/Him, the addressed you, a servant and two masters, God, mammon, the Pharisees who were lovers of money"
  sequence: "He says that the one faithful in what is least is faithful also in much, and the one unjust in what is least is unjust also in much; he therefore asks who will commit true riches to those not faithful in the unrighteous mammon; he asks who will give them what is their own if they have not been faithful in what is another man's; he says no servant can serve two masters, because he will hate the one and love the other or be loyal to the one and despise the other, and that you cannot serve God and mammon; the Pharisees, who were lovers of money, hear all these things and deride Him; He tells them they justify themselves before men, but God knows their hearts, and that what is highly esteemed among men is an abomination in the sight of God"
  norms: "Faithfulness in the least is faithfulness in much, and injustice likewise; faithfulness is required in the unrighteous mammon and in what is another man's; no servant can serve two masters; you cannot serve God and mammon; God knows hearts; what is highly esteemed among men is an abomination in the sight of God"
  ending: "He leaves the Pharisees with the charge of self-justification before men and the ranking of men's high esteem as abomination before God; they give no further reply in this span, and no granting of true riches or of what is one's own is shown"
moves:
  - id: M1
    description: "States that faithfulness or injustice in the least holds also in much, then asks who will commit true riches to those unfaithful in unrighteous mammon, or give them what is their own"
    operator: test
    roles:
      formBearer: "the hearer whose faithfulness in the least is at issue"
      formServer: "none named"
      formDissolver: "none named"
      law: "he who is faithful in what is least is faithful also in much; he who is unjust in what is least is unjust also in much"
    discriminators:
      telos: "to ask who will commit true riches, or give what is one's own, if faithfulness has failed in the least"
      boundedness: "what is least, the unrighteous mammon, and what is another man's as the present charge"
      trajectory: "undecided"
      reference: "participation: least and much remain distinct while sharing one faithfulness or injustice"
    witness: "LUK.16:10-LUK.16:12"
  - id: M2
    description: "Declares that no servant can serve two masters and that you cannot serve God and mammon"
    operator: bound-contain
    roles:
      formBearer: "the servant"
      formServer: "none named"
      formDissolver: "none named"
      law: "no servant can serve two masters; you cannot serve God and mammon"
    discriminators:
      telos: "to keep a servant from split hate/love or loyalty/despising by excluding a second master"
      boundedness: "the servant-master relation; the named pair God and mammon"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.16:13"
  - id: M3
    description: "Pharisees who were lovers of money hear these things and deride Him; He names their self-justification before men against God's knowledge of hearts and ranks what men highly esteem as an abomination in God's sight"
    operator: invert
    roles:
      formBearer: "those who justify themselves before men"
      formServer: "none named"
      formDissolver: "none named"
      law: "God knows your hearts; what is highly esteemed among men is an abomination in the sight of God"
    discriminators:
      telos: "to set God's knowledge of hearts against self-justification before men, and men's high esteem against abomination in God's sight"
      boundedness: "the reply spoken to them; before men versus in the sight of God"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.16:14-LUK.16:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span leaves the speaker unnamed and does not define mammon, the true riches, or what is one's own."
  counterevidence: "Unrighteous mammon remains a field in which someone might still be faithful, and what is highly esteemed among men reaches beyond money, so the span does not equate wealth itself with abomination."
  failedScalePort: "The least/much pairing and the servant-master saying stay inside stewardship and household service and do not display the same exclusive-service relation at a civic or cosmic scale."
  falsify: "A showing that a servant can serve God and mammon together, or that what men highly esteem is also esteemed by God, would cancel the cannot of the two-masters saying and the abomination ranking."
confidenceLedger:
  - id: c1
    claim: "He who is faithful in what is least is faithful also in much, and he who is unjust in what is least is unjust also in much."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.16:10'}]
    inference: null
  - id: c2
    claim: "If you have not been faithful in the unrighteous mammon, who will commit to your trust the true riches?"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.16:11'}]
    inference: null
  - id: c3
    claim: "If you have not been faithful in what is another man's, who will give you what is your own?"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.16:12'}]
    inference: null
  - id: c4
    claim: "No servant can serve two masters; he will hate the one and love the other, or be loyal to the one and despise the other."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.16:13'}]
    inference: null
  - id: c5
    claim: "You cannot serve God and mammon."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.16:13'}]
    inference: null
  - id: c6
    claim: "The Pharisees, who were lovers of money, heard all these things and derided Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.16:14'}]
    inference: null
  - id: c7
    claim: "They are those who justify themselves before men, but God knows their hearts."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.16:15'}]
    inference: null
  - id: c8
    claim: "What is highly esteemed among men is an abomination in the sight of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.16:15'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "If you have not been faithful in the unrighteous mammon, who will commit to your trust the true riches? (Luke 16:11). If you have not been faithful in what is another man's, who will give you what is your own? (Luke 16:12). No servant can serve two masters; he will hate the one and love the other, or be loyal to the one and despise the other (Luke 16:13). You cannot serve God and mammon (Luke 16:13). They are those who justify themselves before men, but God knows their hearts (Luke 16:15)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Luke 16:10–15 — Symbolic Lens

**Span:** LUK.16:10–LUK.16:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Instructional sayings on faithfulness with money and exclusive service, then a hearer reaction and a reply

**Actors and stated stakes:** He/Him, the addressed you, a servant and two masters, God, mammon, the Pharisees who were lovers of money

**Narrative or argumentative sequence:**

1. He says that the one faithful in what is least is faithful also in much, and the one unjust in what is least is unjust also in much.
2. he therefore asks who will commit true riches to those not faithful in the unrighteous mammon.
3. he asks who will give them what is their own if they have not been faithful in what is another man's.
4. he says no servant can serve two masters, because he will hate the one and love the other or be loyal to the one and despise the other, and that you cannot serve God and mammon.
5. the Pharisees, who were lovers of money, hear all these things and deride Him.
6. He tells them they justify themselves before men, but God knows their hearts, and that what is highly esteemed among men is an abomination in the sight of God.

**Explicit norms and causes:** Faithfulness in the least is faithfulness in much, and injustice likewise; faithfulness is required in the unrighteous mammon and in what is another man's; no servant can serve two masters; you cannot serve God and mammon; God knows hearts; what is highly esteemed among men is an abomination in the sight of God

**Ending or unresolved state:** He leaves the Pharisees with the charge of self-justification before men and the ranking of men's high esteem as abomination before God; they give no further reply in this span, and no granting of true riches or of what is one's own is shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| States that faithfulness or injustice in the least holds also in much, then asks who will commit true riches to those unfaithful in unrighteous mammon, or give them what is their own | test; law = he who is faithful in what is least is faithful also in much; he who is unjust in what is least is unjust also in much | telos: to ask who will commit true riches, or give what is one's own, if faithfulness has failed in the least; boundedness: what is least, the unrighteous mammon, and what is another man's as the present charge; trajectory: undecided; reference: participation: least and much remain distinct while sharing one faithfulness or injustice | LUK.16:10-LUK.16:12 |
| Declares that no servant can serve two masters and that you cannot serve God and mammon | bound / contain; law = no servant can serve two masters; you cannot serve God and mammon | telos: to keep a servant from split hate/love or loyalty/despising by excluding a second master; boundedness: the servant-master relation; the named pair God and mammon; trajectory: undecided; reference: undecided | LUK.16:13 |
| Pharisees who were lovers of money hear these things and deride Him; He names their self-justification before men against God's knowledge of hearts and ranks what men highly esteem as an abomination in God's sight | invert; law = God knows your hearts; what is highly esteemed among men is an abomination in the sight of God | telos: to set God's knowledge of hearts against self-justification before men, and men's high esteem against abomination in God's sight; boundedness: the reply spoken to them; before men versus in the sight of God; trajectory: ray; reference: undecided | LUK.16:14-LUK.16:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span leaves the speaker unnamed and does not define mammon, the true riches, or what is one's own.
- **Counterevidence or residue:** Unrighteous mammon remains a field in which someone might still be faithful, and what is highly esteemed among men reaches beyond money, so the span does not equate wealth itself with abomination.
- **Failed scale port:** The least/much pairing and the servant-master saying stay inside stewardship and household service and do not display the same exclusive-service relation at a civic or cosmic scale.
- **What would falsify or revise the reading:** A showing that a servant can serve God and mammon together, or that what men highly esteem is also esteemed by God, would cancel the cannot of the two-masters saying and the abomination ranking.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He who is faithful in what is least is faithful also in much, and he who is unjust in what is least is unjust also in much. | attested | LUK.16:10 | Direct |
| If you have not been faithful in the unrighteous mammon, who will commit to your trust the true riches? | attested | LUK.16:11 | Direct |
| If you have not been faithful in what is another man's, who will give you what is your own? | attested | LUK.16:12 | Direct |
| No servant can serve two masters; he will hate the one and love the other, or be loyal to the one and despise the other. | attested | LUK.16:13 | Direct |
| You cannot serve God and mammon. | attested | LUK.16:13 | Direct |
| The Pharisees, who were lovers of money, heard all these things and derided Him. | attested | LUK.16:14 | Direct |
| They are those who justify themselves before men, but God knows their hearts. | attested | LUK.16:15 | Direct |
| What is highly esteemed among men is an abomination in the sight of God. | attested | LUK.16:15 | Direct |
