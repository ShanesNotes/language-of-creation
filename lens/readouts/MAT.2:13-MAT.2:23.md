---
schemaId: loc.lens-readout.v1
pericopeId: MAT.2:13-MAT.2:23
citation: Matthew 2:13–23
bookCode: MAT
chapterIds: [MAT.2]
historicalArc:
  genre: infancy narrative; flight to Egypt, Herod's slaughter, return to Israel and Nazareth
  actors: an angel of the Lord; Joseph; the young Child and His mother; Herod; the wise men already departed; male children in Bethlehem; Archelaus; Jeremiah the prophet as cited
  sequence: "after the wise men departed, an angel told Joseph to take the Child and His mother, flee to Egypt, and stay until word, for Herod would seek to destroy the Child; Joseph rose by night and departed to Egypt, and was there until Herod's death, that Out of Egypt I called My Son might be fulfilled; Herod, seeing he was deceived, killed the male children in Bethlehem two years old and under; Jeremiah's voice in Ramah is cited; when Herod was dead, an angel in Egypt told Joseph to go to the land of Israel, for those who sought the Child's life were dead; Joseph came into the land of Israel, feared Archelaus in Judea, was warned, turned aside to Galilee, and dwelt in Nazareth, that He shall be called a Nazarene might be fulfilled"
  norms: stay in Egypt until the angel brings word; go to the land of Israel when the seekers are dead
  ending: they dwell in Nazareth; Archelaus still reigns in Judea
moves:
  - id: M1
    description: take the Child and His mother by night into Egypt and stay until Herod's death
    operator: descend-return
    roles:
      formBearer: the young Child
      formServer: Joseph who rises and goes
      formDissolver: Herod who seeks to destroy
      law: flee to Egypt, and stay there until I bring you word
    discriminators:
      telos: keep the Child from Herod
      boundedness: Egypt until Herod's death
      trajectory: loop begun — into Egypt; the return is spoken as fulfilled and then enacted
      reference: Out of Egypt I called My Son names the same Child, not Egypt as His identity
    witness: MAT.2:13-15
  - id: M2
    description: Herod kills the male children in Bethlehem two years old and under; Jeremiah's lament is cited
    operator: invert
    roles:
      formBearer: the male children of Bethlehem
      formServer: none named
      formDissolver: Herod
      law: none named as a kept ordinance; the cited word is Rachel weeping because they are no more
    discriminators:
      telos: Herod's anger spends itself on the children of Bethlehem
      boundedness: Bethlehem and its districts; two years old and under
      trajectory: ray of death; no return of those children is told
      reference: the wise men's time-measure is used, not fused with the Child who has already gone
    witness: MAT.2:16-18
  - id: M3
    description: after Herod's death, come from Egypt into the land of Israel, then turn aside to Nazareth
    operator: descend-return
    roles:
      formBearer: the young Child
      formServer: Joseph
      formDissolver: none named
      law: go to the land of Israel, for those who sought the young Child's life are dead
    discriminators:
      telos: bring the same Child back from Egypt into Israel
      boundedness: the land of Israel; then Galilee, a city called Nazareth
      trajectory: loop closed — out of Egypt into Israel as the same Child
      reference: He shall be called a Nazarene is a spoken name of place, not a vessel
    witness: MAT.2:19-23
philology:
  []
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: How long they remained in Egypt is told only as until Herod's death. Nazareth's prophets-citation is not unpacked.
  counterevidence: The Bethlehem children do not return. The Child's return is to Israel, then a further turn to Galilee for fear of Archelaus.
  failedScalePort: Egypt is not a cosmic underworld by image. Rachel's weeping is not a second cosmology.
  falsify: A close that left the Child in Egypt, or that made Herod's slaughter the last word without the return to Israel, would revise the reading.
confidenceLedger:
  - id: c1
    claim: An angel of the Lord told Joseph to take the young Child and His mother, flee to Egypt, and stay there until word, for Herod would seek the Child to destroy Him.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.2:13}]
    inference: null
  - id: c2
    claim: Joseph rose, took the young Child and His mother by night, departed for Egypt, and was there until the death of Herod, that it might be fulfilled, Out of Egypt I called My Son.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.2:14}, {grade: OSB, ref: MAT.2:15}]
    inference: null
  - id: c3
    claim: Herod, seeing he was deceived by the wise men, put to death all the male children in Bethlehem and its districts, from two years old and under.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.2:16}]
    inference: null
  - id: c4
    claim: Then was fulfilled Jeremiah's word of a voice in Ramah, Rachel weeping for her children because they are no more.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.2:17}, {grade: OSB, ref: MAT.2:18}]
    inference: null
  - id: c5
    claim: When Herod was dead, an angel in Egypt told Joseph to take the Child and His mother and go to the land of Israel, for those who sought the Child's life were dead; he came into the land of Israel.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.2:19}, {grade: OSB, ref: MAT.2:20}, {grade: OSB, ref: MAT.2:21}]
    inference: null
  - id: c6
    claim: Hearing that Archelaus reigned in Judea, he was afraid, was warned in a dream, turned aside into Galilee, and dwelt in Nazareth, that He shall be called a Nazarene might be fulfilled.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.2:22}, {grade: OSB, ref: MAT.2:23}]
    inference: null
  - id: c7
    claim: The same Child is taken into Egypt to escape destruction and is brought back into the land of Israel after Herod is dead.
    rating: derived
    evidence: [{grade: OSB, ref: MAT.2:14}, {grade: OSB, ref: MAT.2:15}, {grade: OSB, ref: MAT.2:21}]
    inference: "2:14–15 locate Him in Egypt until Herod's death, with Out of Egypt I called My Son; 2:21 has Joseph come with Him into the land of Israel."
  - id: c8
    claim: Egypt is a preserving vessel that contains the Child through the span's close.
    rating: speculative
    evidence: [{grade: OSB, ref: MAT.2:15}, {grade: OSB, ref: MAT.2:21}]
    inference: He leaves Egypt; containing through the close is not shown; capped out.
textDefects:
  []
projection:
  status: approved
  note: "The same Child is taken into Egypt to escape destruction and is brought back into the land of Israel after Herod is dead. An angel told Joseph to take the Child and His mother, flee to Egypt, and stay until word, for Herod would seek to destroy Him (Matthew 2:13). He departed by night and was there until Herod's death, that Out of Egypt I called My Son might be fulfilled (Matthew 2:14–15). Herod killed the male children in Bethlehem two years old and under (Matthew 2:16). When Herod was dead, they came into the land of Israel, then, fearing Archelaus, dwelt in Nazareth (Matthew 2:19–23)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Matthew 2:13–23 — Symbolic Lens

**Span:** MAT.2:13–MAT.2:23  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** infancy narrative; flight to Egypt, Herod's slaughter, return to Israel and Nazareth

**Actors and stated stakes:** an angel of the Lord; Joseph; the young Child and His mother; Herod; the wise men already departed; male children in Bethlehem; Archelaus; Jeremiah the prophet as cited

**Narrative or argumentative sequence:**

1. after the wise men departed, an angel told Joseph to take the Child and His mother, flee to Egypt, and stay until word, for Herod would seek to destroy the Child.
2. Joseph rose by night and departed to Egypt, and was there until Herod's death, that Out of Egypt I called My Son might be fulfilled.
3. Herod, seeing he was deceived, killed the male children in Bethlehem two years old and under.
4. Jeremiah's voice in Ramah is cited.
5. when Herod was dead, an angel in Egypt told Joseph to go to the land of Israel, for those who sought the Child's life were dead.
6. Joseph came into the land of Israel, feared Archelaus in Judea, was warned, turned aside to Galilee, and dwelt in Nazareth, that He shall be called a Nazarene might be fulfilled.

**Explicit norms and causes:** stay in Egypt until the angel brings word; go to the land of Israel when the seekers are dead

**Ending or unresolved state:** they dwell in Nazareth; Archelaus still reigns in Judea

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| take the Child and His mother by night into Egypt and stay until Herod's death | descend / return; law = flee to Egypt, and stay there until I bring you word | telos: keep the Child from Herod; boundedness: Egypt until Herod's death; trajectory: loop begun — into Egypt; the return is spoken as fulfilled and then enacted; reference: Out of Egypt I called My Son names the same Child, not Egypt as His identity | MAT.2:13-15 |
| Herod kills the male children in Bethlehem two years old and under; Jeremiah's lament is cited | invert; law = none named as a kept ordinance; the cited word is Rachel weeping because they are no more | telos: Herod's anger spends itself on the children of Bethlehem; boundedness: Bethlehem and its districts; two years old and under; trajectory: ray of death; no return of those children is told; reference: the wise men's time-measure is used, not fused with the Child who has already gone | MAT.2:16-18 |
| after Herod's death, come from Egypt into the land of Israel, then turn aside to Nazareth | descend / return; law = go to the land of Israel, for those who sought the young Child's life are dead | telos: bring the same Child back from Egypt into Israel; boundedness: the land of Israel; then Galilee, a city called Nazareth; trajectory: loop closed — out of Egypt into Israel as the same Child; reference: He shall be called a Nazarene is a spoken name of place, not a vessel | MAT.2:19-23 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** How long they remained in Egypt is told only as until Herod's death. Nazareth's prophets-citation is not unpacked.
- **Counterevidence or residue:** The Bethlehem children do not return. The Child's return is to Israel, then a further turn to Galilee for fear of Archelaus.
- **Failed scale port:** Egypt is not a cosmic underworld by image. Rachel's weeping is not a second cosmology.
- **What would falsify or revise the reading:** A close that left the Child in Egypt, or that made Herod's slaughter the last word without the return to Israel, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| An angel of the Lord told Joseph to take the young Child and His mother, flee to Egypt, and stay there until word, for Herod would seek the Child to destroy Him. | attested | MAT.2:13 | Direct |
| Joseph rose, took the young Child and His mother by night, departed for Egypt, and was there until the death of Herod, that it might be fulfilled, Out of Egypt I called My Son. | attested | MAT.2:14, MAT.2:15 | Direct |
| Herod, seeing he was deceived by the wise men, put to death all the male children in Bethlehem and its districts, from two years old and under. | attested | MAT.2:16 | Direct |
| Then was fulfilled Jeremiah's word of a voice in Ramah, Rachel weeping for her children because they are no more. | attested | MAT.2:17, MAT.2:18 | Direct |
| When Herod was dead, an angel in Egypt told Joseph to take the Child and His mother and go to the land of Israel, for those who sought the Child's life were dead; he came into the land of Israel. | attested | MAT.2:19, MAT.2:20, MAT.2:21 | Direct |
| Hearing that Archelaus reigned in Judea, he was afraid, was warned in a dream, turned aside into Galilee, and dwelt in Nazareth, that He shall be called a Nazarene might be fulfilled. | attested | MAT.2:22, MAT.2:23 | Direct |
| The same Child is taken into Egypt to escape destruction and is brought back into the land of Israel after Herod is dead. | derived | MAT.2:14, MAT.2:15, MAT.2:21 | 2:14–15 locate Him in Egypt until Herod's death, with Out of Egypt I called My Son; 2:21 has Joseph come with Him into the land of Israel. |
| Egypt is a preserving vessel that contains the Child through the span's close. | speculative | MAT.2:15, MAT.2:21 | He leaves Egypt; containing through the close is not shown; capped out. |
