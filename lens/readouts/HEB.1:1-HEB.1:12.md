---
schemaId: loc.lens-readout.v1
pericopeId: HEB.1:1-HEB.1:12
citation: "Hebrews 1:1–12"
bookCode: HEB
chapterIds: [HEB.1]
historicalArc:
  genre: "epistolary opening argument: last-days speech by the Son, then quoted speech ranking Him above the angels"
  actors: "God, the fathers, the prophets, us, His Son, the angels, the firstborn, the Majesty on high, companions, the LORD named in the quotation"
  sequence: "God spoke in time past to the fathers by the prophets at various times and in various ways; in these last days He has spoken to us by His Son; He appointed the Son heir of all things and made the worlds through Him; the Son is the brightness of His glory and the express image of His person and upholds all things by the word of His power; after He had by Himself purged our sins, He sat down at the right hand of the Majesty on high; He has become so much better than the angels, having by inheritance obtained a more excellent name than they; God never said to the angels 'You are My Son, Today I have begotten You' or 'I will be to Him a Father, And He shall be to Me a Son'; when He again brings the firstborn into the world He says let all the angels of God worship Him; of the angels He says He makes them spirits and His ministers a flame of fire; to the Son He says His throne is forever and ever and a scepter of righteousness is the scepter of His kingdom; the Son loved righteousness and hated lawlessness, therefore God, His God, anointed Him with the oil of gladness more than His companions; the LORD in the beginning laid the foundation of the earth and the heavens are the work of His hands; they will perish but He remains, and they will all grow old like a garment; like a cloak He will fold them up and they will be changed, but He is the same and His years will not fail"
  norms: "God speaks to the fathers by the prophets and in these last days by His Son; the Son is appointed heir of all things; He purged our sins by Himself; a more excellent name comes by inheritance; God did not address the Son-formulae to angels; all the angels of God are told to worship the firstborn; angels are made spirits and ministers a flame of fire; the Son's throne is forever and a scepter of righteousness is the scepter of His kingdom; He loved righteousness and hated lawlessness and is therefore anointed more than His companions; the LORD laid the earth's foundation; the addressee remains the same and His years will not fail"
  ending: "The quoted address closes with the heavens and earth folded and changed like a cloak while the addressee remains the same and His years will not fail; the span shows no reply from the angels or from us and does not carry the argument past that quotation"
moves:
  - id: M1
    description: "uphold all things by the word of His power"
    operator: bound-contain
    roles:
      formBearer: "all things"
      formServer: "none named"
      formDissolver: "none named"
      law: "the word of His power"
    discriminators:
      telos: "all things are upheld by the word of His power"
      boundedness: "the word of His power"
      trajectory: "undecided"
      reference: "participation: brightness of His glory and express image of His person, then seated at the right hand of the Majesty on high"
    witness: "HEB.1:3"
  - id: M2
    description: "prove the Son better than the angels by asking which angel God ever called Son and by commanding all the angels of God to worship the firstborn"
    operator: test
    roles:
      formBearer: "the Son's inherited name"
      formServer: "none named"
      formDissolver: "none named"
      law: "You are My Son, Today I have begotten You"
    discriminators:
      telos: "He has by inheritance obtained a more excellent name than they"
      boundedness: "the Son-formulae God never said to the angels; the command that all the angels of God worship Him"
      trajectory: "undecided"
      reference: "undecided"
    witness: "HEB.1:4-HEB.1:6"
  - id: M3
    description: "lay the foundation of the earth and the heavens as the work of His hands, then fold them up like a cloak so they perish, grow old, and are changed while He remains"
    operator: bound-contain
    roles:
      formBearer: "the earth and the heavens"
      formServer: "none named"
      formDissolver: "none named"
      law: "You are the same, And Your years will not fail"
    discriminators:
      telos: "they will be changed; You remain the same"
      boundedness: "in the beginning; the foundation of the earth; a garment and a cloak that can be folded"
      trajectory: "ray"
      reference: "undecided"
    witness: "HEB.1:10-HEB.1:12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span dates speech to time past and these last days and names inheritance without showing a calendar, an estate-law proceeding, or any descent that precedes the purge and the sitting at the right hand."
  counterevidence: "Becoming better than the angels is argued by quotations set side by side, which denies equal precedence without reversing a hierarchy or copying the angels in order to displace them."
  failedScalePort: "Upholding all things and purging our sins occur in one portrait of the Son but never display the same relation at a second scale inside this span."
  falsify: "The bound-contain readings of upholding and of founding-then-folding would need revision if the word of His power were only an unused title and if the garment-cloak lines were not an action of folding and changing the founded earth and heavens."
confidenceLedger:
  - id: c1
    claim: "God spoke in time past to the fathers by the prophets and has in these last days spoken to us by His Son."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:1'}, {grade: OSB, ref: 'HEB.1:2'}]
    inference: null
  - id: c2
    claim: "God appointed the Son heir of all things and made the worlds through Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:2'}]
    inference: null
  - id: c3
    claim: "The Son is the brightness of His glory and the express image of His person, and upholds all things by the word of His power."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:3'}]
    inference: null
  - id: c4
    claim: "When He had by Himself purged our sins, He sat down at the right hand of the Majesty on high."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:3'}]
    inference: null
  - id: c5
    claim: "He has become so much better than the angels, as He has by inheritance obtained a more excellent name than they."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:4'}]
    inference: null
  - id: c6
    claim: "God did not say to any angel 'You are My Son, Today I have begotten You' or 'I will be to Him a Father, And He shall be to Me a Son,' but when He again brings the firstborn into the world He says 'Let all the angels of God worship Him.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:5'}, {grade: OSB, ref: 'HEB.1:6'}]
    inference: null
  - id: c7
    claim: "Of the angels He says He makes His angels spirits and His ministers a flame of fire, but to the Son He says 'Your throne, O God, is forever and ever' and a scepter of righteousness is the scepter of His kingdom."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:7'}, {grade: OSB, ref: 'HEB.1:8'}]
    inference: null
  - id: c8
    claim: "He loved righteousness and hated lawlessness; therefore God, His God, has anointed Him with the oil of gladness more than His companions."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:9'}]
    inference: null
  - id: c9
    claim: "The LORD in the beginning laid the foundation of the earth and the heavens are the work of His hands; they will perish, grow old like a garment, and be folded and changed like a cloak, but He remains the same and His years will not fail."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:10'}, {grade: OSB, ref: 'HEB.1:11'}, {grade: OSB, ref: 'HEB.1:12'}]
    inference: null
  - id: c11
    claim: "The express image would be over-read as a parody-copy that displaces its source, because after being named image He sits at the right hand of the Majesty on high rather than replacing that Majesty."
    rating: speculative
    evidence: [{grade: OSB, ref: 'HEB.1:3'}]
    inference: "Image-language can tempt a reflect-parody tag, but parody needs conflation and a strike against the source, which the right-hand seating does not enact."
textDefects:
  []
projection:
  status: approved
  note: "God spoke in time past to the fathers by the prophets and has in these last days spoken to us by His Son (Hebrews 1:1–2). God appointed the Son heir of all things and made the worlds through Him (Hebrews 1:2). The Son is the brightness of His glory and the express image of His person, and upholds all things by the word of His power (Hebrews 1:3). When He had by Himself purged our sins, He sat down at the right hand of the Majesty on high (Hebrews 1:3). He has become so much better than the angels, as He has by inheritance obtained a more excellent name than they (Hebrews 1:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Hebrews 1:1–12 — Symbolic Lens

**Span:** HEB.1:1–HEB.1:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary opening argument: last-days speech by the Son, then quoted speech ranking Him above the angels

**Actors and stated stakes:** God, the fathers, the prophets, us, His Son, the angels, the firstborn, the Majesty on high, companions, the LORD named in the quotation

**Narrative or argumentative sequence:**

1. God spoke in time past to the fathers by the prophets at various times and in various ways.
2. in these last days He has spoken to us by His Son.
3. He appointed the Son heir of all things and made the worlds through Him.
4. the Son is the brightness of His glory and the express image of His person and upholds all things by the word of His power.
5. after He had by Himself purged our sins, He sat down at the right hand of the Majesty on high.
6. He has become so much better than the angels, having by inheritance obtained a more excellent name than they.
7. God never said to the angels 'You are My Son, Today I have begotten You' or 'I will be to Him a Father, And He shall be to Me a Son'.
8. when He again brings the firstborn into the world He says let all the angels of God worship Him.
9. of the angels He says He makes them spirits and His ministers a flame of fire.
10. to the Son He says His throne is forever and ever and a scepter of righteousness is the scepter of His kingdom.
11. the Son loved righteousness and hated lawlessness, therefore God, His God, anointed Him with the oil of gladness more than His companions.
12. the LORD in the beginning laid the foundation of the earth and the heavens are the work of His hands.
13. they will perish but He remains, and they will all grow old like a garment.
14. like a cloak He will fold them up and they will be changed, but He is the same and His years will not fail.

**Explicit norms and causes:** God speaks to the fathers by the prophets and in these last days by His Son; the Son is appointed heir of all things; He purged our sins by Himself; a more excellent name comes by inheritance; God did not address the Son-formulae to angels; all the angels of God are told to worship the firstborn; angels are made spirits and ministers a flame of fire; the Son's throne is forever and a scepter of righteousness is the scepter of His kingdom; He loved righteousness and hated lawlessness and is therefore anointed more than His companions; the LORD laid the earth's foundation; the addressee remains the same and His years will not fail

**Ending or unresolved state:** The quoted address closes with the heavens and earth folded and changed like a cloak while the addressee remains the same and His years will not fail; the span shows no reply from the angels or from us and does not carry the argument past that quotation

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| uphold all things by the word of His power | bound / contain; law = the word of His power | telos: all things are upheld by the word of His power; boundedness: the word of His power; trajectory: undecided; reference: participation: brightness of His glory and express image of His person, then seated at the right hand of the Majesty on high | HEB.1:3 |
| prove the Son better than the angels by asking which angel God ever called Son and by commanding all the angels of God to worship the firstborn | test; law = You are My Son, Today I have begotten You | telos: He has by inheritance obtained a more excellent name than they; boundedness: the Son-formulae God never said to the angels; the command that all the angels of God worship Him; trajectory: undecided; reference: undecided | HEB.1:4-HEB.1:6 |
| lay the foundation of the earth and the heavens as the work of His hands, then fold them up like a cloak so they perish, grow old, and are changed while He remains | bound / contain; law = You are the same, And Your years will not fail | telos: they will be changed; You remain the same; boundedness: in the beginning; the foundation of the earth; a garment and a cloak that can be folded; trajectory: ray; reference: undecided | HEB.1:10-HEB.1:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span dates speech to time past and these last days and names inheritance without showing a calendar, an estate-law proceeding, or any descent that precedes the purge and the sitting at the right hand.
- **Counterevidence or residue:** Becoming better than the angels is argued by quotations set side by side, which denies equal precedence without reversing a hierarchy or copying the angels in order to displace them.
- **Failed scale port:** Upholding all things and purging our sins occur in one portrait of the Son but never display the same relation at a second scale inside this span.
- **What would falsify or revise the reading:** The bound-contain readings of upholding and of founding-then-folding would need revision if the word of His power were only an unused title and if the garment-cloak lines were not an action of folding and changing the founded earth and heavens.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| God spoke in time past to the fathers by the prophets and has in these last days spoken to us by His Son. | attested | HEB.1:1, HEB.1:2 | Direct |
| God appointed the Son heir of all things and made the worlds through Him. | attested | HEB.1:2 | Direct |
| The Son is the brightness of His glory and the express image of His person, and upholds all things by the word of His power. | attested | HEB.1:3 | Direct |
| When He had by Himself purged our sins, He sat down at the right hand of the Majesty on high. | attested | HEB.1:3 | Direct |
| He has become so much better than the angels, as He has by inheritance obtained a more excellent name than they. | attested | HEB.1:4 | Direct |
| God did not say to any angel 'You are My Son, Today I have begotten You' or 'I will be to Him a Father, And He shall be to Me a Son,' but when He again brings the firstborn into the world He says 'Let all the angels of God worship Him.' | attested | HEB.1:5, HEB.1:6 | Direct |
| Of the angels He says He makes His angels spirits and His ministers a flame of fire, but to the Son He says 'Your throne, O God, is forever and ever' and a scepter of righteousness is the scepter of His kingdom. | attested | HEB.1:7, HEB.1:8 | Direct |
| He loved righteousness and hated lawlessness; therefore God, His God, has anointed Him with the oil of gladness more than His companions. | attested | HEB.1:9 | Direct |
| The LORD in the beginning laid the foundation of the earth and the heavens are the work of His hands; they will perish, grow old like a garment, and be folded and changed like a cloak, but He remains the same and His years will not fail. | attested | HEB.1:10, HEB.1:11, HEB.1:12 | Direct |
| The express image would be over-read as a parody-copy that displaces its source, because after being named image He sits at the right hand of the Majesty on high rather than replacing that Majesty. | speculative | HEB.1:3 | Image-language can tempt a reflect-parody tag, but parody needs conflation and a strike against the source, which the right-hand seating does not enact. |
