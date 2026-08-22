---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.10:23-1CO.10:28
citation: "1 Corinthians 10:23–28"
bookCode: 1CO
chapterIds: [1CO.10]
historicalArc:
  genre: "letter-instruction on lawful versus helpful eating, market meat, unbeliever dinners, and food named as offered to idols"
  actors: "the speaker (me), the addressees (you / no one / each one), those who do not believe who invite to dinner, anyone who says the food was offered to idols, the one who told you"
  sequence: "the speaker says all things are lawful for him but not all things are helpful or edify; he commands that no one seek his own but each one the other's well-being; they are to eat whatever is sold in the meat market, asking no questions for conscience' sake; the reason given is 'the earth is the LORD'S, and all its fullness'; if any of those who do not believe invites them to dinner and they desire to go, they are to eat whatever is set before them, asking no question for conscience' sake; but if anyone says 'This was offered to idols,' they are not to eat it for the sake of the one who told them and for conscience' sake; the earth-formula is repeated"
  norms: "all things are lawful but not all are helpful or edify; let no one seek his own, but each one the other's well-being; eat market meat without questions for conscience' sake, because the earth is the LORD's and all its fullness; eat an unbeliever's dinner food without questions if you desire to go; do not eat when anyone says it was offered to idols, for the teller's sake and conscience' sake"
  ending: "the span closes on the command not to eat food named as offered to idols, repeating the earth-formula; it does not show anyone eating, refusing, or answering the informant"
moves:
  - id: M1
    description: "qualifies 'all things are lawful' by helpfulness and edification, and commands seeking the other's well-being rather than one's own"
    operator: bound-contain
    roles:
      formBearer: "the speaker's 'me' for whom all things are lawful"
      formServer: "each one seeking the other's well-being"
      formDissolver: "none named"
      law: "not all things are helpful; not all things edify; let no one seek his own, but each one the other's well-being"
    discriminators:
      telos: "each one the other's well-being; not all lawful things are helpful or edify"
      boundedness: "command"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.10:23-1CO.10:24"
  - id: M2
    description: "commands eating market meat and an unbeliever's dinner food without questions for conscience' sake, citing the earth as the LORD's and all its fullness"
    operator: bound-contain
    roles:
      formBearer: "the addressee who eats"
      formServer: "none named"
      formDissolver: "none named"
      law: "the earth is the LORD'S, and all its fullness; asking no questions for conscience' sake"
    discriminators:
      telos: "eat whatever without questions for conscience' sake, because the earth is the LORD's and all its fullness"
      boundedness: "meat market and dinner table; command to ask no questions"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.10:25-1CO.10:27"
  - id: M3
    description: "forbids eating when anyone says the food was offered to idols, for the teller's sake and conscience' sake, repeating the earth-formula"
    operator: bound-contain
    roles:
      formBearer: "the one who told you"
      formServer: "the addressee who does not eat"
      formDissolver: "none named"
      law: "do not eat it for the sake of the one who told you, and for conscience' sake; the earth is the LORD's, and all its fullness"
    discriminators:
      telos: "for the sake of the one who told you, and for conscience' sake"
      boundedness: "command; the spoken identification 'This was offered to idols'"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.10:28"
philology:
  - term: "the earth is the LORD'S / LORD's, and all its fullness"
    rootFamily: ""
    grammaticalWork: ""
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names who must say the food was offered to idols, and it never defines helpful, edify, or conscience beyond the commands that use those words."
  counterevidence: "The speaker still says all things are lawful for him, so the later eat and do-not-eat commands sit beside an unrevoked lawfulness claim rather than replacing it."
  failedScalePort: "The quoted LORD-ownership of the earth and its fullness is cited as a reason for table conduct and is not shown as a second-scale event in this span."
  falsify: "A following line that treated named idol-food as still to be eaten without questions, or that applied do-not-eat to unmarked market meat, would collapse the distinction this span draws between unnamed food and food named as offered to idols."
confidenceLedger:
  - id: c1
    claim: "The speaker says all things are lawful for him, but not all things are helpful or edify."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:23'}]
    inference: null
  - id: c2
    claim: "No one is to seek his own, but each one the other's well-being."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:24'}]
    inference: null
  - id: c3
    claim: "The addressees are told to eat whatever is sold in the meat market, asking no questions for conscience' sake."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:25'}]
    inference: null
  - id: c4
    claim: "The market-eating instruction is grounded in the quoted clause 'the earth is the LORD'S, and all its fullness.'"
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:26'}]
    inference: null
  - id: c5
    claim: "If any of those who do not believe invites the addressee to dinner and the addressee desires to go, the addressee is to eat whatever is set before him, asking no question for conscience' sake."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:27'}]
    inference: null
  - id: c6
    claim: "If anyone says 'This was offered to idols,' the addressee is not to eat it for the sake of the one who told him and for conscience' sake."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:28'}]
    inference: null
  - id: c8
    claim: "Reading the repeated earth-formula as an invert from eat to do-not-eat fails, because verse 28 adds the teller's naming and conscience as a further limit rather than reversing the LORD's ownership of the earth."
    rating: speculative
    evidence: [{grade: OSB, ref: '1CO.10:28'}]
    inference: "The span never says the formula now means the opposite; it names a new spoken condition and keeps the same for-clause."
textDefects:
  []
projection:
  status: approved
  note: "He says all things are lawful for him, but not all things are helpful or edify (1 Corinthians 10:23). No one is to seek his own, but each one the other's well-being (1 Corinthians 10:24). They are told to eat whatever is sold in the meat market, asking no questions for conscience' sake (1 Corinthians 10:25). The market-eating instruction is grounded in the quoted clause 'the earth is the LORD'S, and all its fullness.' (1 Corinthians 10:26)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 10:23–28 — Symbolic Lens

**Span:** 1CO.10:23–1CO.10:28  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** letter-instruction on lawful versus helpful eating, market meat, unbeliever dinners, and food named as offered to idols

**Actors and stated stakes:** the speaker (me), the addressees (you / no one / each one), those who do not believe who invite to dinner, anyone who says the food was offered to idols, the one who told you

**Narrative or argumentative sequence:**

1. the speaker says all things are lawful for him but not all things are helpful or edify.
2. he commands that no one seek his own but each one the other's well-being.
3. they are to eat whatever is sold in the meat market, asking no questions for conscience' sake.
4. the reason given is 'the earth is the LORD'S, and all its fullness'.
5. if any of those who do not believe invites them to dinner and they desire to go, they are to eat whatever is set before them, asking no question for conscience' sake.
6. but if anyone says 'This was offered to idols,' they are not to eat it for the sake of the one who told them and for conscience' sake.
7. the earth-formula is repeated.

**Explicit norms and causes:** all things are lawful but not all are helpful or edify; let no one seek his own, but each one the other's well-being; eat market meat without questions for conscience' sake, because the earth is the LORD's and all its fullness; eat an unbeliever's dinner food without questions if you desire to go; do not eat when anyone says it was offered to idols, for the teller's sake and conscience' sake

**Ending or unresolved state:** the span closes on the command not to eat food named as offered to idols, repeating the earth-formula; it does not show anyone eating, refusing, or answering the informant

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| qualifies 'all things are lawful' by helpfulness and edification, and commands seeking the other's well-being rather than one's own | bound / contain; law = not all things are helpful; not all things edify; let no one seek his own, but each one the other's well-being | telos: each one the other's well-being; not all lawful things are helpful or edify; boundedness: command; trajectory: undecided; reference: undecided | 1CO.10:23-1CO.10:24 |
| commands eating market meat and an unbeliever's dinner food without questions for conscience' sake, citing the earth as the LORD's and all its fullness | bound / contain; law = the earth is the LORD'S, and all its fullness; asking no questions for conscience' sake | telos: eat whatever without questions for conscience' sake, because the earth is the LORD's and all its fullness; boundedness: meat market and dinner table; command to ask no questions; trajectory: undecided; reference: undecided | 1CO.10:25-1CO.10:27 |
| forbids eating when anyone says the food was offered to idols, for the teller's sake and conscience' sake, repeating the earth-formula | bound / contain; law = do not eat it for the sake of the one who told you, and for conscience' sake; the earth is the LORD's, and all its fullness | telos: for the sake of the one who told you, and for conscience' sake; boundedness: command; the spoken identification 'This was offered to idols'; trajectory: undecided; reference: undecided | 1CO.10:28 |

## Philology notes

- **Term or formula:** the earth is the LORD'S / LORD's, and all its fullness.
- **Root-family or textual relation:** .
- **Grammatical work performed:** .
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The span never names who must say the food was offered to idols, and it never defines helpful, edify, or conscience beyond the commands that use those words.
- **Counterevidence or residue:** The speaker still says all things are lawful for him, so the later eat and do-not-eat commands sit beside an unrevoked lawfulness claim rather than replacing it.
- **Failed scale port:** The quoted LORD-ownership of the earth and its fullness is cited as a reason for table conduct and is not shown as a second-scale event in this span.
- **What would falsify or revise the reading:** A following line that treated named idol-food as still to be eaten without questions, or that applied do-not-eat to unmarked market meat, would collapse the distinction this span draws between unnamed food and food named as offered to idols.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker says all things are lawful for him, but not all things are helpful or edify. | attested | 1CO.10:23 | Direct |
| No one is to seek his own, but each one the other's well-being. | attested | 1CO.10:24 | Direct |
| The addressees are told to eat whatever is sold in the meat market, asking no questions for conscience' sake. | attested | 1CO.10:25 | Direct |
| The market-eating instruction is grounded in the quoted clause 'the earth is the LORD'S, and all its fullness.' | attested | 1CO.10:26 | Direct |
| If any of those who do not believe invites the addressee to dinner and the addressee desires to go, the addressee is to eat whatever is set before him, asking no question for conscience' sake. | attested | 1CO.10:27 | Direct |
| If anyone says 'This was offered to idols,' the addressee is not to eat it for the sake of the one who told him and for conscience' sake. | attested | 1CO.10:28 | Direct |
| Reading the repeated earth-formula as an invert from eat to do-not-eat fails, because verse 28 adds the teller's naming and conscience as a further limit rather than reversing the LORD's ownership of the earth. | speculative | 1CO.10:28 | The span never says the formula now means the opposite; it names a new spoken condition and keeps the same for-clause. |
