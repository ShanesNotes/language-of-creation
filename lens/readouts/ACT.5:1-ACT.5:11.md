---
schemaId: loc.lens-readout.v1
pericopeId: ACT.5:1-ACT.5:11
citation: "Acts 5:1–11"
bookCode: ACT
chapterIds: [ACT.5]
historicalArc:
  genre: "Acts narrative: a couple sells land, keeps back part of the price, and both die after Peter's questions"
  actors: "Ananias, Sapphira his wife, Peter, Satan as named by Peter, the Holy Spirit, the young men, all who heard, the church"
  sequence: "Ananias, with Sapphira his wife, sold a possession; he kept back part of the proceeds, his wife also being aware of it, and brought a certain part and laid it at the apostles' feet; Peter asked why Satan had filled Ananias's heart to lie to the Holy Spirit and keep back part of the price of the land; Peter said that while it remained it was his own, and after it was sold it was in his own control, and that he had not lied to men but to God; Ananias, hearing these words, fell down and breathed his last; great fear came upon all who heard; the young men wrapped him up, carried him out, and buried him; about three hours later his wife came in, not knowing what had happened; Peter asked her whether they sold the land for so much; she said yes, for so much; Peter asked how they agreed together to test the Spirit of the Lord, and said the feet of those who buried her husband were at the door and would carry her out; she immediately fell down at his feet and breathed her last; the young men found her dead, carried her out, and buried her by her husband; great fear came upon all the church and upon all who heard these things"
  norms: "Peter names the keep-back as a lie to the Holy Spirit and to God; while the land remained it was their own, and after it was sold it was in their own control; Peter names their agreement as testing the Spirit of the Lord"
  ending: "Sapphira is buried by her husband and great fear is upon the church and all who heard; the span does not show any restoration of either spouse or any later use of the kept-back money"
moves:
  - id: M1
    description: "sell a possession, keep back part of the proceeds with the wife's knowledge, and lay a certain part at the apostles' feet"
    operator: transgress
    roles:
      formBearer: "the proceeds of the land"
      formServer: "none named"
      formDissolver: "Ananias, with Sapphira aware"
      law: "Peter names the keep-back as a lie to the Holy Spirit and to God, while also saying the land and the sale were in their own control"
    discriminators:
      telos: "Peter says they have not lied to men but to God"
      boundedness: "the apostles' feet as the place the certain part is laid; their own control of the land and sale"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.5:1-ACT.5:4"
  - id: M2
    description: "question Ananias about the lie; he falls, breathes his last, and is buried"
    operator: test
    roles:
      formBearer: "Ananias"
      formServer: "Peter"
      formDissolver: "none named"
      law: "You have not lied to men but to God"
    discriminators:
      telos: "the lie to God is named; Ananias dies hearing the words"
      boundedness: "Peter's questions; the young men who carry him out"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.5:3-ACT.5:6"
  - id: M3
    description: "ask Sapphira whether they sold the land for so much; her yes reveals the agreed lie; she falls and is buried by her husband"
    operator: test
    roles:
      formBearer: "Sapphira"
      formServer: "Peter"
      formDissolver: "none named"
      law: "they have agreed together to test the Spirit of the Lord"
    discriminators:
      telos: "the question discloses the agreed lie; she dies and is buried by her husband"
      boundedness: "three hours later; the door where the young men stand"
      trajectory: "ray"
      reference: "undecided"
    witness: "ACT.5:7-ACT.5:10"
  - id: M4
    description: "great fear comes upon all the church and upon all who heard these things"
    operator: bound-contain
    roles:
      formBearer: "the church and all who heard"
      formServer: "none named"
      formDissolver: "none named"
      law: "great fear came upon all the church"
    discriminators:
      telos: "fear upon the church and hearers"
      boundedness: "the church as the named assembly on which fear comes"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ACT.5:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the land's location, the amount kept back, or any prior rule that the whole price had to be laid down."
  counterevidence: "Peter says the land was their own and the sale in their own control, so the keep-back is not shown as crossing a required-gift boundary."
  failedScalePort: "The two deaths share a pattern of falling and burial, but that is one couple's sequence, not the same relation at two scales."
  falsify: "A command that the whole price had to be given, or a close in which either spouse was restored as the same living form, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "Ananias, with Sapphira his wife, sold a possession."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:1'}]
    inference: null
  - id: c2
    claim: "He kept back part of the proceeds, his wife also being aware of it, and brought a certain part and laid it at the apostles' feet."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:2'}]
    inference: null
  - id: c3
    claim: "Peter asked why Satan had filled Ananias's heart to lie to the Holy Spirit and keep back part of the price of the land."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:3'}]
    inference: null
  - id: c4
    claim: "Peter said that while it remained it was his own, and after it was sold it was in his own control, and that he had not lied to men but to God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:4'}]
    inference: null
  - id: c5
    claim: "Ananias, hearing these words, fell down and breathed his last, and the young men wrapped him up, carried him out, and buried him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:5'}, {grade: OSB, ref: 'ACT.5:6'}]
    inference: null
  - id: c6
    claim: "About three hours later Sapphira came in, not knowing what had happened."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:7'}]
    inference: null
  - id: c7
    claim: "Peter asked her whether they sold the land for so much, and she said, Yes, for so much."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:8'}, {grade: OSB, ref: 'ACT.5:9'}]
    inference: null
  - id: c8
    claim: "Peter asked how they had agreed together to test the Spirit of the Lord, and said the young men who buried her husband would carry her out."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:9'}]
    inference: null
  - id: c9
    claim: "She immediately fell down at his feet and breathed her last; the young men found her dead, carried her out, and buried her by her husband."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:10'}]
    inference: null
  - id: c10
    claim: "Great fear came upon all the church and upon all who heard these things."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.5:11'}]
    inference: null
  - id: c11
    claim: "Peter's question whether they sold the land for so much reveals Sapphira's adherence to the agreed lie: she answers yes, and he names that they agreed together to test the Spirit of the Lord."
    rating: derived
    evidence: [{grade: OSB, ref: 'ACT.5:8'}, {grade: OSB, ref: 'ACT.5:9'}]
    inference: "5:8 applies the price-question; 5:9 she answers yes, and Peter names the agreement as testing the Spirit."
textDefects:
  []
projection:
  status: approved
  note: "Peter's question whether they sold the land for so much reveals Sapphira's adherence to the agreed lie: she answers yes, and he names that they agreed together to test the Spirit of the Lord. Ananias, with Sapphira his wife, sold a possession (Acts 5:1). He kept back part of the proceeds, his wife also being aware of it, and brought a certain part and laid it at the apostles' feet (Acts 5:2). Peter asked why Satan had filled Ananias's heart to lie to the Holy Spirit and keep back part of the price of the land (Acts 5:3)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: [test]
  threadClaims:
    test: [c11]
---

# Acts 5:1–11 — Symbolic Lens

**Span:** ACT.5:1–ACT.5:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative: a couple sells land, keeps back part of the price, and both die after Peter's questions

**Actors and stated stakes:** Ananias, Sapphira his wife, Peter, Satan as named by Peter, the Holy Spirit, the young men, all who heard, the church

**Narrative or argumentative sequence:**

1. Ananias, with Sapphira his wife, sold a possession.
2. he kept back part of the proceeds, his wife also being aware of it, and brought a certain part and laid it at the apostles' feet.
3. Peter asked why Satan had filled Ananias's heart to lie to the Holy Spirit and keep back part of the price of the land.
4. Peter said that while it remained it was his own, and after it was sold it was in his own control, and that he had not lied to men but to God.
5. Ananias, hearing these words, fell down and breathed his last.
6. great fear came upon all who heard.
7. the young men wrapped him up, carried him out, and buried him.
8. about three hours later his wife came in, not knowing what had happened.
9. Peter asked her whether they sold the land for so much.
10. she said yes, for so much.
11. Peter asked how they agreed together to test the Spirit of the Lord, and said the feet of those who buried her husband were at the door and would carry her out.
12. she immediately fell down at his feet and breathed her last.
13. the young men found her dead, carried her out, and buried her by her husband.
14. great fear came upon all the church and upon all who heard these things.

**Explicit norms and causes:** Peter names the keep-back as a lie to the Holy Spirit and to God; while the land remained it was their own, and after it was sold it was in their own control; Peter names their agreement as testing the Spirit of the Lord

**Ending or unresolved state:** Sapphira is buried by her husband and great fear is upon the church and all who heard; the span does not show any restoration of either spouse or any later use of the kept-back money

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| sell a possession, keep back part of the proceeds with the wife's knowledge, and lay a certain part at the apostles' feet | transgress; law = Peter names the keep-back as a lie to the Holy Spirit and to God, while also saying the land and the sale were in their own control | telos: Peter says they have not lied to men but to God; boundedness: the apostles' feet as the place the certain part is laid; their own control of the land and sale; trajectory: ray; reference: undecided | ACT.5:1-ACT.5:4 |
| question Ananias about the lie; he falls, breathes his last, and is buried | test; law = You have not lied to men but to God | telos: the lie to God is named; Ananias dies hearing the words; boundedness: Peter's questions; the young men who carry him out; trajectory: ray; reference: undecided | ACT.5:3-ACT.5:6 |
| ask Sapphira whether they sold the land for so much; her yes reveals the agreed lie; she falls and is buried by her husband | test; law = they have agreed together to test the Spirit of the Lord | telos: the question discloses the agreed lie; she dies and is buried by her husband; boundedness: three hours later; the door where the young men stand; trajectory: ray; reference: undecided | ACT.5:7-ACT.5:10 |
| great fear comes upon all the church and upon all who heard these things | bound / contain; law = great fear came upon all the church | telos: fear upon the church and hearers; boundedness: the church as the named assembly on which fear comes; trajectory: undecided; reference: undecided | ACT.5:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name the land's location, the amount kept back, or any prior rule that the whole price had to be laid down.
- **Counterevidence or residue:** Peter says the land was their own and the sale in their own control, so the keep-back is not shown as crossing a required-gift boundary.
- **Failed scale port:** The two deaths share a pattern of falling and burial, but that is one couple's sequence, not the same relation at two scales.
- **What would falsify or revise the reading:** A command that the whole price had to be given, or a close in which either spouse was restored as the same living form, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Ananias, with Sapphira his wife, sold a possession. | attested | ACT.5:1 | Direct |
| He kept back part of the proceeds, his wife also being aware of it, and brought a certain part and laid it at the apostles' feet. | attested | ACT.5:2 | Direct |
| Peter asked why Satan had filled Ananias's heart to lie to the Holy Spirit and keep back part of the price of the land. | attested | ACT.5:3 | Direct |
| Peter said that while it remained it was his own, and after it was sold it was in his own control, and that he had not lied to men but to God. | attested | ACT.5:4 | Direct |
| Ananias, hearing these words, fell down and breathed his last, and the young men wrapped him up, carried him out, and buried him. | attested | ACT.5:5, ACT.5:6 | Direct |
| About three hours later Sapphira came in, not knowing what had happened. | attested | ACT.5:7 | Direct |
| Peter asked her whether they sold the land for so much, and she said, Yes, for so much. | attested | ACT.5:8, ACT.5:9 | Direct |
| Peter asked how they had agreed together to test the Spirit of the Lord, and said the young men who buried her husband would carry her out. | attested | ACT.5:9 | Direct |
| She immediately fell down at his feet and breathed her last; the young men found her dead, carried her out, and buried her by her husband. | attested | ACT.5:10 | Direct |
| Great fear came upon all the church and upon all who heard these things. | attested | ACT.5:11 | Direct |
| Peter's question whether they sold the land for so much reveals Sapphira's adherence to the agreed lie: she answers yes, and he names that they agreed together to test the Spirit of the Lord. | derived | ACT.5:8, ACT.5:9 | 5:8 applies the price-question; 5:9 she answers yes, and Peter names the agreement as testing the Spirit. |
