---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.3:12-2CO.3:18
citation: "2 Corinthians 3:12–18"
bookCode: 2CO
chapterIds: [2CO.3]
historicalArc:
  genre: "epistle argument on apostolic speech, Moses’ veil, later reading of Moses, and present unveiled change"
  actors: "the speakers (we), Moses, the children of Israel, their minds and heart, Christ, one who turns to the Lord, the Lord, the Spirit of the Lord, we all"
  sequence: "since the speakers have such hope, they use great boldness of speech; unlike them, Moses put a veil over his face so the children of Israel could not look steadily at the end of what was passing away; their minds were blinded; until this day the same veil remains unlifted in the reading of the Old Testament, because the veil is taken away in Christ; even to this day, when Moses is read, a veil lies on their heart; when one turns to the Lord, the veil is taken away; the Lord is the Spirit, and where the Spirit of the Lord is, there is liberty; we all, with unveiled face, behold as in a mirror the glory of the Lord and are being transformed into the same image from glory to glory, by the Spirit of the Lord"
  norms: "great boldness of speech follows from such hope; the veil is taken away in Christ and when one turns to the Lord; where the Spirit of the Lord is, there is liberty"
  ending: "we all with unveiled face behold as in a mirror the glory of the Lord and are being transformed into the same image from glory to glory by the Spirit of the Lord; the veil still remains to this day in the reading of Moses for those not said to turn; the span does not show what such hope was or what was passing away"
moves:
  - id: M1
    description: "Moses puts a veil over his face so the children of Israel cannot look steadily at the end of what was passing away, while the speakers use great boldness of speech from such hope"
    operator: bound-contain
    roles:
      formBearer: "Moses’ face"
      formServer: "none named"
      formDissolver: "none named"
      law: "the children of Israel could not look steadily at the end of what was passing away"
    discriminators:
      telos: "so that the children of Israel could not look steadily at the end of what was passing away"
      boundedness: "a veil over Moses’ face"
      trajectory: "ray"
      reference: "undecided"
    witness: "2CO.3:12-2CO.3:13"
  - id: M2
    description: "their minds are blinded, and the same veil remains unlifted in the reading of the Old Testament and lies on their heart when Moses is read, even to this day"
    operator: bound-contain
    roles:
      formBearer: "their minds and heart"
      formServer: "none named"
      formDissolver: "none named"
      law: "the same veil remains unlifted in the reading of the Old Testament, because the veil is taken away in Christ"
    discriminators:
      telos: "their minds were blinded, and the same veil remains unlifted in that reading"
      boundedness: "the reading of the Old Testament and their heart, even to this day"
      trajectory: "ray"
      reference: "undecided"
    witness: "2CO.3:14-2CO.3:15"
  - id: M3
    description: "takes the veil away when one turns to the Lord, locates liberty where the Spirit of the Lord is, and transforms those who behold with unveiled face into the same image from glory to glory"
    operator: invert
    roles:
      formBearer: "the one who turns, and we all"
      formServer: "the Lord, the Spirit of the Lord"
      formDissolver: "none named"
      law: "when one turns to the Lord, the veil is taken away; where the Spirit of the Lord is, there is liberty"
    discriminators:
      telos: "the veil is taken away; liberty where the Spirit of the Lord is; being transformed into the same image"
      boundedness: "when one turns to the Lord; where the Spirit of the Lord is"
      trajectory: "ray"
      reference: "participation"
    witness: "2CO.3:16-2CO.3:18"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span withholds the content of such hope and of what was passing away that the opening therefore-clause assumes."
  counterevidence: "Verse 14 states that the same veil remains unlifted in the reading of the Old Testament because the veil is taken away in Christ, so remaining and removal stand in one sentence."
  failedScalePort: "The covering on Moses’ face and the covering on heart and reading share the word veil without showing a second distinct scale for the same relation."
  falsify: "A witness that the mirror-image replaced or attacked the Lord’s glory would revise the participation reading of being transformed into the same image."
confidenceLedger:
  - id: c1
    claim: "Since the speakers have such hope, they use great boldness of speech."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:12'}]
    inference: null
  - id: c2
    claim: "Moses put a veil over his face so that the children of Israel could not look steadily at the end of what was passing away."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:13'}]
    inference: null
  - id: c3
    claim: "Their minds were blinded."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:14'}]
    inference: null
  - id: c4
    claim: "Until this day the same veil remains unlifted in the reading of the Old Testament."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:14'}]
    inference: null
  - id: c5
    claim: "The veil is taken away in Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:14'}]
    inference: null
  - id: c6
    claim: "Even to this day, when Moses is read, a veil lies on their heart."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:15'}]
    inference: null
  - id: c7
    claim: "When one turns to the Lord, the veil is taken away."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:16'}]
    inference: null
  - id: c8
    claim: "The Lord is the Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:17'}]
    inference: null
  - id: c9
    claim: "Where the Spirit of the Lord is, there is liberty."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:17'}]
    inference: null
  - id: c10
    claim: "We all, with unveiled face, behold as in a mirror the glory of the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:18'}]
    inference: null
  - id: c11
    claim: "They are being transformed into the same image from glory to glory, just as by the Spirit of the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:18'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Since the speakers have such hope, they use great boldness of speech (2 Corinthians 3:12). Moses put a veil over his face so that the children of Israel could not look steadily at the end of what was passing away (2 Corinthians 3:13). Their minds were blinded (2 Corinthians 3:14). Until this day the same veil remains unlifted in the reading of the Old Testament (2 Corinthians 3:14). The veil is taken away in Christ (2 Corinthians 3:14). Even to this day, when Moses is read, a veil lies on their heart (2 Corinthians 3:15). When one turns to the Lord, the veil is taken away (2 Corinthians 3:16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 3:12–18 — Symbolic Lens

**Span:** 2CO.3:12–2CO.3:18  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument on apostolic speech, Moses’ veil, later reading of Moses, and present unveiled change

**Actors and stated stakes:** the speakers (we), Moses, the children of Israel, their minds and heart, Christ, one who turns to the Lord, the Lord, the Spirit of the Lord, we all

**Narrative or argumentative sequence:**

1. since the speakers have such hope, they use great boldness of speech.
2. unlike them, Moses put a veil over his face so the children of Israel could not look steadily at the end of what was passing away.
3. their minds were blinded.
4. until this day the same veil remains unlifted in the reading of the Old Testament, because the veil is taken away in Christ.
5. even to this day, when Moses is read, a veil lies on their heart.
6. when one turns to the Lord, the veil is taken away.
7. the Lord is the Spirit, and where the Spirit of the Lord is, there is liberty.
8. we all, with unveiled face, behold as in a mirror the glory of the Lord and are being transformed into the same image from glory to glory, by the Spirit of the Lord.

**Explicit norms and causes:** great boldness of speech follows from such hope; the veil is taken away in Christ and when one turns to the Lord; where the Spirit of the Lord is, there is liberty

**Ending or unresolved state:** we all with unveiled face behold as in a mirror the glory of the Lord and are being transformed into the same image from glory to glory by the Spirit of the Lord; the veil still remains to this day in the reading of Moses for those not said to turn; the span does not show what such hope was or what was passing away

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Moses puts a veil over his face so the children of Israel cannot look steadily at the end of what was passing away, while the speakers use great boldness of speech from such hope | bound / contain; law = the children of Israel could not look steadily at the end of what was passing away | telos: so that the children of Israel could not look steadily at the end of what was passing away; boundedness: a veil over Moses’ face; trajectory: ray; reference: undecided | 2CO.3:12-2CO.3:13 |
| their minds are blinded, and the same veil remains unlifted in the reading of the Old Testament and lies on their heart when Moses is read, even to this day | bound / contain; law = the same veil remains unlifted in the reading of the Old Testament, because the veil is taken away in Christ | telos: their minds were blinded, and the same veil remains unlifted in that reading; boundedness: the reading of the Old Testament and their heart, even to this day; trajectory: ray; reference: undecided | 2CO.3:14-2CO.3:15 |
| takes the veil away when one turns to the Lord, locates liberty where the Spirit of the Lord is, and transforms those who behold with unveiled face into the same image from glory to glory | invert; law = when one turns to the Lord, the veil is taken away; where the Spirit of the Lord is, there is liberty | telos: the veil is taken away; liberty where the Spirit of the Lord is; being transformed into the same image; boundedness: when one turns to the Lord; where the Spirit of the Lord is; trajectory: ray; reference: participation | 2CO.3:16-2CO.3:18 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span withholds the content of such hope and of what was passing away that the opening therefore-clause assumes.
- **Counterevidence or residue:** Verse 14 states that the same veil remains unlifted in the reading of the Old Testament because the veil is taken away in Christ, so remaining and removal stand in one sentence.
- **Failed scale port:** The covering on Moses’ face and the covering on heart and reading share the word veil without showing a second distinct scale for the same relation.
- **What would falsify or revise the reading:** A witness that the mirror-image replaced or attacked the Lord’s glory would revise the participation reading of being transformed into the same image.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Since the speakers have such hope, they use great boldness of speech. | attested | 2CO.3:12 | Direct |
| Moses put a veil over his face so that the children of Israel could not look steadily at the end of what was passing away. | attested | 2CO.3:13 | Direct |
| Their minds were blinded. | attested | 2CO.3:14 | Direct |
| Until this day the same veil remains unlifted in the reading of the Old Testament. | attested | 2CO.3:14 | Direct |
| The veil is taken away in Christ. | attested | 2CO.3:14 | Direct |
| Even to this day, when Moses is read, a veil lies on their heart. | attested | 2CO.3:15 | Direct |
| When one turns to the Lord, the veil is taken away. | attested | 2CO.3:16 | Direct |
| The Lord is the Spirit. | attested | 2CO.3:17 | Direct |
| Where the Spirit of the Lord is, there is liberty. | attested | 2CO.3:17 | Direct |
| We all, with unveiled face, behold as in a mirror the glory of the Lord. | attested | 2CO.3:18 | Direct |
| They are being transformed into the same image from glory to glory, just as by the Spirit of the Lord. | attested | 2CO.3:18 | Direct |
