---
schemaId: loc.lens-readout.v1
pericopeId: MAT.10:32-MAT.11:1
citation: "Matthew 10:32–11:1"
bookCode: MAT
chapterIds: [MAT.10, MAT.11]
historicalArc:
  genre: "Instructional discourse closing a command to the twelve, then a brief departure notice."
  actors: "Jesus, whoever confesses or denies him, men, the Father in heaven, a man and his father, a daughter and her mother, a daughter-in-law and her mother-in-law, son, household, the twelve disciples (you), a prophet, a righteous man, little ones, Him who sent Jesus"
  sequence: "Jesus pledges to confess before his Father in heaven whoever confesses him before men, and to deny whoever denies him before men; he tells hearers not to think he came to bring peace on earth, saying he did not come to bring peace but a sword; he says he has come to set a man against his father, a daughter against her mother, and a daughter-in-law against her mother-in-law, and that a man's enemies will be those of his own household; he says the one who loves father or mother more than him is not worthy of him, and the one who loves son or daughter more than him is not worthy of him; he says the one who does not take his cross and follow after him is not worthy of him; he says the one who finds his life will lose it, and the one who loses his life for his sake will find it; he says the one who receives the hearers receives him, and the one who receives him receives Him who sent him; he says the one who receives a prophet in the name of a prophet shall receive a prophet's reward, and likewise a righteous man; he says whoever gives one of these little ones only a cup of cold water in the name of a disciple shall by no means lose his reward; when he finished commanding his twelve disciples, he departed from there to teach and to preach in their cities"
  norms: "Confess him before men, matched by his confession before the Father; do not think he came to bring peace on earth; do not love father, mother, son, or daughter more than him; take one's cross and follow after him; lose one's life for his sake; receive the ones he addresses; give even a cup of cold water in the name of a disciple."
  ending: "The commanding of the twelve ends; Jesus leaves that place to teach and preach in their cities. Confession or denial before the Father is promised, not shown; household enmity is declared, not narrated as happening; no one in the span takes a cross or loses a life; rewards are promised, not given."
moves:
  - id: M1
    description: "Pledges to confess or deny before the Father whoever confesses or denies him before men"
    operator: bound-contain
    roles:
      formBearer: "Jesus, the one confessed or denied"
      formServer: "whoever confesses him before men"
      formDissolver: "whoever denies him before men"
      law: "Whoever confesses or denies him before men, he will confess or deny before his Father in heaven"
    discriminators:
      telos: "Jesus will confess before the Father whoever confesses him before men, and deny whoever denies him."
      boundedness: "place and audience: before men, before My Father who is in heaven"
      trajectory: "ray"
      reference: "participation"
    witness: "MAT.10:32-MAT.10:33"
  - id: M2
    description: "Denies that he came to bring peace on earth and names a sword that sets household members against one another"
    operator: invert
    roles:
      formBearer: "a man's household"
      formServer: "none named"
      formDissolver: "the sword of his coming"
      law: "I did not come to bring peace on earth but a sword"
    discriminators:
      telos: "He came to bring a sword and to set kin against kin, not peace on earth."
      boundedness: "place: on earth; household as the site of the split"
      trajectory: "ray"
      reference: "undecided"
    witness: "MAT.10:34-MAT.10:36"
  - id: M3
    description: "Ranks love of him above love of father, mother, son, or daughter, and requires taking one's cross and following"
    operator: bound-contain
    roles:
      formBearer: "the hearer whose worthiness of Jesus is at issue"
      formServer: "he who takes his cross and follows after Jesus"
      formDissolver: "love of father, mother, son, or daughter when it exceeds love of him"
      law: "He who loves father or mother more than Me, or son or daughter more than Me, or does not take his cross and follow after Me, is not worthy of Me"
    discriminators:
      telos: "Worthiness of Jesus requires loving him more than family and taking one's cross to follow him."
      boundedness: "command: not worthy of Me; the cross taken in following"
      trajectory: "ray"
      reference: "undecided"
    witness: "MAT.10:37-MAT.10:38"
  - id: M4
    description: "Reverses finding and losing life, conditioning the finding on losing life for his sake"
    operator: invert
    roles:
      formBearer: "one's life"
      formServer: "he who loses his life for My sake"
      formDissolver: "he who finds his life"
      law: "He who finds his life will lose it, and he who loses his life for My sake will find it"
    discriminators:
      telos: "Losing one's life for Jesus' sake is the path that finds it; finding it otherwise loses it."
      boundedness: "command: for My sake"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MAT.10:39"
  - id: M5
    description: "Identifies receiving the disciples with receiving him and the one who sent him, and ties named reception to corresponding reward"
    operator: bound-contain
    roles:
      formBearer: "the sent ones (you) whose reception is at issue"
      formServer: "whoever receives them, or gives a cup of cold water in the name of a disciple"
      formDissolver: "none named"
      law: "He who receives you receives Me, and he who receives Me receives Him who sent Me; reward according to the name in which one receives"
    discriminators:
      telos: "Receiving the sent ones receives Jesus and the sender; named reception yields corresponding reward, and even a cup of cold water will not lose its reward."
      boundedness: "office/name: in the name of a prophet, a righteous man, or a disciple"
      trajectory: "ray"
      reference: "participation"
    witness: "MAT.10:40-MAT.10:42"
philology:
  - term: "quoted household-opposition clauses"
    rootFamily: ""
    grammaticalWork: ""
    translationGap: "none claimed"
    status: "attested"
  - term: "in the name of"
    rootFamily: ""
    grammaticalWork: ""
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows the Father confessing or denying anyone, never names what a prophet's or righteous man's reward consists of, and never identifies the cities in which Jesus then teaches."
  counterevidence: "After the sword and household enmity, the same speech promises reception, named rewards, and a cup of cold water, so division is not the last relation the span enacts."
  failedScalePort: "Prophet, righteous man, and little one sit as parallel named cases of reception-and-reward, not as one relation proven at distinct household and heavenly scales."
  falsify: "A sentence in this span that showed Jesus bringing peace on earth without splitting households, or that left his act before the Father unmatched to confession before men, would revise the invert and the confession-binding reads."
confidenceLedger:
  - id: c1
    claim: "Jesus will confess before his Father in heaven whoever confesses him before men, and will deny before his Father whoever denies him before men."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:32'}, {grade: OSB, ref: 'MAT.10:33'}]
    inference: null
  - id: c2
    claim: "Jesus tells hearers not to think he came to bring peace on earth; he did not come to bring peace but a sword."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:34'}]
    inference: null
  - id: c3
    claim: "Jesus says he has come to set a man against his father, a daughter against her mother, and a daughter-in-law against her mother-in-law, and that a man's enemies will be those of his own household."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:35'}, {grade: OSB, ref: 'MAT.10:36'}]
    inference: null
  - id: c4
    claim: "Whoever loves father or mother more than Jesus, or son or daughter more than Jesus, is not worthy of him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:37'}]
    inference: null
  - id: c5
    claim: "Whoever does not take his cross and follow after Jesus is not worthy of him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:38'}]
    inference: null
  - id: c6
    claim: "He who finds his life will lose it, and he who loses his life for Jesus' sake will find it."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:39'}]
    inference: null
  - id: c7
    claim: "He who receives the addressed disciples receives Jesus, and he who receives Jesus receives Him who sent Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:40'}]
    inference: null
  - id: c8
    claim: "He who receives a prophet in the name of a prophet shall receive a prophet's reward, and he who receives a righteous man in the name of a righteous man shall receive a righteous man's reward."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:41'}]
    inference: null
  - id: c9
    claim: "Whoever gives one of these little ones only a cup of cold water in the name of a disciple shall by no means lose his reward."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.10:42'}]
    inference: null
  - id: c10
    claim: "When Jesus finished commanding his twelve disciples, he departed from there to teach and to preach in their cities."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.11:1'}]
    inference: null
  - id: c12
    claim: "Reading 'He who receives you receives Me' as identity-collapse of disciples with Jesus fails, because the span still distinguishes prophet, righteous man, disciple, Jesus, and Him who sent Me, and assigns reward by name."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.10:40'}, {grade: OSB, ref: 'MAT.10:41'}]
    inference: "The tempting over-read treats the reception chain as conflation; the named offices and 'Him who sent Me' keep the chain as participation, so the collapse is not earned."
textDefects:
  []
projection:
  status: approved
  note: "He who finds his life will lose it, and he who loses his life for Jesus' sake will find it. Jesus will confess before his Father in heaven whoever confesses him before men, and will deny before his Father whoever denies him before men (Matthew 10:32–33). Jesus tells hearers not to think he came to bring peace on earth; he did not come to bring peace but a sword (Matthew 10:34). Jesus says he has come to set a man against his father, a daughter against her mother, and a daughter-in-law against her mother-in-law, and that a man's enemies will be those of his own household (Matthew 10:35–36)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [invert]
  threadClaims:
    invert: [c6]
---

# Matthew 10:32–11:1 — Symbolic Lens

**Span:** MAT.10:32–MAT.11:1  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Instructional discourse closing a command to the twelve, then a brief departure notice.

**Actors and stated stakes:** Jesus, whoever confesses or denies him, men, the Father in heaven, a man and his father, a daughter and her mother, a daughter-in-law and her mother-in-law, son, household, the twelve disciples (you), a prophet, a righteous man, little ones, Him who sent Jesus

**Narrative or argumentative sequence:**

1. Jesus pledges to confess before his Father in heaven whoever confesses him before men, and to deny whoever denies him before men.
2. he tells hearers not to think he came to bring peace on earth, saying he did not come to bring peace but a sword.
3. he says he has come to set a man against his father, a daughter against her mother, and a daughter-in-law against her mother-in-law, and that a man's enemies will be those of his own household.
4. he says the one who loves father or mother more than him is not worthy of him, and the one who loves son or daughter more than him is not worthy of him.
5. he says the one who does not take his cross and follow after him is not worthy of him.
6. he says the one who finds his life will lose it, and the one who loses his life for his sake will find it.
7. he says the one who receives the hearers receives him, and the one who receives him receives Him who sent him.
8. he says the one who receives a prophet in the name of a prophet shall receive a prophet's reward, and likewise a righteous man.
9. he says whoever gives one of these little ones only a cup of cold water in the name of a disciple shall by no means lose his reward.
10. when he finished commanding his twelve disciples, he departed from there to teach and to preach in their cities.

**Explicit norms and causes:** Confess him before men, matched by his confession before the Father; do not think he came to bring peace on earth; do not love father, mother, son, or daughter more than him; take one's cross and follow after him; lose one's life for his sake; receive the ones he addresses; give even a cup of cold water in the name of a disciple.

**Ending or unresolved state:** The commanding of the twelve ends; Jesus leaves that place to teach and preach in their cities. Confession or denial before the Father is promised, not shown; household enmity is declared, not narrated as happening; no one in the span takes a cross or loses a life; rewards are promised, not given.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Pledges to confess or deny before the Father whoever confesses or denies him before men | bound / contain; law = Whoever confesses or denies him before men, he will confess or deny before his Father in heaven | telos: Jesus will confess before the Father whoever confesses him before men, and deny whoever denies him.; boundedness: place and audience: before men, before My Father who is in heaven; trajectory: ray; reference: participation | MAT.10:32-MAT.10:33 |
| Denies that he came to bring peace on earth and names a sword that sets household members against one another | invert; law = I did not come to bring peace on earth but a sword | telos: He came to bring a sword and to set kin against kin, not peace on earth.; boundedness: place: on earth; household as the site of the split; trajectory: ray; reference: undecided | MAT.10:34-MAT.10:36 |
| Ranks love of him above love of father, mother, son, or daughter, and requires taking one's cross and following | bound / contain; law = He who loves father or mother more than Me, or son or daughter more than Me, or does not take his cross and follow after Me, is not worthy of Me | telos: Worthiness of Jesus requires loving him more than family and taking one's cross to follow him.; boundedness: command: not worthy of Me; the cross taken in following; trajectory: ray; reference: undecided | MAT.10:37-MAT.10:38 |
| Reverses finding and losing life, conditioning the finding on losing life for his sake | invert; law = He who finds his life will lose it, and he who loses his life for My sake will find it | telos: Losing one's life for Jesus' sake is the path that finds it; finding it otherwise loses it.; boundedness: command: for My sake; trajectory: undecided; reference: undecided | MAT.10:39 |
| Identifies receiving the disciples with receiving him and the one who sent him, and ties named reception to corresponding reward | bound / contain; law = He who receives you receives Me, and he who receives Me receives Him who sent Me; reward according to the name in which one receives | telos: Receiving the sent ones receives Jesus and the sender; named reception yields corresponding reward, and even a cup of cold water will not lose its reward.; boundedness: office/name: in the name of a prophet, a righteous man, or a disciple; trajectory: ray; reference: participation | MAT.10:40-MAT.10:42 |

## Philology notes

- **Term or formula:** quoted household-opposition clauses.
- **Root-family or textual relation:** .
- **Grammatical work performed:** .
- **Translation gap and verification status:** none claimed; attested.

- **Term or formula:** in the name of.
- **Root-family or textual relation:** .
- **Grammatical work performed:** .
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The span never shows the Father confessing or denying anyone, never names what a prophet's or righteous man's reward consists of, and never identifies the cities in which Jesus then teaches.
- **Counterevidence or residue:** After the sword and household enmity, the same speech promises reception, named rewards, and a cup of cold water, so division is not the last relation the span enacts.
- **Failed scale port:** Prophet, righteous man, and little one sit as parallel named cases of reception-and-reward, not as one relation proven at distinct household and heavenly scales.
- **What would falsify or revise the reading:** A sentence in this span that showed Jesus bringing peace on earth without splitting households, or that left his act before the Father unmatched to confession before men, would revise the invert and the confession-binding reads.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus will confess before his Father in heaven whoever confesses him before men, and will deny before his Father whoever denies him before men. | attested | MAT.10:32, MAT.10:33 | Direct |
| Jesus tells hearers not to think he came to bring peace on earth; he did not come to bring peace but a sword. | attested | MAT.10:34 | Direct |
| Jesus says he has come to set a man against his father, a daughter against her mother, and a daughter-in-law against her mother-in-law, and that a man's enemies will be those of his own household. | attested | MAT.10:35, MAT.10:36 | Direct |
| Whoever loves father or mother more than Jesus, or son or daughter more than Jesus, is not worthy of him. | attested | MAT.10:37 | Direct |
| Whoever does not take his cross and follow after Jesus is not worthy of him. | attested | MAT.10:38 | Direct |
| He who finds his life will lose it, and he who loses his life for Jesus' sake will find it. | attested | MAT.10:39 | Direct |
| He who receives the addressed disciples receives Jesus, and he who receives Jesus receives Him who sent Jesus. | attested | MAT.10:40 | Direct |
| He who receives a prophet in the name of a prophet shall receive a prophet's reward, and he who receives a righteous man in the name of a righteous man shall receive a righteous man's reward. | attested | MAT.10:41 | Direct |
| Whoever gives one of these little ones only a cup of cold water in the name of a disciple shall by no means lose his reward. | attested | MAT.10:42 | Direct |
| When Jesus finished commanding his twelve disciples, he departed from there to teach and to preach in their cities. | attested | MAT.11:1 | Direct |
| Reading 'He who receives you receives Me' as identity-collapse of disciples with Jesus fails, because the span still distinguishes prophet, righteous man, disciple, Jesus, and Him who sent Me, and assigns reward by name. | speculative | MAT.10:40, MAT.10:41 | The tempting over-read treats the reception chain as conflation; the named offices and 'Him who sent Me' keep the chain as participation, so the collapse is not earned. |
