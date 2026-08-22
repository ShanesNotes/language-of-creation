---
schemaId: loc.lens-readout.v1
pericopeId: MRK.8:11-MRK.8:21
citation: "Mark 8:11–21"
bookCode: MRK
chapterIds: [MRK.8]
historicalArc:
  genre: "Gospel narrative: a Pharisee dispute over a requested sign, then a boat exchange about a warning and forgotten bread."
  actors: "Pharisees, Jesus, this generation (named in speech), the disciples, Herod (named in the charge, not present)"
  sequence: "Pharisees come out and dispute with Him, seeking a sign from heaven and testing Him; He sighs deeply in His spirit, asks why this generation seeks a sign, and says no sign shall be given to this generation; He leaves them, gets into the boat again, and departs to the other side; the disciples had forgotten to take bread and did not have more than one loaf in the boat; He charges them to take heed and beware of the leaven of the Pharisees and the leaven of Herod; they reason among themselves that it is because they have no bread; Jesus, aware of it, asks why they reason because they have no bread, whether they do not yet perceive nor understand, whether their heart is still hardened, and whether having eyes they do not see, having ears they do not hear, and they do not remember; He asks how many baskets full of fragments they took up when He broke the five loaves for the five thousand, and they say Twelve; He asks how many large baskets they took up when He broke the seven for the four thousand, and they say Seven; He asks how it is they do not understand."
  norms: "The Pharisees test Him by seeking a sign from heaven; He states that no sign shall be given to this generation; He commands the disciples to take heed and beware of the leaven of the Pharisees and of Herod; He treats perceiving, understanding, seeing, hearing, and remembering the two feedings as what they should already do."
  ending: "The Pharisees receive no sign and are left behind; in the boat the disciples name the fragment-counts Twelve and Seven, and He still says they do not understand; the span does not define the leaven, give a sign, or show them coming to understanding."
moves:
  - id: M1
    description: "Pharisees dispute with Him and seek a sign from heaven, testing Him"
    operator: test
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "a sign from heaven as the demand they seek while testing Him"
    discriminators:
      telos: "they seek a sign from heaven while testing Him; the text does not state a further end for the test"
      boundedness: "the demand names a sign from heaven; no time, office, or vow contains the testing"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.8:11"
  - id: M2
    description: "He refuses a sign to this generation and leaves them by boat for the other side"
    operator: bound-contain
    roles:
      formBearer: "this generation"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "no sign shall be given to this generation"
    discriminators:
      telos: "He withholds any sign from this generation after sighing deeply in His spirit"
      boundedness: "the spoken refusal names this generation as its addressee; getting into the boat and departing separates Him from the disputers"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.8:12-MRK.8:13"
  - id: M3
    description: "He charges the disciples to beware of the leaven of the Pharisees and of Herod"
    operator: bound-contain
    roles:
      formBearer: "the disciples"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "take heed, beware of the leaven of the Pharisees and the leaven of Herod"
    discriminators:
      telos: "the charge aims to keep them from the leaven of the Pharisees and the leaven of Herod"
      boundedness: "the warning is spoken in the boat and names Pharisees and Herod as the two sources of the leaven"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.8:15"
  - id: M4
    description: "He questions their no-bread reasoning against the two remembered feedings"
    operator: test
    roles:
      formBearer: "the disciples"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "perceive, understand, see, hear, and remember"
    discriminators:
      telos: "the questions press them to perceive and remember rather than reason from having no bread"
      boundedness: "the quiz is limited to the two feedings' fragment-counts and to their present reasoning about bread"
      trajectory: "undecided"
      reference: "they conflate the leaven-charge with having no bread; He points them to the feedings whose fragment-counts they still name"
    witness: "MRK.8:16-MRK.8:21"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never defines the leaven of the Pharisees or of Herod and never shows what sign from heaven would have been."
  counterevidence: "The disciples correctly name Twelve and Seven, so a reading that they remember nothing contradicts their answers."
  failedScalePort: "The sign-from-heaven demand and the boat-bread confusion share seeing language, but the span does not show the same relation at two scales."
  falsify: "If the leaven-charge were shown to mean only the forgotten loaf, or if a sign were given to this generation in this span, the withholding-and-quiz reading would need revision."
confidenceLedger:
  - id: c1
    claim: "The Pharisees came out and began to dispute with Him, seeking from Him a sign from heaven, testing Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:11'}]
    inference: null
  - id: c2
    claim: "He sighed deeply in His spirit and said that no sign shall be given to this generation."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:12'}]
    inference: null
  - id: c3
    claim: "He left them, and getting into the boat again, departed to the other side."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:13'}]
    inference: null
  - id: c4
    claim: "The disciples had forgotten to take bread and did not have more than one loaf with them in the boat."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:14'}]
    inference: null
  - id: c5
    claim: "He charged them to take heed and beware of the leaven of the Pharisees and the leaven of Herod."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:15'}]
    inference: null
  - id: c6
    claim: "They reasoned among themselves that it is because they have no bread."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:16'}]
    inference: null
  - id: c7
    claim: "Jesus, aware of their reasoning, asked why they reason because they have no bread, whether they do not yet perceive nor understand, whether their heart is still hardened, and whether having eyes they do not see and having ears they do not hear and they do not remember."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:17'}, {grade: OSB, ref: 'MRK.8:18'}]
    inference: null
  - id: c8
    claim: "They said Twelve when asked how many baskets they took up from the five loaves for the five thousand, and Seven when asked how many large baskets from the seven for the four thousand."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:19'}, {grade: OSB, ref: 'MRK.8:20'}, {grade: OSB, ref: 'MRK.8:21'}]
    inference: null
  - id: c9
    claim: "He said to them, How is it you do not understand?"
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:21'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The Pharisees came out and began to dispute with Him, seeking from Him a sign from heaven, testing Him (Mark 8:11). He sighed deeply in His spirit and said that no sign shall be given to this generation (Mark 8:12). He left them, and getting into the boat again, departed to the other side (Mark 8:13). The disciples had forgotten to take bread and did not have more than one loaf with them in the boat (Mark 8:14). He charged them to take heed and beware of the leaven of the Pharisees and the leaven of Herod (Mark 8:15). He said to them, How is it you do not understand? (Mark 8:21)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Mark 8:11–21 — Symbolic Lens

**Span:** MRK.8:11–MRK.8:21  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative: a Pharisee dispute over a requested sign, then a boat exchange about a warning and forgotten bread.

**Actors and stated stakes:** Pharisees, Jesus, this generation (named in speech), the disciples, Herod (named in the charge, not present)

**Narrative or argumentative sequence:**

1. Pharisees come out and dispute with Him, seeking a sign from heaven and testing Him.
2. He sighs deeply in His spirit, asks why this generation seeks a sign, and says no sign shall be given to this generation.
3. He leaves them, gets into the boat again, and departs to the other side.
4. the disciples had forgotten to take bread and did not have more than one loaf in the boat.
5. He charges them to take heed and beware of the leaven of the Pharisees and the leaven of Herod.
6. they reason among themselves that it is because they have no bread.
7. Jesus, aware of it, asks why they reason because they have no bread, whether they do not yet perceive nor understand, whether their heart is still hardened, and whether having eyes they do not see, having ears they do not hear, and they do not remember.
8. He asks how many baskets full of fragments they took up when He broke the five loaves for the five thousand, and they say Twelve.
9. He asks how many large baskets they took up when He broke the seven for the four thousand, and they say Seven.
10. He asks how it is they do not understand.

**Explicit norms and causes:** The Pharisees test Him by seeking a sign from heaven; He states that no sign shall be given to this generation; He commands the disciples to take heed and beware of the leaven of the Pharisees and of Herod; He treats perceiving, understanding, seeing, hearing, and remembering the two feedings as what they should already do.

**Ending or unresolved state:** The Pharisees receive no sign and are left behind; in the boat the disciples name the fragment-counts Twelve and Seven, and He still says they do not understand; the span does not define the leaven, give a sign, or show them coming to understanding.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Pharisees dispute with Him and seek a sign from heaven, testing Him | test; law = a sign from heaven as the demand they seek while testing Him | telos: they seek a sign from heaven while testing Him; the text does not state a further end for the test; boundedness: the demand names a sign from heaven; no time, office, or vow contains the testing; trajectory: undecided; reference: undecided | MRK.8:11 |
| He refuses a sign to this generation and leaves them by boat for the other side | bound / contain; law = no sign shall be given to this generation | telos: He withholds any sign from this generation after sighing deeply in His spirit; boundedness: the spoken refusal names this generation as its addressee; getting into the boat and departing separates Him from the disputers; trajectory: undecided; reference: undecided | MRK.8:12-MRK.8:13 |
| He charges the disciples to beware of the leaven of the Pharisees and of Herod | bound / contain; law = take heed, beware of the leaven of the Pharisees and the leaven of Herod | telos: the charge aims to keep them from the leaven of the Pharisees and the leaven of Herod; boundedness: the warning is spoken in the boat and names Pharisees and Herod as the two sources of the leaven; trajectory: undecided; reference: undecided | MRK.8:15 |
| He questions their no-bread reasoning against the two remembered feedings | test; law = perceive, understand, see, hear, and remember | telos: the questions press them to perceive and remember rather than reason from having no bread; boundedness: the quiz is limited to the two feedings' fragment-counts and to their present reasoning about bread; trajectory: undecided; reference: they conflate the leaven-charge with having no bread; He points them to the feedings whose fragment-counts they still name | MRK.8:16-MRK.8:21 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never defines the leaven of the Pharisees or of Herod and never shows what sign from heaven would have been.
- **Counterevidence or residue:** The disciples correctly name Twelve and Seven, so a reading that they remember nothing contradicts their answers.
- **Failed scale port:** The sign-from-heaven demand and the boat-bread confusion share seeing language, but the span does not show the same relation at two scales.
- **What would falsify or revise the reading:** If the leaven-charge were shown to mean only the forgotten loaf, or if a sign were given to this generation in this span, the withholding-and-quiz reading would need revision.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Pharisees came out and began to dispute with Him, seeking from Him a sign from heaven, testing Him. | attested | MRK.8:11 | Direct |
| He sighed deeply in His spirit and said that no sign shall be given to this generation. | attested | MRK.8:12 | Direct |
| He left them, and getting into the boat again, departed to the other side. | attested | MRK.8:13 | Direct |
| The disciples had forgotten to take bread and did not have more than one loaf with them in the boat. | attested | MRK.8:14 | Direct |
| He charged them to take heed and beware of the leaven of the Pharisees and the leaven of Herod. | attested | MRK.8:15 | Direct |
| They reasoned among themselves that it is because they have no bread. | attested | MRK.8:16 | Direct |
| Jesus, aware of their reasoning, asked why they reason because they have no bread, whether they do not yet perceive nor understand, whether their heart is still hardened, and whether having eyes they do not see and having ears they do not hear and they do not remember. | attested | MRK.8:17, MRK.8:18 | Direct |
| They said Twelve when asked how many baskets they took up from the five loaves for the five thousand, and Seven when asked how many large baskets from the seven for the four thousand. | attested | MRK.8:19, MRK.8:20, MRK.8:21 | Direct |
| He said to them, How is it you do not understand? | attested | MRK.8:21 | Direct |
