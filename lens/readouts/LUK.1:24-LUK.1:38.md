---
schemaId: loc.lens-readout.v1
pericopeId: LUK.1:24-LUK.1:38
citation: "Luke 1:24–38"
bookCode: LUK
chapterIds: [LUK.1]
historicalArc:
  genre: "infancy narrative; Elizabeth conceives, Gabriel speaks to Mary in Nazareth"
  actors: "Elizabeth; Gabriel; Mary; Joseph of David's house as named; the Lord God"
  sequence: "after those days Elizabeth conceived and hid five months, the Lord took away her reproach; in the sixth month Gabriel was sent to Nazareth to Mary, a virgin betrothed to Joseph; he said rejoice highly favored, the Lord is with you; she was troubled; do not be afraid, you will conceive in your womb and bring forth a Son, Jesus, Son of the Highest, throne of David, no end of kingdom; Mary asked how, since I do not know a man; Holy Spirit will come upon you, power of the Highest will overshadow you, the Holy One born will be called Son of God; Elizabeth your relative has conceived in her old age, sixth month for her who was called barren; with God nothing impossible; Mary said behold the maidservant, let it be to me according to your word; the angel departed"
  norms: "let it be to me according to your word; with God nothing will be impossible"
  ending: "Mary's let-it-be; the angel departed; the birth is not yet"
moves:
  - id: M1
    description: "Elizabeth conceives in the days the Lord takes away her reproach among people"
    operator: invert
    roles:
      formBearer: "Mary / Elizabeth"
      formServer: "Gabriel"
      formDissolver: "none named"
      law: "Thus the Lord has dealt with me, to take away my reproach among people"
    discriminators:
      telos: "take away reproach by conceiving"
      boundedness: "five months of hiding"
      trajectory: "undecided"
      reference: "she conceives; she is not the Lord"
    witness: "LUK.1:24-25"
  - id: M2
    description: "Gabriel announces conception in the womb; Mary asks how; the Spirit will overshadow; she who was called barren has conceived; Mary consents"
    operator: test
    roles:
      formBearer: "Mary / Elizabeth"
      formServer: "Gabriel"
      formDissolver: "none named"
      law: "Let it be to me according to your word"
    discriminators:
      telos: "disclose whether she will receive the word"
      boundedness: "Nazareth; the womb as announced"
      trajectory: "undecided — conception is promised, birth not shown"
      reference: "overshadow is upon her; she is not the Highest"
    witness: "LUK.1:26-38"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "How the conceiving of Elizabeth relates in time to Mary's word is only the sixth month. The womb is announced, not shown as a vessel holding through a birth."
  counterevidence: "You will conceive is future in the speech. Let-it-be is consent, not a narrated remaining-in-womb through the close of birth."
  failedScalePort: "Womb is not a cosmic vessel by image. Throne of David is not a second kingdom-map here."
  falsify: "A close that left Elizabeth's reproach unnamed as taken away, or that had Mary refuse the word, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "After those days Elizabeth conceived and hid herself five months, saying the Lord had looked on her to take away her reproach among people."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.1:24'}, {grade: OSB, ref: 'LUK.1:25'}]
    inference: null
  - id: c2
    claim: "In the sixth month Gabriel was sent to Nazareth to a virgin betrothed to Joseph of the house of David; the virgin's name was Mary."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.1:26'}, {grade: OSB, ref: 'LUK.1:27'}]
    inference: null
  - id: c3
    claim: "The angel said, Rejoice, highly favored one, the Lord is with you; do not be afraid, Mary, you have found favor with God."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.1:28'}, {grade: OSB, ref: 'LUK.1:30'}]
    inference: null
  - id: c4
    claim: "Behold, you will conceive in your womb and bring forth a Son, and shall call His name JESUS. He will be called the Son of the Highest; of His kingdom there will be no end."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.1:31'}, {grade: OSB, ref: 'LUK.1:32'}, {grade: OSB, ref: 'LUK.1:33'}]
    inference: null
  - id: c5
    claim: "Mary said, How can this be, since I do not know a man? The angel said the Holy Spirit will come upon you, and the power of the Highest will overshadow you."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.1:34'}, {grade: OSB, ref: 'LUK.1:35'}]
    inference: null
  - id: c6
    claim: "Elizabeth her relative has conceived a son in her old age; this is the sixth month for her who was called barren. With God nothing will be impossible."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.1:36'}, {grade: OSB, ref: 'LUK.1:37'}]
    inference: null
  - id: c7
    claim: "Mary said, Behold the maidservant of the Lord! Let it be to me according to your word. And the angel departed from her."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.1:38'}]
    inference: null
  - id: c8
    claim: "She who was called barren has conceived; the expected reproach of barrenness is turned."
    rating: derived
    evidence: [{grade: OSB, ref: 'LUK.1:25'}, {grade: OSB, ref: 'LUK.1:36'}]
    inference: "1:25 names reproach taken away; 1:36 names her who was called barren now in the sixth month."
  - id: c9
    claim: "Mary's How can this be is answered, and she consents, Let it be to me according to your word, so the question discloses her receiving of the word."
    rating: derived
    evidence: [{grade: OSB, ref: 'LUK.1:34'}, {grade: OSB, ref: 'LUK.1:38'}]
    inference: "1:34 applies the question; 1:38 is the let-it-be that receives the word."
  - id: c10
    claim: "The womb contains the Child through the span's close."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.1:31'}, {grade: OSB, ref: 'LUK.1:38'}]
    inference: "Conceive is future in the speech; birth is not shown; capped out."
textDefects:
  []
projection:
  status: approved
  note: "She who was called barren has conceived; the expected reproach of barrenness is turned. Mary's How can this be is answered, and she consents, Let it be to me according to your word, so the question discloses her receiving of the word. Elizabeth conceived, and the Lord took away her reproach (Luke 1:24–25). Gabriel was sent to Mary in Nazareth; she will conceive in her womb a Son, Jesus, called the Son of the Highest (Luke 1:26–33). She asked how, since she did not know a man; the Spirit will overshadow her; Elizabeth, called barren, is in her sixth month (Luke 1:34–37)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: [invert]
  threadClaims:
    invert: [c8]
---

# Luke 1:24–38 — Symbolic Lens

**Span:** LUK.1:24–LUK.1:38  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** infancy narrative; Elizabeth conceives, Gabriel speaks to Mary in Nazareth

**Actors and stated stakes:** Elizabeth; Gabriel; Mary; Joseph of David's house as named; the Lord God

**Narrative or argumentative sequence:**

1. after those days Elizabeth conceived and hid five months, the Lord took away her reproach.
2. in the sixth month Gabriel was sent to Nazareth to Mary, a virgin betrothed to Joseph.
3. he said rejoice highly favored, the Lord is with you.
4. she was troubled.
5. do not be afraid, you will conceive in your womb and bring forth a Son, Jesus, Son of the Highest, throne of David, no end of kingdom.
6. Mary asked how, since I do not know a man.
7. Holy Spirit will come upon you, power of the Highest will overshadow you, the Holy One born will be called Son of God.
8. Elizabeth your relative has conceived in her old age, sixth month for her who was called barren.
9. with God nothing impossible.
10. Mary said behold the maidservant, let it be to me according to your word.
11. the angel departed.

**Explicit norms and causes:** let it be to me according to your word; with God nothing will be impossible

**Ending or unresolved state:** Mary's let-it-be; the angel departed; the birth is not yet

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Elizabeth conceives in the days the Lord takes away her reproach among people | invert; law = Thus the Lord has dealt with me, to take away my reproach among people | telos: take away reproach by conceiving; boundedness: five months of hiding; trajectory: undecided; reference: she conceives; she is not the Lord | LUK.1:24-25 |
| Gabriel announces conception in the womb; Mary asks how; the Spirit will overshadow; she who was called barren has conceived; Mary consents | test; law = Let it be to me according to your word | telos: disclose whether she will receive the word; boundedness: Nazareth; the womb as announced; trajectory: undecided — conception is promised, birth not shown; reference: overshadow is upon her; she is not the Highest | LUK.1:26-38 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** How the conceiving of Elizabeth relates in time to Mary's word is only the sixth month. The womb is announced, not shown as a vessel holding through a birth.
- **Counterevidence or residue:** You will conceive is future in the speech. Let-it-be is consent, not a narrated remaining-in-womb through the close of birth.
- **Failed scale port:** Womb is not a cosmic vessel by image. Throne of David is not a second kingdom-map here.
- **What would falsify or revise the reading:** A close that left Elizabeth's reproach unnamed as taken away, or that had Mary refuse the word, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| After those days Elizabeth conceived and hid herself five months, saying the Lord had looked on her to take away her reproach among people. | attested | LUK.1:24, LUK.1:25 | Direct |
| In the sixth month Gabriel was sent to Nazareth to a virgin betrothed to Joseph of the house of David; the virgin's name was Mary. | attested | LUK.1:26, LUK.1:27 | Direct |
| The angel said, Rejoice, highly favored one, the Lord is with you; do not be afraid, Mary, you have found favor with God. | attested | LUK.1:28, LUK.1:30 | Direct |
| Behold, you will conceive in your womb and bring forth a Son, and shall call His name JESUS. He will be called the Son of the Highest; of His kingdom there will be no end. | attested | LUK.1:31, LUK.1:32, LUK.1:33 | Direct |
| Mary said, How can this be, since I do not know a man? The angel said the Holy Spirit will come upon you, and the power of the Highest will overshadow you. | attested | LUK.1:34, LUK.1:35 | Direct |
| Elizabeth her relative has conceived a son in her old age; this is the sixth month for her who was called barren. With God nothing will be impossible. | attested | LUK.1:36, LUK.1:37 | Direct |
| Mary said, Behold the maidservant of the Lord! Let it be to me according to your word. And the angel departed from her. | attested | LUK.1:38 | Direct |
| She who was called barren has conceived; the expected reproach of barrenness is turned. | derived | LUK.1:25, LUK.1:36 | 1:25 names reproach taken away; 1:36 names her who was called barren now in the sixth month. |
| Mary's How can this be is answered, and she consents, Let it be to me according to your word, so the question discloses her receiving of the word. | derived | LUK.1:34, LUK.1:38 | 1:34 applies the question; 1:38 is the let-it-be that receives the word. |
| The womb contains the Child through the span's close. | speculative | LUK.1:31, LUK.1:38 | Conceive is future in the speech; birth is not shown; capped out. |
