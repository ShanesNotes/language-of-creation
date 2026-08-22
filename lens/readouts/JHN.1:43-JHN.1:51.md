---
schemaId: loc.lens-readout.v1
pericopeId: JHN.1:43-JHN.1:51
citation: "John 1:43–51"
bookCode: JHN
chapterIds: [JHN.1]
historicalArc:
  genre: "Gospel narrative of naming, finding, and recognition as Jesus turns toward Galilee and Philip brings Nathanael."
  actors: "Jesus, Simon the son of Jonah (called Cephas), Philip, Nathanael, Andrew and Peter (named as city-mates, not acting), Moses and the prophets (cited as writers), angels of God (promised, not seen)"
  sequence: "Jesus looks at him and says he is Simon the son of Jonah and shall be called Cephas, which is translated A Stone; the following day Jesus wanted to go to Galilee, found Philip, and said Follow Me; Philip was from Bethsaida, the city of Andrew and Peter; Philip found Nathanael and said they have found Him of whom Moses in the law and also the prophets wrote, Jesus of Nazareth, the son of Joseph; Nathanael asked whether anything good can come out of Nazareth; Philip said Come and see; Jesus saw Nathanael coming toward Him and said he is an Israelite indeed in whom is no deceit; Nathanael asked how Jesus knows him; Jesus said that before Philip called him, when he was under the fig tree, He saw him; Nathanael answered Rabbi, You are the Son of God, You are the King of Israel; Jesus asked whether he believes because Jesus said he saw him under the fig tree, and said he will see greater things than these; Jesus said hereafter he shall see heaven open and the angels of God ascending and descending upon the Son of Man."
  norms: "Follow Me as a spoken command; Moses in the law and the prophets as the written standard for the one found; an Israelite indeed in whom is no deceit; belief tied to the fig-tree saying; promised greater sight of heaven open and angels upon the Son of Man."
  ending: "The span closes on Jesus's promise that hereafter Nathanael shall see heaven open and the angels of God ascending and descending upon the Son of Man; that seeing is not shown, and the Galilee journey Jesus wanted is not completed."
moves:
  - id: M1
    description: "Philip identifies Jesus of Nazareth, son of Joseph, as the one Moses and the prophets wrote of; Nathanael asks whether anything good can come out of Nazareth; Philip tells him to come and see."
    operator: test
    roles:
      formBearer: "Philip's claim that Jesus of Nazareth is the one written of"
      formServer: "Philip, inviting come and see"
      formDissolver: "none named"
      law: "Moses in the law and also the prophets; whether anything good can come out of Nazareth"
    discriminators:
      telos: "The question probes whether Nazareth can yield good; Philip's invitation serves seeing rather than a verbal defense."
      boundedness: "The challenge is bounded to Nazareth as origin; the reply is the local invitation Come and see."
      trajectory: "undecided"
      reference: "participation: Philip refers the found man to Moses and the prophets as distinct writers, without collapsing writer and subject"
    witness: "JHN.1:45-JHN.1:47"
  - id: M2
    description: "Jesus sees Nathanael coming, calls him an Israelite indeed in whom is no deceit, and when asked how he knows him, says he saw him under the fig tree before Philip called him."
    operator: test
    roles:
      formBearer: "Nathanael as Israelite indeed"
      formServer: "Jesus, disclosing by prior seeing"
      formDissolver: "none named"
      law: "an Israelite indeed, in whom is no deceit"
    discriminators:
      telos: "Jesus discloses Nathanael as without deceit and grounds that knowledge in a seeing already done under the fig tree."
      boundedness: "The seeing is placed under the fig tree and timed before Philip called you."
      trajectory: "undecided"
      reference: "participation: Jesus distinguishes his seeing from Philip's call rather than treating the call as the source of the knowledge"
    witness: "JHN.1:47-JHN.1:49"
  - id: M3
    description: "Nathanael answers that Jesus is Rabbi, the Son of God, and the King of Israel."
    operator: invert
    roles:
      formBearer: "Jesus as addressee of Nathanael's titles"
      formServer: "Nathanael, confessing"
      formDissolver: "none named"
      law: "You are the Son of God; You are the King of Israel"
    discriminators:
      telos: "Nathanael ascribes Rabbi, Son of God, and King of Israel to the man Philip had named from Nazareth."
      boundedness: "The confession is spoken to Jesus in this encounter; no later or public scene is shown."
      trajectory: "undecided"
      reference: "participation: Nathanael addresses Jesus as Rabbi while naming him, keeping speaker and addressee distinct"
    witness: "JHN.1:49"
  - id: M4
    description: "Jesus asks whether Nathanael believes because of the fig-tree saying and promises he will see heaven open and the angels of God ascending and descending upon the Son of Man."
    operator: test
    roles:
      formBearer: "Nathanael's belief measured against the fig-tree seeing"
      formServer: "Jesus, questioning and promising"
      formDissolver: "none named"
      law: "greater things than these; heaven open; angels of God upon the Son of Man"
    discriminators:
      telos: "Jesus tests whether the fig-tree saying is the ground of belief and promises greater sight rather than closing on that saying."
      boundedness: "The greater seeing is timed hereafter and located upon the Son of Man, with heaven open."
      trajectory: "undecided"
      reference: "participation: angels of God move upon the Son of Man while heaven remains the opened source, not collapsed into him"
    witness: "JHN.1:50-JHN.1:51"
philology:
  - term: "Cephas (which is translated, A Stone)"
    rootFamily: "JHN.1:43 in-text gloss"
    grammaticalWork: "The narrator translates the given name Cephas as A Stone inside the verse."
    translationGap: "The English supplies the gloss; no further source-language analysis is claimed."
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span is missing any introduction of the him Jesus looks at before naming him Simon, and the Galilee trip Jesus wanted remains unfinished."
  counterevidence: "Nathanael is coming toward Jesus after the Nazareth question, so that question does not stand as a final refusal, while the angels' ascending and descending remains a promised sight rather than an enacted return."
  failedScalePort: "The fig-tree seeing and the promised heaven-open seeing are both acts of sight but are not shown as the same relation at two scales in this span."
  falsify: "Completing the promised heaven-open seeing inside this span, or naming a source-place the angel traffic would copy, would revise the withheld descend-return and invert readings of the last saying."
confidenceLedger:
  - id: c1
    claim: "Jesus says Simon the son of Jonah shall be called Cephas, which is translated, A Stone."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:43'}]
    inference: null
  - id: c2
    claim: "The following day Jesus wanted to go to Galilee, found Philip, and said to him, Follow Me."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:43'}]
    inference: null
  - id: c3
    claim: "Philip found Nathanael and said they have found Him of whom Moses in the law, and also the prophets, wrote: Jesus of Nazareth, the son of Joseph."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:45'}]
    inference: null
  - id: c4
    claim: "Nathanael asked whether anything good can come out of Nazareth, and Philip said, Come and see."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:46'}, {grade: OSB, ref: 'JHN.1:47'}]
    inference: null
  - id: c5
    claim: "Jesus said of Nathanael, Behold, an Israelite indeed, in whom is no deceit."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:47'}]
    inference: null
  - id: c6
    claim: "Jesus said that before Philip called Nathanael, when he was under the fig tree, He saw him."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:49'}]
    inference: null
  - id: c7
    claim: "Nathanael answered, Rabbi, You are the Son of God! You are the King of Israel!"
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:49'}]
    inference: null
  - id: c8
    claim: "Jesus asked whether Nathanael believes because He said, I saw you under the fig tree, and said he will see greater things than these."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:50'}]
    inference: null
  - id: c9
    claim: "Jesus said hereafter he shall see heaven open, and the angels of God ascending and descending upon the Son of Man."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.1:51'}]
    inference: null
  - id: c10
    claim: "Nathanael's confession as Son of God and King of Israel reverses his question whether anything good can come out of Nazareth."
    rating: derived
    evidence: [{grade: OSB, ref: 'JHN.1:46'}, {grade: OSB, ref: 'JHN.1:45'}, {grade: OSB, ref: 'JHN.1:49'}]
    inference: "The same Nathanael who questioned good coming out of Nazareth then ascribes those titles to the man Philip had named Jesus of Nazareth."
  - id: c11
    claim: "Tagging the last saying as descend-return, or as invert of a named place onto the Son of Man, over-reads a promised future sight this span does not enact."
    rating: speculative
    evidence: [{grade: OSB, ref: 'JHN.1:51'}]
    inference: "Angels ascending and descending are spoken as what shall be seen hereafter; no lower state is entered and no source-place is named in-span to reverse."
textDefects:
  - ref: JHN.1:45
    kind: mash
    note: "wrote-Jesus glues the clause end to the name without spacing or punctuation."
projection:
  status: approved
  note: "Nathanael's confession as Son of God and King of Israel reverses his question whether anything good can come out of Nazareth. Jesus says Simon the son of Jonah shall be called Cephas, which is translated, A Stone (John 1:43). The following day Jesus wanted to go to Galilee, found Philip, and said to him, Follow Me (John 1:43). Philip found Nathanael and said they have found Him of whom Moses in the law, and also the prophets, wrote: Jesus of Nazareth, the son of Joseph (John 1:45). Jesus said of Nathanael, Behold, an Israelite indeed, in whom is no deceit (John 1:47)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: [invert]
  threadClaims:
    invert: [c10]
---

# John 1:43–51 — Symbolic Lens

**Span:** JHN.1:43–JHN.1:51  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of naming, finding, and recognition as Jesus turns toward Galilee and Philip brings Nathanael.

**Actors and stated stakes:** Jesus, Simon the son of Jonah (called Cephas), Philip, Nathanael, Andrew and Peter (named as city-mates, not acting), Moses and the prophets (cited as writers), angels of God (promised, not seen)

**Narrative or argumentative sequence:**

1. Jesus looks at him and says he is Simon the son of Jonah and shall be called Cephas, which is translated A Stone.
2. the following day Jesus wanted to go to Galilee, found Philip, and said Follow Me.
3. Philip was from Bethsaida, the city of Andrew and Peter.
4. Philip found Nathanael and said they have found Him of whom Moses in the law and also the prophets wrote, Jesus of Nazareth, the son of Joseph.
5. Nathanael asked whether anything good can come out of Nazareth.
6. Philip said Come and see.
7. Jesus saw Nathanael coming toward Him and said he is an Israelite indeed in whom is no deceit.
8. Nathanael asked how Jesus knows him.
9. Jesus said that before Philip called him, when he was under the fig tree, He saw him.
10. Nathanael answered Rabbi, You are the Son of God, You are the King of Israel.
11. Jesus asked whether he believes because Jesus said he saw him under the fig tree, and said he will see greater things than these.
12. Jesus said hereafter he shall see heaven open and the angels of God ascending and descending upon the Son of Man.

**Explicit norms and causes:** Follow Me as a spoken command; Moses in the law and the prophets as the written standard for the one found; an Israelite indeed in whom is no deceit; belief tied to the fig-tree saying; promised greater sight of heaven open and angels upon the Son of Man.

**Ending or unresolved state:** The span closes on Jesus's promise that hereafter Nathanael shall see heaven open and the angels of God ascending and descending upon the Son of Man; that seeing is not shown, and the Galilee journey Jesus wanted is not completed.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Philip identifies Jesus of Nazareth, son of Joseph, as the one Moses and the prophets wrote of; Nathanael asks whether anything good can come out of Nazareth; Philip tells him to come and see. | test; law = Moses in the law and also the prophets; whether anything good can come out of Nazareth | telos: The question probes whether Nazareth can yield good; Philip's invitation serves seeing rather than a verbal defense.; boundedness: The challenge is bounded to Nazareth as origin; the reply is the local invitation Come and see.; trajectory: undecided; reference: participation: Philip refers the found man to Moses and the prophets as distinct writers, without collapsing writer and subject | JHN.1:45-JHN.1:47 |
| Jesus sees Nathanael coming, calls him an Israelite indeed in whom is no deceit, and when asked how he knows him, says he saw him under the fig tree before Philip called him. | test; law = an Israelite indeed, in whom is no deceit | telos: Jesus discloses Nathanael as without deceit and grounds that knowledge in a seeing already done under the fig tree.; boundedness: The seeing is placed under the fig tree and timed before Philip called you.; trajectory: undecided; reference: participation: Jesus distinguishes his seeing from Philip's call rather than treating the call as the source of the knowledge | JHN.1:47-JHN.1:49 |
| Nathanael answers that Jesus is Rabbi, the Son of God, and the King of Israel. | invert; law = You are the Son of God; You are the King of Israel | telos: Nathanael ascribes Rabbi, Son of God, and King of Israel to the man Philip had named from Nazareth.; boundedness: The confession is spoken to Jesus in this encounter; no later or public scene is shown.; trajectory: undecided; reference: participation: Nathanael addresses Jesus as Rabbi while naming him, keeping speaker and addressee distinct | JHN.1:49 |
| Jesus asks whether Nathanael believes because of the fig-tree saying and promises he will see heaven open and the angels of God ascending and descending upon the Son of Man. | test; law = greater things than these; heaven open; angels of God upon the Son of Man | telos: Jesus tests whether the fig-tree saying is the ground of belief and promises greater sight rather than closing on that saying.; boundedness: The greater seeing is timed hereafter and located upon the Son of Man, with heaven open.; trajectory: undecided; reference: participation: angels of God move upon the Son of Man while heaven remains the opened source, not collapsed into him | JHN.1:50-JHN.1:51 |

## Philology notes

- **Term or formula:** Cephas (which is translated, A Stone).
- **Root-family or textual relation:** JHN.1:43 in-text gloss.
- **Grammatical work performed:** The narrator translates the given name Cephas as A Stone inside the verse..
- **Translation gap and verification status:** The English supplies the gloss; no further source-language analysis is claimed.; attested.


## Resistance log

- **Unexpressed detail or register:** The span is missing any introduction of the him Jesus looks at before naming him Simon, and the Galilee trip Jesus wanted remains unfinished.
- **Counterevidence or residue:** Nathanael is coming toward Jesus after the Nazareth question, so that question does not stand as a final refusal, while the angels' ascending and descending remains a promised sight rather than an enacted return.
- **Failed scale port:** The fig-tree seeing and the promised heaven-open seeing are both acts of sight but are not shown as the same relation at two scales in this span.
- **What would falsify or revise the reading:** Completing the promised heaven-open seeing inside this span, or naming a source-place the angel traffic would copy, would revise the withheld descend-return and invert readings of the last saying.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus says Simon the son of Jonah shall be called Cephas, which is translated, A Stone. | attested | JHN.1:43 | Direct |
| The following day Jesus wanted to go to Galilee, found Philip, and said to him, Follow Me. | attested | JHN.1:43 | Direct |
| Philip found Nathanael and said they have found Him of whom Moses in the law, and also the prophets, wrote: Jesus of Nazareth, the son of Joseph. | attested | JHN.1:45 | Direct |
| Nathanael asked whether anything good can come out of Nazareth, and Philip said, Come and see. | attested | JHN.1:46, JHN.1:47 | Direct |
| Jesus said of Nathanael, Behold, an Israelite indeed, in whom is no deceit. | attested | JHN.1:47 | Direct |
| Jesus said that before Philip called Nathanael, when he was under the fig tree, He saw him. | attested | JHN.1:49 | Direct |
| Nathanael answered, Rabbi, You are the Son of God! You are the King of Israel! | attested | JHN.1:49 | Direct |
| Jesus asked whether Nathanael believes because He said, I saw you under the fig tree, and said he will see greater things than these. | attested | JHN.1:50 | Direct |
| Jesus said hereafter he shall see heaven open, and the angels of God ascending and descending upon the Son of Man. | attested | JHN.1:51 | Direct |
| Nathanael's confession as Son of God and King of Israel reverses his question whether anything good can come out of Nazareth. | derived | JHN.1:46, JHN.1:45, JHN.1:49 | The same Nathanael who questioned good coming out of Nazareth then ascribes those titles to the man Philip had named Jesus of Nazareth. |
| Tagging the last saying as descend-return, or as invert of a named place onto the Son of Man, over-reads a promised future sight this span does not enact. | speculative | JHN.1:51 | Angels ascending and descending are spoken as what shall be seen hereafter; no lower state is entered and no source-place is named in-span to reverse. |
