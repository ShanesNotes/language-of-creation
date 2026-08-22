---
schemaId: loc.lens-readout.v1
pericopeId: LUK.10:16-LUK.10:21
citation: "Luke 10:16–21"
bookCode: LUK
chapterIds: [LUK.10]
historicalArc:
  genre: "Gospel address and return-report: a hearing-and-rejection saying, the seventy’s joyful report, Jesus’ reply, and His thanksgiving to the Father"
  actors: "Jesus, the seventy, demons, Satan, serpents and scorpions, the enemy, spirits, Him who sent Jesus, the Father, the wise and prudent, babes"
  sequence: "Jesus says that the one who hears the addressees hears Him, the one who rejects them rejects Him, and the one who rejects Him rejects the One who sent Him; the seventy then return with joy and tell the Lord that even the demons are subject to them in His name; He answers that He saw Satan fall like lightning from heaven; He gives them authority to trample on serpents and scorpions and over all the power of the enemy, and says nothing shall by any means hurt them; He tells them not to rejoice that the spirits are subject to them, but to rejoice that their names are written in heaven; in that hour He rejoices in the Spirit and thanks the Father, Lord of heaven and earth, that He has hidden these things from the wise and prudent and revealed them to babes, for so it seemed good in the Father’s sight"
  norms: "Hearing the addressees is hearing Jesus; rejecting them is rejecting Him and the One who sent Him; authority over the enemy is given by Jesus; they must not rejoice in the spirits being subject to them, but rejoice that their names are written in heaven; hiding these things from the wise and prudent and revealing them to babes seemed good in the Father’s sight"
  ending: "The span closes with Jesus thanking the Father that this hiding and revealing seemed good in His sight; it does not show the seventy’s reply to the joy-redirect, what “these things” are apart from the speech, or any later outcome of Satan’s fall"
moves:
  - id: M1
    description: "Jesus chains hearing and rejecting the addressees to hearing and rejecting Himself and the One who sent Him"
    operator: bound-contain
    roles:
      formBearer: "Jesus and the One who sent Him, as the source hearing the addressees either reaches or refuses"
      formServer: "the addressees as those who may be heard"
      formDissolver: "none named"
      law: "he who hears you hears Me; he who rejects you rejects Me; he who rejects Me rejects Him who sent Me"
    discriminators:
      telos: "hearing the addressees reaches Jesus and the Sender; rejecting them rejects that source"
      boundedness: "the sending-chain you / Me / Him who sent Me"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.10:16"
  - id: M2
    description: "Jesus says He saw Satan fall like lightning from heaven"
    operator: descend-return
    roles:
      formBearer: "Satan"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided"
      boundedness: "heaven as the place named in the fall; the time of the seeing relative to the return is unstated"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.10:18"
  - id: M3
    description: "Jesus gives the addressees authority to trample on serpents and scorpions and over all the power of the enemy, and says nothing shall hurt them"
    operator: bound-contain
    roles:
      formBearer: "the addressees who receive the authority"
      formServer: "Jesus who gives it"
      formDissolver: "none named"
      law: "authority to trample on serpents and scorpions and over all the power of the enemy; nothing shall by any means hurt you"
    discriminators:
      telos: "they are set over the enemy’s power and are not to be hurt"
      boundedness: "the gift “I give you,” named over serpents, scorpions, and all the power of the enemy"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.10:19"
  - id: M4
    description: "Jesus forbids rejoicing that the spirits are subject to them and commands rejoicing that their names are written in heaven"
    operator: bound-contain
    roles:
      formBearer: "the addressees whose names are written in heaven"
      formServer: "Jesus who limits the object of their joy"
      formDissolver: "none named"
      law: "do not rejoice in this, that the spirits are subject to you, but rather rejoice because your names are written in heaven"
    discriminators:
      telos: "their joy is to rest on names written in heaven rather than on spirits being subject"
      boundedness: "the command nevertheless not to rejoice in this but rather in the heavenly writing"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.10:20"
  - id: M5
    description: "Jesus thanks the Father for hiding these things from the wise and prudent and revealing them to babes"
    operator: invert
    roles:
      formBearer: "these things as what is hidden or revealed"
      formServer: "the Father who reveals them to babes"
      formDissolver: "none named"
      law: "You have hidden these things from the wise and prudent and revealed them to babes; so it seemed good in Your sight"
    discriminators:
      telos: "the hiding and revealing seemed good in the Father’s sight; Jesus thanks Him"
      boundedness: "in that hour; in the Father’s sight; the Father named Lord of heaven and earth"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.10:21"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Where the seventy had gone, and what “these things” names apart from this speech, remains unshown in the span."
  counterevidence: "The seventy’s report that demons are subject in His name stands as spoken fact before joy is redirected, so subjection of spirits is not denied."
  failedScalePort: "Falling from heaven and having names written in heaven share the word heaven without showing the same relation at two scales."
  falsify: "A because linking their victory to Satan’s fall, or praise of rejoicing in spirits being subject as the Father’s revealed good, would revise the causal restraint and the joy-limit."
confidenceLedger:
  - id: c1
    claim: "He who hears the addressees hears Jesus, he who rejects them rejects Him, and he who rejects Him rejects Him who sent Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:16'}]
    inference: null
  - id: c2
    claim: "The seventy returned with joy, saying that even the demons are subject to them in the Lord’s name."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:17'}]
    inference: null
  - id: c3
    claim: "Jesus said He saw Satan fall like lightning from heaven."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:18'}]
    inference: null
  - id: c4
    claim: "Jesus gives them authority to trample on serpents and scorpions and over all the power of the enemy, and says nothing shall by any means hurt them."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:19'}]
    inference: null
  - id: c5
    claim: "Jesus tells them not to rejoice that the spirits are subject to them, but to rejoice because their names are written in heaven."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:20'}]
    inference: null
  - id: c6
    claim: "In that hour Jesus rejoiced in the Spirit and thanked the Father, Lord of heaven and earth, that He hid these things from the wise and prudent and revealed them to babes, for so it seemed good in His sight."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.10:21'}]
    inference: null
  - id: c8
    claim: "Hiding these things from the wise and prudent while revealing them to babes reverses who receives them."
    rating: derived
    evidence: [{grade: OSB, ref: 'LUK.10:21'}]
    inference: "The paired verbs hide-from-wise and reveal-to-babes invert the expected knowers, and Jesus thanks the Father that this seemed good in His sight."
  - id: c9
    claim: "This span does not show the seventy’s subjection of demons as the cause of Satan’s fall from heaven."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.10:17'}, {grade: OSB, ref: 'LUK.10:18'}]
    inference: "Jesus answers their report with I saw, not with a because that makes their mission the fall’s cause."
textDefects:
  []
projection:
  status: approved
  note: "He who hears the seventy hears Him, and he who rejects them rejects Him who sent Him (Luke 10:16). The seventy returned with joy: even the demons were subject in His name (Luke 10:17). He said He saw Satan fall like lightning from heaven, and gave them authority over the enemy's power (Luke 10:18–19). They are not to rejoice that the spirits are subject, but that their names are written in heaven (Luke 10:20). He thanked the Father for hiding these things from the wise and prudent and revealing them to babes (Luke 10:21)."
  claimIds: [c1, c2, c3, c4, c5, c6, c8]
  threadIds: [invert]
  threadClaims:
    invert: [c8]
---

# Luke 10:16–21 — Symbolic Lens

**Span:** LUK.10:16–LUK.10:21  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel address and return-report: a hearing-and-rejection saying, the seventy’s joyful report, Jesus’ reply, and His thanksgiving to the Father

**Actors and stated stakes:** Jesus, the seventy, demons, Satan, serpents and scorpions, the enemy, spirits, Him who sent Jesus, the Father, the wise and prudent, babes

**Narrative or argumentative sequence:**

1. Jesus says that the one who hears the addressees hears Him, the one who rejects them rejects Him, and the one who rejects Him rejects the One who sent Him.
2. the seventy then return with joy and tell the Lord that even the demons are subject to them in His name.
3. He answers that He saw Satan fall like lightning from heaven.
4. He gives them authority to trample on serpents and scorpions and over all the power of the enemy, and says nothing shall by any means hurt them.
5. He tells them not to rejoice that the spirits are subject to them, but to rejoice that their names are written in heaven.
6. in that hour He rejoices in the Spirit and thanks the Father, Lord of heaven and earth, that He has hidden these things from the wise and prudent and revealed them to babes, for so it seemed good in the Father’s sight.

**Explicit norms and causes:** Hearing the addressees is hearing Jesus; rejecting them is rejecting Him and the One who sent Him; authority over the enemy is given by Jesus; they must not rejoice in the spirits being subject to them, but rejoice that their names are written in heaven; hiding these things from the wise and prudent and revealing them to babes seemed good in the Father’s sight

**Ending or unresolved state:** The span closes with Jesus thanking the Father that this hiding and revealing seemed good in His sight; it does not show the seventy’s reply to the joy-redirect, what “these things” are apart from the speech, or any later outcome of Satan’s fall

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Jesus chains hearing and rejecting the addressees to hearing and rejecting Himself and the One who sent Him | bound / contain; law = he who hears you hears Me; he who rejects you rejects Me; he who rejects Me rejects Him who sent Me | telos: hearing the addressees reaches Jesus and the Sender; rejecting them rejects that source; boundedness: the sending-chain you / Me / Him who sent Me; trajectory: undecided; reference: participation | LUK.10:16 |
| Jesus says He saw Satan fall like lightning from heaven | descend / return; law = none named | telos: undecided; boundedness: heaven as the place named in the fall; the time of the seeing relative to the return is unstated; trajectory: ray; reference: undecided | LUK.10:18 |
| Jesus gives the addressees authority to trample on serpents and scorpions and over all the power of the enemy, and says nothing shall hurt them | bound / contain; law = authority to trample on serpents and scorpions and over all the power of the enemy; nothing shall by any means hurt you | telos: they are set over the enemy’s power and are not to be hurt; boundedness: the gift “I give you,” named over serpents, scorpions, and all the power of the enemy; trajectory: undecided; reference: participation | LUK.10:19 |
| Jesus forbids rejoicing that the spirits are subject to them and commands rejoicing that their names are written in heaven | bound / contain; law = do not rejoice in this, that the spirits are subject to you, but rather rejoice because your names are written in heaven | telos: their joy is to rest on names written in heaven rather than on spirits being subject; boundedness: the command nevertheless not to rejoice in this but rather in the heavenly writing; trajectory: undecided; reference: participation | LUK.10:20 |
| Jesus thanks the Father for hiding these things from the wise and prudent and revealing them to babes | invert; law = You have hidden these things from the wise and prudent and revealed them to babes; so it seemed good in Your sight | telos: the hiding and revealing seemed good in the Father’s sight; Jesus thanks Him; boundedness: in that hour; in the Father’s sight; the Father named Lord of heaven and earth; trajectory: undecided; reference: undecided | LUK.10:21 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Where the seventy had gone, and what “these things” names apart from this speech, remains unshown in the span.
- **Counterevidence or residue:** The seventy’s report that demons are subject in His name stands as spoken fact before joy is redirected, so subjection of spirits is not denied.
- **Failed scale port:** Falling from heaven and having names written in heaven share the word heaven without showing the same relation at two scales.
- **What would falsify or revise the reading:** A because linking their victory to Satan’s fall, or praise of rejoicing in spirits being subject as the Father’s revealed good, would revise the causal restraint and the joy-limit.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He who hears the addressees hears Jesus, he who rejects them rejects Him, and he who rejects Him rejects Him who sent Him. | attested | LUK.10:16 | Direct |
| The seventy returned with joy, saying that even the demons are subject to them in the Lord’s name. | attested | LUK.10:17 | Direct |
| Jesus said He saw Satan fall like lightning from heaven. | attested | LUK.10:18 | Direct |
| Jesus gives them authority to trample on serpents and scorpions and over all the power of the enemy, and says nothing shall by any means hurt them. | attested | LUK.10:19 | Direct |
| Jesus tells them not to rejoice that the spirits are subject to them, but to rejoice because their names are written in heaven. | attested | LUK.10:20 | Direct |
| In that hour Jesus rejoiced in the Spirit and thanked the Father, Lord of heaven and earth, that He hid these things from the wise and prudent and revealed them to babes, for so it seemed good in His sight. | attested | LUK.10:21 | Direct |
| Hiding these things from the wise and prudent while revealing them to babes reverses who receives them. | derived | LUK.10:21 | The paired verbs hide-from-wise and reveal-to-babes invert the expected knowers, and Jesus thanks the Father that this seemed good in His sight. |
| This span does not show the seventy’s subjection of demons as the cause of Satan’s fall from heaven. | speculative | LUK.10:17, LUK.10:18 | Jesus answers their report with I saw, not with a because that makes their mission the fall’s cause. |
