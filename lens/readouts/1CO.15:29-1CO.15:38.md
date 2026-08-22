---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.15:29-1CO.15:38
citation: "1 Corinthians 15:29–38"
bookCode: 1CO
chapterIds: [1CO.15]
historicalArc:
  genre: "epistle argument: rhetorical questions about present practices if the dead do not rise, a rebuke, then a sowing answer to how the dead are raised"
  actors: "Paul, they who are baptized for the dead, we who stand in jeopardy, the addressees, some who do not have the knowledge of God, someone who will ask, God"
  sequence: "Paul asks what those baptized for the dead will do if the dead do not rise at all, and why they are then baptized for the dead; he asks why we stand in jeopardy every hour; he affirms, by the boasting in them which he has in Christ Jesus our Lord, that he dies daily; he asks what advantage fighting with beasts at Ephesus is to him, in the manner of men, if the dead do not rise; he quotes, Let us eat and drink, for tomorrow we die; he says do not be deceived, evil company corrupts good habits; he tells them to awake to righteousness and not sin, because some do not have the knowledge of God, and he speaks this to their shame; someone will ask how the dead are raised up and with what body they come; he calls that person foolish and says what you sow is not made alive unless it dies; he says the sower does not sow the body that shall be, but mere grain, perhaps wheat or some other grain; God gives it a body as He pleases, and to each seed its own body"
  norms: "the dead rising as the condition that makes the named practices worthwhile; do not be deceived; evil company corrupts good habits; awake to righteousness and do not sin; knowledge of God; what is sown is not made alive unless it dies; God gives each seed its own body as He pleases"
  ending: "The span closes with God giving each seed its own body as He pleases; it does not show a raised body, explain baptism for the dead, or narrate the fight at Ephesus."
moves:
  - id: M1
    description: "press baptism for the dead, hourly jeopardy, daily dying, and fighting beasts as pointless if the dead do not rise"
    operator: test
    roles:
      formBearer: "the dead"
      formServer: "Paul"
      formDissolver: "none named"
      law: "the dead rise"
    discriminators:
      telos: "to show those practices lose their point if the dead do not rise at all"
      boundedness: "the questions are conditional on the dead not rising at all"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.15:29-1CO.15:32"
  - id: M2
    description: "someone asks how the dead are raised up and with what body they come"
    operator: test
    roles:
      formBearer: "the dead"
      formServer: "none named"
      formDissolver: "none named"
      law: "the dead are raised up"
    discriminators:
      telos: "to demand how the dead are raised and with what body they come"
      boundedness: "undecided"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.15:35"
  - id: M3
    description: "answer that what is sown dies to be made alive, is not the body that shall be, and receives from God its own body"
    operator: descend-return
    roles:
      formBearer: "what you sow"
      formServer: "God"
      formDissolver: "none named"
      law: "what you sow is not made alive unless it dies; God gives each seed its own body as He pleases"
    discriminators:
      telos: "the sown thing is made alive; God gives a body as He pleases"
      boundedness: "each seed its own body"
      trajectory: "undecided"
      reference: "participation"
    witness: "1CO.15:36-1CO.15:38"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span names baptism for the dead, a fight with beasts at Ephesus, and hourly jeopardy without narrating those events or defining the rite."
  counterevidence: "The denial that the sower sows the body that shall be resists treating the sown thing's being made alive as the same body coming back."
  failedScalePort: "The grain comparison illustrates the dead's rising without showing that same death-and-given-body relation independently at another scale in this span."
  falsify: "A following line that equated the sown body with the body that shall be, or that made rising possible without dying, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "Paul asks what they will do who are baptized for the dead if the dead do not rise at all."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:29'}]
    inference: null
  - id: c2
    claim: "He asks why we stand in jeopardy every hour and affirms he dies daily."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:30'}, {grade: OSB, ref: '1CO.15:31'}]
    inference: null
  - id: c3
    claim: "If the dead do not rise, he quotes, Let us eat and drink, for tomorrow we die."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:32'}]
    inference: null
  - id: c4
    claim: "He says, Do not be deceived: Evil company corrupts good habits."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:33'}]
    inference: null
  - id: c5
    claim: "He tells them to awake to righteousness and not sin, because some do not have the knowledge of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:34'}]
    inference: null
  - id: c6
    claim: "Someone will ask how the dead are raised up and with what body they come."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:35'}]
    inference: null
  - id: c7
    claim: "What you sow is not made alive unless it dies."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:36'}]
    inference: null
  - id: c8
    claim: "The sower does not sow the body that shall be, but mere grain."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:37'}]
    inference: null
  - id: c9
    claim: "God gives it a body as He pleases, and to each seed its own body."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.15:38'}]
    inference: null
textDefects:
  - ref: 1CO.15:37
    kind: mash
    note: "stored English glues grain-perhaps without a space after the hyphen"
projection:
  status: approved
  note: "He asks why we stand in jeopardy every hour and affirms he dies daily (1 Corinthians 15:30–31). If the dead do not rise, he quotes, Let us eat and drink, for tomorrow we die (1 Corinthians 15:32). He says, Do not be deceived: Evil company corrupts good habits (1 Corinthians 15:33). He tells them to awake to righteousness and not sin, because some do not have the knowledge of God (1 Corinthians 15:34). What you sow is not made alive unless it dies (1 Corinthians 15:36). God gives it a body as He pleases, and to each seed its own body (1 Corinthians 15:38)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 15:29–38 — Symbolic Lens

**Span:** 1CO.15:29–1CO.15:38  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument: rhetorical questions about present practices if the dead do not rise, a rebuke, then a sowing answer to how the dead are raised

**Actors and stated stakes:** Paul, they who are baptized for the dead, we who stand in jeopardy, the addressees, some who do not have the knowledge of God, someone who will ask, God

**Narrative or argumentative sequence:**

1. Paul asks what those baptized for the dead will do if the dead do not rise at all, and why they are then baptized for the dead.
2. he asks why we stand in jeopardy every hour.
3. he affirms, by the boasting in them which he has in Christ Jesus our Lord, that he dies daily.
4. he asks what advantage fighting with beasts at Ephesus is to him, in the manner of men, if the dead do not rise.
5. he quotes, Let us eat and drink, for tomorrow we die.
6. he says do not be deceived, evil company corrupts good habits.
7. he tells them to awake to righteousness and not sin, because some do not have the knowledge of God, and he speaks this to their shame.
8. someone will ask how the dead are raised up and with what body they come.
9. he calls that person foolish and says what you sow is not made alive unless it dies.
10. he says the sower does not sow the body that shall be, but mere grain, perhaps wheat or some other grain.
11. God gives it a body as He pleases, and to each seed its own body.

**Explicit norms and causes:** the dead rising as the condition that makes the named practices worthwhile; do not be deceived; evil company corrupts good habits; awake to righteousness and do not sin; knowledge of God; what is sown is not made alive unless it dies; God gives each seed its own body as He pleases

**Ending or unresolved state:** The span closes with God giving each seed its own body as He pleases; it does not show a raised body, explain baptism for the dead, or narrate the fight at Ephesus.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| press baptism for the dead, hourly jeopardy, daily dying, and fighting beasts as pointless if the dead do not rise | test; law = the dead rise | telos: to show those practices lose their point if the dead do not rise at all; boundedness: the questions are conditional on the dead not rising at all; trajectory: undecided; reference: undecided | 1CO.15:29-1CO.15:32 |
| someone asks how the dead are raised up and with what body they come | test; law = the dead are raised up | telos: to demand how the dead are raised and with what body they come; boundedness: undecided; trajectory: undecided; reference: undecided | 1CO.15:35 |
| answer that what is sown dies to be made alive, is not the body that shall be, and receives from God its own body | descend / return; law = what you sow is not made alive unless it dies; God gives each seed its own body as He pleases | telos: the sown thing is made alive; God gives a body as He pleases; boundedness: each seed its own body; trajectory: undecided; reference: participation | 1CO.15:36-1CO.15:38 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names baptism for the dead, a fight with beasts at Ephesus, and hourly jeopardy without narrating those events or defining the rite.
- **Counterevidence or residue:** The denial that the sower sows the body that shall be resists treating the sown thing's being made alive as the same body coming back.
- **Failed scale port:** The grain comparison illustrates the dead's rising without showing that same death-and-given-body relation independently at another scale in this span.
- **What would falsify or revise the reading:** A following line that equated the sown body with the body that shall be, or that made rising possible without dying, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul asks what they will do who are baptized for the dead if the dead do not rise at all. | attested | 1CO.15:29 | Direct |
| He asks why we stand in jeopardy every hour and affirms he dies daily. | attested | 1CO.15:30, 1CO.15:31 | Direct |
| If the dead do not rise, he quotes, Let us eat and drink, for tomorrow we die. | attested | 1CO.15:32 | Direct |
| He says, Do not be deceived: Evil company corrupts good habits. | attested | 1CO.15:33 | Direct |
| He tells them to awake to righteousness and not sin, because some do not have the knowledge of God. | attested | 1CO.15:34 | Direct |
| Someone will ask how the dead are raised up and with what body they come. | attested | 1CO.15:35 | Direct |
| What you sow is not made alive unless it dies. | attested | 1CO.15:36 | Direct |
| The sower does not sow the body that shall be, but mere grain. | attested | 1CO.15:37 | Direct |
| God gives it a body as He pleases, and to each seed its own body. | attested | 1CO.15:38 | Direct |
