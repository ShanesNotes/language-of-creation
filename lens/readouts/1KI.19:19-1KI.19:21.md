---
schemaId: loc.lens-readout.v1
pericopeId: 1KI.19:19-1KI.19:21
citation: "1 Kings 19:19–21"
bookCode: 1KI
chapterIds: [1KI.19]
historicalArc:
  genre: "brief narrative of a royal request for a vineyard, the owner's refusal, and the king's withdrawal from food"
  actors: "Ahab, Naboth"
  sequence: "Ahab asks Naboth to give him the vineyard so it will be Ahab's garden for herbs, because it is near Ahab's house; Ahab offers a better vineyard in return, or money if Naboth prefers; Naboth answers that the Lord forbid he should give the inheritance of his fathers to Ahab; Ahab's spirit is disturbed, he lies down on his bed, covers his face, and will not eat any food"
  norms: "Naboth cites the Lord's forbid against giving the inheritance of his fathers; Ahab proposes a better vineyard or money as the return"
  ending: "Ahab lies on his bed with his face covered and will not eat; the span does not show the vineyard changing hands or any further action"
moves:
  - id: M1
    description: "Ahab asks Naboth to give the vineyard as a herb garden near Ahab's house, offering a better vineyard or money"
    operator: transgress
    roles:
      formBearer: "Naboth's vineyard"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "it will be my garden for herbs; for it is near my house"
      boundedness: "undecided"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1KI.19:19"
  - id: M2
    description: "Naboth refuses to give Ahab the inheritance of his fathers, citing the Lord's forbid"
    operator: bound-contain
    roles:
      formBearer: "the inheritance of Naboth's fathers"
      formServer: "Naboth"
      formDissolver: "none named"
      law: "The Lord forbid that I should give the inheritance of my fathers to you"
    discriminators:
      telos: "keep the inheritance of the fathers from being given to Ahab"
      boundedness: "the Lord's forbid and the inheritance of the fathers"
      trajectory: "undecided"
      reference: "participation"
    witness: "1KI.19:20"
  - id: M3
    description: "Ahab's spirit is disturbed, and he lies down on his bed, covers his face, and will not eat food"
    operator: descend-return
    roles:
      formBearer: "Ahab"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided"
      boundedness: "his bed, his covered face, and his refusal of food"
      trajectory: "ray"
      reference: "undecided"
    witness: "1KI.19:21"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The phrase inheritance of my fathers is a genealogical and legal title this lens does not consume as an operator."
  counterevidence: "Ahab offers a better vineyard or money and does not take the plot in this span, so the request can be read as a purchase rather than a completed crossing."
  failedScalePort: "The kept vineyard and the king's lying on the bed with a covered face do not display the same relation at a second scale inside this span."
  falsify: "If this span showed Naboth giving the vineyard, or showed Ahab's covered face as ordinary sleep, the kept-inheritance and descent-only reading would have to change."
confidenceLedger:
  - id: c1
    claim: "Ahab asks Naboth to give him the vineyard so it will be Ahab's garden for herbs, because it is near Ahab's house."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:19'}]
    inference: null
  - id: c2
    claim: "Ahab offers a better vineyard in return, or money if Naboth prefers."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:19'}]
    inference: null
  - id: c3
    claim: "Naboth says the Lord forbid that he should give the inheritance of his fathers to Ahab."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:20'}]
    inference: null
  - id: c4
    claim: "Ahab's spirit was disturbed; he lay down on his bed and covered his face, and would not eat any food."
    rating: attested
    evidence: [{grade: OSB, ref: '1KI.19:21'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Ahab asks Naboth to give him the vineyard so it will be Ahab's garden for herbs, because it is near Ahab's house (1 Kings 19:19). Ahab offers a better vineyard in return, or money if Naboth prefers (1 Kings 19:19). Naboth says the Lord forbid that he should give the inheritance of his fathers to Ahab (1 Kings 19:20). Ahab's spirit was disturbed; he lay down on his bed and covered his face, and would not eat any food (1 Kings 19:21)."
  claimIds: [c1, c2, c3, c4]
  threadIds: []
  threadClaims: {}
---

# 1 Kings 19:19–21 — Symbolic Lens

**Span:** 1KI.19:19–1KI.19:21  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** brief narrative of a royal request for a vineyard, the owner's refusal, and the king's withdrawal from food

**Actors and stated stakes:** Ahab, Naboth

**Narrative or argumentative sequence:**

1. Ahab asks Naboth to give him the vineyard so it will be Ahab's garden for herbs, because it is near Ahab's house.
2. Ahab offers a better vineyard in return, or money if Naboth prefers.
3. Naboth answers that the Lord forbid he should give the inheritance of his fathers to Ahab.
4. Ahab's spirit is disturbed, he lies down on his bed, covers his face, and will not eat any food.

**Explicit norms and causes:** Naboth cites the Lord's forbid against giving the inheritance of his fathers; Ahab proposes a better vineyard or money as the return

**Ending or unresolved state:** Ahab lies on his bed with his face covered and will not eat; the span does not show the vineyard changing hands or any further action

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Ahab asks Naboth to give the vineyard as a herb garden near Ahab's house, offering a better vineyard or money | transgress; law = none named | telos: it will be my garden for herbs; for it is near my house; boundedness: undecided; trajectory: undecided; reference: undecided | 1KI.19:19 |
| Naboth refuses to give Ahab the inheritance of his fathers, citing the Lord's forbid | bound / contain; law = The Lord forbid that I should give the inheritance of my fathers to you | telos: keep the inheritance of the fathers from being given to Ahab; boundedness: the Lord's forbid and the inheritance of the fathers; trajectory: undecided; reference: participation | 1KI.19:20 |
| Ahab's spirit is disturbed, and he lies down on his bed, covers his face, and will not eat food | descend / return; law = none named | telos: undecided; boundedness: his bed, his covered face, and his refusal of food; trajectory: ray; reference: undecided | 1KI.19:21 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The phrase inheritance of my fathers is a genealogical and legal title this lens does not consume as an operator.
- **Counterevidence or residue:** Ahab offers a better vineyard or money and does not take the plot in this span, so the request can be read as a purchase rather than a completed crossing.
- **Failed scale port:** The kept vineyard and the king's lying on the bed with a covered face do not display the same relation at a second scale inside this span.
- **What would falsify or revise the reading:** If this span showed Naboth giving the vineyard, or showed Ahab's covered face as ordinary sleep, the kept-inheritance and descent-only reading would have to change.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Ahab asks Naboth to give him the vineyard so it will be Ahab's garden for herbs, because it is near Ahab's house. | attested | 1KI.19:19 | Direct |
| Ahab offers a better vineyard in return, or money if Naboth prefers. | attested | 1KI.19:19 | Direct |
| Naboth says the Lord forbid that he should give the inheritance of his fathers to Ahab. | attested | 1KI.19:20 | Direct |
| Ahab's spirit was disturbed; he lay down on his bed and covered his face, and would not eat any food. | attested | 1KI.19:21 | Direct |
