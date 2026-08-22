---
schemaId: loc.lens-readout.v1
pericopeId: ROM.13:11-ROM.14:4
citation: "Romans 13:11–14:4"
bookCode: ROM
chapterIds: [ROM.13, ROM.14]
historicalArc:
  genre: "epistle exhortation: a time-urgent charge to wake and walk, then a charge to receive the weak in faith without food-disputes"
  actors: "the addressees (we/us/you), the one weak in the faith, the one who eats all things, the one who eats only vegetables, God, another's servant, that servant's master"
  sequence: "they are told to do this knowing the time, that it is high time to awake out of sleep, for salvation is nearer than when they first believed; the night is far spent and the day is at hand, so they are to cast off the works of darkness and put on the armor of light; they are to walk properly as in the day, not in revelry and drunkenness, lewdness and lust, strife and envy; they are to put on the Lord Jesus Christ and make no provision for the flesh to fulfill its lusts; they are to receive one weak in the faith, but not to disputes over doubtful things; one believes he may eat all things, while the weak eats only vegetables; the eater must not despise the non-eater, and the non-eater must not judge the eater, for God has received him; the addressee is asked who he is to judge another's servant, who stands or falls to his own master and will be made to stand because God is able to make him stand"
  norms: "know the time and awake out of sleep because salvation is nearer than when they first believed; cast off the works of darkness and put on the armor of light because the night is far spent and the day is at hand; walk properly as in the day, not in revelry and drunkenness, lewdness and lust, strife and envy; put on the Lord Jesus Christ; make no provision for the flesh to fulfill its lusts; receive the one weak in the faith, but not to disputes over doubtful things; the eater must not despise the non-eater; the non-eater must not judge the eater, for God has received him; do not judge another's servant, who stands or falls to his own master"
  ending: "the span closes by asking who the addressee is to judge another's servant and by asserting that the servant will be made to stand because God is able to make him stand; it does not show the day arriving, the weak actually received, or the eating dispute settled"
moves:
  - id: M1
    description: "call to awake out of sleep because the time is late and salvation is nearer"
    operator: bound-contain
    roles:
      formBearer: "the addressees still in sleep"
      formServer: "none named"
      formDissolver: "none named"
      law: "now it is high time to awake out of sleep; salvation is nearer than when we first believed"
    discriminators:
      telos: "awake out of sleep, for now our salvation is nearer than when we first believed"
      boundedness: "time"
      trajectory: "ray"
      reference: "undecided"
    witness: "ROM.13:11-ROM.13:12"
  - id: M2
    description: "cast off works of darkness, put on armor of light and the Lord Jesus Christ, and refuse provision for flesh-lusts"
    operator: bound-contain
    roles:
      formBearer: "the addressees' walk"
      formServer: "none named"
      formDissolver: "the flesh, to fulfill its lusts"
      law: "walk properly, as in the day; make no provision for the flesh, to fulfill its lusts"
    discriminators:
      telos: "walk properly, as in the day; put on the Lord Jesus Christ"
      boundedness: "command"
      trajectory: "ray"
      reference: "participation"
    witness: "ROM.13:12-ROM.13:14"
  - id: M3
    description: "receive the weak in faith without disputes, forbidding despise and judgment over eating because God has received him"
    operator: bound-contain
    roles:
      formBearer: "one who is weak in the faith"
      formServer: "the addressees commanded to receive; God who has received him"
      formDissolver: "disputes over doubtful things, and the one who despises or judges"
      law: "Receive one who is weak in the faith, but not to disputes over doubtful things; God has received him"
    discriminators:
      telos: "receive one who is weak in the faith; God has received him"
      boundedness: "command"
      trajectory: "undecided"
      reference: "participation"
    witness: "ROM.14:1-ROM.14:3"
  - id: M4
    description: "bar judging another's servant and locate standing or falling with his own master, who can make him stand"
    operator: bound-contain
    roles:
      formBearer: "another's servant"
      formServer: "God; his own master"
      formDissolver: "the addressee who would judge"
      law: "To his own master he stands or falls"
    discriminators:
      telos: "he will be made to stand, for God is able to make him stand"
      boundedness: "office"
      trajectory: "undecided"
      reference: "participation"
    witness: "ROM.14:4"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The opening And do this points back to prior commands this span does not quote, and the vice-list plus nearer-salvation calendar stay as exhortation rather than operator material."
  counterevidence: "The text reports that one eats all things and the weak eats only vegetables without dissolving either practice, which resists treating the food line as the same cast-off and put-on limit as the darkness and light commands."
  failedScalePort: "Human reception of the weak and God's having received him share a verb but address different persons, so the receive-relation does not port cleanly across community and divine scales in this span."
  falsify: "A command authorizing the addressee to judge the servant, or staging reception as a venue for disputes over doubtful things, would revise the bound-contain reading of the 14:1-4 charges."
confidenceLedger:
  - id: c1
    claim: "The addressees are told it is high time to awake out of sleep, for now their salvation is nearer than when they first believed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.13:11'}]
    inference: null
  - id: c2
    claim: "The night is far spent and the day is at hand; they are told to cast off the works of darkness and put on the armor of light."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.13:12'}]
    inference: null
  - id: c3
    claim: "They are told to walk properly as in the day, not in revelry and drunkenness, lewdness and lust, strife and envy."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.13:13'}]
    inference: null
  - id: c4
    claim: "They are told to put on the Lord Jesus Christ and make no provision for the flesh to fulfill its lusts."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.13:14'}]
    inference: null
  - id: c5
    claim: "They are told to receive one who is weak in the faith, but not to disputes over doubtful things."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.14:1'}]
    inference: null
  - id: c6
    claim: "One believes he may eat all things, but he who is weak eats only vegetables."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.14:2'}]
    inference: null
  - id: c7
    claim: "The eater must not despise the non-eater, and the non-eater must not judge the eater, for God has received him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.14:3'}]
    inference: null
  - id: c8
    claim: "The addressee is asked who he is to judge another's servant; that servant stands or falls to his own master, and he will be made to stand, for God is able to make him stand."
    rating: attested
    evidence: [{grade: OSB, ref: 'ROM.14:4'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "It is high time to awake out of sleep; salvation is nearer than when they first believed (Romans 13:11). The night is far spent, the day is at hand; they are told to cast off works of darkness, put on the armor of light, and put on the Lord Jesus Christ (Romans 13:12–14). They are told to receive one weak in the faith, not to disputes over doubtful things (Romans 14:1). One eats all things, another only vegetables; neither despise nor judge, for God has received him (Romans 14:2–3). Another's servant stands or falls to his own master; God is able to make him stand (Romans 14:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Romans 13:11–14:4 — Symbolic Lens

**Span:** ROM.13:11–ROM.14:4  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation: a time-urgent charge to wake and walk, then a charge to receive the weak in faith without food-disputes

**Actors and stated stakes:** the addressees (we/us/you), the one weak in the faith, the one who eats all things, the one who eats only vegetables, God, another's servant, that servant's master

**Narrative or argumentative sequence:**

1. they are told to do this knowing the time, that it is high time to awake out of sleep, for salvation is nearer than when they first believed.
2. the night is far spent and the day is at hand, so they are to cast off the works of darkness and put on the armor of light.
3. they are to walk properly as in the day, not in revelry and drunkenness, lewdness and lust, strife and envy.
4. they are to put on the Lord Jesus Christ and make no provision for the flesh to fulfill its lusts.
5. they are to receive one weak in the faith, but not to disputes over doubtful things.
6. one believes he may eat all things, while the weak eats only vegetables.
7. the eater must not despise the non-eater, and the non-eater must not judge the eater, for God has received him.
8. the addressee is asked who he is to judge another's servant, who stands or falls to his own master and will be made to stand because God is able to make him stand.

**Explicit norms and causes:** know the time and awake out of sleep because salvation is nearer than when they first believed; cast off the works of darkness and put on the armor of light because the night is far spent and the day is at hand; walk properly as in the day, not in revelry and drunkenness, lewdness and lust, strife and envy; put on the Lord Jesus Christ; make no provision for the flesh to fulfill its lusts; receive the one weak in the faith, but not to disputes over doubtful things; the eater must not despise the non-eater; the non-eater must not judge the eater, for God has received him; do not judge another's servant, who stands or falls to his own master

**Ending or unresolved state:** the span closes by asking who the addressee is to judge another's servant and by asserting that the servant will be made to stand because God is able to make him stand; it does not show the day arriving, the weak actually received, or the eating dispute settled

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| call to awake out of sleep because the time is late and salvation is nearer | bound / contain; law = now it is high time to awake out of sleep; salvation is nearer than when we first believed | telos: awake out of sleep, for now our salvation is nearer than when we first believed; boundedness: time; trajectory: ray; reference: undecided | ROM.13:11-ROM.13:12 |
| cast off works of darkness, put on armor of light and the Lord Jesus Christ, and refuse provision for flesh-lusts | bound / contain; law = walk properly, as in the day; make no provision for the flesh, to fulfill its lusts | telos: walk properly, as in the day; put on the Lord Jesus Christ; boundedness: command; trajectory: ray; reference: participation | ROM.13:12-ROM.13:14 |
| receive the weak in faith without disputes, forbidding despise and judgment over eating because God has received him | bound / contain; law = Receive one who is weak in the faith, but not to disputes over doubtful things; God has received him | telos: receive one who is weak in the faith; God has received him; boundedness: command; trajectory: undecided; reference: participation | ROM.14:1-ROM.14:3 |
| bar judging another's servant and locate standing or falling with his own master, who can make him stand | bound / contain; law = To his own master he stands or falls | telos: he will be made to stand, for God is able to make him stand; boundedness: office; trajectory: undecided; reference: participation | ROM.14:4 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The opening And do this points back to prior commands this span does not quote, and the vice-list plus nearer-salvation calendar stay as exhortation rather than operator material.
- **Counterevidence or residue:** The text reports that one eats all things and the weak eats only vegetables without dissolving either practice, which resists treating the food line as the same cast-off and put-on limit as the darkness and light commands.
- **Failed scale port:** Human reception of the weak and God's having received him share a verb but address different persons, so the receive-relation does not port cleanly across community and divine scales in this span.
- **What would falsify or revise the reading:** A command authorizing the addressee to judge the servant, or staging reception as a venue for disputes over doubtful things, would revise the bound-contain reading of the 14:1-4 charges.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees are told it is high time to awake out of sleep, for now their salvation is nearer than when they first believed. | attested | ROM.13:11 | Direct |
| The night is far spent and the day is at hand; they are told to cast off the works of darkness and put on the armor of light. | attested | ROM.13:12 | Direct |
| They are told to walk properly as in the day, not in revelry and drunkenness, lewdness and lust, strife and envy. | attested | ROM.13:13 | Direct |
| They are told to put on the Lord Jesus Christ and make no provision for the flesh to fulfill its lusts. | attested | ROM.13:14 | Direct |
| They are told to receive one who is weak in the faith, but not to disputes over doubtful things. | attested | ROM.14:1 | Direct |
| One believes he may eat all things, but he who is weak eats only vegetables. | attested | ROM.14:2 | Direct |
| The eater must not despise the non-eater, and the non-eater must not judge the eater, for God has received him. | attested | ROM.14:3 | Direct |
| The addressee is asked who he is to judge another's servant; that servant stands or falls to his own master, and he will be made to stand, for God is able to make him stand. | attested | ROM.14:4 | Direct |
