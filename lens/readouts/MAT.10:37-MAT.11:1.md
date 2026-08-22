---
schemaId: loc.lens-readout.v1
pericopeId: MAT.10:37-MAT.11:1
citation: "Matthew 10:37–11:1"
bookCode: MAT
chapterIds: [MAT.10, MAT.11]
historicalArc:
  genre: "Closing instruction in a charge to the twelve, then a narrative notice of departure"
  actors: "Jesus, His twelve disciples, hearers who love family or take a cross, those who receive the addressees, a prophet, a righteous man, little ones, a disciple, Him who sent Jesus"
  sequence: "Jesus says that anyone who loves father or mother more than Him is not worthy of Him, and likewise anyone who loves son or daughter more than Him; He says that anyone who does not take his cross and follow after Him is not worthy of Him; He says that one who finds his life will lose it, and one who loses his life for His sake will find it; He says that one who receives the addressees receives Him, and one who receives Him receives the one who sent Him; He says that receiving a prophet in a prophet's name brings a prophet's reward, and receiving a righteous man in a righteous man's name brings a righteous man's reward; He says that giving one of these little ones only a cup of cold water in a disciple's name will by no means lose its reward; when He finished commanding the twelve, He left that place to teach and preach in their cities"
  norms: "Worthiness of Jesus requires loving Him more than father, mother, son, or daughter, and taking one's cross to follow after Him; finding one's life loses it, and losing one's life for His sake finds it; receiving the addressees is receiving Jesus and the one who sent Him; a prophet's reward, a righteous man's reward, and a disciple-named gift of cold water are the named standards of reception"
  ending: "Jesus finishes commanding the twelve and departs to teach and preach in their cities; the span does not show the disciples going out, anyone taking a cross or losing a life, or any reward being paid"
moves:
  - id: M1
    description: "Declares hearers unworthy of Him if they love father, mother, son, or daughter more than Him, or if they do not take their cross and follow after Him"
    operator: bound-contain
    roles:
      formBearer: "the hearer whose worthiness of Jesus is at issue"
      formServer: "none named"
      formDissolver: "none named"
      law: "loving father, mother, son, or daughter more than Jesus, or not taking one's cross and following after Him, makes one not worthy of Him"
    discriminators:
      telos: "to be worthy of Me"
      boundedness: "the command that love of Him outrank love of father, mother, son, or daughter, and that one take his cross and follow"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MAT.10:37-MAT.10:38"
  - id: M2
    description: "States that finding one's life loses it and losing one's life for His sake finds it"
    operator: invert
    roles:
      formBearer: "the hearer's life"
      formServer: "the one who loses his life for Jesus' sake"
      formDissolver: "none named"
      law: "he who finds his life will lose it, and he who loses his life for My sake will find it"
    discriminators:
      telos: "he who loses his life for My sake will find it"
      boundedness: "for My sake"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MAT.10:39"
  - id: M3
    description: "Chains reception of the addressees through Himself to the sender and attaches matching rewards to named reception, down to a cup of cold water"
    operator: bound-contain
    roles:
      formBearer: "the addressees, a prophet, a righteous man, and the little ones"
      formServer: "the one who receives them in the named capacity"
      formDissolver: "none named"
      law: "he who receives you receives Me, and he who receives Me receives Him who sent Me; reward matches the name of reception"
    discriminators:
      telos: "he shall by no means lose his reward"
      boundedness: "in the name of a prophet, a righteous man, or a disciple"
      trajectory: "undecided"
      reference: "participation (you, Me, and Him who sent Me remain distinct)"
    witness: "MAT.10:40-MAT.10:42"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows a disciple taking a cross, losing a life, receiving a prophet, or collecting a named reward."
  counterevidence: "The family sayings still name father, mother, son, and daughter as loves and only forbid loving them more than Jesus, which blocks reading kinship as abolished."
  failedScalePort: "The prophet, righteous man, and cup-of-water series stays inside one named-reception-and-reward relation and never opens a second scale."
  falsify: "An enacted taking of the cross or a paid reward inside this span would revise the reading that worthiness, life-exchange, and reception remain commanded and promised rather than performed."
confidenceLedger:
  - id: c1
    claim: "Jesus says that one who loves father or mother more than Him, or son or daughter more than Him, is not worthy of Him, and that one who does not take his cross and follow after Him is not worthy of Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:37'}, {grade: OSB, ref: 'MAT.10:38'}]
    inference: null
  - id: c2
    claim: "He says that one who finds his life will lose it, and one who loses his life for His sake will find it."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:39'}]
    inference: null
  - id: c3
    claim: "He says that one who receives the addressees receives Him, and one who receives Him receives the one who sent Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:40'}]
    inference: null
  - id: c4
    claim: "He says that one who receives a prophet in the name of a prophet shall receive a prophet's reward, and one who receives a righteous man in the name of a righteous man shall receive a righteous man's reward."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:41'}]
    inference: null
  - id: c5
    claim: "He says that whoever gives one of these little ones only a cup of cold water in the name of a disciple shall by no means lose his reward."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:42'}]
    inference: null
  - id: c6
    claim: "When Jesus finished commanding His twelve disciples, He departed from there to teach and to preach in their cities."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.11:1'}]
    inference: null
  - id: c8
    claim: "Reading take-his-cross as an already enacted descent into death over-reads the span, which only states a worthiness condition and then shows Jesus departing to teach and preach."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.10:38'}, {grade: OSB, ref: 'MAT.11:1'}]
    inference: "No one in these verses takes a cross, dies, or returns."
textDefects:
  []
projection:
  status: approved
  note: "Jesus says that one who loves father or mother more than Him, or son or daughter more than Him, is not worthy of Him, and that one who does not take his cross and follow after Him is not worthy of Him (Matthew 10:37–38). He says that one who finds his life will lose it, and one who loses his life for His sake will find it (Matthew 10:39). He says that one who receives the addressees receives Him, and one who receives Him receives the one who sent Him (Matthew 10:40)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [invert]
  threadClaims:
    invert: [c2]
---

# Matthew 10:37–11:1 — Symbolic Lens

**Span:** MAT.10:37–MAT.11:1  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Closing instruction in a charge to the twelve, then a narrative notice of departure

**Actors and stated stakes:** Jesus, His twelve disciples, hearers who love family or take a cross, those who receive the addressees, a prophet, a righteous man, little ones, a disciple, Him who sent Jesus

**Narrative or argumentative sequence:**

1. Jesus says that anyone who loves father or mother more than Him is not worthy of Him, and likewise anyone who loves son or daughter more than Him.
2. He says that anyone who does not take his cross and follow after Him is not worthy of Him.
3. He says that one who finds his life will lose it, and one who loses his life for His sake will find it.
4. He says that one who receives the addressees receives Him, and one who receives Him receives the one who sent Him.
5. He says that receiving a prophet in a prophet's name brings a prophet's reward, and receiving a righteous man in a righteous man's name brings a righteous man's reward.
6. He says that giving one of these little ones only a cup of cold water in a disciple's name will by no means lose its reward.
7. when He finished commanding the twelve, He left that place to teach and preach in their cities.

**Explicit norms and causes:** Worthiness of Jesus requires loving Him more than father, mother, son, or daughter, and taking one's cross to follow after Him; finding one's life loses it, and losing one's life for His sake finds it; receiving the addressees is receiving Jesus and the one who sent Him; a prophet's reward, a righteous man's reward, and a disciple-named gift of cold water are the named standards of reception

**Ending or unresolved state:** Jesus finishes commanding the twelve and departs to teach and preach in their cities; the span does not show the disciples going out, anyone taking a cross or losing a life, or any reward being paid

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Declares hearers unworthy of Him if they love father, mother, son, or daughter more than Him, or if they do not take their cross and follow after Him | bound / contain; law = loving father, mother, son, or daughter more than Jesus, or not taking one's cross and following after Him, makes one not worthy of Him | telos: to be worthy of Me; boundedness: the command that love of Him outrank love of father, mother, son, or daughter, and that one take his cross and follow; trajectory: undecided; reference: undecided | MAT.10:37-MAT.10:38 |
| States that finding one's life loses it and losing one's life for His sake finds it | invert; law = he who finds his life will lose it, and he who loses his life for My sake will find it | telos: he who loses his life for My sake will find it; boundedness: for My sake; trajectory: undecided; reference: undecided | MAT.10:39 |
| Chains reception of the addressees through Himself to the sender and attaches matching rewards to named reception, down to a cup of cold water | bound / contain; law = he who receives you receives Me, and he who receives Me receives Him who sent Me; reward matches the name of reception | telos: he shall by no means lose his reward; boundedness: in the name of a prophet, a righteous man, or a disciple; trajectory: undecided; reference: participation (you, Me, and Him who sent Me remain distinct) | MAT.10:40-MAT.10:42 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows a disciple taking a cross, losing a life, receiving a prophet, or collecting a named reward.
- **Counterevidence or residue:** The family sayings still name father, mother, son, and daughter as loves and only forbid loving them more than Jesus, which blocks reading kinship as abolished.
- **Failed scale port:** The prophet, righteous man, and cup-of-water series stays inside one named-reception-and-reward relation and never opens a second scale.
- **What would falsify or revise the reading:** An enacted taking of the cross or a paid reward inside this span would revise the reading that worthiness, life-exchange, and reception remain commanded and promised rather than performed.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus says that one who loves father or mother more than Him, or son or daughter more than Him, is not worthy of Him, and that one who does not take his cross and follow after Him is not worthy of Him. | attested | MAT.10:37, MAT.10:38 | Direct |
| He says that one who finds his life will lose it, and one who loses his life for His sake will find it. | attested | MAT.10:39 | Direct |
| He says that one who receives the addressees receives Him, and one who receives Him receives the one who sent Him. | attested | MAT.10:40 | Direct |
| He says that one who receives a prophet in the name of a prophet shall receive a prophet's reward, and one who receives a righteous man in the name of a righteous man shall receive a righteous man's reward. | attested | MAT.10:41 | Direct |
| He says that whoever gives one of these little ones only a cup of cold water in the name of a disciple shall by no means lose his reward. | attested | MAT.10:42 | Direct |
| When Jesus finished commanding His twelve disciples, He departed from there to teach and to preach in their cities. | attested | MAT.11:1 | Direct |
| Reading take-his-cross as an already enacted descent into death over-reads the span, which only states a worthiness condition and then shows Jesus departing to teach and preach. | speculative | MAT.10:38, MAT.11:1 | No one in these verses takes a cross, dies, or returns. |
