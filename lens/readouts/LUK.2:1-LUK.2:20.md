---
schemaId: loc.lens-readout.v1
pericopeId: LUK.2:1-LUK.2:20
citation: "Luke 2:1–20"
bookCode: LUK
chapterIds: [LUK.2]
historicalArc:
  genre: "Gospel narrative of a birth during a named Roman census, with an angelic announcement to night shepherds."
  actors: "Caesar Augustus, Quirinius, Joseph, Mary, her firstborn Son, shepherds, an angel of the Lord, a multitude of the heavenly host, those who heard the shepherds"
  sequence: "A decree goes out from Caesar Augustus that all the world should be registered; this census first took place while Quirinius was governing Syria; all went to be registered, everyone to his own city; Joseph went up from Nazareth in Galilee into Judea to Bethlehem, the city of David, because he was of the house and lineage of David, to be registered with Mary, his betrothed wife, who was with child; while they were there the days were completed for her to be delivered; she brought forth her firstborn Son, wrapped Him in swaddling cloths, and laid Him in a manger because there was no room for them in the inn; shepherds in the same country were living in the fields keeping watch over their flock by night; an angel of the Lord stood before them, the glory of the Lord shone around them, and they were greatly afraid; the angel told them not to be afraid and brought good tidings of great joy which will be to all people: there is born this day in the city of David a Savior, who is Christ the Lord; the sign given is a Babe wrapped in swaddling cloths, lying in a manger; a multitude of the heavenly host appeared with the angel praising God; when the angels had gone away into heaven, the shepherds went in haste to Bethlehem and found Mary and Joseph and the Babe lying in a manger; they made widely known the saying told them concerning this Child; all who heard it marveled; Mary kept all these things and pondered them in her heart; the shepherds returned, glorifying and praising God for all they had heard and seen, as it was told them"
  norms: "The imperial decree requires that all the world be registered, everyone to his own city; Joseph goes because he is of David's house and lineage; the Child is laid in a manger because there was no room in the inn; the angel tells the shepherds not to be afraid and names a sign; the shepherds go because the Lord has made the thing known; they report as it was told them."
  ending: "The shepherds return glorifying and praising God for what they heard and seen matching what was told; Mary keeps and ponders these things in her heart; hearers have marveled. The span does not show the census finished, the family leaving Bethlehem, or the Child's later life."
moves:
  - id: M1
    description: "Decree that all the world be registered, and go up with Mary to Bethlehem, the city of David, to be registered"
    operator: bound-contain
    roles:
      formBearer: "Joseph, of the house and lineage of David"
      formServer: "none named"
      formDissolver: "none named"
      law: "Caesar Augustus's decree that all the world should be registered, everyone to his own city"
    discriminators:
      telos: "all the world should be registered; Joseph is enrolled in David's city because of house and lineage"
      boundedness: "the decree; each person's own city; the time while Quirinius was governing Syria"
      trajectory: "ray"
      reference: "participation — Joseph goes as one of David's house and lineage without being named David"
    witness: "LUK.2:1-LUK.2:5"
  - id: M2
    description: "Bring forth the firstborn Son, wrap Him in swaddling cloths, and lay Him in a manger"
    operator: bound-contain
    roles:
      formBearer: "her firstborn Son"
      formServer: "Mary"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "the days were completed for her to be delivered, and she brought forth her firstborn Son"
      boundedness: "swaddling cloths; the manger; no room for them in the inn"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.2:6-LUK.2:7"
  - id: M3
    description: "Stand before night shepherds with the Lord's glory, announce a Savior born in David's city, and give the wrapped manger-Babe as the sign"
    operator: bound-contain
    roles:
      formBearer: "the Savior born this day, who is Christ the Lord"
      formServer: "an angel of the Lord, with the heavenly host"
      formDissolver: "none named"
      law: "the sign: a Babe wrapped in swaddling cloths, lying in a manger"
    discriminators:
      telos: "good tidings of great joy which will be to all people; glory to God in the highest, and on earth peace, goodwill toward men"
      boundedness: "this day; the city of David; the manger-sign"
      trajectory: "undecided"
      reference: "participation — the sign points to the Babe and stays distinct from the titles Savior, Christ the Lord"
    witness: "LUK.2:8-LUK.2:14"
  - id: M4
    description: "Go in haste to Bethlehem, find the Babe in the manger, make the saying known, and return praising God as it was told"
    operator: bound-contain
    roles:
      formBearer: "the Child / the Babe lying in a manger"
      formServer: "the shepherds"
      formDissolver: "none named"
      law: "the saying which the Lord made known, as it was told them"
    discriminators:
      telos: "see this thing that has come to pass; make the saying widely known; glorify and praise God for what was heard and seen as told"
      boundedness: "Bethlehem; the manger-find; the saying told them; Mary keeping these things in her heart"
      trajectory: "undecided"
      reference: "participation — heard and seen match the saying without the shepherds replacing the Lord who made it known"
    witness: "LUK.2:15-LUK.2:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Quirinius's governorship, the census's dating clause, and David's house-and-lineage notice remain civil and genealogical register that this reading does not turn into a second operator."
  counterevidence: "Mary keeps and ponders these things in her heart while the shepherds make the saying widely known, so the span holds two receptions and does not reduce the birth to one public containing of the word."
  failedScalePort: "The decree that all the world should be registered and the tidings of joy which will be to all people share the word all without showing the same city-assignment relation at imperial and shepherd scales."
  falsify: "The bound-contain reading of the manger would need revision if wrapping and lying were not restated as the identifying sign and later found, or if the span named a reversed royal rank as the point of the placement."
confidenceLedger:
  - id: c1
    claim: "A decree went out from Caesar Augustus that all the world should be registered."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:1'}]
    inference: null
  - id: c2
    claim: "All went to be registered, everyone to his own city."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:3'}]
    inference: null
  - id: c3
    claim: "Joseph went up from Galilee, out of Nazareth, into Judea, to Bethlehem, the city of David, because he was of the house and lineage of David."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:4'}]
    inference: null
  - id: c4
    claim: "Joseph went to be registered with Mary, his betrothed wife, who was with child."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:5'}]
    inference: null
  - id: c5
    claim: "She brought forth her firstborn Son, wrapped Him in swaddling cloths, and laid Him in a manger, because there was no room for them in the inn."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:7'}]
    inference: null
  - id: c6
    claim: "Shepherds in the same country were living out in the fields, keeping watch over their flock by night."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:8'}]
    inference: null
  - id: c7
    claim: "An angel of the Lord stood before them, the glory of the Lord shone around them, and they were greatly afraid."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:9'}]
    inference: null
  - id: c8
    claim: "The angel told them not to be afraid and brought good tidings of great joy which will be to all people."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:10'}]
    inference: null
  - id: c9
    claim: "There is born this day in the city of David a Savior, who is Christ the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:11'}]
    inference: null
  - id: c10
    claim: "The sign given is a Babe wrapped in swaddling cloths, lying in a manger."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:12'}]
    inference: null
  - id: c11
    claim: "A multitude of the heavenly host praised God, saying glory to God in the highest, and on earth peace, goodwill toward men."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:13'}, {grade: OSB, ref: 'LUK.2:14'}]
    inference: null
  - id: c12
    claim: "When the angels had gone away from them into heaven, the shepherds went to Bethlehem to see this thing which the Lord had made known to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:15'}]
    inference: null
  - id: c13
    claim: "They came with haste and found Mary and Joseph, and the Babe lying in a manger."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:16'}]
    inference: null
  - id: c14
    claim: "When they had seen Him, they made widely known the saying which was told them concerning this Child."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:17'}]
    inference: null
  - id: c15
    claim: "All those who heard it marveled at those things which were told them by the shepherds."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:18'}]
    inference: null
  - id: c16
    claim: "Mary kept all these things and pondered them in her heart."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:19'}]
    inference: null
  - id: c17
    claim: "The shepherds returned, glorifying and praising God for all the things that they had heard and seen, as it was told them."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.2:20'}]
    inference: null
  - id: c20
    claim: "Reading the manger as an inversion of imperial or Davidic honor fails in this span."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.2:7'}, {grade: OSB, ref: 'LUK.2:12'}]
    inference: "The text states no room in the inn as the cause and calls the wrapped Babe a sign, without naming a reversed rank."
textDefects:
  - ref: LUK.2:8
    kind: study-note leak
    note: ""
projection:
  status: approved
  note: "A decree went out from Caesar Augustus that all the world should be registered (Luke 2:1). All went to be registered, everyone to his own city (Luke 2:3). Joseph went up from Galilee, out of Nazareth, into Judea, to Bethlehem, the city of David, because he was of the house and lineage of David (Luke 2:4). Joseph went to be registered with Mary, his betrothed wife, who was with child (Luke 2:5). She brought forth her firstborn Son, wrapped Him in swaddling cloths, and laid Him in a manger, because there was no room for them in the inn (Luke 2:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17]
  threadIds: []
  threadClaims: {}
---

# Luke 2:1–20 — Symbolic Lens

**Span:** LUK.2:1–LUK.2:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of a birth during a named Roman census, with an angelic announcement to night shepherds.

**Actors and stated stakes:** Caesar Augustus, Quirinius, Joseph, Mary, her firstborn Son, shepherds, an angel of the Lord, a multitude of the heavenly host, those who heard the shepherds

**Narrative or argumentative sequence:**

1. A decree goes out from Caesar Augustus that all the world should be registered.
2. this census first took place while Quirinius was governing Syria.
3. all went to be registered, everyone to his own city.
4. Joseph went up from Nazareth in Galilee into Judea to Bethlehem, the city of David, because he was of the house and lineage of David, to be registered with Mary, his betrothed wife, who was with child.
5. while they were there the days were completed for her to be delivered.
6. she brought forth her firstborn Son, wrapped Him in swaddling cloths, and laid Him in a manger because there was no room for them in the inn.
7. shepherds in the same country were living in the fields keeping watch over their flock by night.
8. an angel of the Lord stood before them, the glory of the Lord shone around them, and they were greatly afraid.
9. the angel told them not to be afraid and brought good tidings of great joy which will be to all people: there is born this day in the city of David a Savior, who is Christ the Lord.
10. the sign given is a Babe wrapped in swaddling cloths, lying in a manger.
11. a multitude of the heavenly host appeared with the angel praising God.
12. when the angels had gone away into heaven, the shepherds went in haste to Bethlehem and found Mary and Joseph and the Babe lying in a manger.
13. they made widely known the saying told them concerning this Child.
14. all who heard it marveled.
15. Mary kept all these things and pondered them in her heart.
16. the shepherds returned, glorifying and praising God for all they had heard and seen, as it was told them.

**Explicit norms and causes:** The imperial decree requires that all the world be registered, everyone to his own city; Joseph goes because he is of David's house and lineage; the Child is laid in a manger because there was no room in the inn; the angel tells the shepherds not to be afraid and names a sign; the shepherds go because the Lord has made the thing known; they report as it was told them.

**Ending or unresolved state:** The shepherds return glorifying and praising God for what they heard and seen matching what was told; Mary keeps and ponders these things in her heart; hearers have marveled. The span does not show the census finished, the family leaving Bethlehem, or the Child's later life.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Decree that all the world be registered, and go up with Mary to Bethlehem, the city of David, to be registered | bound / contain; law = Caesar Augustus's decree that all the world should be registered, everyone to his own city | telos: all the world should be registered; Joseph is enrolled in David's city because of house and lineage; boundedness: the decree; each person's own city; the time while Quirinius was governing Syria; trajectory: ray; reference: participation — Joseph goes as one of David's house and lineage without being named David | LUK.2:1-LUK.2:5 |
| Bring forth the firstborn Son, wrap Him in swaddling cloths, and lay Him in a manger | bound / contain; law = none named | telos: the days were completed for her to be delivered, and she brought forth her firstborn Son; boundedness: swaddling cloths; the manger; no room for them in the inn; trajectory: ray; reference: undecided | LUK.2:6-LUK.2:7 |
| Stand before night shepherds with the Lord's glory, announce a Savior born in David's city, and give the wrapped manger-Babe as the sign | bound / contain; law = the sign: a Babe wrapped in swaddling cloths, lying in a manger | telos: good tidings of great joy which will be to all people; glory to God in the highest, and on earth peace, goodwill toward men; boundedness: this day; the city of David; the manger-sign; trajectory: undecided; reference: participation — the sign points to the Babe and stays distinct from the titles Savior, Christ the Lord | LUK.2:8-LUK.2:14 |
| Go in haste to Bethlehem, find the Babe in the manger, make the saying known, and return praising God as it was told | bound / contain; law = the saying which the Lord made known, as it was told them | telos: see this thing that has come to pass; make the saying widely known; glorify and praise God for what was heard and seen as told; boundedness: Bethlehem; the manger-find; the saying told them; Mary keeping these things in her heart; trajectory: undecided; reference: participation — heard and seen match the saying without the shepherds replacing the Lord who made it known | LUK.2:15-LUK.2:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Quirinius's governorship, the census's dating clause, and David's house-and-lineage notice remain civil and genealogical register that this reading does not turn into a second operator.
- **Counterevidence or residue:** Mary keeps and ponders these things in her heart while the shepherds make the saying widely known, so the span holds two receptions and does not reduce the birth to one public containing of the word.
- **Failed scale port:** The decree that all the world should be registered and the tidings of joy which will be to all people share the word all without showing the same city-assignment relation at imperial and shepherd scales.
- **What would falsify or revise the reading:** The bound-contain reading of the manger would need revision if wrapping and lying were not restated as the identifying sign and later found, or if the span named a reversed royal rank as the point of the placement.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| A decree went out from Caesar Augustus that all the world should be registered. | attested | LUK.2:1 | Direct |
| All went to be registered, everyone to his own city. | attested | LUK.2:3 | Direct |
| Joseph went up from Galilee, out of Nazareth, into Judea, to Bethlehem, the city of David, because he was of the house and lineage of David. | attested | LUK.2:4 | Direct |
| Joseph went to be registered with Mary, his betrothed wife, who was with child. | attested | LUK.2:5 | Direct |
| She brought forth her firstborn Son, wrapped Him in swaddling cloths, and laid Him in a manger, because there was no room for them in the inn. | attested | LUK.2:7 | Direct |
| Shepherds in the same country were living out in the fields, keeping watch over their flock by night. | attested | LUK.2:8 | Direct |
| An angel of the Lord stood before them, the glory of the Lord shone around them, and they were greatly afraid. | attested | LUK.2:9 | Direct |
| The angel told them not to be afraid and brought good tidings of great joy which will be to all people. | attested | LUK.2:10 | Direct |
| There is born this day in the city of David a Savior, who is Christ the Lord. | attested | LUK.2:11 | Direct |
| The sign given is a Babe wrapped in swaddling cloths, lying in a manger. | attested | LUK.2:12 | Direct |
| A multitude of the heavenly host praised God, saying glory to God in the highest, and on earth peace, goodwill toward men. | attested | LUK.2:13, LUK.2:14 | Direct |
| When the angels had gone away from them into heaven, the shepherds went to Bethlehem to see this thing which the Lord had made known to them. | attested | LUK.2:15 | Direct |
| They came with haste and found Mary and Joseph, and the Babe lying in a manger. | attested | LUK.2:16 | Direct |
| When they had seen Him, they made widely known the saying which was told them concerning this Child. | attested | LUK.2:17 | Direct |
| All those who heard it marveled at those things which were told them by the shepherds. | attested | LUK.2:18 | Direct |
| Mary kept all these things and pondered them in her heart. | attested | LUK.2:19 | Direct |
| The shepherds returned, glorifying and praising God for all the things that they had heard and seen, as it was told them. | attested | LUK.2:20 | Direct |
| Reading the manger as an inversion of imperial or Davidic honor fails in this span. | speculative | LUK.2:7, LUK.2:12 | The text states no room in the inn as the cause and calls the wrapped Babe a sign, without naming a reversed rank. |
