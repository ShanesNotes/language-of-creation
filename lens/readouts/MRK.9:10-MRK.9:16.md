---
schemaId: loc.lens-readout.v1
pericopeId: MRK.9:10-MRK.9:16
citation: "Mark 9:10–16"
bookCode: MRK
chapterIds: [MRK.9]
historicalArc:
  genre: "Gospel narrative: a kept word, a question-and-answer, then arrival at a crowd and a dispute"
  actors: "they who kept the word, Him, the scribes, Elijah (spoken of), the Son of Man (spoken of), the disciples, a great multitude / all the people"
  sequence: "They kept this word to themselves, questioning what the rising from the dead meant; they asked Him why the scribes say Elijah must come first; He said Elijah is coming first and restores all things, and asked how it is written that the Son of Man must suffer many things and be treated with contempt; He said Elijah has also come, and they did to him whatever they wished, as it is written of him; He came to the disciples and saw a great multitude around them and scribes disputing with them; when they saw Him, all the people were greatly amazed, ran to Him, and greeted Him; He asked the scribes what they were discussing with them"
  norms: "The scribes say Elijah must come first; He affirms Elijah is coming first and restores all things; it is written concerning the Son of Man that He must suffer many things and be treated with contempt; what was done to Elijah is as it is written of him; they kept the word to themselves"
  ending: "He asks the scribes what they are discussing with them; the meaning of rising from the dead, the content of the dispute, and the cause of the people's amazement are not given"
moves:
  - id: M1
    description: "They keep the word to themselves and question what the rising from the dead meant"
    operator: bound-contain
    roles:
      formBearer: "the kept word"
      formServer: "they who keep it to themselves"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "they keep the word while seeking what the rising from the dead meant"
      boundedness: "kept to themselves"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.9:10"
  - id: M2
    description: "They ask Him why the scribes say Elijah must come first, and He affirms that coming and restoration while asking how it is written that the Son of Man must suffer many things and be treated with contempt"
    operator: test
    roles:
      formBearer: "none named"
      formServer: "none named"
      formDissolver: "none named"
      law: "the scribes' saying that Elijah must come first; what is written concerning the Son of Man"
    discriminators:
      telos: "to answer the Elijah-first saying and to raise the written suffering of the Son of Man"
      boundedness: "the scribes' saying and what is written"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.9:11-MRK.9:12"
  - id: M3
    description: "He declares that Elijah has also come and that they did to him whatever they wished, as it is written of him"
    operator: transgress
    roles:
      formBearer: "Elijah who has come"
      formServer: "none named"
      formDissolver: "they who did to him whatever they wished"
      law: "as it is written of him"
    discriminators:
      telos: "they did to him whatever they wished, as it is written of him"
      boundedness: "whatever they wished against as it is written of him"
      trajectory: "ray"
      reference: "undecided"
    witness: "MRK.9:13"
  - id: M4
    description: "He comes to the disciples, sees a great multitude around them and scribes disputing with them, and asks the scribes what they are discussing with them"
    operator: test
    roles:
      formBearer: "the disciples"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided"
      boundedness: "the multitude around the disciples and the scribes disputing with them"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.9:14-MRK.9:16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span withholds the prior word they keep, who the questioning they are, what rising from the dead means, what the scribes discuss, and why the people were greatly amazed."
  counterevidence: "He affirms that Elijah restores all things even while reporting that they did to the already-come Elijah whatever they wished, so restoration and mistreatment stand unreconciled here."
  failedScalePort: "The pairing of Elijah's treatment with the Son of Man's written suffering stays inside one dialogue and does not appear at another scale in this span."
  falsify: "Showing that they did to him whatever they wished names permitted service rather than unbounded treatment, or that His Elijah answer does not press the written suffering of the Son of Man, would revise the transgress and test assignments."
confidenceLedger:
  - id: c1
    claim: "They kept this word to themselves, questioning what the rising from the dead meant."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:10'}]
    inference: null
  - id: c2
    claim: "They asked Him why the scribes say that Elijah must come first."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:11'}]
    inference: null
  - id: c3
    claim: "He said Elijah is coming first and restores all things, and asked how it is written concerning the Son of Man that He must suffer many things and be treated with contempt."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:12'}]
    inference: null
  - id: c4
    claim: "He said Elijah has also come, and they did to him whatever they wished, as it is written of him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:13'}]
    inference: null
  - id: c5
    claim: "When He came to the disciples, He saw a great multitude around them and scribes disputing with them."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:14'}]
    inference: null
  - id: c6
    claim: "When they saw Him, all the people were greatly amazed, and running to Him, greeted Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:15'}]
    inference: null
  - id: c7
    claim: "He asked the scribes what they were discussing with them."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:16'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "They kept this word to themselves, questioning what the rising from the dead meant (Mark 9:10). They asked why the scribes say Elijah must come first (Mark 9:11). He said Elijah is coming first and restores all things, and that the Son of Man must suffer and be treated with contempt (Mark 9:12). He said Elijah has also come, and they did to him whatever they wished, as it is written of him (Mark 9:13). A multitude and scribes were disputing with the disciples; the people ran to greet Him (Mark 9:14–15). He asked the scribes, What are you discussing with them? (Mark 9:16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Mark 9:10–16 — Symbolic Lens

**Span:** MRK.9:10–MRK.9:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative: a kept word, a question-and-answer, then arrival at a crowd and a dispute

**Actors and stated stakes:** they who kept the word, Him, the scribes, Elijah (spoken of), the Son of Man (spoken of), the disciples, a great multitude / all the people

**Narrative or argumentative sequence:**

1. They kept this word to themselves, questioning what the rising from the dead meant.
2. they asked Him why the scribes say Elijah must come first.
3. He said Elijah is coming first and restores all things, and asked how it is written that the Son of Man must suffer many things and be treated with contempt.
4. He said Elijah has also come, and they did to him whatever they wished, as it is written of him.
5. He came to the disciples and saw a great multitude around them and scribes disputing with them.
6. when they saw Him, all the people were greatly amazed, ran to Him, and greeted Him.
7. He asked the scribes what they were discussing with them.

**Explicit norms and causes:** The scribes say Elijah must come first; He affirms Elijah is coming first and restores all things; it is written concerning the Son of Man that He must suffer many things and be treated with contempt; what was done to Elijah is as it is written of him; they kept the word to themselves

**Ending or unresolved state:** He asks the scribes what they are discussing with them; the meaning of rising from the dead, the content of the dispute, and the cause of the people's amazement are not given

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| They keep the word to themselves and question what the rising from the dead meant | bound / contain; law = none named | telos: they keep the word while seeking what the rising from the dead meant; boundedness: kept to themselves; trajectory: undecided; reference: undecided | MRK.9:10 |
| They ask Him why the scribes say Elijah must come first, and He affirms that coming and restoration while asking how it is written that the Son of Man must suffer many things and be treated with contempt | test; law = the scribes' saying that Elijah must come first; what is written concerning the Son of Man | telos: to answer the Elijah-first saying and to raise the written suffering of the Son of Man; boundedness: the scribes' saying and what is written; trajectory: undecided; reference: undecided | MRK.9:11-MRK.9:12 |
| He declares that Elijah has also come and that they did to him whatever they wished, as it is written of him | transgress; law = as it is written of him | telos: they did to him whatever they wished, as it is written of him; boundedness: whatever they wished against as it is written of him; trajectory: ray; reference: undecided | MRK.9:13 |
| He comes to the disciples, sees a great multitude around them and scribes disputing with them, and asks the scribes what they are discussing with them | test; law = none named | telos: undecided; boundedness: the multitude around the disciples and the scribes disputing with them; trajectory: undecided; reference: undecided | MRK.9:14-MRK.9:16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span withholds the prior word they keep, who the questioning they are, what rising from the dead means, what the scribes discuss, and why the people were greatly amazed.
- **Counterevidence or residue:** He affirms that Elijah restores all things even while reporting that they did to the already-come Elijah whatever they wished, so restoration and mistreatment stand unreconciled here.
- **Failed scale port:** The pairing of Elijah's treatment with the Son of Man's written suffering stays inside one dialogue and does not appear at another scale in this span.
- **What would falsify or revise the reading:** Showing that they did to him whatever they wished names permitted service rather than unbounded treatment, or that His Elijah answer does not press the written suffering of the Son of Man, would revise the transgress and test assignments.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| They kept this word to themselves, questioning what the rising from the dead meant. | attested | MRK.9:10 | Direct |
| They asked Him why the scribes say that Elijah must come first. | attested | MRK.9:11 | Direct |
| He said Elijah is coming first and restores all things, and asked how it is written concerning the Son of Man that He must suffer many things and be treated with contempt. | attested | MRK.9:12 | Direct |
| He said Elijah has also come, and they did to him whatever they wished, as it is written of him. | attested | MRK.9:13 | Direct |
| When He came to the disciples, He saw a great multitude around them and scribes disputing with them. | attested | MRK.9:14 | Direct |
| When they saw Him, all the people were greatly amazed, and running to Him, greeted Him. | attested | MRK.9:15 | Direct |
| He asked the scribes what they were discussing with them. | attested | MRK.9:16 | Direct |
