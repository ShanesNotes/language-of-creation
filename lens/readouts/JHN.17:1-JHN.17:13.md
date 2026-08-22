---
schemaId: loc.lens-readout.v1
pericopeId: JHN.17:1-JHN.17:13
citation: "John 17:1–13"
bookCode: JHN
chapterIds: [JHN.17]
historicalArc:
  genre: "Spoken prayer: Jesus addresses the Father after speaking other words, lifting His eyes to heaven."
  actors: "Jesus, the Father, the men given to Jesus out of the world, the world as what He does not pray for, the son of perdition"
  sequence: "Jesus lifted His eyes to heaven and told the Father the hour has come, asking Him to glorify the Son so the Son may also glorify the Father; He stated that the Father had given Him authority over all flesh, that He should give eternal life to as many as the Father had given Him; He said eternal life is that they may know the Father, the only true God, and Jesus Christ whom the Father sent; He said He had glorified the Father on the earth and finished the work given Him to do, and asked to be glorified together with the Father with the glory He had with the Father before the world was; He said He had manifested the Father's name to the men given Him out of the world, who were the Father's, were given to Him, and have kept the Father's word; they have known that all things given to Jesus are from the Father, because He gave them the words the Father gave Him, and they received them, knew He came forth from the Father, and believed the Father sent Him; He prayed for those given Him and not for the world, for they are the Father's, and said all His are the Father's and the Father's are His, and He is glorified in them; He said He is no longer in the world, they are in the world, and He comes to the Father, and asked the Holy Father to keep through His name those given Him, that they may be one as the Father and Son are; He said that while He was with them in the world He kept them in the Father's name, and none of them is lost except the son of perdition, that the Scripture might be fulfilled; He said He now comes to the Father and speaks these things in the world, that they may have His joy fulfilled in themselves."
  norms: "The Father is the only true God; Jesus is the one the Father sent; eternal life is knowing them; the given men have kept the Father's word and believed the sending; Jesus does not pray for the world but for those given Him; the Holy Father is asked to keep them through His name so they may be one as the Father and Son are; the son of perdition's loss is that the Scripture might be fulfilled."
  ending: "Jesus is coming to the Father and speaking these things in the world so the given men may have His joy fulfilled in themselves; the asked keeping and oneness are not shown as granted, and the prayer does not end in this span."
moves:
  - id: M1
    description: "Jesus gives the Father's words to the men given Him out of the world, and they keep the word and receive the words"
    operator: bound-contain
    roles:
      formBearer: "the men given out of the world"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "the Father's word"
    discriminators:
      telos: "they keep the word, receive the words, and know the Father sent Jesus"
      boundedness: "the men given Him out of the world"
      trajectory: "undecided"
      reference: "participation: they receive words the Father gave Jesus and know He came forth from the Father"
    witness: "JHN.17:6-JHN.17:8"
  - id: M2
    description: "Jesus prays for those given Him and not for the world, declaring they are the Father's"
    operator: bound-contain
    roles:
      formBearer: "those whom the Father has given Jesus"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "they are Yours"
    discriminators:
      telos: "He is glorified in them"
      boundedness: "prayer for the given, not for the world"
      trajectory: "undecided"
      reference: "participation: all Mine are Yours and Yours are Mine, while the given remain a named set"
    witness: "JHN.17:9-JHN.17:10"
  - id: M3
    description: "Jesus asks the Holy Father to keep through His name those given Him, as He kept them in that name while with them"
    operator: bound-contain
    roles:
      formBearer: "those given Him who are in the world"
      formServer: "the Holy Father"
      formDissolver: "none named"
      law: "the Father's name"
    discriminators:
      telos: "that they may be one as We are, and that they may have His joy fulfilled in themselves"
      boundedness: "keep through the Father's name; they remain in the world"
      trajectory: "undecided"
      reference: "participation: one as We are stays comparative, not identity-collapse"
    witness: "JHN.17:11-JHN.17:13"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows the Father granting the asked glory or keeping, never narrates what the hour does, and never tells what the son of perdition did."
  counterevidence: "Jesus still speaks these things in the world after saying He is no longer in the world, and one of the given men is lost even as He says He kept them."
  failedScalePort: "The request that they be one as We are names a likeness but does not show that oneness working at a second scale inside this span."
  falsify: "If Jesus prayed for the world as this prayer's object, or if He did not ask the Father to keep the given men through His name, the bound-contain reading of the given set would need revision."
confidenceLedger:
  - id: c1
    claim: "Jesus lifted His eyes to heaven and said the hour has come, asking the Father to glorify the Son so the Son also may glorify the Father."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:1'}]
    inference: null
  - id: c2
    claim: "The Father has given Him authority over all flesh, that He should give eternal life to as many as the Father has given Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:2'}]
    inference: null
  - id: c3
    claim: "Eternal life is that they may know the Father, the only true God, and Jesus Christ whom the Father has sent."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:3'}]
    inference: null
  - id: c4
    claim: "Jesus has glorified the Father on the earth and finished the work given Him to do."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:4'}]
    inference: null
  - id: c5
    claim: "Jesus asks the Father to glorify Him together with Himself, with the glory He had with the Father before the world was."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:5'}]
    inference: null
  - id: c6
    claim: "Jesus manifested the Father's name to the men given Him out of the world; they were the Father's, were given to Him, and have kept the Father's word."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:6'}]
    inference: null
  - id: c7
    claim: "They have known that all things given to Jesus are from the Father."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:7'}]
    inference: null
  - id: c8
    claim: "Jesus gave them the words the Father gave Him; they received them, knew surely that He came forth from the Father, and believed that the Father sent Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:8'}]
    inference: null
  - id: c9
    claim: "Jesus prays for those given Him and does not pray for the world, for they are the Father's."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:9'}]
    inference: null
  - id: c10
    claim: "All Jesus's are the Father's, and the Father's are His, and He is glorified in them."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:10'}]
    inference: null
  - id: c11
    claim: "Jesus is no longer in the world, these are in the world, and He comes to the Father; He asks the Holy Father to keep through His name those given Him, that they may be one as We are."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:11'}]
    inference: null
  - id: c12
    claim: "While He was with them in the world He kept them in the Father's name; none of them is lost except the son of perdition, that the Scripture might be fulfilled."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:12'}]
    inference: null
  - id: c13
    claim: "Jesus now comes to the Father and speaks these things in the world, that they may have His joy fulfilled in themselves."
    rating: attested
    evidence: [{grade: OSB, ref: 'JHN.17:13'}]
    inference: null
  - id: c14
    claim: "A reading that takes 'that they may be one as We are' as collapsing the given men into the Father would fail, because the span keeps the comparative 'as,' names the Father the only true God, and keeps Jesus as the one the Father sent."
    rating: speculative
    evidence: [{grade: OSB, ref: 'JHN.17:11'}, {grade: OSB, ref: 'JHN.17:3'}]
    inference: "Requested oneness tempts a conflation reading the stored wording does not enact."
textDefects:
  []
projection:
  status: approved
  note: "Jesus lifted His eyes to heaven and said the hour has come, asking the Father to glorify the Son so the Son also may glorify the Father (John 17:1). The Father has given Him authority over all flesh, that He should give eternal life to as many as the Father has given Him (John 17:2). Eternal life is that they may know the Father, the only true God, and Jesus Christ whom the Father has sent (John 17:3). Jesus has glorified the Father on the earth and finished the work given Him to do (John 17:4). They have known that all things given to Jesus are from the Father (John 17:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]
  threadIds: []
  threadClaims: {}
---

# John 17:1–13 — Symbolic Lens

**Span:** JHN.17:1–JHN.17:13  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Spoken prayer: Jesus addresses the Father after speaking other words, lifting His eyes to heaven.

**Actors and stated stakes:** Jesus, the Father, the men given to Jesus out of the world, the world as what He does not pray for, the son of perdition

**Narrative or argumentative sequence:**

1. Jesus lifted His eyes to heaven and told the Father the hour has come, asking Him to glorify the Son so the Son may also glorify the Father.
2. He stated that the Father had given Him authority over all flesh, that He should give eternal life to as many as the Father had given Him.
3. He said eternal life is that they may know the Father, the only true God, and Jesus Christ whom the Father sent.
4. He said He had glorified the Father on the earth and finished the work given Him to do, and asked to be glorified together with the Father with the glory He had with the Father before the world was.
5. He said He had manifested the Father's name to the men given Him out of the world, who were the Father's, were given to Him, and have kept the Father's word.
6. they have known that all things given to Jesus are from the Father, because He gave them the words the Father gave Him, and they received them, knew He came forth from the Father, and believed the Father sent Him.
7. He prayed for those given Him and not for the world, for they are the Father's, and said all His are the Father's and the Father's are His, and He is glorified in them.
8. He said He is no longer in the world, they are in the world, and He comes to the Father, and asked the Holy Father to keep through His name those given Him, that they may be one as the Father and Son are.
9. He said that while He was with them in the world He kept them in the Father's name, and none of them is lost except the son of perdition, that the Scripture might be fulfilled.
10. He said He now comes to the Father and speaks these things in the world, that they may have His joy fulfilled in themselves.

**Explicit norms and causes:** The Father is the only true God; Jesus is the one the Father sent; eternal life is knowing them; the given men have kept the Father's word and believed the sending; Jesus does not pray for the world but for those given Him; the Holy Father is asked to keep them through His name so they may be one as the Father and Son are; the son of perdition's loss is that the Scripture might be fulfilled.

**Ending or unresolved state:** Jesus is coming to the Father and speaking these things in the world so the given men may have His joy fulfilled in themselves; the asked keeping and oneness are not shown as granted, and the prayer does not end in this span.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Jesus gives the Father's words to the men given Him out of the world, and they keep the word and receive the words | bound / contain; law = the Father's word | telos: they keep the word, receive the words, and know the Father sent Jesus; boundedness: the men given Him out of the world; trajectory: undecided; reference: participation: they receive words the Father gave Jesus and know He came forth from the Father | JHN.17:6-JHN.17:8 |
| Jesus prays for those given Him and not for the world, declaring they are the Father's | bound / contain; law = they are Yours | telos: He is glorified in them; boundedness: prayer for the given, not for the world; trajectory: undecided; reference: participation: all Mine are Yours and Yours are Mine, while the given remain a named set | JHN.17:9-JHN.17:10 |
| Jesus asks the Holy Father to keep through His name those given Him, as He kept them in that name while with them | bound / contain; law = the Father's name | telos: that they may be one as We are, and that they may have His joy fulfilled in themselves; boundedness: keep through the Father's name; they remain in the world; trajectory: undecided; reference: participation: one as We are stays comparative, not identity-collapse | JHN.17:11-JHN.17:13 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows the Father granting the asked glory or keeping, never narrates what the hour does, and never tells what the son of perdition did.
- **Counterevidence or residue:** Jesus still speaks these things in the world after saying He is no longer in the world, and one of the given men is lost even as He says He kept them.
- **Failed scale port:** The request that they be one as We are names a likeness but does not show that oneness working at a second scale inside this span.
- **What would falsify or revise the reading:** If Jesus prayed for the world as this prayer's object, or if He did not ask the Father to keep the given men through His name, the bound-contain reading of the given set would need revision.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus lifted His eyes to heaven and said the hour has come, asking the Father to glorify the Son so the Son also may glorify the Father. | attested | JHN.17:1 | Direct |
| The Father has given Him authority over all flesh, that He should give eternal life to as many as the Father has given Him. | attested | JHN.17:2 | Direct |
| Eternal life is that they may know the Father, the only true God, and Jesus Christ whom the Father has sent. | attested | JHN.17:3 | Direct |
| Jesus has glorified the Father on the earth and finished the work given Him to do. | attested | JHN.17:4 | Direct |
| Jesus asks the Father to glorify Him together with Himself, with the glory He had with the Father before the world was. | attested | JHN.17:5 | Direct |
| Jesus manifested the Father's name to the men given Him out of the world; they were the Father's, were given to Him, and have kept the Father's word. | attested | JHN.17:6 | Direct |
| They have known that all things given to Jesus are from the Father. | attested | JHN.17:7 | Direct |
| Jesus gave them the words the Father gave Him; they received them, knew surely that He came forth from the Father, and believed that the Father sent Him. | attested | JHN.17:8 | Direct |
| Jesus prays for those given Him and does not pray for the world, for they are the Father's. | attested | JHN.17:9 | Direct |
| All Jesus's are the Father's, and the Father's are His, and He is glorified in them. | attested | JHN.17:10 | Direct |
| Jesus is no longer in the world, these are in the world, and He comes to the Father; He asks the Holy Father to keep through His name those given Him, that they may be one as We are. | attested | JHN.17:11 | Direct |
| While He was with them in the world He kept them in the Father's name; none of them is lost except the son of perdition, that the Scripture might be fulfilled. | attested | JHN.17:12 | Direct |
| Jesus now comes to the Father and speaks these things in the world, that they may have His joy fulfilled in themselves. | attested | JHN.17:13 | Direct |
| A reading that takes 'that they may be one as We are' as collapsing the given men into the Father would fail, because the span keeps the comparative 'as,' names the Father the only true God, and keeps Jesus as the one the Father sent. | speculative | JHN.17:11, JHN.17:3 | Requested oneness tempts a conflation reading the stored wording does not enact. |
