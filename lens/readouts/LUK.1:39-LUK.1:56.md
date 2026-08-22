---
schemaId: loc.lens-readout.v1
pericopeId: LUK.1:39-LUK.1:56
citation: Luke 1:39–56
bookCode: LUK
chapterIds: [LUK.1]
historicalArc:
  genre: "infancy narrative; Mary enters Elizabeth's house, the babe leaps, the Magnificat"
  actors: "Mary; Elizabeth; the babe in Elizabeth's womb; the Lord; the proud, mighty, lowly, hungry, rich; Israel / Abraham"
  sequence: Mary went with haste to a city of Judah, entered the house of Zacharias, greeted Elizabeth; the babe leaped; Elizabeth was filled with the Holy Spirit, blessed Mary and the fruit of her womb, asked why the mother of my Lord should come to me; blessed is she who believed; Mary magnifies the Lord, who regarded her lowly state; He scatters the proud, puts down the mighty, exalts the lowly, fills the hungry, sends the rich empty, helps Israel as He spoke to Abraham; Mary remained about three months and returned to her house
  norms: blessed is she who believed; He has regarded the lowly
  ending: she returns to her house; the things spoken are not yet fulfilled as public events in this span
moves:
  - id: M1
    description: Mary enters the house of Zacharias; the babe leaps; Elizabeth, filled with the Holy Spirit, blesses her and names her the mother of my Lord
    operator: test
    roles:
      formBearer: Elizabeth and the babe
      formServer: Mary who comes and greets
      formDissolver: none named
      law: Blessed is she who believed
    discriminators:
      telos: disclose by leaping and blessing that the greeting has arrived as the mother of my Lord
      boundedness: the house of Zacharias; the womb
      trajectory: undecided — she will leave for her own house
      reference: mother of my Lord keeps Mary distinct from the Lord
    witness: LUK.1:39-45
  - id: M2
    description: He has put down the mighty from their thrones and exalted the lowly; filled the hungry, sent the rich empty
    operator: invert
    roles:
      formBearer: the lowly / the hungry
      formServer: none named
      formDissolver: the proud / the mighty / the rich
      law: He has put down the mighty from their thrones, And exalted the lowly
    discriminators:
      telos: turn expected thrones and fullness
      boundedness: His arm; generation to generation
      trajectory: stated as done in the song; not shown as a political scene here
      reference: the lowly are exalted, not fused with the mighty they replace
    witness: LUK.1:46-55
  - id: M3
    description: Mary remained about three months and returned to her house
    operator: bound-contain
    roles:
      formBearer: Mary
      formServer: none named
      formDissolver: none named
      law: Mary remained with her about three months, and returned to her house
    discriminators:
      telos: a counted stay, then return to her own house
      boundedness: the house of Zacharias; her house
      trajectory: "loop of entering and returning; Zacharias's house does not hold through the close"
      reference: two houses remain two
    witness: LUK.1:56
philology:
  - term: afulfillment
    rootFamily: "LUK.1:45 stored English"
    grammaticalWork: blesses her who believed; missing space is a stored split
    translationGap: stored afulfillment
    status: logged as split
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: "Three months stay chronological. The city of Judah is unnamed further. Abraham's seed is recalled, not a genealogy list."
  counterevidence: "The house of Zacharias is left. The Magnificat's puttings-down are song, not a narrated coup."
  failedScalePort: Womb-leaping is not a cosmic vessel-thread. Thrones in the song are not a map of this visit.
  falsify: "A close that left her in Zacharias's house, or that ranked the rich filled and the hungry empty, would revise the song's ranking."
confidenceLedger:
  - id: c1
    claim: Mary went into the hill country with haste, to a city of Judah, entered the house of Zacharias, and greeted Elizabeth.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.1:39}, {grade: OSB, ref: LUK.1:40}]
    inference: null
  - id: c2
    claim: When Elizabeth heard the greeting, the babe leaped in her womb, and Elizabeth was filled with the Holy Spirit. She said, Blessed are you among women, and blessed is the fruit of your womb. Why is this granted to me, that the mother of my Lord should come to me.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.1:41}, {grade: OSB, ref: LUK.1:42}, {grade: OSB, ref: LUK.1:43}]
    inference: null
  - id: c3
    claim: Blessed is she who believed, for there will be a fulfillment of those things which were told her from the Lord.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.1:45}]
    inference: null
  - id: c4
    claim: He has put down the mighty from their thrones, and exalted the lowly. He has filled the hungry with good things, and the rich He has sent away empty.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.1:52}, {grade: OSB, ref: LUK.1:53}]
    inference: null
  - id: c5
    claim: He has helped His servant Israel, in remembrance of His mercy, as He spoke to Abraham and to his seed forever. Mary remained about three months and returned to her house.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.1:54}, {grade: OSB, ref: LUK.1:55}, {grade: OSB, ref: LUK.1:56}]
    inference: null
  - id: c6
    claim: "Expected thrones and fullness are reversed in the song; the visit itself ends with her return to her own house, so Zacharias's house does not contain through the close."
    rating: derived
    evidence: [{grade: OSB, ref: LUK.1:52}, {grade: OSB, ref: LUK.1:53}, {grade: OSB, ref: LUK.1:56}]
    inference: 52–53 name the reversal; 56 names the return to her house.
  - id: c7
    claim: The leaping babe is a completed descent-and-return.
    rating: speculative
    evidence: [{grade: OSB, ref: LUK.1:41}]
    inference: Leaping in the womb is not a going-down-and-back of a born form; capped out.
textDefects:
  - ref: LUK.1:45
    kind: split
    note: stored afulfillment
projection:
  status: approved
  note: "Expected thrones and fullness are reversed in the song; the visit itself ends with her return to her own house, so Zacharias's house does not contain through the close. Mary entered the house of Zacharias and greeted Elizabeth; the babe leaped, and Elizabeth, filled with the Holy Spirit, blessed her as the mother of her Lord (Luke 1:40–43). Blessed is she who believed (Luke 1:45). He has put down the mighty from their thrones and exalted the lowly; filled the hungry and sent the rich empty (Luke 1:52–53). Mary remained about three months and returned to her house (Luke 1:56)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [invert]
  threadClaims:
    invert: [c6]
---

# Luke 1:39–56 — Symbolic Lens

**Span:** LUK.1:39–LUK.1:56  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** infancy narrative; Mary enters Elizabeth's house, the babe leaps, the Magnificat

**Actors and stated stakes:** Mary; Elizabeth; the babe in Elizabeth's womb; the Lord; the proud, mighty, lowly, hungry, rich; Israel / Abraham

**Narrative or argumentative sequence:**

1. Mary went with haste to a city of Judah, entered the house of Zacharias, greeted Elizabeth.
2. the babe leaped.
3. Elizabeth was filled with the Holy Spirit, blessed Mary and the fruit of her womb, asked why the mother of my Lord should come to me.
4. blessed is she who believed.
5. Mary magnifies the Lord, who regarded her lowly state.
6. He scatters the proud, puts down the mighty, exalts the lowly, fills the hungry, sends the rich empty, helps Israel as He spoke to Abraham.
7. Mary remained about three months and returned to her house.

**Explicit norms and causes:** blessed is she who believed; He has regarded the lowly

**Ending or unresolved state:** she returns to her house; the things spoken are not yet fulfilled as public events in this span

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Mary enters the house of Zacharias; the babe leaps; Elizabeth, filled with the Holy Spirit, blesses her and names her the mother of my Lord | test; law = Blessed is she who believed | telos: disclose by leaping and blessing that the greeting has arrived as the mother of my Lord; boundedness: the house of Zacharias; the womb; trajectory: undecided — she will leave for her own house; reference: mother of my Lord keeps Mary distinct from the Lord | LUK.1:39-45 |
| He has put down the mighty from their thrones and exalted the lowly; filled the hungry, sent the rich empty | invert; law = He has put down the mighty from their thrones, And exalted the lowly | telos: turn expected thrones and fullness; boundedness: His arm; generation to generation; trajectory: stated as done in the song; not shown as a political scene here; reference: the lowly are exalted, not fused with the mighty they replace | LUK.1:46-55 |
| Mary remained about three months and returned to her house | bound / contain; law = Mary remained with her about three months, and returned to her house | telos: a counted stay, then return to her own house; boundedness: the house of Zacharias; her house; trajectory: loop of entering and returning; Zacharias's house does not hold through the close; reference: two houses remain two | LUK.1:56 |

## Philology notes

- **Term or formula:** afulfillment.
- **Root-family or textual relation:** LUK.1:45 stored English.
- **Grammatical work performed:** blesses her who believed; missing space is a stored split.
- **Translation gap and verification status:** stored afulfillment; logged as split.

## Resistance log

- **Unexpressed detail or register:** Three months stay chronological. The city of Judah is unnamed further. Abraham's seed is recalled, not a genealogy list.
- **Counterevidence or residue:** The house of Zacharias is left. The Magnificat's puttings-down are song, not a narrated coup.
- **Failed scale port:** Womb-leaping is not a cosmic vessel-thread. Thrones in the song are not a map of this visit.
- **What would falsify or revise the reading:** A close that left her in Zacharias's house, or that ranked the rich filled and the hungry empty, would revise the song's ranking.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Mary went into the hill country with haste, to a city of Judah, entered the house of Zacharias, and greeted Elizabeth. | attested | LUK.1:39, LUK.1:40 | Direct |
| When Elizabeth heard the greeting, the babe leaped in her womb, and Elizabeth was filled with the Holy Spirit. She said, Blessed are you among women, and blessed is the fruit of your womb. Why is this granted to me, that the mother of my Lord should come to me. | attested | LUK.1:41, LUK.1:42, LUK.1:43 | Direct |
| Blessed is she who believed, for there will be a fulfillment of those things which were told her from the Lord. | attested | LUK.1:45 | Direct |
| He has put down the mighty from their thrones, and exalted the lowly. He has filled the hungry with good things, and the rich He has sent away empty. | attested | LUK.1:52, LUK.1:53 | Direct |
| He has helped His servant Israel, in remembrance of His mercy, as He spoke to Abraham and to his seed forever. Mary remained about three months and returned to her house. | attested | LUK.1:54, LUK.1:55, LUK.1:56 | Direct |
| Expected thrones and fullness are reversed in the song; the visit itself ends with her return to her own house, so Zacharias's house does not contain through the close. | derived | LUK.1:52, LUK.1:53, LUK.1:56 | 52–53 name the reversal; 56 names the return to her house. |
| The leaping babe is a completed descent-and-return. | speculative | LUK.1:41 | Leaping in the womb is not a going-down-and-back of a born form; capped out. |
