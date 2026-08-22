---
schemaId: loc.lens-readout.v1
pericopeId: MAT.2:1-MAT.2:12
citation: "Matthew 2:1–12"
bookCode: MAT
chapterIds: [MAT.2]
historicalArc:
  genre: "infancy narrative; wise men from the East, Herod, Bethlehem"
  actors: "wise men from the East; Herod; all Jerusalem; chief priests and scribes; the young Child and Mary His mother"
  sequence: "after Jesus was born in Bethlehem of Judea in the days of Herod, wise men from the East came to Jerusalem asking where He is who has been born King of the Jews, for they saw His star; Herod was troubled and all Jerusalem; he inquired where the Christ was to be born; they said Bethlehem, citing the prophet that Bethlehem is not the least; Herod secretly determined the time, sent them to Bethlehem to search and bring word that he might worship; they departed, the star went before them and stood over where the Child was; they rejoiced, came into the house, saw the Child with Mary, worshiped, opened gifts; warned in a dream not to return to Herod, they departed for their own country another way"
  norms: "search carefully; do not return to Herod as warned"
  ending: "they go home another way; Herod is not told"
moves:
  - id: M1
    description: "ask in Jerusalem for the born King; Herod is troubled; scribes name Bethlehem not the least"
    operator: invert
    roles:
      formBearer: "the actors of the move"
      formServer: "none named"
      formDissolver: "none named"
      law: "Bethlehem, in the land of Judah, Are not the least among the rulers of Judah"
    discriminators:
      telos: "find the Child where the prophet locates Him"
      boundedness: "Jerusalem then Bethlehem"
      trajectory: "ray toward Bethlehem"
      reference: "the star is not fused with the Child"
    witness: "MAT.2:1-6"
  - id: M2
    description: "Herod sends them to search; the star leads to the house; they worship and depart another way"
    operator: test
    roles:
      formBearer: "the actors of the move"
      formServer: "none named"
      formDissolver: "none named"
      law: "being divinely warned in a dream that they should not return to Herod"
    discriminators:
      telos: "worship the Child and not report to Herod"
      boundedness: "the house; another way home"
      trajectory: "they do not return to Herod"
      reference: "gifts are opened; they are not the Child"
    witness: "MAT.2:7-12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "How many wise men is unnamed. What gold frankincense myrrh signify is not told."
  counterevidence: "Herod says he will worship and does not. The house is entered and left."
  failedScalePort: "Star is not a cosmic heaven-port. House is not a temple by image."
  falsify: "A close that had them return to Herod, or that made Jerusalem the birthplace, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "After Jesus was born in Bethlehem of Judea in the days of Herod, wise men from the East came to Jerusalem asking where He is who has been born King of the Jews, for they saw His star in the East."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.2:1'}, {grade: OSB, ref: 'MAT.2:2'}]
    inference: null
  - id: c2
    claim: "When Herod heard this he was troubled, and all Jerusalem with him; the chief priests and scribes said the Christ was to be born in Bethlehem of Judea."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.2:3'}, {grade: OSB, ref: 'MAT.2:4'}, {grade: OSB, ref: 'MAT.2:5'}]
    inference: null
  - id: c3
    claim: "It is written, Bethlehem in the land of Judah are not the least among the rulers of Judah, for out of you shall come a Ruler."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.2:6'}]
    inference: null
  - id: c4
    claim: "Herod secretly called the wise men, sent them to Bethlehem, and said to bring back word that he might come and worship."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.2:7'}, {grade: OSB, ref: 'MAT.2:8'}]
    inference: null
  - id: c5
    claim: "The star went before them and stood over where the Child was; they came into the house, saw the young Child with Mary His mother, and worshiped Him, and opened their treasures."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.2:9'}, {grade: OSB, ref: 'MAT.2:10'}, {grade: OSB, ref: 'MAT.2:11'}]
    inference: null
  - id: c6
    claim: "Being divinely warned in a dream that they should not return to Herod, they departed for their own country another way."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.2:12'}]
    inference: null
  - id: c7
    claim: "Bethlehem, named not the least, is where they find the Child; the expected least-town ranking is turned by the cited prophet."
    rating: derived
    evidence: [{grade: OSB, ref: 'MAT.2:6'}, {grade: OSB, ref: 'MAT.2:11'}]
    inference: "2:6 says Bethlehem is not the least; 2:11 they find the Child there."
  - id: c8
    claim: "The house contains the Child through the close."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.2:11'}, {grade: OSB, ref: 'MAT.2:12'}]
    inference: "They enter and then depart; containing through the close is not shown; capped out."
textDefects:
  []
projection:
  status: approved
  note: "Bethlehem, named not the least, is where they find the Child; the expected least-town ranking is turned by the cited prophet. Wise men from the East came to Jerusalem asking where He is who has been born King of the Jews (Matthew 2:1–2). Herod was troubled; the scribes said Bethlehem, for the prophet wrote it is not the least (Matthew 2:3–6). The star led them to the house; they saw the Child with Mary, worshiped, and opened gifts; warned not to return to Herod, they went home another way (Matthew 2:9–12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [invert]
  threadClaims:
    invert: [c7]
---

# Matthew 2:1–12 — Symbolic Lens

**Span:** MAT.2:1–MAT.2:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** infancy narrative; wise men from the East, Herod, Bethlehem

**Actors and stated stakes:** wise men from the East; Herod; all Jerusalem; chief priests and scribes; the young Child and Mary His mother

**Narrative or argumentative sequence:**

1. after Jesus was born in Bethlehem of Judea in the days of Herod, wise men from the East came to Jerusalem asking where He is who has been born King of the Jews, for they saw His star.
2. Herod was troubled and all Jerusalem.
3. he inquired where the Christ was to be born.
4. they said Bethlehem, citing the prophet that Bethlehem is not the least.
5. Herod secretly determined the time, sent them to Bethlehem to search and bring word that he might worship.
6. they departed, the star went before them and stood over where the Child was.
7. they rejoiced, came into the house, saw the Child with Mary, worshiped, opened gifts.
8. warned in a dream not to return to Herod, they departed for their own country another way.

**Explicit norms and causes:** search carefully; do not return to Herod as warned

**Ending or unresolved state:** they go home another way; Herod is not told

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| ask in Jerusalem for the born King; Herod is troubled; scribes name Bethlehem not the least | invert; law = Bethlehem, in the land of Judah, Are not the least among the rulers of Judah | telos: find the Child where the prophet locates Him; boundedness: Jerusalem then Bethlehem; trajectory: ray toward Bethlehem; reference: the star is not fused with the Child | MAT.2:1-6 |
| Herod sends them to search; the star leads to the house; they worship and depart another way | test; law = being divinely warned in a dream that they should not return to Herod | telos: worship the Child and not report to Herod; boundedness: the house; another way home; trajectory: they do not return to Herod; reference: gifts are opened; they are not the Child | MAT.2:7-12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** How many wise men is unnamed. What gold frankincense myrrh signify is not told.
- **Counterevidence or residue:** Herod says he will worship and does not. The house is entered and left.
- **Failed scale port:** Star is not a cosmic heaven-port. House is not a temple by image.
- **What would falsify or revise the reading:** A close that had them return to Herod, or that made Jerusalem the birthplace, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| After Jesus was born in Bethlehem of Judea in the days of Herod, wise men from the East came to Jerusalem asking where He is who has been born King of the Jews, for they saw His star in the East. | attested | MAT.2:1, MAT.2:2 | Direct |
| When Herod heard this he was troubled, and all Jerusalem with him; the chief priests and scribes said the Christ was to be born in Bethlehem of Judea. | attested | MAT.2:3, MAT.2:4, MAT.2:5 | Direct |
| It is written, Bethlehem in the land of Judah are not the least among the rulers of Judah, for out of you shall come a Ruler. | attested | MAT.2:6 | Direct |
| Herod secretly called the wise men, sent them to Bethlehem, and said to bring back word that he might come and worship. | attested | MAT.2:7, MAT.2:8 | Direct |
| The star went before them and stood over where the Child was; they came into the house, saw the young Child with Mary His mother, and worshiped Him, and opened their treasures. | attested | MAT.2:9, MAT.2:10, MAT.2:11 | Direct |
| Being divinely warned in a dream that they should not return to Herod, they departed for their own country another way. | attested | MAT.2:12 | Direct |
| Bethlehem, named not the least, is where they find the Child; the expected least-town ranking is turned by the cited prophet. | derived | MAT.2:6, MAT.2:11 | 2:6 says Bethlehem is not the least; 2:11 they find the Child there. |
| The house contains the Child through the close. | speculative | MAT.2:11, MAT.2:12 | They enter and then depart; containing through the close is not shown; capped out. |
