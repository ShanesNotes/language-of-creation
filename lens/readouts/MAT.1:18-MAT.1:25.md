---
schemaId: loc.lens-readout.v1
pericopeId: MAT.1:18-MAT.1:25
citation: "Matthew 1:18–25"
bookCode: MAT
chapterIds: [MAT.1]
historicalArc:
  genre: "Gospel birth narrative: betrothal, discovered pregnancy, an intended private dismissal, a dream command, a cited prophetic word, and the husband's obedience in taking and naming."
  actors: "Mary, Joseph her husband, the Holy Spirit, an angel of the Lord, the Lord, the prophet, the Son named JESUS, His people"
  sequence: "After Mary was betrothed to Joseph, before they came together, she was found with child of the Holy Spirit; Joseph her husband, being just man and not wanting to make her a public example, was minded to put her away secretly; while he thought about these things, an angel of the Lord appeared to him in a dream; the angel addressed him as Joseph, son of David, told him not to be afraid to take Mary his wife, and said that which is conceived in her is of the Holy Spirit; the angel said she will bring forth a Son and Joseph shall call His name JESUS, for He will save His people from their sins; the narrator says all this was done that it might be fulfilled which was spoken by the Lord through the prophet; the cited word is that the virgin shall be with child and bear a Son, and they shall call His name Immanuel, which is translated God with us; Joseph, being aroused from sleep, did as the angel of the Lord commanded him and took to him his wife; he did not know her till she had brought forth her firstborn Son, and he called His name JESUS"
  norms: "Joseph is just and does not want to make Mary a public example; the angel commands him not to be afraid to take Mary his wife, because that which is conceived in her is of the Holy Spirit; he shall call the Son JESUS, for He will save His people from their sins; all this was done that it might be fulfilled which was spoken by the Lord through the prophet; Joseph does as the angel of the Lord commanded; he did not know her till she had brought forth her firstborn Son."
  ending: "Joseph takes Mary as his wife, does not know her till she brings forth her firstborn Son, and calls His name JESUS. The intended secret putting-away and the public example are not enacted. The promised saving of His people from their sins is not shown. How they shall call the child Immanuel beside Joseph's naming Him JESUS is not further told."
moves:
  - id: M1
    description: "Find Mary with child of the Holy Spirit before she and Joseph come together"
    operator: bound-contain
    roles:
      formBearer: "Mary, found with child while betrothed"
      formServer: "none named"
      formDissolver: "none named"
      law: "before they came together; the child is of the Holy Spirit"
    discriminators:
      telos: "Presents the birth of Jesus Christ as of the Holy Spirit, not from coming together."
      boundedness: "Betrothal and the limit before they came together; origin named as of the Holy Spirit."
      trajectory: "ray"
      reference: "participation: the child is of the Holy Spirit while Mary remains the mother found with child"
    witness: "MAT.1:18"
  - id: M2
    description: "Resolve to put Mary away secretly rather than make her a public example"
    operator: bound-contain
    roles:
      formBearer: "Mary, whose public example is at stake"
      formServer: "Joseph, being just and keeping the matter from public example"
      formDissolver: "none named"
      law: "being just; not wanting to make her a public example"
    discriminators:
      telos: "Being just, he does not want to make her a public example and is minded to put her away secretly."
      boundedness: "Secret rather than public; the putting-away is only minded, not enacted."
      trajectory: "undecided"
      reference: "undecided"
    witness: "MAT.1:19"
  - id: M3
    description: "Command Joseph in a dream not to fear taking Mary and to name the son JESUS"
    operator: invert
    roles:
      formBearer: "Mary as wife; that which is conceived in her"
      formServer: "an angel of the Lord, speaking in the dream"
      formDissolver: "none named"
      law: "do not be afraid to take Mary your wife; the conceived is of the Holy Spirit; call His name JESUS, for He will save His people from their sins"
    discriminators:
      telos: "Joseph is not to fear taking Mary his wife; the Son named JESUS will save His people from their sins."
      boundedness: "A dream appearance to Joseph, son of David; the command to take Mary as wife and to name the child."
      trajectory: "undecided"
      reference: "participation: Joseph is addressed as son of David; the child is of the Holy Spirit; the name JESUS is tied to saving His people from their sins"
    witness: "MAT.1:20-MAT.1:21"
  - id: M4
    description: "Declare all this done to fulfill what the Lord spoke through the prophet about the virgin and Immanuel"
    operator: bound-contain
    roles:
      formBearer: "the virgin and the Son called Immanuel"
      formServer: "the Lord, speaking through the prophet"
      formDissolver: "none named"
      law: "what was spoken by the Lord through the prophet"
    discriminators:
      telos: "All this was done that it might be fulfilled which was spoken by the Lord through the prophet."
      boundedness: "The events are kept as fulfillment of that spoken word; the virgin with child and the name Immanuel."
      trajectory: "ray"
      reference: "participation: Immanuel is translated God with us, keeping the name and the gloss distinct while the event fulfills the word"
    witness: "MAT.1:22-MAT.1:23"
  - id: M5
    description: "Take Mary as wife, not know her till she bears her firstborn, and name him JESUS"
    operator: bound-contain
    roles:
      formBearer: "Mary as wife; her firstborn Son"
      formServer: "Joseph, doing as the angel commanded"
      formDissolver: "none named"
      law: "the angel of the Lord commanded him; he did not know her till she had brought forth; he called His name JESUS"
    discriminators:
      telos: "Joseph does as the angel commanded: he takes his wife, does not know her till the birth, and names the firstborn JESUS."
      boundedness: "The time-limit till she had brought forth her firstborn Son; taking her as wife; the commanded name."
      trajectory: "ray"
      reference: "participation: he takes her as wife yet does not know her till the birth, and he names as commanded"
    witness: "MAT.1:24-MAT.1:25"
philology:
  - term: "JESUS, for He will save His people from their sins"
    rootFamily: "in-text name-cause: the commanded name is given because He will save"
    grammaticalWork: "the for-clause etymologizes the name JESUS as the reason Joseph shall call the Son that name"
    translationGap: "stored English does not show a Hebrew or Greek root joining the name to save; the causal for-clause carries the link"
    status: "attested as English name-cause; source-language root unverified"
  - term: "Immanuel, which is translated, God with us"
    rootFamily: "in-text translation gloss of the cited name"
    grammaticalWork: "the narrator translates Immanuel and thereby names the child God with us without replacing the name JESUS"
    translationGap: "none claimed; the span itself supplies the gloss"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the prophet, date the birth, unfold Joseph's being son of David as a genealogy, or specify the legal steps of putting away beyond secret versus public example."
  counterevidence: "The text calls Joseph just and does not present his minded secret putting-away as an enacted violation of the betrothal."
  failedScalePort: "Immanuel is translated God with us in this span and does not enact a second-scale presence beside the naming, so no heaven-and-earth port is claimed."
  falsify: "A telling in which Joseph knew Mary before the birth, or in which he completed the secret putting-away, would overturn the till-birth limit and the reversal of his plan."
confidenceLedger:
  - id: c1
    claim: "After His mother Mary was betrothed to Joseph, before they came together, she was found with child of the Holy Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.1:18'}]
    inference: null
  - id: c2
    claim: "Joseph her husband, being just man and not wanting to make her a public example, was minded to put her away secretly."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.1:19'}]
    inference: null
  - id: c3
    claim: "While Joseph thought about these things, an angel of the Lord appeared to him in a dream, saying he should not be afraid to take Mary his wife, for that which is conceived in her is of the Holy Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.1:20'}]
    inference: null
  - id: c4
    claim: "The angel said she will bring forth a Son, and Joseph shall call His name JESUS, for He will save His people from their sins."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.1:21'}]
    inference: null
  - id: c5
    claim: "All this was done that it might be fulfilled which was spoken by the Lord through the prophet."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.1:22'}]
    inference: null
  - id: c6
    claim: "The cited word says the virgin shall be with child and bear a Son, and they shall call His name Immanuel, which is translated God with us."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.1:23'}]
    inference: null
  - id: c7
    claim: "Joseph, being aroused from sleep, did as the angel of the Lord commanded him and took to him his wife."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.1:24'}]
    inference: null
  - id: c8
    claim: "Joseph did not know her till she had brought forth her firstborn Son, and he called His name JESUS."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.1:25'}]
    inference: null
  - id: c9
    claim: "Joseph does not carry out the secret putting-away he had been minded to do; after the dream he takes Mary as his wife."
    rating: derived
    evidence: [{grade: OSB, ref: 'MAT.1:19'}, {grade: OSB, ref: 'MAT.1:20'}, {grade: OSB, ref: 'MAT.1:24'}]
    inference: "He is only minded to put her away secretly in MAT.1:19; the angel tells him to take her in MAT.1:20, and MAT.1:24 shows him taking her as commanded, so the dismissal is not what he enacts."
  - id: c10
    claim: "Joseph's sleep is not shown as a descent into a dissolving state from which he returns as a renewed form."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.1:20'}, {grade: OSB, ref: 'MAT.1:24'}]
    inference: "The span uses the dream as the medium of the angel's command and waking as the cue that he did as commanded, without narrating a lower world."
textDefects:
  - ref: MAT.1:19
    kind: split
    note: "stored English reads 'being just man' with the article a dropped before just"
projection:
  status: approved
  note: "After His mother Mary was betrothed to Joseph, before they came together, she was found with child of the Holy Spirit (Matthew 1:18). Joseph her husband, being just man and not wanting to make her a public example, was minded to put her away secretly (Matthew 1:19). While Joseph thought about these things, an angel of the Lord appeared to him in a dream, saying he should not be afraid to take Mary his wife, for that which is conceived in her is of the Holy Spirit (Matthew 1:20)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: [invert]
  threadClaims:
    invert: [c9]
---

# Matthew 1:18–25 — Symbolic Lens

**Span:** MAT.1:18–MAT.1:25  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel birth narrative: betrothal, discovered pregnancy, an intended private dismissal, a dream command, a cited prophetic word, and the husband's obedience in taking and naming.

**Actors and stated stakes:** Mary, Joseph her husband, the Holy Spirit, an angel of the Lord, the Lord, the prophet, the Son named JESUS, His people

**Narrative or argumentative sequence:**

1. After Mary was betrothed to Joseph, before they came together, she was found with child of the Holy Spirit.
2. Joseph her husband, being just man and not wanting to make her a public example, was minded to put her away secretly.
3. while he thought about these things, an angel of the Lord appeared to him in a dream.
4. the angel addressed him as Joseph, son of David, told him not to be afraid to take Mary his wife, and said that which is conceived in her is of the Holy Spirit.
5. the angel said she will bring forth a Son and Joseph shall call His name JESUS, for He will save His people from their sins.
6. the narrator says all this was done that it might be fulfilled which was spoken by the Lord through the prophet.
7. the cited word is that the virgin shall be with child and bear a Son, and they shall call His name Immanuel, which is translated God with us.
8. Joseph, being aroused from sleep, did as the angel of the Lord commanded him and took to him his wife.
9. he did not know her till she had brought forth her firstborn Son, and he called His name JESUS.

**Explicit norms and causes:** Joseph is just and does not want to make Mary a public example; the angel commands him not to be afraid to take Mary his wife, because that which is conceived in her is of the Holy Spirit; he shall call the Son JESUS, for He will save His people from their sins; all this was done that it might be fulfilled which was spoken by the Lord through the prophet; Joseph does as the angel of the Lord commanded; he did not know her till she had brought forth her firstborn Son.

**Ending or unresolved state:** Joseph takes Mary as his wife, does not know her till she brings forth her firstborn Son, and calls His name JESUS. The intended secret putting-away and the public example are not enacted. The promised saving of His people from their sins is not shown. How they shall call the child Immanuel beside Joseph's naming Him JESUS is not further told.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Find Mary with child of the Holy Spirit before she and Joseph come together | bound / contain; law = before they came together; the child is of the Holy Spirit | telos: Presents the birth of Jesus Christ as of the Holy Spirit, not from coming together.; boundedness: Betrothal and the limit before they came together; origin named as of the Holy Spirit.; trajectory: ray; reference: participation: the child is of the Holy Spirit while Mary remains the mother found with child | MAT.1:18 |
| Resolve to put Mary away secretly rather than make her a public example | bound / contain; law = being just; not wanting to make her a public example | telos: Being just, he does not want to make her a public example and is minded to put her away secretly.; boundedness: Secret rather than public; the putting-away is only minded, not enacted.; trajectory: undecided; reference: undecided | MAT.1:19 |
| Command Joseph in a dream not to fear taking Mary and to name the son JESUS | invert; law = do not be afraid to take Mary your wife; the conceived is of the Holy Spirit; call His name JESUS, for He will save His people from their sins | telos: Joseph is not to fear taking Mary his wife; the Son named JESUS will save His people from their sins.; boundedness: A dream appearance to Joseph, son of David; the command to take Mary as wife and to name the child.; trajectory: undecided; reference: participation: Joseph is addressed as son of David; the child is of the Holy Spirit; the name JESUS is tied to saving His people from their sins | MAT.1:20-MAT.1:21 |
| Declare all this done to fulfill what the Lord spoke through the prophet about the virgin and Immanuel | bound / contain; law = what was spoken by the Lord through the prophet | telos: All this was done that it might be fulfilled which was spoken by the Lord through the prophet.; boundedness: The events are kept as fulfillment of that spoken word; the virgin with child and the name Immanuel.; trajectory: ray; reference: participation: Immanuel is translated God with us, keeping the name and the gloss distinct while the event fulfills the word | MAT.1:22-MAT.1:23 |
| Take Mary as wife, not know her till she bears her firstborn, and name him JESUS | bound / contain; law = the angel of the Lord commanded him; he did not know her till she had brought forth; he called His name JESUS | telos: Joseph does as the angel commanded: he takes his wife, does not know her till the birth, and names the firstborn JESUS.; boundedness: The time-limit till she had brought forth her firstborn Son; taking her as wife; the commanded name.; trajectory: ray; reference: participation: he takes her as wife yet does not know her till the birth, and he names as commanded | MAT.1:24-MAT.1:25 |

## Philology notes

- **Term or formula:** JESUS, for He will save His people from their sins.
- **Root-family or textual relation:** in-text name-cause: the commanded name is given because He will save.
- **Grammatical work performed:** the for-clause etymologizes the name JESUS as the reason Joseph shall call the Son that name.
- **Translation gap and verification status:** stored English does not show a Hebrew or Greek root joining the name to save; the causal for-clause carries the link; attested as English name-cause; source-language root unverified.

- **Term or formula:** Immanuel, which is translated, God with us.
- **Root-family or textual relation:** in-text translation gloss of the cited name.
- **Grammatical work performed:** the narrator translates Immanuel and thereby names the child God with us without replacing the name JESUS.
- **Translation gap and verification status:** none claimed; the span itself supplies the gloss; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not name the prophet, date the birth, unfold Joseph's being son of David as a genealogy, or specify the legal steps of putting away beyond secret versus public example.
- **Counterevidence or residue:** The text calls Joseph just and does not present his minded secret putting-away as an enacted violation of the betrothal.
- **Failed scale port:** Immanuel is translated God with us in this span and does not enact a second-scale presence beside the naming, so no heaven-and-earth port is claimed.
- **What would falsify or revise the reading:** A telling in which Joseph knew Mary before the birth, or in which he completed the secret putting-away, would overturn the till-birth limit and the reversal of his plan.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| After His mother Mary was betrothed to Joseph, before they came together, she was found with child of the Holy Spirit. | attested | MAT.1:18 | Direct |
| Joseph her husband, being just man and not wanting to make her a public example, was minded to put her away secretly. | attested | MAT.1:19 | Direct |
| While Joseph thought about these things, an angel of the Lord appeared to him in a dream, saying he should not be afraid to take Mary his wife, for that which is conceived in her is of the Holy Spirit. | attested | MAT.1:20 | Direct |
| The angel said she will bring forth a Son, and Joseph shall call His name JESUS, for He will save His people from their sins. | attested | MAT.1:21 | Direct |
| All this was done that it might be fulfilled which was spoken by the Lord through the prophet. | attested | MAT.1:22 | Direct |
| The cited word says the virgin shall be with child and bear a Son, and they shall call His name Immanuel, which is translated God with us. | attested | MAT.1:23 | Direct |
| Joseph, being aroused from sleep, did as the angel of the Lord commanded him and took to him his wife. | attested | MAT.1:24 | Direct |
| Joseph did not know her till she had brought forth her firstborn Son, and he called His name JESUS. | attested | MAT.1:25 | Direct |
| Joseph does not carry out the secret putting-away he had been minded to do; after the dream he takes Mary as his wife. | derived | MAT.1:19, MAT.1:20, MAT.1:24 | He is only minded to put her away secretly in MAT.1:19; the angel tells him to take her in MAT.1:20, and MAT.1:24 shows him taking her as commanded, so the dismissal is not what he enacts. |
| Joseph's sleep is not shown as a descent into a dissolving state from which he returns as a renewed form. | speculative | MAT.1:20, MAT.1:24 | The span uses the dream as the medium of the angel's command and waking as the cue that he did as commanded, without narrating a lower world. |
