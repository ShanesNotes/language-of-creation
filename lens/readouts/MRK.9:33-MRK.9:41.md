---
schemaId: loc.lens-readout.v1
pericopeId: MRK.9:33-MRK.9:41
citation: "Mark 9:33–41"
bookCode: MRK
chapterIds: [MRK.9]
historicalArc:
  genre: "Gospel narrative: a house questioning at Capernaum, a teaching on being first, a child set among the twelve, and a reported ban on an outsider"
  actors: "Jesus, the twelve, John, a little child, an unnamed person who casts out demons in Jesus' name (reported, not on stage), Him who sent Me"
  sequence: "He came to Capernaum and in the house asked what they disputed among themselves on the road; they kept silent, for on the road they had disputed who would be the greatest; He sat down, called the twelve, and said if anyone desires to be first he shall be last of all and servant of all; He took a little child, set him in the midst of them, took him in His arms, and said whoever receives one of these little children in My name receives Me, and whoever receives Me receives not Me but Him who sent Me; John said they saw someone who does not follow them casting out demons in His name and forbade him because he does not follow them; Jesus said do not forbid him, for no one who works a miracle in My name can soon afterward speak evil of Me; he who is not against us is on our side; whoever gives you a cup of water to drink in My name, because you belong to Christ, will by no means lose his reward"
  norms: "If anyone desires to be first, he shall be last of all and servant of all; receiving one of these little children in My name is receiving Me, and receiving Me is receiving Him who sent Me; do not forbid one who works a miracle in My name; he who is not against us is on our side; a cup of water given in My name because you belong to Christ will by no means lose its reward"
  ending: "The span closes on Jesus' assurance that the cup given in His name will not lose its reward; the twelve's reply and the outsider's later conduct are not shown"
moves:
  - id: M1
    description: "asks what they disputed on the road; they keep silent about who would be the greatest"
    operator: test
    roles:
      formBearer: "the twelve, whose dispute about being greatest is at issue"
      formServer: "Jesus who asks in the house"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "the question is to bring into the open what they disputed among themselves on the road"
      boundedness: "the house at Capernaum; the question is limited to the road dispute"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.9:33-MRK.9:34"
  - id: M2
    description: "sits, calls the twelve, and makes the one who desires to be first last of all and servant of all"
    operator: invert
    roles:
      formBearer: "anyone who desires to be first"
      formServer: "Jesus who sits, calls the twelve, and speaks"
      formDissolver: "none named"
      law: "If anyone desires to be first, he shall be last of all and servant of all"
    discriminators:
      telos: "desired firstness is to consist in being last of all and servant of all"
      boundedness: "spoken to the twelve after He sat down and called them"
      trajectory: "undecided"
      reference: "participation: desired firstness is kept only as last of all and servant of all, not as a rival rank"
    witness: "MRK.9:35"
  - id: M3
    description: "sets a little child in their midst, takes him in His arms, and says receiving the child in His name is receiving Him and Him who sent Him"
    operator: bound-contain
    roles:
      formBearer: "one of these little children"
      formServer: "Jesus who sets, holds, and names the reception"
      formDissolver: "none named"
      law: "Whoever receives one of these little children in My name receives Me; and whoever receives Me, receives not Me but Him who sent Me"
    discriminators:
      telos: "receiving the child in His name is receiving Him and the Sender"
      boundedness: "in My name; in the midst of them; in His arms"
      trajectory: "undecided"
      reference: "participation: the child, Me, and Him who sent Me stay distinct while one reception is the next"
    witness: "MRK.9:36-MRK.9:37"
  - id: M4
    description: "John reports they forbade someone who casts out demons in His name because he does not follow them"
    operator: transgress
    roles:
      formBearer: "the unnamed person working in His name"
      formServer: "none named"
      formDissolver: "John and those who forbade him because he does not follow us"
      law: "they treat follow us as the ground of the ban against work in Your name"
    discriminators:
      telos: "their stated end is that he does not follow us, not the work done in the name"
      boundedness: "follow us is the limit they apply; it is not the limit Jesus then keeps"
      trajectory: "undecided"
      reference: "conflation: following us is treated as the same as the right to work in Your name"
    witness: "MRK.9:38"
  - id: M5
    description: "tells them not to forbid him and keeps miracle-work and a cup of water inside His name"
    operator: bound-contain
    roles:
      formBearer: "the one who works a miracle in His name, and those who belong to Christ"
      formServer: "Jesus who forbids the forbidding"
      formDissolver: "none named"
      law: "Do not forbid him; no one who works a miracle in My name can soon afterward speak evil of Me; he who is not against us is on our side; a cup of water in My name because you belong to Christ will by no means lose its reward"
    discriminators:
      telos: "the name-worker is not to be forbidden, and the cup given in the name is not to lose its reward"
      boundedness: "in My name; soon afterward; because you belong to Christ"
      trajectory: "undecided"
      reference: "participation: work in the name and a cup in the name share His side without requiring that the giver follow us"
    witness: "MRK.9:39-MRK.9:41"
philology:
  - term: "in My name / in Your name"
    rootFamily: "repeated English formula at MRK.9:37, MRK.9:38, MRK.9:39, MRK.9:41"
    grammaticalWork: "the name is the stated condition of receiving the child, of the outsider's miracle, and of the cup of water"
    translationGap: "the underlying name-word is not verified beyond this stored English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show the twelve answering Him, obeying the ban-reversal, or any later speech of the outsider."
  counterevidence: "The child is taken in His arms as a living person, so the first/last invert does not exhaust the holding, and the ban is already done when John reports it."
  failedScalePort: "The span does not carry the name-bounded child and the name-bounded cup onto a second scale such as a city or a nation."
  falsify: "The invert of desired firstness would fail if last of all and servant of all were only a second rank left standing beside the greatest, and the transgress reading of the ban would be revised if Jesus had kept follow us as His own test of the name."
confidenceLedger:
  - id: c1
    claim: "When He was in the house in Capernaum He asked them what they disputed among themselves on the road."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:33'}]
    inference: null
  - id: c2
    claim: "They kept silent, for on the road they had disputed among themselves who would be the greatest."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:34'}]
    inference: null
  - id: c3
    claim: "He sat down, called the twelve, and said if anyone desires to be first, he shall be last of all and servant of all."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:35'}]
    inference: null
  - id: c4
    claim: "He took a little child, set him in the midst of them, and when He had taken him in His arms He spoke to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:36'}]
    inference: null
  - id: c5
    claim: "Whoever receives one of these little children in My name receives Me; and whoever receives Me, receives not Me but Him who sent Me."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:37'}]
    inference: null
  - id: c6
    claim: "John said they saw someone who does not follow them casting out demons in His name, and they forbade him because he does not follow them."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:38'}]
    inference: null
  - id: c7
    claim: "Jesus said do not forbid him, for no one who works a miracle in My name can soon afterward speak evil of Me."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:39'}]
    inference: null
  - id: c8
    claim: "He who is not against us is on our side."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:40'}]
    inference: null
  - id: c9
    claim: "Whoever gives you a cup of water to drink in My name, because you belong to Christ, will by no means lose his reward."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:41'}]
    inference: null
textDefects:
  - ref: MRK.9:33
    kind: study-note leak
    note: "heading The Way of Discipleship is prefixed to the verse before Then He came to Capernaum"
  - ref: MRK.9:36
    kind: split
    note: "stored English reads took little child with the article before little dropped"
projection:
  status: approved
  note: "In the house in Capernaum He asked what they disputed on the road (Mark 9:33). They kept silent, for they had disputed who would be the greatest (Mark 9:34). He said, if anyone desires to be first, he shall be last of all and servant of all (Mark 9:35). He took a little child, set him in the midst, and took him in His arms (Mark 9:36). John said they forbade a man casting out demons in His name because he does not follow them; Jesus said, Do not forbid him; he who is not against us is on our side (Mark 9:38–40). Whoever gives you a cup of water in My name will not lose his reward (Mark 9:41)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: [invert]
  threadClaims:
    invert: [c3]
---

# Mark 9:33–41 — Symbolic Lens

**Span:** MRK.9:33–MRK.9:41  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative: a house questioning at Capernaum, a teaching on being first, a child set among the twelve, and a reported ban on an outsider

**Actors and stated stakes:** Jesus, the twelve, John, a little child, an unnamed person who casts out demons in Jesus' name (reported, not on stage), Him who sent Me

**Narrative or argumentative sequence:**

1. He came to Capernaum and in the house asked what they disputed among themselves on the road.
2. they kept silent, for on the road they had disputed who would be the greatest.
3. He sat down, called the twelve, and said if anyone desires to be first he shall be last of all and servant of all.
4. He took a little child, set him in the midst of them, took him in His arms, and said whoever receives one of these little children in My name receives Me, and whoever receives Me receives not Me but Him who sent Me.
5. John said they saw someone who does not follow them casting out demons in His name and forbade him because he does not follow them.
6. Jesus said do not forbid him, for no one who works a miracle in My name can soon afterward speak evil of Me.
7. he who is not against us is on our side.
8. whoever gives you a cup of water to drink in My name, because you belong to Christ, will by no means lose his reward.

**Explicit norms and causes:** If anyone desires to be first, he shall be last of all and servant of all; receiving one of these little children in My name is receiving Me, and receiving Me is receiving Him who sent Me; do not forbid one who works a miracle in My name; he who is not against us is on our side; a cup of water given in My name because you belong to Christ will by no means lose its reward

**Ending or unresolved state:** The span closes on Jesus' assurance that the cup given in His name will not lose its reward; the twelve's reply and the outsider's later conduct are not shown

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| asks what they disputed on the road; they keep silent about who would be the greatest | test; law = none named | telos: the question is to bring into the open what they disputed among themselves on the road; boundedness: the house at Capernaum; the question is limited to the road dispute; trajectory: undecided; reference: undecided | MRK.9:33-MRK.9:34 |
| sits, calls the twelve, and makes the one who desires to be first last of all and servant of all | invert; law = If anyone desires to be first, he shall be last of all and servant of all | telos: desired firstness is to consist in being last of all and servant of all; boundedness: spoken to the twelve after He sat down and called them; trajectory: undecided; reference: participation: desired firstness is kept only as last of all and servant of all, not as a rival rank | MRK.9:35 |
| sets a little child in their midst, takes him in His arms, and says receiving the child in His name is receiving Him and Him who sent Him | bound / contain; law = Whoever receives one of these little children in My name receives Me; and whoever receives Me, receives not Me but Him who sent Me | telos: receiving the child in His name is receiving Him and the Sender; boundedness: in My name; in the midst of them; in His arms; trajectory: undecided; reference: participation: the child, Me, and Him who sent Me stay distinct while one reception is the next | MRK.9:36-MRK.9:37 |
| John reports they forbade someone who casts out demons in His name because he does not follow them | transgress; law = they treat follow us as the ground of the ban against work in Your name | telos: their stated end is that he does not follow us, not the work done in the name; boundedness: follow us is the limit they apply; it is not the limit Jesus then keeps; trajectory: undecided; reference: conflation: following us is treated as the same as the right to work in Your name | MRK.9:38 |
| tells them not to forbid him and keeps miracle-work and a cup of water inside His name | bound / contain; law = Do not forbid him; no one who works a miracle in My name can soon afterward speak evil of Me; he who is not against us is on our side; a cup of water in My name because you belong to Christ will by no means lose its reward | telos: the name-worker is not to be forbidden, and the cup given in the name is not to lose its reward; boundedness: in My name; soon afterward; because you belong to Christ; trajectory: undecided; reference: participation: work in the name and a cup in the name share His side without requiring that the giver follow us | MRK.9:39-MRK.9:41 |

## Philology notes

- **Term or formula:** in My name / in Your name.
- **Root-family or textual relation:** repeated English formula at MRK.9:37, MRK.9:38, MRK.9:39, MRK.9:41.
- **Grammatical work performed:** the name is the stated condition of receiving the child, of the outsider's miracle, and of the cup of water.
- **Translation gap and verification status:** the underlying name-word is not verified beyond this stored English; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not show the twelve answering Him, obeying the ban-reversal, or any later speech of the outsider.
- **Counterevidence or residue:** The child is taken in His arms as a living person, so the first/last invert does not exhaust the holding, and the ban is already done when John reports it.
- **Failed scale port:** The span does not carry the name-bounded child and the name-bounded cup onto a second scale such as a city or a nation.
- **What would falsify or revise the reading:** The invert of desired firstness would fail if last of all and servant of all were only a second rank left standing beside the greatest, and the transgress reading of the ban would be revised if Jesus had kept follow us as His own test of the name.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When He was in the house in Capernaum He asked them what they disputed among themselves on the road. | attested | MRK.9:33 | Direct |
| They kept silent, for on the road they had disputed among themselves who would be the greatest. | attested | MRK.9:34 | Direct |
| He sat down, called the twelve, and said if anyone desires to be first, he shall be last of all and servant of all. | attested | MRK.9:35 | Direct |
| He took a little child, set him in the midst of them, and when He had taken him in His arms He spoke to them. | attested | MRK.9:36 | Direct |
| Whoever receives one of these little children in My name receives Me; and whoever receives Me, receives not Me but Him who sent Me. | attested | MRK.9:37 | Direct |
| John said they saw someone who does not follow them casting out demons in His name, and they forbade him because he does not follow them. | attested | MRK.9:38 | Direct |
| Jesus said do not forbid him, for no one who works a miracle in My name can soon afterward speak evil of Me. | attested | MRK.9:39 | Direct |
| He who is not against us is on our side. | attested | MRK.9:40 | Direct |
| Whoever gives you a cup of water to drink in My name, because you belong to Christ, will by no means lose his reward. | attested | MRK.9:41 | Direct |
