---
schemaId: loc.lens-readout.v1
pericopeId: LUK.4:16-LUK.4:22
citation: "Luke 4:16–22"
bookCode: LUK
chapterIds: [LUK.4]
historicalArc:
  genre: "Gospel narrative of a Sabbath synagogue reading in Nazareth and the hearers’ first response."
  actors: "Jesus, the attendant, all who were in the synagogue"
  sequence: "He came to Nazareth, where He had been brought up; as His custom was, He went into the synagogue on the Sabbath day and stood up to read; He was handed the book of the prophet Isaiah, opened it, and found the place where it was written; the writing says the Spirit of the LORD is upon the speaker, who is anointed to preach the gospel to the poor, sent to heal the brokenhearted, to proclaim liberty to captives and recovery of sight to the blind, to set at liberty the oppressed, and to proclaim the acceptable year of the LORD; He closed the book, gave it back to the attendant, and sat down; the eyes of all in the synagogue were fixed on Him; He began to say that today this Scripture is fulfilled in their hearing; all bore witness to Him and marveled at the gracious words from His mouth; they asked whether this is Joseph’s son"
  norms: "His custom of synagogue attendance on the Sabbath; standing up to read; the book of the prophet Isaiah as what is handed, opened, and found written; Scripture as something that can be fulfilled; the Spirit of the LORD, anointing, and sending as the writing’s named cause."
  ending: "All bore witness and marveled at the gracious words from His mouth, then asked whether this is Joseph’s son; the span does not record His reply or any later deed."
moves:
  - id: M1
    description: "Come to Nazareth and, as custom, enter the synagogue on the Sabbath and stand up to read"
    operator: bound-contain
    roles:
      formBearer: "Jesus, whose upbringing-place and custom frame the entry"
      formServer: "none named"
      formDissolver: "none named"
      law: "His custom of going into the synagogue on the Sabbath day to read"
    discriminators:
      telos: "He stood up to read"
      boundedness: "Nazareth where He had been brought up; the synagogue; the Sabbath day; custom"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.4:16"
  - id: M2
    description: "Receive the book of Isaiah, open it, and read the written Spirit-anointing and sending to the poor, captives, blind, and oppressed, including the acceptable year of the LORD"
    operator: bound-contain
    roles:
      formBearer: "the written Me whose anointing and sending the found place names, toward the poor, brokenhearted, captives, blind, and oppressed"
      formServer: "the Spirit of the LORD, upon the speaker, by whom the LORD has anointed and sent him"
      formDissolver: "none named"
      law: "the found written place in the book of the prophet Isaiah"
    discriminators:
      telos: "preach the gospel to the poor, heal the brokenhearted, proclaim liberty to captives, recovery of sight to the blind, set at liberty the oppressed, and proclaim the acceptable year of the LORD"
      boundedness: "the book of the prophet Isaiah; the place where it was written"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.4:17-LUK.4:19"
  - id: M3
    description: "Close the book, give it back to the attendant, sit down, and declare that today this Scripture is fulfilled in their hearing"
    operator: bound-contain
    roles:
      formBearer: "this Scripture, whose fulfillment is now claimed"
      formServer: "Jesus, who locates that fulfillment in their hearing today"
      formDissolver: "none named"
      law: "Today this Scripture is fulfilled in your hearing"
    discriminators:
      telos: "this Scripture is fulfilled"
      boundedness: "Today; in your hearing; the synagogue after the book is closed and given back"
      trajectory: "undecided"
      reference: "participation — He keeps this Scripture named as Scripture while locating its fulfillment in their hearing"
    witness: "LUK.4:20-LUK.4:21"
  - id: M4
    description: "Bear witness and marvel at the gracious words from His mouth, and ask whether this is Joseph’s son"
    operator: test
    roles:
      formBearer: "Jesus, identified by gracious words and by the Joseph’s-son question"
      formServer: "none named"
      formDissolver: "none named"
      law: "the parentage they name, Joseph’s son"
    discriminators:
      telos: "undecided — they bear witness and marvel, and they also ask if this is Joseph’s son"
      boundedness: "all who react; the father-name Joseph"
      trajectory: "undecided"
      reference: "undecided — they name Joseph as father after the writing named the LORD’s Spirit, without showing one source replacing the other"
    witness: "LUK.4:22"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span withholds any answer to the Joseph’s-son question and never enacts the quoted healings, while that parentage stays a genealogical identification and the acceptable year stays a named calendar phrase rather than a counted chronology."
  counterevidence: "All bore witness and marveled at the gracious words even as they identified Him as Joseph’s son, so the synagogue’s response does not sit cleanly as reception or rejection of the anointed Me."
  failedScalePort: "The written program of healing the brokenhearted, freeing captives, and recovering sight does not reappear as bodily events here, so that restoration relation does not port from the quotation to enacted deeds in this span."
  falsify: "The reading would need revision if He had kept the book and claimed to replace Isaiah, if He had located fulfillment outside today and their hearing, or if they had not asked whether He was Joseph’s son."
confidenceLedger:
  - id: c1
    claim: "He came to Nazareth, where He had been brought up, and as His custom was went into the synagogue on the Sabbath day and stood up to read."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:16'}]
    inference: null
  - id: c2
    claim: "He was handed the book of the prophet Isaiah, opened it, and found the place where it was written."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:17'}]
    inference: null
  - id: c3
    claim: "The found writing says the Spirit of the LORD is upon the speaker because He has anointed him to preach the gospel to the poor, and has sent him to heal the brokenhearted, proclaim liberty to the captives, recovery of sight to the blind, and set at liberty those who are oppressed."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:18'}]
    inference: null
  - id: c4
    claim: "The found writing continues, to proclaim the acceptable year of the LORD."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:19'}]
    inference: null
  - id: c5
    claim: "He closed the book, gave it back to the attendant, and sat down, and the eyes of all who were in the synagogue were fixed on Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:20'}]
    inference: null
  - id: c6
    claim: "He began to say to them, Today this Scripture is fulfilled in your hearing."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:21'}]
    inference: null
  - id: c7
    claim: "All bore witness to Him and marveled at the gracious words which proceeded out of His mouth."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:22'}]
    inference: null
  - id: c8
    claim: "They said, Is this not Joseph’s son?"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:22'}]
    inference: null
  - id: c10
    claim: "A parody reading in which Joseph’s son copies and displaces the Spirit-anointed Me fails because the synagogue also bears witness and marvels, and they do not voice a counterfeit of the Isaiah formula."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.4:18'}, {grade: OSB, ref: 'LUK.4:22'}]
    inference: "Reflect-parody needs a pliable copy used to attack a source; this span gives a parentage question beside gracious-word marvel, not a counterfeit anointing formula."
textDefects:
  - ref: LUK.4:18
    kind: mash
    note: "punctuation glued to next word"
projection:
  status: approved
  note: "He came to Nazareth, where He had been brought up, and as His custom was went into the synagogue on the Sabbath day and stood up to read (Luke 4:16). He was handed the book of the prophet Isaiah, opened it, and found the place where it was written (Luke 4:17). The found writing says the Spirit of the LORD is upon the speaker because He has anointed him to preach the gospel to the poor, and has sent him to heal the brokenhearted, proclaim liberty to the captives, recovery of sight to the blind, and set at liberty those who are oppressed (Luke 4:18)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Luke 4:16–22 — Symbolic Lens

**Span:** LUK.4:16–LUK.4:22  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of a Sabbath synagogue reading in Nazareth and the hearers’ first response.

**Actors and stated stakes:** Jesus, the attendant, all who were in the synagogue

**Narrative or argumentative sequence:**

1. He came to Nazareth, where He had been brought up.
2. as His custom was, He went into the synagogue on the Sabbath day and stood up to read.
3. He was handed the book of the prophet Isaiah, opened it, and found the place where it was written.
4. the writing says the Spirit of the LORD is upon the speaker, who is anointed to preach the gospel to the poor, sent to heal the brokenhearted, to proclaim liberty to captives and recovery of sight to the blind, to set at liberty the oppressed, and to proclaim the acceptable year of the LORD.
5. He closed the book, gave it back to the attendant, and sat down.
6. the eyes of all in the synagogue were fixed on Him.
7. He began to say that today this Scripture is fulfilled in their hearing.
8. all bore witness to Him and marveled at the gracious words from His mouth.
9. they asked whether this is Joseph’s son.

**Explicit norms and causes:** His custom of synagogue attendance on the Sabbath; standing up to read; the book of the prophet Isaiah as what is handed, opened, and found written; Scripture as something that can be fulfilled; the Spirit of the LORD, anointing, and sending as the writing’s named cause.

**Ending or unresolved state:** All bore witness and marveled at the gracious words from His mouth, then asked whether this is Joseph’s son; the span does not record His reply or any later deed.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Come to Nazareth and, as custom, enter the synagogue on the Sabbath and stand up to read | bound / contain; law = His custom of going into the synagogue on the Sabbath day to read | telos: He stood up to read; boundedness: Nazareth where He had been brought up; the synagogue; the Sabbath day; custom; trajectory: undecided; reference: undecided | LUK.4:16 |
| Receive the book of Isaiah, open it, and read the written Spirit-anointing and sending to the poor, captives, blind, and oppressed, including the acceptable year of the LORD | bound / contain; law = the found written place in the book of the prophet Isaiah | telos: preach the gospel to the poor, heal the brokenhearted, proclaim liberty to captives, recovery of sight to the blind, set at liberty the oppressed, and proclaim the acceptable year of the LORD; boundedness: the book of the prophet Isaiah; the place where it was written; trajectory: undecided; reference: undecided | LUK.4:17-LUK.4:19 |
| Close the book, give it back to the attendant, sit down, and declare that today this Scripture is fulfilled in their hearing | bound / contain; law = Today this Scripture is fulfilled in your hearing | telos: this Scripture is fulfilled; boundedness: Today; in your hearing; the synagogue after the book is closed and given back; trajectory: undecided; reference: participation — He keeps this Scripture named as Scripture while locating its fulfillment in their hearing | LUK.4:20-LUK.4:21 |
| Bear witness and marvel at the gracious words from His mouth, and ask whether this is Joseph’s son | test; law = the parentage they name, Joseph’s son | telos: undecided — they bear witness and marvel, and they also ask if this is Joseph’s son; boundedness: all who react; the father-name Joseph; trajectory: undecided; reference: undecided — they name Joseph as father after the writing named the LORD’s Spirit, without showing one source replacing the other | LUK.4:22 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span withholds any answer to the Joseph’s-son question and never enacts the quoted healings, while that parentage stays a genealogical identification and the acceptable year stays a named calendar phrase rather than a counted chronology.
- **Counterevidence or residue:** All bore witness and marveled at the gracious words even as they identified Him as Joseph’s son, so the synagogue’s response does not sit cleanly as reception or rejection of the anointed Me.
- **Failed scale port:** The written program of healing the brokenhearted, freeing captives, and recovering sight does not reappear as bodily events here, so that restoration relation does not port from the quotation to enacted deeds in this span.
- **What would falsify or revise the reading:** The reading would need revision if He had kept the book and claimed to replace Isaiah, if He had located fulfillment outside today and their hearing, or if they had not asked whether He was Joseph’s son.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He came to Nazareth, where He had been brought up, and as His custom was went into the synagogue on the Sabbath day and stood up to read. | attested | LUK.4:16 | Direct |
| He was handed the book of the prophet Isaiah, opened it, and found the place where it was written. | attested | LUK.4:17 | Direct |
| The found writing says the Spirit of the LORD is upon the speaker because He has anointed him to preach the gospel to the poor, and has sent him to heal the brokenhearted, proclaim liberty to the captives, recovery of sight to the blind, and set at liberty those who are oppressed. | attested | LUK.4:18 | Direct |
| The found writing continues, to proclaim the acceptable year of the LORD. | attested | LUK.4:19 | Direct |
| He closed the book, gave it back to the attendant, and sat down, and the eyes of all who were in the synagogue were fixed on Him. | attested | LUK.4:20 | Direct |
| He began to say to them, Today this Scripture is fulfilled in your hearing. | attested | LUK.4:21 | Direct |
| All bore witness to Him and marveled at the gracious words which proceeded out of His mouth. | attested | LUK.4:22 | Direct |
| They said, Is this not Joseph’s son? | attested | LUK.4:22 | Direct |
| A parody reading in which Joseph’s son copies and displaces the Spirit-anointed Me fails because the synagogue also bears witness and marvels, and they do not voice a counterfeit of the Isaiah formula. | speculative | LUK.4:18, LUK.4:22 | Reflect-parody needs a pliable copy used to attack a source; this span gives a parentage question beside gracious-word marvel, not a counterfeit anointing formula. |
