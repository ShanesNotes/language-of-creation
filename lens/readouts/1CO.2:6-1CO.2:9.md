---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.2:6-1CO.2:9
citation: "1 Corinthians 2:6–9"
bookCode: 1CO
chapterIds: [1CO.2]
historicalArc:
  genre: "epistolary argument on the wisdom the speakers utter"
  actors: "we (speakers), those who are mature, rulers of this age, God, the Lord of glory, those who love Him"
  sequence: "speakers say they speak wisdom among those who are mature; that wisdom is not the wisdom of this age, nor of the rulers of this age, who are coming to nothing; they speak the wisdom of God in a mystery, the hidden wisdom God ordained before the ages for our glory; none of the rulers of this age knew that wisdom, for had they known they would not have crucified the Lord of glory; a quoted saying states that eye has not seen, nor ear heard, nor have entered into the heart of man the things which God has prepared for those who love Him"
  norms: "the spoken wisdom is not this age's nor its rulers'; God ordained the hidden wisdom before the ages for our glory; the rulers' crucifixion of the Lord of glory is given as proof they did not know; God has prepared things for those who love Him"
  ending: "the span closes on the cited saying that eye, ear, and heart of man have not received the prepared things; it does not show the mature receiving them, the rulers' coming-to-nothing completed, or any sequel to the crucifixion"
moves:
  - id: M1
    description: "speak God's hidden wisdom in a mystery among the mature, excluding this-age wisdom and its rulers"
    operator: bound-contain
    roles:
      formBearer: "the wisdom of God spoken among the mature"
      formServer: "speakers who utter it; God who ordained it before the ages"
      formDissolver: "none named"
      law: "not the wisdom of this age nor of its rulers; hidden and ordained before the ages for our glory"
    discriminators:
      telos: "God ordained the hidden wisdom before the ages for our glory"
      boundedness: "among those who are mature; in a mystery; hidden; not the wisdom of this age"
      trajectory: "undecided"
      reference: "participation; speakers speak the wisdom of God as God's, distinct from this age's wisdom"
    witness: "1CO.2:6-1CO.2:7"
  - id: M2
    description: "fail to know the hidden wisdom and crucify the Lord of glory"
    operator: invert
    roles:
      formBearer: "the Lord of glory"
      formServer: "none named"
      formDissolver: "none named"
      law: "the hidden wisdom which none of the rulers of this age knew"
    discriminators:
      telos: "undecided; not-knowing is given as cause, not an end the crucifixion serves"
      boundedness: "rulers of this age, who did not know the hidden wisdom"
      trajectory: "ray"
      reference: "undecided"
    witness: "1CO.2:8"
  - id: M3
    description: "cite that eye, ear, and heart of man have not received the things God prepared for those who love Him"
    operator: bound-contain
    roles:
      formBearer: "the things which God has prepared"
      formServer: "God, who prepared them for those who love Him"
      formDissolver: "none named"
      law: "prepared for those who love Him; eye, ear, and heart of man have not received them"
    discriminators:
      telos: "God has prepared things for those who love Him"
      boundedness: "eye has not seen, ear has not heard, and they have not entered the heart of man"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.2:9"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span leaves the speakers unnamed beyond we and does not identify the source of the quoted saying about eye, ear, and heart."
  counterevidence: "The speakers still speak the hidden wisdom among the mature, so mystery here does not mean the wisdom goes unsaid."
  failedScalePort: "The rulers' not-knowing that issues in crucifixion does not recur as the same relation in the saying, where eye, ear, and heart simply have not received the prepared things."
  falsify: "A wording that equated this-age wisdom with God's wisdom, or that showed the rulers knowing the mystery while still crucifying the Lord of glory, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "We speak wisdom among those who are mature, yet not the wisdom of this age, nor of the rulers of this age, who are coming to nothing."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:6'}]
    inference: null
  - id: c2
    claim: "We speak the wisdom of God in a mystery, the hidden wisdom which God ordained before the ages for our glory."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:7'}]
    inference: null
  - id: c3
    claim: "None of the rulers of this age knew that wisdom; had they known, they would not have crucified the Lord of glory."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:8'}]
    inference: null
  - id: c4
    claim: "Eye has not seen, nor ear heard, nor have entered into the heart of man the things which God has prepared for those who love Him."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.2:9'}]
    inference: null
  - id: c6
    claim: "Reading the hidden mystery as a strategy that made the rulers crucify the Lord of glory in order to reach our glory overruns this span."
    rating: speculative
    evidence: [{grade: OSB, ref: '1CO.2:8'}]
    inference: "The text states a counterfactual about not-knowing and an ordinance of wisdom for our glory, not a purpose-clause that God hid wisdom so as to bring about the crucifixion."
textDefects:
  []
projection:
  status: approved
  note: "We speak wisdom among those who are mature, yet not the wisdom of this age, nor of the rulers of this age, who are coming to nothing (1 Corinthians 2:6). We speak the wisdom of God in a mystery, the hidden wisdom which God ordained before the ages for our glory (1 Corinthians 2:7). None of the rulers of this age knew that wisdom; had they known, they would not have crucified the Lord of glory (1 Corinthians 2:8). Eye has not seen, nor ear heard, nor have entered into the heart of man the things which God has prepared for those who love Him (1 Corinthians 2:9)."
  claimIds: [c1, c2, c3, c4]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 2:6–9 — Symbolic Lens

**Span:** 1CO.2:6–1CO.2:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary argument on the wisdom the speakers utter

**Actors and stated stakes:** we (speakers), those who are mature, rulers of this age, God, the Lord of glory, those who love Him

**Narrative or argumentative sequence:**

1. speakers say they speak wisdom among those who are mature.
2. that wisdom is not the wisdom of this age, nor of the rulers of this age, who are coming to nothing.
3. they speak the wisdom of God in a mystery, the hidden wisdom God ordained before the ages for our glory.
4. none of the rulers of this age knew that wisdom, for had they known they would not have crucified the Lord of glory.
5. a quoted saying states that eye has not seen, nor ear heard, nor have entered into the heart of man the things which God has prepared for those who love Him.

**Explicit norms and causes:** the spoken wisdom is not this age's nor its rulers'; God ordained the hidden wisdom before the ages for our glory; the rulers' crucifixion of the Lord of glory is given as proof they did not know; God has prepared things for those who love Him

**Ending or unresolved state:** the span closes on the cited saying that eye, ear, and heart of man have not received the prepared things; it does not show the mature receiving them, the rulers' coming-to-nothing completed, or any sequel to the crucifixion

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| speak God's hidden wisdom in a mystery among the mature, excluding this-age wisdom and its rulers | bound / contain; law = not the wisdom of this age nor of its rulers; hidden and ordained before the ages for our glory | telos: God ordained the hidden wisdom before the ages for our glory; boundedness: among those who are mature; in a mystery; hidden; not the wisdom of this age; trajectory: undecided; reference: participation; speakers speak the wisdom of God as God's, distinct from this age's wisdom | 1CO.2:6-1CO.2:7 |
| fail to know the hidden wisdom and crucify the Lord of glory | invert; law = the hidden wisdom which none of the rulers of this age knew | telos: undecided; not-knowing is given as cause, not an end the crucifixion serves; boundedness: rulers of this age, who did not know the hidden wisdom; trajectory: ray; reference: undecided | 1CO.2:8 |
| cite that eye, ear, and heart of man have not received the things God prepared for those who love Him | bound / contain; law = prepared for those who love Him; eye, ear, and heart of man have not received them | telos: God has prepared things for those who love Him; boundedness: eye has not seen, ear has not heard, and they have not entered the heart of man; trajectory: undecided; reference: undecided | 1CO.2:9 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span leaves the speakers unnamed beyond we and does not identify the source of the quoted saying about eye, ear, and heart.
- **Counterevidence or residue:** The speakers still speak the hidden wisdom among the mature, so mystery here does not mean the wisdom goes unsaid.
- **Failed scale port:** The rulers' not-knowing that issues in crucifixion does not recur as the same relation in the saying, where eye, ear, and heart simply have not received the prepared things.
- **What would falsify or revise the reading:** A wording that equated this-age wisdom with God's wisdom, or that showed the rulers knowing the mystery while still crucifying the Lord of glory, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| We speak wisdom among those who are mature, yet not the wisdom of this age, nor of the rulers of this age, who are coming to nothing. | attested | 1CO.2:6 | Direct |
| We speak the wisdom of God in a mystery, the hidden wisdom which God ordained before the ages for our glory. | attested | 1CO.2:7 | Direct |
| None of the rulers of this age knew that wisdom; had they known, they would not have crucified the Lord of glory. | attested | 1CO.2:8 | Direct |
| Eye has not seen, nor ear heard, nor have entered into the heart of man the things which God has prepared for those who love Him. | attested | 1CO.2:9 | Direct |
| Reading the hidden mystery as a strategy that made the rulers crucify the Lord of glory in order to reach our glory overruns this span. | speculative | 1CO.2:8 | The text states a counterfactual about not-knowing and an ordinance of wisdom for our glory, not a purpose-clause that God hid wisdom so as to bring about the crucifixion. |
