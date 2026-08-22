---
schemaId: loc.lens-readout.v1
pericopeId: JHN.1:35-JHN.1:51
citation: "John 1:35–51"
bookCode: JHN
chapterIds: [JHN.1]
historicalArc:
  genre: "Gospel narrative of successive meetings over two days in which disciples follow, find, and name Jesus, ending in a spoken promise of greater seeing"
  actors: "John, two of John's disciples (one named Andrew), Jesus, Simon (Peter), Philip, Nathanael"
  sequence: "The next day John stands with two disciples; he looks at Jesus walking and says Behold the Lamb of God; the two hear him and follow Jesus; Jesus turns and asks what they seek; they call him Rabbi, translated Teacher, and ask where he is staying; he says Come and see; they come, see, and remain with him that day, about the tenth hour; Andrew, one of the two, first finds his brother Simon and says they have found the Messiah, translated the Christ; Andrew brings Simon to Jesus; Jesus looks at him and says he is Simon son of Jonah and shall be called Cephas, translated A Stone; the following day Jesus wants to go to Galilee, finds Philip, and says Follow Me; Philip is from Bethsaida, the city of Andrew and Peter; Philip finds Nathanael and says they have found the one Moses in the law and the prophets wrote, Jesus of Nazareth, the son of Joseph; Nathanael asks whether anything good can come out of Nazareth; Philip says Come and see; Jesus sees Nathanael coming and says he is an Israelite indeed in whom is no deceit; Nathanael asks how Jesus knows him; Jesus says that before Philip called him, when he was under the fig tree, he saw him; Nathanael answers that Jesus is Rabbi, the Son of God, and the King of Israel; Jesus asks whether he believes because of the fig-tree saying and tells him he will see greater things; Jesus says hereafter he shall see heaven open and the angels of God ascending and descending upon the Son of Man"
  norms: "John's identification Behold the Lamb of God; Jesus's questions What do you seek and do you believe; the invitations Come and see and Follow Me; remaining with him that day; in-text glosses Rabbi/Teacher, Messiah/Christ, Cephas/A Stone; Moses in the law and the prophets as the cited written standard; Jesus's naming of Simon as Cephas and of Nathanael as an Israelite without deceit; Nathanael's titles Son of God and King of Israel; the promised seeing of heaven open and angels upon the Son of Man"
  ending: "The span closes on Jesus's promise that Nathanael will see greater things than the fig-tree knowledge: heaven open, and angels of God ascending and descending upon the Son of Man; that seeing is not shown as already happening"
moves:
  - id: M1
    description: "Jesus questions two followers about what they seek and has them come, see, and remain at his staying place that day"
    operator: test
    roles:
      formBearer: "the two disciples"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "the question What do you seek, answered by coming to see where he stays"
    discriminators:
      telos: "they come and see where he is staying and remain with him that day"
      boundedness: "his staying place and that day (about the tenth hour)"
      trajectory: "ray"
      reference: "participation"
    witness: "JHN.1:38-JHN.1:39"
  - id: M2
    description: "Andrew finds Simon, announces the Messiah, and brings him to Jesus, who names him Cephas"
    operator: bound-contain
    roles:
      formBearer: "Simon"
      formServer: "Andrew"
      formDissolver: "none named"
      law: "You shall be called Cephas, translated A Stone"
    discriminators:
      telos: "Simon is brought to Jesus and shall be called Cephas"
      boundedness: "the given name Cephas, translated A Stone"
      trajectory: "ray"
      reference: "participation"
    witness: "JHN.1:41-JHN.1:43"
  - id: M3
    description: "Jesus finds Philip and says Follow Me; Philip finds Nathanael from Moses and the prophets; Nathanael questions Nazareth; Philip answers Come and see"
    operator: test
    roles:
      formBearer: "Philip's identification of Jesus of Nazareth as the one Moses and the prophets wrote"
      formServer: "Philip"
      formDissolver: "none named"
      law: "Him of whom Moses in the law, and also the prophets, wrote"
    discriminators:
      telos: "Nathanael is told to come and see the one identified from the law and the prophets"
      boundedness: "Nazareth as the objected origin; Moses in the law and the prophets as the cited standard"
      trajectory: "ray"
      reference: "participation"
    witness: "JHN.1:43-JHN.1:47"
  - id: M4
    description: "Jesus names Nathanael an Israelite without deceit, cites the fig-tree seeing, receives Son of God and King of Israel, and promises greater seeing"
    operator: invert
    roles:
      formBearer: "Nathanael's estimate of Jesus"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "an Israelite indeed, in whom is no deceit"
    discriminators:
      telos: "Nathanael confesses Rabbi, Son of God, and King of Israel and is promised he will see greater things"
      boundedness: "the fig tree as the named place of prior seeing; hereafter for the greater things"
      trajectory: "undecided"
      reference: "participation"
    witness: "JHN.1:47-JHN.1:51"
philology:
  - term: "Rabbi"
    rootFamily: "JHN.1:39"
    grammaticalWork: ""
    translationGap: "none claimed"
    status: "attested"
  - term: "Messiah"
    rootFamily: "JHN.1:41"
    grammaticalWork: ""
    translationGap: "none claimed"
    status: "attested"
  - term: "Cephas"
    rootFamily: "JHN.1:43"
    grammaticalWork: ""
    translationGap: "none claimed"
    status: "attested"
  - term: "Come and see"
    rootFamily: "JHN.1:39"
    grammaticalWork: ""
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The tenth-hour notice and the place-names Bethsaida, Galilee, Nazareth, and the fig tree remain time and geography and never enter an operator is logged."
  counterevidence: "Jesus calls Nathanael an Israelite indeed with no deceit after the Nazareth slight, which prevents reading that slight as a dissolving attack."
  failedScalePort: "The heaven-open angels upon the Son of Man stay a future saying in this span and do not replay the meeting-and-finding relation at a second enacted scale."
  falsify: "The invert on Nathanael's confession would be withdrawn if he had not first asked whether anything good can come from Nazareth, or if he still refused the titles after the fig-tree word."
confidenceLedger:
  - id: c1
    claim: "John looks at Jesus walking and says, Behold the Lamb of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:36'}]
    inference: null
  - id: c2
    claim: "The two disciples hear John speak and follow Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:37'}]
    inference: null
  - id: c3
    claim: "Jesus turns, sees them following, and asks, What do you seek?"
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:38'}]
    inference: null
  - id: c4
    claim: "They call him Rabbi, translated Teacher, ask where he is staying, hear Come and see, come and see, and remain with him that day."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:39'}]
    inference: null
  - id: c5
    claim: "Andrew finds his brother Simon, says We have found the Messiah, translated the Christ, and brings him to Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:41'}, {grade: OSB, ref: 'JHN.1:42'}]
    inference: null
  - id: c6
    claim: "Jesus says Simon the son of Jonah shall be called Cephas, translated A Stone."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:43'}]
    inference: null
  - id: c7
    claim: "The following day Jesus finds Philip and says, Follow Me."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:43'}]
    inference: null
  - id: c8
    claim: "Philip finds Nathanael and says they have found the one Moses in the law and the prophets wrote, Jesus of Nazareth, the son of Joseph."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:45'}]
    inference: null
  - id: c9
    claim: "Nathanael asks, Can anything good come out of Nazareth?"
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:46'}]
    inference: null
  - id: c10
    claim: "Philip says to Nathanael, Come and see."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:47'}]
    inference: null
  - id: c11
    claim: "Jesus says of Nathanael, Behold, an Israelite indeed, in whom is no deceit!"
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:47'}]
    inference: null
  - id: c12
    claim: "Jesus says that before Philip called him, when he was under the fig tree, he saw him."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:49'}]
    inference: null
  - id: c13
    claim: "Nathanael answers, Rabbi, You are the Son of God! You are the King of Israel!"
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:49'}]
    inference: null
  - id: c14
    claim: "Jesus says he will see greater things, and that hereafter he shall see heaven open and the angels of God ascending and descending upon the Son of Man."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:50'}, {grade: OSB, ref: 'JHN.1:51'}]
    inference: null
  - id: c16
    claim: "Nathanael's confession reverses the value he had placed on Nazareth."
    rating: derived
    evidence: [{grade: OSB, ref: 'JHN.1:46'}, {grade: OSB, ref: 'JHN.1:45'}, {grade: OSB, ref: 'JHN.1:49'}]
    inference: "The same speaker who asked whether anything good can come from Nazareth then, after the fig-tree word, calls that Nazarene Son of God and King of Israel."
  - id: c17
    claim: "Reading the angels ascending and descending upon the Son of Man as an enacted descend-return of Jesus fails, because the saying is promised hereafter and this span never shows him entering a lower state and coming back."
    rating: speculative
    evidence: [{grade: OSB, ref: 'JHN.1:51'}]
    inference: "Ascending and descending names future seeing of angels upon the Son of Man, not a completed descent and return of the same form in these verses."
textDefects:
  - ref: JHN.1:45
    kind: mash
    note: "wrote-Jesus glues the citation clause to the name without a following space"
projection:
  status: approved
  note: "John looks at Jesus walking and says, Behold the Lamb of God (John 1:36). The two disciples hear John speak and follow Jesus (John 1:37). Jesus turns, sees them following, and asks, What do you seek? (John 1:38). They call him Rabbi, translated Teacher, ask where he is staying, hear Come and see, come and see, and remain with him that day (John 1:39). Andrew finds his brother Simon, says We have found the Messiah, translated the Christ, and brings him to Jesus (John 1:41–42). Jesus says Simon the son of Jonah shall be called Cephas, translated A Stone (John 1:43)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c16]
  threadIds: [invert]
  threadClaims:
    invert: [c16]
---

# John 1:35–51 — Symbolic Lens

**Span:** JHN.1:35–JHN.1:51  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of successive meetings over two days in which disciples follow, find, and name Jesus, ending in a spoken promise of greater seeing

**Actors and stated stakes:** John, two of John's disciples (one named Andrew), Jesus, Simon (Peter), Philip, Nathanael

**Narrative or argumentative sequence:**

1. The next day John stands with two disciples.
2. he looks at Jesus walking and says Behold the Lamb of God.
3. the two hear him and follow Jesus.
4. Jesus turns and asks what they seek.
5. they call him Rabbi, translated Teacher, and ask where he is staying.
6. he says Come and see.
7. they come, see, and remain with him that day, about the tenth hour.
8. Andrew, one of the two, first finds his brother Simon and says they have found the Messiah, translated the Christ.
9. Andrew brings Simon to Jesus.
10. Jesus looks at him and says he is Simon son of Jonah and shall be called Cephas, translated A Stone.
11. the following day Jesus wants to go to Galilee, finds Philip, and says Follow Me.
12. Philip is from Bethsaida, the city of Andrew and Peter.
13. Philip finds Nathanael and says they have found the one Moses in the law and the prophets wrote, Jesus of Nazareth, the son of Joseph.
14. Nathanael asks whether anything good can come out of Nazareth.
15. Philip says Come and see.
16. Jesus sees Nathanael coming and says he is an Israelite indeed in whom is no deceit.
17. Nathanael asks how Jesus knows him.
18. Jesus says that before Philip called him, when he was under the fig tree, he saw him.
19. Nathanael answers that Jesus is Rabbi, the Son of God, and the King of Israel.
20. Jesus asks whether he believes because of the fig-tree saying and tells him he will see greater things.
21. Jesus says hereafter he shall see heaven open and the angels of God ascending and descending upon the Son of Man.

**Explicit norms and causes:** John's identification Behold the Lamb of God; Jesus's questions What do you seek and do you believe; the invitations Come and see and Follow Me; remaining with him that day; in-text glosses Rabbi/Teacher, Messiah/Christ, Cephas/A Stone; Moses in the law and the prophets as the cited written standard; Jesus's naming of Simon as Cephas and of Nathanael as an Israelite without deceit; Nathanael's titles Son of God and King of Israel; the promised seeing of heaven open and angels upon the Son of Man

**Ending or unresolved state:** The span closes on Jesus's promise that Nathanael will see greater things than the fig-tree knowledge: heaven open, and angels of God ascending and descending upon the Son of Man; that seeing is not shown as already happening

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Jesus questions two followers about what they seek and has them come, see, and remain at his staying place that day | test; law = the question What do you seek, answered by coming to see where he stays | telos: they come and see where he is staying and remain with him that day; boundedness: his staying place and that day (about the tenth hour); trajectory: ray; reference: participation | JHN.1:38-JHN.1:39 |
| Andrew finds Simon, announces the Messiah, and brings him to Jesus, who names him Cephas | bound / contain; law = You shall be called Cephas, translated A Stone | telos: Simon is brought to Jesus and shall be called Cephas; boundedness: the given name Cephas, translated A Stone; trajectory: ray; reference: participation | JHN.1:41-JHN.1:43 |
| Jesus finds Philip and says Follow Me; Philip finds Nathanael from Moses and the prophets; Nathanael questions Nazareth; Philip answers Come and see | test; law = Him of whom Moses in the law, and also the prophets, wrote | telos: Nathanael is told to come and see the one identified from the law and the prophets; boundedness: Nazareth as the objected origin; Moses in the law and the prophets as the cited standard; trajectory: ray; reference: participation | JHN.1:43-JHN.1:47 |
| Jesus names Nathanael an Israelite without deceit, cites the fig-tree seeing, receives Son of God and King of Israel, and promises greater seeing | invert; law = an Israelite indeed, in whom is no deceit | telos: Nathanael confesses Rabbi, Son of God, and King of Israel and is promised he will see greater things; boundedness: the fig tree as the named place of prior seeing; hereafter for the greater things; trajectory: undecided; reference: participation | JHN.1:47-JHN.1:51 |

## Philology notes

- **Term or formula:** Rabbi.
- **Root-family or textual relation:** .
- **Grammatical work performed:** .
- **Translation gap and verification status:** none claimed; attested.

- **Term or formula:** Messiah.
- **Root-family or textual relation:** .
- **Grammatical work performed:** .
- **Translation gap and verification status:** none claimed; attested.

- **Term or formula:** Cephas.
- **Root-family or textual relation:** .
- **Grammatical work performed:** .
- **Translation gap and verification status:** none claimed; attested.

- **Term or formula:** Come and see.
- **Root-family or textual relation:** .
- **Grammatical work performed:** .
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The tenth-hour notice and the place-names Bethsaida, Galilee, Nazareth, and the fig tree remain time and geography and never enter an operator is logged.
- **Counterevidence or residue:** Jesus calls Nathanael an Israelite indeed with no deceit after the Nazareth slight, which prevents reading that slight as a dissolving attack.
- **Failed scale port:** The heaven-open angels upon the Son of Man stay a future saying in this span and do not replay the meeting-and-finding relation at a second enacted scale.
- **What would falsify or revise the reading:** The invert on Nathanael's confession would be withdrawn if he had not first asked whether anything good can come from Nazareth, or if he still refused the titles after the fig-tree word.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| John looks at Jesus walking and says, Behold the Lamb of God. | attested | JHN.1:36 | Direct |
| The two disciples hear John speak and follow Jesus. | attested | JHN.1:37 | Direct |
| Jesus turns, sees them following, and asks, What do you seek? | attested | JHN.1:38 | Direct |
| They call him Rabbi, translated Teacher, ask where he is staying, hear Come and see, come and see, and remain with him that day. | attested | JHN.1:39 | Direct |
| Andrew finds his brother Simon, says We have found the Messiah, translated the Christ, and brings him to Jesus. | attested | JHN.1:41, JHN.1:42 | Direct |
| Jesus says Simon the son of Jonah shall be called Cephas, translated A Stone. | attested | JHN.1:43 | Direct |
| The following day Jesus finds Philip and says, Follow Me. | attested | JHN.1:43 | Direct |
| Philip finds Nathanael and says they have found the one Moses in the law and the prophets wrote, Jesus of Nazareth, the son of Joseph. | attested | JHN.1:45 | Direct |
| Nathanael asks, Can anything good come out of Nazareth? | attested | JHN.1:46 | Direct |
| Philip says to Nathanael, Come and see. | attested | JHN.1:47 | Direct |
| Jesus says of Nathanael, Behold, an Israelite indeed, in whom is no deceit! | attested | JHN.1:47 | Direct |
| Jesus says that before Philip called him, when he was under the fig tree, he saw him. | attested | JHN.1:49 | Direct |
| Nathanael answers, Rabbi, You are the Son of God! You are the King of Israel! | attested | JHN.1:49 | Direct |
| Jesus says he will see greater things, and that hereafter he shall see heaven open and the angels of God ascending and descending upon the Son of Man. | attested | JHN.1:50, JHN.1:51 | Direct |
| Nathanael's confession reverses the value he had placed on Nazareth. | derived | JHN.1:46, JHN.1:45, JHN.1:49 | The same speaker who asked whether anything good can come from Nazareth then, after the fig-tree word, calls that Nazarene Son of God and King of Israel. |
| Reading the angels ascending and descending upon the Son of Man as an enacted descend-return of Jesus fails, because the saying is promised hereafter and this span never shows him entering a lower state and coming back. | speculative | JHN.1:51 | Ascending and descending names future seeing of angels upon the Son of Man, not a completed descent and return of the same form in these verses. |
