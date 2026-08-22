---
schemaId: loc.lens-readout.v1
pericopeId: HEB.1:10-HEB.2:3
citation: "Hebrews 1:10–2:3"
bookCode: HEB
chapterIds: [HEB.1, HEB.2]
historicalArc:
  genre: "Epistolary argument quoting Scripture, then a warning to hearers."
  actors: "You LORD (quoted addressee), He (speaker of the seating word), angels, enemies, those who will inherit salvation, we (writer and hearers), the Lord who first spoke the salvation, those who heard Him"
  sequence: "Quoted speech tells You, LORD, that in the beginning He laid the foundation of the earth and that the heavens are the work of His hands; they will perish but He remains, and they will all grow old like a garment; like a cloak He will fold them up and they will be changed, but He is the same and His years will not fail; He has never said to any of the angels, Sit at My right hand till I make Your enemies Your footstool; the angels are all ministering spirits sent forth to minister for those who will inherit salvation; therefore we must give the more earnest heed to the things we have heard, lest we drift away; the word spoken through angels proved steadfast, and every transgression and disobedience received a just reward; the span asks how we shall escape if we neglect so great a salvation, which at the first began to be spoken by the Lord and was confirmed to us by those who heard Him"
  norms: "We must give the more earnest heed to the things we have heard; the word spoken through angels proved steadfast; every transgression and disobedience received a just reward; neglecting so great a salvation is posed as leaving no escape."
  ending: "The span closes on an unfinished question about escaping if the hearers neglect the salvation first spoken by the Lord and confirmed by those who heard Him; the sentence ends at a comma, so later confirmation is not shown; the folding of the works, the making of enemies into a footstool, and any actual drift or escape are not enacted here."
moves:
  - id: M1
    description: "Address You, LORD, as having laid earth's foundation and made the heavens, then fold those works like a cloak to be changed while You remain the same"
    operator: bound-contain
    roles:
      formBearer: "You, LORD, who remain the same"
      formServer: "none named"
      formDissolver: "none named"
      law: "You remain; You are the same; Your years will not fail"
    discriminators:
      telos: "They will perish, but You remain; You are the same, and Your years will not fail"
      boundedness: "in the beginning; Your years will not fail; cloak/garment as simile only"
      trajectory: "undecided"
      reference: "participation: the heavens are the work of Your hands, distinct from You who remain"
    witness: "HEB.1:10-HEB.1:12"
  - id: M2
    description: "Deny that He ever told an angel to sit at His right hand until enemies become a footstool, and send the angels as ministering spirits for those who will inherit salvation"
    operator: bound-contain
    roles:
      formBearer: "the one told to sit at the right hand, never an angel"
      formServer: "angels as ministering spirits sent forth to minister"
      formDissolver: "none named"
      law: "Sit at My right hand is never said to angels; they are sent to minister for those who will inherit salvation"
    discriminators:
      telos: "sent forth to minister for those who will inherit salvation"
      boundedness: "office of the right hand versus ministering spirits; time till enemies are a footstool; the seating word withheld from angels"
      trajectory: "undecided"
      reference: "participation: angels minister for heirs of salvation and are not given the seat"
    witness: "HEB.1:13-HEB.1:14"
  - id: M3
    description: "Require more earnest heed to what was heard lest the hearers drift, and ask how they will escape if they neglect the salvation first spoken by the Lord, given that the angel-spoken word proved steadfast with a just reward for transgression"
    operator: bound-contain
    roles:
      formBearer: "we who must not drift from the things heard"
      formServer: "those who heard Him and confirmed the spoken salvation to us"
      formDissolver: "none named"
      law: "we must give the more earnest heed to the things we have heard; the word spoken through angels proved steadfast; every transgression and disobedience received a just reward"
    discriminators:
      telos: "give the more earnest heed to the things we have heard, lest we drift away"
      boundedness: "the things heard; the word spoken through angels; salvation spoken by the Lord and confirmed by hearers"
      trajectory: "undecided"
      reference: "participation: spoken by the Lord, confirmed by those who heard Him, received by us"
    witness: "HEB.2:1-HEB.2:3"
philology:
  - term: "garment / cloak"
    rootFamily: ""
    grammaticalWork: ""
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The quotation does not name its source, and HEB.2:3 stops at a comma before any further confirmation of the salvation is given."
  counterevidence: "They will perish and they will be changed name the works' future without bringing those works back, and the cloak remains a simile, which blocks a completed descent-return or a narrated vessel."
  failedScalePort: "The folding of heavens and earth does not recur as the same relation in the angel-office contrast or in the warning against drift."
  falsify: "The reading would change if the stored English seated an angel at the right hand or showed hearers already escaped after neglecting the salvation."
confidenceLedger:
  - id: c1
    claim: "You, LORD, in the beginning laid the foundation of the earth, and the heavens are the work of Your hands."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:10'}]
    inference: null
  - id: c2
    claim: "They will perish, but You remain; they will grow old like a garment, and like a cloak You will fold them up and they will be changed, but You are the same and Your years will not fail."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:11'}, {grade: OSB, ref: 'HEB.1:12'}]
    inference: null
  - id: c3
    claim: "He has never said to any of the angels: Sit at My right hand, till I make Your enemies Your footstool."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:13'}]
    inference: null
  - id: c4
    claim: "Angels are all ministering spirits sent forth to minister for those who will inherit salvation."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.1:14'}]
    inference: null
  - id: c5
    claim: "We must give the more earnest heed to the things we have heard, lest we drift away."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.2:1'}]
    inference: null
  - id: c6
    claim: "The word spoken through angels proved steadfast, and every transgression and disobedience received a just reward."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.2:2'}]
    inference: null
  - id: c7
    claim: "How shall we escape if we neglect so great a salvation, which at the first began to be spoken by the Lord and was confirmed to us by those who heard Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.2:3'}]
    inference: null
  - id: c9
    claim: "A tempting join of You, LORD, with the seated addressee as one named Son, or of the folded works as a world that returns, is not spoken in this span."
    rating: speculative
    evidence: [{grade: OSB, ref: 'HEB.1:10'}, {grade: OSB, ref: 'HEB.1:12'}, {grade: OSB, ref: 'HEB.1:13'}]
    inference: "HEB.1:10 addresses You, LORD, and HEB.1:13 withholds the seating word from angels without one shared name, while HEB.1:12 says they will be changed and does not return them."
textDefects:
  []
projection:
  status: approved
  note: "You, LORD, in the beginning laid the foundation of the earth, and the heavens are the work of Your hands (Hebrews 1:10). They will perish, but You remain; they will grow old like a garment, and like a cloak You will fold them up and they will be changed, but You are the same and Your years will not fail (Hebrews 1:11–12). He has never said to any of the angels: Sit at My right hand, till I make Your enemies Your footstool (Hebrews 1:13). Angels are all ministering spirits sent forth to minister for those who will inherit salvation (Hebrews 1:14)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Hebrews 1:10–2:3 — Symbolic Lens

**Span:** HEB.1:10–HEB.2:3  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistolary argument quoting Scripture, then a warning to hearers.

**Actors and stated stakes:** You LORD (quoted addressee), He (speaker of the seating word), angels, enemies, those who will inherit salvation, we (writer and hearers), the Lord who first spoke the salvation, those who heard Him

**Narrative or argumentative sequence:**

1. Quoted speech tells You, LORD, that in the beginning He laid the foundation of the earth and that the heavens are the work of His hands.
2. they will perish but He remains, and they will all grow old like a garment.
3. like a cloak He will fold them up and they will be changed, but He is the same and His years will not fail.
4. He has never said to any of the angels, Sit at My right hand till I make Your enemies Your footstool.
5. the angels are all ministering spirits sent forth to minister for those who will inherit salvation.
6. therefore we must give the more earnest heed to the things we have heard, lest we drift away.
7. the word spoken through angels proved steadfast, and every transgression and disobedience received a just reward.
8. the span asks how we shall escape if we neglect so great a salvation, which at the first began to be spoken by the Lord and was confirmed to us by those who heard Him.

**Explicit norms and causes:** We must give the more earnest heed to the things we have heard; the word spoken through angels proved steadfast; every transgression and disobedience received a just reward; neglecting so great a salvation is posed as leaving no escape.

**Ending or unresolved state:** The span closes on an unfinished question about escaping if the hearers neglect the salvation first spoken by the Lord and confirmed by those who heard Him; the sentence ends at a comma, so later confirmation is not shown; the folding of the works, the making of enemies into a footstool, and any actual drift or escape are not enacted here.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Address You, LORD, as having laid earth's foundation and made the heavens, then fold those works like a cloak to be changed while You remain the same | bound / contain; law = You remain; You are the same; Your years will not fail | telos: They will perish, but You remain; You are the same, and Your years will not fail; boundedness: in the beginning; Your years will not fail; cloak/garment as simile only; trajectory: undecided; reference: participation: the heavens are the work of Your hands, distinct from You who remain | HEB.1:10-HEB.1:12 |
| Deny that He ever told an angel to sit at His right hand until enemies become a footstool, and send the angels as ministering spirits for those who will inherit salvation | bound / contain; law = Sit at My right hand is never said to angels; they are sent to minister for those who will inherit salvation | telos: sent forth to minister for those who will inherit salvation; boundedness: office of the right hand versus ministering spirits; time till enemies are a footstool; the seating word withheld from angels; trajectory: undecided; reference: participation: angels minister for heirs of salvation and are not given the seat | HEB.1:13-HEB.1:14 |
| Require more earnest heed to what was heard lest the hearers drift, and ask how they will escape if they neglect the salvation first spoken by the Lord, given that the angel-spoken word proved steadfast with a just reward for transgression | bound / contain; law = we must give the more earnest heed to the things we have heard; the word spoken through angels proved steadfast; every transgression and disobedience received a just reward | telos: give the more earnest heed to the things we have heard, lest we drift away; boundedness: the things heard; the word spoken through angels; salvation spoken by the Lord and confirmed by hearers; trajectory: undecided; reference: participation: spoken by the Lord, confirmed by those who heard Him, received by us | HEB.2:1-HEB.2:3 |

## Philology notes

- **Term or formula:** garment / cloak.
- **Root-family or textual relation:** .
- **Grammatical work performed:** .
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The quotation does not name its source, and HEB.2:3 stops at a comma before any further confirmation of the salvation is given.
- **Counterevidence or residue:** They will perish and they will be changed name the works' future without bringing those works back, and the cloak remains a simile, which blocks a completed descent-return or a narrated vessel.
- **Failed scale port:** The folding of heavens and earth does not recur as the same relation in the angel-office contrast or in the warning against drift.
- **What would falsify or revise the reading:** The reading would change if the stored English seated an angel at the right hand or showed hearers already escaped after neglecting the salvation.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| You, LORD, in the beginning laid the foundation of the earth, and the heavens are the work of Your hands. | attested | HEB.1:10 | Direct |
| They will perish, but You remain; they will grow old like a garment, and like a cloak You will fold them up and they will be changed, but You are the same and Your years will not fail. | attested | HEB.1:11, HEB.1:12 | Direct |
| He has never said to any of the angels: Sit at My right hand, till I make Your enemies Your footstool. | attested | HEB.1:13 | Direct |
| Angels are all ministering spirits sent forth to minister for those who will inherit salvation. | attested | HEB.1:14 | Direct |
| We must give the more earnest heed to the things we have heard, lest we drift away. | attested | HEB.2:1 | Direct |
| The word spoken through angels proved steadfast, and every transgression and disobedience received a just reward. | attested | HEB.2:2 | Direct |
| How shall we escape if we neglect so great a salvation, which at the first began to be spoken by the Lord and was confirmed to us by those who heard Him. | attested | HEB.2:3 | Direct |
| A tempting join of You, LORD, with the seated addressee as one named Son, or of the folded works as a world that returns, is not spoken in this span. | speculative | HEB.1:10, HEB.1:12, HEB.1:13 | HEB.1:10 addresses You, LORD, and HEB.1:13 withholds the seating word from angels without one shared name, while HEB.1:12 says they will be changed and does not return them. |
