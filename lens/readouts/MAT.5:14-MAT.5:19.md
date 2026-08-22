---
schemaId: loc.lens-readout.v1
pericopeId: MAT.5:14-MAT.5:19
citation: "Matthew 5:14–19"
bookCode: MAT
chapterIds: [MAT.5]
historicalArc:
  genre: "Instructional speech: the speaker names the addressees, gives a lamp-and-house practice, then denies destroying the Law or the Prophets and ranks keepers and breakers of commandments."
  actors: "unnamed speaker (I), the addressed you, they who light a lamp, men who see good works, your Father in heaven, whoever breaks one of the least commandments and teaches men so, whoever does and teaches them"
  sequence: "Speaker names you as the light of the world; a city set on a hill cannot be hidden; people light a lamp and put it on a lampstand, not under a basket, so it gives light to all in the house; speaker commands that your light shine before men so they see your good works and glorify your Father in heaven; speaker tells them not to think he came to destroy the Law or the Prophets, saying he came to fulfill; till heaven and earth pass away, one jot or one tittle will by no means pass from the law till all is fulfilled; whoever breaks one of the least of these commandments and teaches men so shall be called least in the kingdom of heaven, but whoever does and teaches them shall be called great."
  norms: "Let your light shine before men so they see good works and glorify your Father in heaven; do not think I came to destroy the Law or the Prophets; I came to fulfill; one jot or one tittle will by no means pass from the law till all is fulfilled; breaking a least commandment and teaching men so brings the name least, doing and teaching them brings the name great."
  ending: "The span closes with the least/great naming in the kingdom of heaven according to breaking-and-teaching versus doing-and-teaching the commandments; it does not show heaven and earth passing, the fulfillment completed, or any named person receiving either title."
moves:
  - id: M1
    description: "Names the addressees the light of the world and a city set on a hill that cannot be hidden"
    operator: bound-contain
    roles:
      formBearer: "the addressed you, named as the light of the world and as a city set on a hill"
      formServer: "none named"
      formDissolver: "none named"
      law: "a city that is set on a hill cannot be hidden"
    discriminators:
      telos: "a city set on a hill cannot be hidden"
      boundedness: "place — a city set on a hill"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MAT.5:14"
  - id: M2
    description: "Puts a lit lamp on a lampstand rather than under a basket so it lights the house, and commands that their light shine before men"
    operator: bound-contain
    roles:
      formBearer: "the lamp / your light"
      formServer: "they who put the lamp on a lampstand; the addressees told to let their light shine"
      formDissolver: "none named"
      law: "they do not put a lit lamp under a basket but on a lampstand, and it gives light to all who are in the house; let your light shine before men so they see your good works and glorify your Father in heaven"
    discriminators:
      telos: "it gives light to all who are in the house; men see good works and glorify your Father in heaven"
      boundedness: "vessel/place — lampstand not basket, and the house; command — let your light so shine before men toward the Father's glory"
      trajectory: "undecided"
      reference: "participation"
    witness: "MAT.5:15-MAT.5:16"
  - id: M3
    description: "Denies coming to destroy the Law or the Prophets and keeps every jot and tittle until heaven and earth pass and all is fulfilled"
    operator: bound-contain
    roles:
      formBearer: "the Law or the Prophets"
      formServer: "the speaker (I), who came not to destroy but to fulfill"
      formDissolver: "none named"
      law: "one jot or one tittle will by no means pass from the law till all is fulfilled"
    discriminators:
      telos: "not to destroy but to fulfill"
      boundedness: "time — till heaven and earth pass away; command — the law's jot and tittle held till all is fulfilled"
      trajectory: "undecided"
      reference: "participation"
    witness: "MAT.5:17-MAT.5:18"
  - id: M4
    description: "Names breaker-teachers least and doer-teachers great in the kingdom of heaven"
    operator: bound-contain
    roles:
      formBearer: "the least of these commandments"
      formServer: "whoever does and teaches them"
      formDissolver: "whoever breaks one of the least of these commandments and teaches men so"
      law: "whoever breaks one of the least of these commandments and teaches men so shall be called least in the kingdom of heaven; whoever does and teaches them shall be called great"
    discriminators:
      telos: "whoever does and teaches them shall be called great in the kingdom of heaven"
      boundedness: "command — the least of these commandments; rank-name in the kingdom of heaven"
      trajectory: "undecided"
      reference: "participation"
    witness: "MAT.5:19"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the speaker or lists which commandments count as these, and it never shows the fulfillment or the passing of heaven and earth."
  counterevidence: "Whoever breaks a least commandment and teaches men so is still called least in the kingdom of heaven, so the breaking does not expel him or erase the ranking law."
  failedScalePort: "The hill-city and the house-lamp share height and brightness but do not carry one named relation across two scales, because one cannot be hidden while the other gives light to people in the house."
  falsify: "An in-span line in which the speaker destroyed the Law, hid the lamp under a basket, or called the breaker-teacher great would force a revision of the bound-contain reading."
confidenceLedger:
  - id: c1
    claim: "The speaker names the addressees \"the light of the world\" and says a city set on a hill cannot be hidden."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.5:14'}]
    inference: null
  - id: c2
    claim: "They light a lamp and put it on a lampstand, not under a basket, and it gives light to all who are in the house."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.5:15'}]
    inference: null
  - id: c3
    claim: "The addressees are told to let their light shine before men so that men may see their good works and glorify their Father in heaven."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.5:16'}]
    inference: null
  - id: c4
    claim: "The speaker says he did not come to destroy the Law or the Prophets but to fulfill."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.5:17'}]
    inference: null
  - id: c5
    claim: "Till heaven and earth pass away, one jot or one tittle will by no means pass from the law till all is fulfilled."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.5:18'}]
    inference: null
  - id: c6
    claim: "Whoever breaks one of the least of these commandments and teaches men so shall be called least in the kingdom of heaven; whoever does and teaches them shall be called great."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.5:19'}]
    inference: null
  - id: c8
    claim: "Reading the addressees as \"the light of the world\" that replaces the Father as source fails, because commanded shining ends in men glorifying the Father in heaven."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.5:14'}, {grade: OSB, ref: 'MAT.5:16'}]
    inference: "The tempting over-read treats world-light as a self-grounding source, but MAT.5:16 routes seen works to the Father's glory and so blocks conflation."
textDefects:
  []
projection:
  status: approved
  note: "He names the addressees \"the light of the world\" and says a city set on a hill cannot be hidden (Matthew 5:14). They light a lamp and put it on a lampstand, not under a basket, and it gives light to all who are in the house (Matthew 5:15). They are told to let their light shine before men so that men may see their good works and glorify their Father in heaven (Matthew 5:16). He says he did not come to destroy the Law or the Prophets but to fulfill (Matthew 5:17)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Matthew 5:14–19 — Symbolic Lens

**Span:** MAT.5:14–MAT.5:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Instructional speech: the speaker names the addressees, gives a lamp-and-house practice, then denies destroying the Law or the Prophets and ranks keepers and breakers of commandments.

**Actors and stated stakes:** unnamed speaker (I), the addressed you, they who light a lamp, men who see good works, your Father in heaven, whoever breaks one of the least commandments and teaches men so, whoever does and teaches them

**Narrative or argumentative sequence:**

1. Speaker names you as the light of the world.
2. a city set on a hill cannot be hidden.
3. people light a lamp and put it on a lampstand, not under a basket, so it gives light to all in the house.
4. speaker commands that your light shine before men so they see your good works and glorify your Father in heaven.
5. speaker tells them not to think he came to destroy the Law or the Prophets, saying he came to fulfill.
6. till heaven and earth pass away, one jot or one tittle will by no means pass from the law till all is fulfilled.
7. whoever breaks one of the least of these commandments and teaches men so shall be called least in the kingdom of heaven, but whoever does and teaches them shall be called great.

**Explicit norms and causes:** Let your light shine before men so they see good works and glorify your Father in heaven; do not think I came to destroy the Law or the Prophets; I came to fulfill; one jot or one tittle will by no means pass from the law till all is fulfilled; breaking a least commandment and teaching men so brings the name least, doing and teaching them brings the name great.

**Ending or unresolved state:** The span closes with the least/great naming in the kingdom of heaven according to breaking-and-teaching versus doing-and-teaching the commandments; it does not show heaven and earth passing, the fulfillment completed, or any named person receiving either title.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Names the addressees the light of the world and a city set on a hill that cannot be hidden | bound / contain; law = a city that is set on a hill cannot be hidden | telos: a city set on a hill cannot be hidden; boundedness: place — a city set on a hill; trajectory: undecided; reference: undecided | MAT.5:14 |
| Puts a lit lamp on a lampstand rather than under a basket so it lights the house, and commands that their light shine before men | bound / contain; law = they do not put a lit lamp under a basket but on a lampstand, and it gives light to all who are in the house; let your light shine before men so they see your good works and glorify your Father in heaven | telos: it gives light to all who are in the house; men see good works and glorify your Father in heaven; boundedness: vessel/place — lampstand not basket, and the house; command — let your light so shine before men toward the Father's glory; trajectory: undecided; reference: participation | MAT.5:15-MAT.5:16 |
| Denies coming to destroy the Law or the Prophets and keeps every jot and tittle until heaven and earth pass and all is fulfilled | bound / contain; law = one jot or one tittle will by no means pass from the law till all is fulfilled | telos: not to destroy but to fulfill; boundedness: time — till heaven and earth pass away; command — the law's jot and tittle held till all is fulfilled; trajectory: undecided; reference: participation | MAT.5:17-MAT.5:18 |
| Names breaker-teachers least and doer-teachers great in the kingdom of heaven | bound / contain; law = whoever breaks one of the least of these commandments and teaches men so shall be called least in the kingdom of heaven; whoever does and teaches them shall be called great | telos: whoever does and teaches them shall be called great in the kingdom of heaven; boundedness: command — the least of these commandments; rank-name in the kingdom of heaven; trajectory: undecided; reference: participation | MAT.5:19 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names the speaker or lists which commandments count as these, and it never shows the fulfillment or the passing of heaven and earth.
- **Counterevidence or residue:** Whoever breaks a least commandment and teaches men so is still called least in the kingdom of heaven, so the breaking does not expel him or erase the ranking law.
- **Failed scale port:** The hill-city and the house-lamp share height and brightness but do not carry one named relation across two scales, because one cannot be hidden while the other gives light to people in the house.
- **What would falsify or revise the reading:** An in-span line in which the speaker destroyed the Law, hid the lamp under a basket, or called the breaker-teacher great would force a revision of the bound-contain reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker names the addressees "the light of the world" and says a city set on a hill cannot be hidden. | attested | MAT.5:14 | Direct |
| They light a lamp and put it on a lampstand, not under a basket, and it gives light to all who are in the house. | attested | MAT.5:15 | Direct |
| The addressees are told to let their light shine before men so that men may see their good works and glorify their Father in heaven. | attested | MAT.5:16 | Direct |
| The speaker says he did not come to destroy the Law or the Prophets but to fulfill. | attested | MAT.5:17 | Direct |
| Till heaven and earth pass away, one jot or one tittle will by no means pass from the law till all is fulfilled. | attested | MAT.5:18 | Direct |
| Whoever breaks one of the least of these commandments and teaches men so shall be called least in the kingdom of heaven; whoever does and teaches them shall be called great. | attested | MAT.5:19 | Direct |
| Reading the addressees as "the light of the world" that replaces the Father as source fails, because commanded shining ends in men glorifying the Father in heaven. | speculative | MAT.5:14, MAT.5:16 | The tempting over-read treats world-light as a self-grounding source, but MAT.5:16 routes seen works to the Father's glory and so blocks conflation. |
