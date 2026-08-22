---
schemaId: loc.lens-readout.v1
pericopeId: ACT.10:34-ACT.10:43
citation: "Acts 10:34–43"
bookCode: ACT
chapterIds: [ACT.10]
historicalArc:
  genre: "Spoken proclamation: Peter addresses hearers who already know the word proclaimed in Judea, stating God’s impartiality and reciting Jesus’ work, death, raising, and the promised remission of sins."
  actors: "Peter, God, whoever in every nation fears God and works righteousness, the children of Israel, Jesus Christ / Jesus of Nazareth, John, the devil, the speakers as witnesses, those who killed Jesus, witnesses chosen before by God, the people, the living and the dead, the prophets, whoever believes in Him"
  sequence: "Peter opens his mouth and says he perceives that God shows no partiality; he says that in every nation whoever fears God and works righteousness is accepted by Him; he names the word God sent to the children of Israel as preaching peace through Jesus Christ, who is Lord of all; he says that word was proclaimed throughout all Judea and began from Galilee after the baptism John preached; he recounts that God anointed Jesus of Nazareth with the Holy Spirit and with power, and that Jesus went about doing good and healing all who were oppressed by the devil, because God was with Him; he says the speakers are witnesses of what Jesus did in the land of the Jews and in Jerusalem, and that they killed Him by hanging on a tree; God raised Him on the third day and showed Him openly; this showing was not to all the people but to witnesses chosen beforehand, who ate and drank with Him after He arose from the dead; He commanded them to preach to the people and to testify that God ordained Him Judge of the living and the dead; Peter closes with the prophets’ witness that through His name whoever believes in Him will receive remission of sins"
  norms: "God shows no partiality; fearing Him and working righteousness is the stated standard of acceptance; Jesus is Lord of all; God anointed Jesus of Nazareth with the Holy Spirit and with power and was with Him; God raised Him; God chose the witnesses beforehand; He is ordained by God to be Judge of the living and the dead; through His name, whoever believes in Him receives remission of sins"
  ending: "The speech ends with the prophets’ witness that whoever believes in Him will receive remission of sins; it does not show any hearer’s reply or any later act."
moves:
  - id: M1
    description: "Peter announces that God shows no partiality and accepts, from every nation, whoever fears Him and works righteousness"
    operator: bound-contain
    roles:
      formBearer: "none named"
      formServer: "none named"
      formDissolver: "none named"
      law: "God shows no partiality; in every nation whoever fears Him and works righteousness is accepted by Him"
    discriminators:
      telos: "God accepts, from every nation, whoever fears Him and works righteousness"
      boundedness: "fear of God and working righteousness, not nation, mark who is accepted"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.10:34-ACT.10:35"
  - id: M2
    description: "Peter recites the word God sent to Israel as peace through Jesus Christ, Lord of all, proclaimed from Galilee through Judea after John’s baptism, and as God’s anointing of Jesus of Nazareth, who heals those the devil oppressed because God was with Him"
    operator: bound-contain
    roles:
      formBearer: "Jesus of Nazareth"
      formServer: "God, who anoints Jesus with the Holy Spirit and power and is with Him"
      formDissolver: "the devil, named as oppressor of those Jesus heals"
      law: "God sent the word to the children of Israel; Jesus Christ is Lord of all; God anointed Jesus with the Holy Spirit and with power; God was with Him"
    discriminators:
      telos: "preaching peace through Jesus Christ; doing good and healing all who were oppressed by the devil"
      boundedness: "the word is sent to Israel and proclaimed from Galilee through Judea after John’s baptism; Jesus acts as one God anointed and was with"
      trajectory: "ray: the word is sent and proclaimed through the land, and Jesus went about doing good and healing"
      reference: "participation: God anoints Jesus of Nazareth and is with Him, keeping sender and anointed distinct"
    witness: "ACT.10:36-ACT.10:38"
  - id: M3
    description: "The witnesses report that they killed Jesus by hanging on a tree, that God raised Him on the third day, and that chosen witnesses ate and drank with Him after He arose"
    operator: descend-return
    roles:
      formBearer: "Jesus, the same Him they killed and God raised"
      formServer: "God, who raised Him, showed Him, and chose the witnesses beforehand"
      formDissolver: "they who killed Him by hanging on a tree"
      law: "God raised Him on the third day; God showed Him not to all the people but to witnesses chosen before by God"
    discriminators:
      telos: "God raises the killed one and shows Him to witnesses chosen beforehand"
      boundedness: "the third day; shown not to all the people but to witnesses chosen before by God; eating and drinking after He arose"
      trajectory: "loop: the same Him is killed, raised, and later eats and drinks with the chosen witnesses"
      reference: "participation: chosen witnesses eat and drink with Him after He arose and are not identified as Him"
    witness: "ACT.10:39-ACT.10:41"
  - id: M4
    description: "Jesus commands the witnesses to preach that God ordained Him Judge of the living and the dead, and the prophets witness that whoever believes in Him receives remission of sins through His name"
    operator: bound-contain
    roles:
      formBearer: "Jesus, ordained Judge of the living and the dead"
      formServer: "the commanded witnesses, and the prophets who witness to Him"
      formDissolver: "none named"
      law: "He is ordained by God to be Judge of the living and the dead; through His name, whoever believes in Him will receive remission of sins"
    discriminators:
      telos: "preach and testify the ordained Judge; through His name, whoever believes in Him receives remission of sins"
      boundedness: "the command to preach to the people; the office of Judge of the living and the dead; remission through His name"
      trajectory: "undecided"
      reference: "participation: the prophets witness to Him, and remission is through His name"
    witness: "ACT.10:42-ACT.10:43"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the hearers or show whether they receive the promised remission of sins."
  counterevidence: "Peter still says God sent the word to the children of Israel and that it was proclaimed throughout Judea from Galilee, so the impartiality sentence does not erase that particular sending."
  failedScalePort: "Acceptance from every nation, the Galilee-to-Judea proclamation, table-fellowship after the raising, and judging the living and the dead sit beside one another without the span restating one shared relation at two scales."
  falsify: "A wording that made acceptance depend on nation, or that omitted God raising the one they killed on a tree, would revise the impartiality sentence and the death-and-raising sequence."
confidenceLedger:
  - id: c1
    claim: "Peter opens his mouth and says that God shows no partiality."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:34'}]
    inference: null
  - id: c2
    claim: "In every nation, whoever fears God and works righteousness is accepted by Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:35'}]
    inference: null
  - id: c3
    claim: "God sent the word to the children of Israel, preaching peace through Jesus Christ, who is Lord of all."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:36'}]
    inference: null
  - id: c4
    claim: "That word was proclaimed throughout all Judea and began from Galilee after the baptism which John preached."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:37'}]
    inference: null
  - id: c5
    claim: "God anointed Jesus of Nazareth with the Holy Spirit and with power; He went about doing good and healing all who were oppressed by the devil, for God was with Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:38'}]
    inference: null
  - id: c6
    claim: "The speakers are witnesses of what He did in the land of the Jews and in Jerusalem, and they killed Him by hanging on a tree."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:39'}]
    inference: null
  - id: c7
    claim: "God raised Him on the third day and showed Him openly, not to all the people but to witnesses chosen before by God, who ate and drank with Him after He arose from the dead."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:40'}, {grade: OSB, ref: 'ACT.10:41'}]
    inference: null
  - id: c8
    claim: "He commanded them to preach to the people and to testify that it is He who was ordained by God to be Judge of the living and the dead."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:42'}]
    inference: null
  - id: c9
    claim: "All the prophets witness that, through His name, whoever believes in Him will receive remission of sins."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.10:43'}]
    inference: null
textDefects:
  - ref: ACT.10:36
    kind: mash
    note: "hyphen glues a clause boundary in Christ-He and a trailing all-"
projection:
  status: approved
  note: "Peter opens his mouth and says that God shows no partiality (Acts 10:34). In every nation, whoever fears God and works righteousness is accepted by Him (Acts 10:35). God sent the word to the children of Israel, preaching peace through Jesus Christ, who is Lord of all (Acts 10:36). That word was proclaimed throughout all Judea and began from Galilee after the baptism which John preached (Acts 10:37). God anointed Jesus of Nazareth with the Holy Spirit and with power; He went about doing good and healing all who were oppressed by the devil, for God was with Him (Acts 10:38)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Acts 10:34–43 — Symbolic Lens

**Span:** ACT.10:34–ACT.10:43  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Spoken proclamation: Peter addresses hearers who already know the word proclaimed in Judea, stating God’s impartiality and reciting Jesus’ work, death, raising, and the promised remission of sins.

**Actors and stated stakes:** Peter, God, whoever in every nation fears God and works righteousness, the children of Israel, Jesus Christ / Jesus of Nazareth, John, the devil, the speakers as witnesses, those who killed Jesus, witnesses chosen before by God, the people, the living and the dead, the prophets, whoever believes in Him

**Narrative or argumentative sequence:**

1. Peter opens his mouth and says he perceives that God shows no partiality.
2. he says that in every nation whoever fears God and works righteousness is accepted by Him.
3. he names the word God sent to the children of Israel as preaching peace through Jesus Christ, who is Lord of all.
4. he says that word was proclaimed throughout all Judea and began from Galilee after the baptism John preached.
5. he recounts that God anointed Jesus of Nazareth with the Holy Spirit and with power, and that Jesus went about doing good and healing all who were oppressed by the devil, because God was with Him.
6. he says the speakers are witnesses of what Jesus did in the land of the Jews and in Jerusalem, and that they killed Him by hanging on a tree.
7. God raised Him on the third day and showed Him openly.
8. this showing was not to all the people but to witnesses chosen beforehand, who ate and drank with Him after He arose from the dead.
9. He commanded them to preach to the people and to testify that God ordained Him Judge of the living and the dead.
10. Peter closes with the prophets’ witness that through His name whoever believes in Him will receive remission of sins.

**Explicit norms and causes:** God shows no partiality; fearing Him and working righteousness is the stated standard of acceptance; Jesus is Lord of all; God anointed Jesus of Nazareth with the Holy Spirit and with power and was with Him; God raised Him; God chose the witnesses beforehand; He is ordained by God to be Judge of the living and the dead; through His name, whoever believes in Him receives remission of sins

**Ending or unresolved state:** The speech ends with the prophets’ witness that whoever believes in Him will receive remission of sins; it does not show any hearer’s reply or any later act.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Peter announces that God shows no partiality and accepts, from every nation, whoever fears Him and works righteousness | bound / contain; law = God shows no partiality; in every nation whoever fears Him and works righteousness is accepted by Him | telos: God accepts, from every nation, whoever fears Him and works righteousness; boundedness: fear of God and working righteousness, not nation, mark who is accepted; trajectory: undecided; reference: undecided | ACT.10:34-ACT.10:35 |
| Peter recites the word God sent to Israel as peace through Jesus Christ, Lord of all, proclaimed from Galilee through Judea after John’s baptism, and as God’s anointing of Jesus of Nazareth, who heals those the devil oppressed because God was with Him | bound / contain; law = God sent the word to the children of Israel; Jesus Christ is Lord of all; God anointed Jesus with the Holy Spirit and with power; God was with Him | telos: preaching peace through Jesus Christ; doing good and healing all who were oppressed by the devil; boundedness: the word is sent to Israel and proclaimed from Galilee through Judea after John’s baptism; Jesus acts as one God anointed and was with; trajectory: ray: the word is sent and proclaimed through the land, and Jesus went about doing good and healing; reference: participation: God anoints Jesus of Nazareth and is with Him, keeping sender and anointed distinct | ACT.10:36-ACT.10:38 |
| The witnesses report that they killed Jesus by hanging on a tree, that God raised Him on the third day, and that chosen witnesses ate and drank with Him after He arose | descend / return; law = God raised Him on the third day; God showed Him not to all the people but to witnesses chosen before by God | telos: God raises the killed one and shows Him to witnesses chosen beforehand; boundedness: the third day; shown not to all the people but to witnesses chosen before by God; eating and drinking after He arose; trajectory: loop: the same Him is killed, raised, and later eats and drinks with the chosen witnesses; reference: participation: chosen witnesses eat and drink with Him after He arose and are not identified as Him | ACT.10:39-ACT.10:41 |
| Jesus commands the witnesses to preach that God ordained Him Judge of the living and the dead, and the prophets witness that whoever believes in Him receives remission of sins through His name | bound / contain; law = He is ordained by God to be Judge of the living and the dead; through His name, whoever believes in Him will receive remission of sins | telos: preach and testify the ordained Judge; through His name, whoever believes in Him receives remission of sins; boundedness: the command to preach to the people; the office of Judge of the living and the dead; remission through His name; trajectory: undecided; reference: participation: the prophets witness to Him, and remission is through His name | ACT.10:42-ACT.10:43 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name the hearers or show whether they receive the promised remission of sins.
- **Counterevidence or residue:** Peter still says God sent the word to the children of Israel and that it was proclaimed throughout Judea from Galilee, so the impartiality sentence does not erase that particular sending.
- **Failed scale port:** Acceptance from every nation, the Galilee-to-Judea proclamation, table-fellowship after the raising, and judging the living and the dead sit beside one another without the span restating one shared relation at two scales.
- **What would falsify or revise the reading:** A wording that made acceptance depend on nation, or that omitted God raising the one they killed on a tree, would revise the impartiality sentence and the death-and-raising sequence.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Peter opens his mouth and says that God shows no partiality. | attested | ACT.10:34 | Direct |
| In every nation, whoever fears God and works righteousness is accepted by Him. | attested | ACT.10:35 | Direct |
| God sent the word to the children of Israel, preaching peace through Jesus Christ, who is Lord of all. | attested | ACT.10:36 | Direct |
| That word was proclaimed throughout all Judea and began from Galilee after the baptism which John preached. | attested | ACT.10:37 | Direct |
| God anointed Jesus of Nazareth with the Holy Spirit and with power; He went about doing good and healing all who were oppressed by the devil, for God was with Him. | attested | ACT.10:38 | Direct |
| The speakers are witnesses of what He did in the land of the Jews and in Jerusalem, and they killed Him by hanging on a tree. | attested | ACT.10:39 | Direct |
| God raised Him on the third day and showed Him openly, not to all the people but to witnesses chosen before by God, who ate and drank with Him after He arose from the dead. | attested | ACT.10:40, ACT.10:41 | Direct |
| He commanded them to preach to the people and to testify that it is He who was ordained by God to be Judge of the living and the dead. | attested | ACT.10:42 | Direct |
| All the prophets witness that, through His name, whoever believes in Him will receive remission of sins. | attested | ACT.10:43 | Direct |
