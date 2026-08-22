---
schemaId: loc.lens-readout.v1
pericopeId: EXO.2:5-EXO.2:10
citation: Exodus 2:5–10
bookCode: EXO
chapterIds: [EXO.2]
historicalArc:
  genre: infancy narrative; Pharaoh's daughter draws the Hebrew child from the river
  actors: Pharaoh's daughter; her maidens; a maid; the child; his sister; the child's mother
  sequence: "Pharaoh's daughter came down to bathe at the river, saw the ark among the reeds, and sent a maid to get it; she opened it, saw the child crying, and had compassion, saying this is one of the Hebrews' children; his sister offered to call a Hebrew nurse; Pharaoh's daughter said Go; the maiden called the child's mother; take this child and nurse him for me, I will pay you; the woman nursed him; when the boy was grown she brought him to Pharaoh's daughter and he became her son; she called his name Moses, because I drew him out of the water"
  norms: the child is identified as a Hebrew; the nurse is paid; the name is given from the drawing-out
  ending: he is her son, named Moses; no return to the reeds is told
moves:
  - id: M1
    description: come down to the river, take the ark from the reeds, open it, and have compassion on the crying child
    operator: descend-return
    roles:
      formBearer: the child in the ark
      formServer: Pharaoh's daughter
      formDissolver: none named
      law: This is one of the Hebrews' children
    discriminators:
      telos: take the child from the water alive
      boundedness: the ark among the reeds; the river
      trajectory: loop — out of the water as the same child
      reference: he is a Hebrew child, not made Egyptian by the finding
    witness: EXO.2:5-6
  - id: M2
    description: the sister fetches the child's mother as nurse; when grown he is brought back and named Moses because he was drawn out of the water
    operator: bound-contain
    roles:
      formBearer: the child
      formServer: the mother who nurses for wages
      formDissolver: none named
      law: Because I drew him out of the water
    discriminators:
      telos: nurse him, then make him her son under the name of the drawing-out
      boundedness: Pharaoh's daughter's command and pay
      trajectory: the ark does not hold him through the close
      reference: the mother nurses him without ceasing to be his mother; he becomes Pharaoh's daughter's son by naming
    witness: EXO.2:7-10
philology:
  - term: Moses / I drew him out of the water
    rootFamily: EXO.2:10
    grammaticalWork: the text itself names him from the drawing-out
    translationGap: Hebrew/Egyptian etymology not checked
    status: in-text gloss; lexicon unverified
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: Who set the ark among the reeds is outside this span. How long the nursing lasted is only when the boy was grown.
  counterevidence: The ark is opened and left; it does not contain him through the close. Becoming her son is adoption by naming, not a second birth.
  failedScalePort: River is not a cosmic sea by image. Ark is not a temple by image.
  falsify: A close that left him in the ark among the reeds, or that omitted the drawing-out as the name's cause, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Pharaoh's daughter came down to bathe at the river, saw the ark among the reeds, and sent a maid to get it.
    rating: attested
    evidence: [{grade: OSB, ref: EXO.2:5}]
    inference: null
  - id: c2
    claim: When she opened the ark she saw the child crying, had compassion, and said, This is one of the Hebrews' children.
    rating: attested
    evidence: [{grade: OSB, ref: EXO.2:6}]
    inference: null
  - id: c3
    claim: His sister offered to call a Hebrew nurse; Pharaoh's daughter sent her; the child's mother was called and paid to nurse him.
    rating: attested
    evidence: [{grade: OSB, ref: EXO.2:7}, {grade: OSB, ref: EXO.2:8}, {grade: OSB, ref: EXO.2:9}]
    inference: null
  - id: c4
    claim: When the boy was grown she brought him to Pharaoh's daughter, and he became her son; she called his name Moses, Because I drew him out of the water.
    rating: attested
    evidence: [{grade: OSB, ref: EXO.2:10}]
    inference: null
  - id: c5
    claim: The same child taken from the ark in the river is drawn out of the water and named from that drawing-out.
    rating: derived
    evidence: [{grade: OSB, ref: EXO.2:5}, {grade: OSB, ref: EXO.2:6}, {grade: OSB, ref: EXO.2:10}]
    inference: "2:5–6 locate him in the ark at the river; 2:10 names him from being drawn out of the water."
  - id: c6
    claim: The ark contains the child through the span's close.
    rating: speculative
    evidence: [{grade: OSB, ref: EXO.2:5}, {grade: OSB, ref: EXO.2:10}]
    inference: The ark is opened and he is nursed elsewhere; containing through the close is not shown; capped out.
textDefects:
  []
projection:
  status: approved
  note: "The same child taken from the ark in the river is drawn out of the water and named from that drawing-out. Pharaoh's daughter came down to the river, saw the ark among the reeds, and had it brought; she opened it, saw the child crying, and said, This is one of the Hebrews' children (Exodus 2:5–6). His mother was paid to nurse him (Exodus 2:7–9). When he was grown he became Pharaoh's daughter's son, and she named him Moses, Because I drew him out of the water (Exodus 2:10)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: [descend-return]
  threadClaims:
    descend-return: [c5]
---

# Exodus 2:5–10 — Symbolic Lens

**Span:** EXO.2:5–EXO.2:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** infancy narrative; Pharaoh's daughter draws the Hebrew child from the river

**Actors and stated stakes:** Pharaoh's daughter; her maidens; a maid; the child; his sister; the child's mother

**Narrative or argumentative sequence:**

1. Pharaoh's daughter came down to bathe at the river, saw the ark among the reeds, and sent a maid to get it.
2. she opened it, saw the child crying, and had compassion, saying this is one of the Hebrews' children.
3. his sister offered to call a Hebrew nurse.
4. Pharaoh's daughter said Go; the maiden called the child's mother.
5. take this child and nurse him for me, I will pay you; the woman nursed him.
6. when the boy was grown she brought him to Pharaoh's daughter and he became her son.
7. she called his name Moses, because I drew him out of the water.

**Explicit norms and causes:** the child is identified as a Hebrew; the nurse is paid; the name is given from the drawing-out

**Ending or unresolved state:** he is her son, named Moses; no return to the reeds is told

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| come down to the river, take the ark from the reeds, open it, and have compassion on the crying child | descend / return; law = This is one of the Hebrews' children | telos: take the child from the water alive; boundedness: the ark among the reeds; the river; trajectory: loop — out of the water as the same child; reference: he is a Hebrew child, not made Egyptian by the finding | EXO.2:5-6 |
| the sister fetches the child's mother as nurse; when grown he is brought back and named Moses because he was drawn out of the water | bound / contain; law = Because I drew him out of the water | telos: nurse him, then make him her son under the name of the drawing-out; boundedness: Pharaoh's daughter's command and pay; trajectory: the ark does not hold him through the close; reference: the mother nurses him without ceasing to be his mother; he becomes Pharaoh's daughter's son by naming | EXO.2:7-10 |

## Philology notes

- **Term or formula:** Moses / I drew him out of the water.
- **Root-family or textual relation:** EXO.2:10.
- **Grammatical work performed:** the text itself names him from the drawing-out.
- **Translation gap and verification status:** Hebrew/Egyptian etymology not checked; in-text gloss; lexicon unverified.

## Resistance log

- **Unexpressed detail or register:** Who set the ark among the reeds is outside this span. How long the nursing lasted is only when the boy was grown.
- **Counterevidence or residue:** The ark is opened and left; it does not contain him through the close. Becoming her son is adoption by naming, not a second birth.
- **Failed scale port:** River is not a cosmic sea by image. Ark is not a temple by image.
- **What would falsify or revise the reading:** A close that left him in the ark among the reeds, or that omitted the drawing-out as the name's cause, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Pharaoh's daughter came down to bathe at the river, saw the ark among the reeds, and sent a maid to get it. | attested | EXO.2:5 | Direct |
| When she opened the ark she saw the child crying, had compassion, and said, This is one of the Hebrews' children. | attested | EXO.2:6 | Direct |
| His sister offered to call a Hebrew nurse; Pharaoh's daughter sent her; the child's mother was called and paid to nurse him. | attested | EXO.2:7, EXO.2:8, EXO.2:9 | Direct |
| When the boy was grown she brought him to Pharaoh's daughter, and he became her son; she called his name Moses, Because I drew him out of the water. | attested | EXO.2:10 | Direct |
| The same child taken from the ark in the river is drawn out of the water and named from that drawing-out. | derived | EXO.2:5, EXO.2:6, EXO.2:10 | 2:5–6 locate him in the ark at the river; 2:10 names him from being drawn out of the water. |
| The ark contains the child through the span's close. | speculative | EXO.2:5, EXO.2:10 | The ark is opened and he is nursed elsewhere; containing through the close is not shown; capped out. |
