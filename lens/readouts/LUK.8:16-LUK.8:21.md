---
schemaId: loc.lens-readout.v1
pericopeId: LUK.8:16-LUK.8:21
citation: "Luke 8:16–21"
bookCode: LUK
chapterIds: [LUK.8]
historicalArc:
  genre: "Jesus teaching-speech (lamp proverb and hearing rule) followed by a blocked family approach and His reply"
  actors: "Jesus; a generic lighter of a lamp; those who enter; hearers; whoever has and whoever does not have; His mother and brothers; the crowd; unnamed reporters"
  sequence: "No one, when he has lit a lamp, covers it with a vessel or puts it under a bed, but sets it on a lampstand so those who enter may see the light; nothing secret will not be revealed, nor anything hidden that will not be known and come to light; therefore take heed how you hear; whoever has, to him more will be given, and whoever does not have, even what he seems to have will be taken from him; His mother and brothers come to Him and cannot approach Him because of the crowd; some tell Him they are standing outside desiring to see Him; He answers that His mother and brothers are these who hear the word of God and do it"
  norms: "A lit lamp is not covered with a vessel or put under a bed but set on a lampstand so those who enter may see the light; nothing secret or hidden will fail to be revealed, known, and come to light; take heed how you hear; more is given to whoever has, and even what he seems to have is taken from whoever does not have; His mother and brothers are those who hear the word of God and do it"
  ending: "He answers the report by naming those who hear the word of God and do it as His mother and brothers; the span does not show the family entering, seeing Him, or hearing and doing, and it does not show the crowd parting"
moves:
  - id: M1
    description: "Places a lit lamp on a lampstand rather than covering it with a vessel or putting it under a bed, declares that hidden things will come to light, and commands heed in hearing under a have-or-take measure"
    operator: bound-contain
    roles:
      formBearer: "the lit lamp and the light it gives"
      formServer: "the one who lights the lamp and sets it on a lampstand"
      formDissolver: "none named"
      law: "a lit lamp is set on a lampstand so those who enter may see the light; nothing hidden will not come to light; take heed how you hear"
    discriminators:
      telos: "that those who enter may see the light"
      boundedness: "place: lampstand; refused coverings: vessel and bed; command: take heed how you hear"
      trajectory: "ray"
      reference: "undecided — the lamp is not presented as a copy of another source; seeming versus having is named without an enacted copy"
    witness: "LUK.8:16-LUK.8:18"
  - id: M2
    description: "Answers a blocked family visit by naming as mother and brothers those who hear the word of God and do it"
    operator: invert
    roles:
      formBearer: "His mother-and-brothers relation"
      formServer: "those who hear the word of God and do it"
      formDissolver: "none named"
      law: "My mother and My brothers are these who hear the word of God and do it"
    discriminators:
      telos: "to name as mother and brothers those who hear the word of God and do it"
      boundedness: "place: standing outside, unable to approach because of the crowd; criterion: hear the word of God and do it"
      trajectory: "undecided — they come and remain outside, and the span does not return them inside or send them away"
      reference: "participation — hearers-and-doers receive the names mother and brothers without the answer erasing Him as the one they desire to see"
    witness: "LUK.8:19-LUK.8:21"
philology:
  - term: "light / come to light"
    rootFamily: "LUK.8:16 see the light; LUK.8:17 come to light"
    grammaticalWork: "the lamp proverb's purpose clause is restated as a general disclosure rule for what is secret or hidden"
    translationGap: "none claimed from stored English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the brothers, does not say whether the family later enters or hears and does the word, and does not state what more is given or what the one without only seems to have."
  counterevidence: "The messengers are still calling them His mother and brothers as they stand outside, and He has not denied those names; covering with a vessel is the refused act, not the proverb's prescribed placement."
  failedScalePort: "The proverb's purpose that those who enter may see the light is not holding at the family visit, where they are remaining outside, desiring to see Him, and receiving a hearing-and-doing identification instead of entry."
  falsify: "The bound-contain reading would be revised if He covered the lamp, admitted the family as mother and brothers because they stood outside, or applied a trial question to a named hearer."
confidenceLedger:
  - id: c2
    claim: "Nothing is secret that will not be revealed, nor anything hidden that will not be known and come to light."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.8:17'}]
    inference: null
  - id: c3
    claim: "He says, therefore take heed how you hear."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.8:18'}]
    inference: null
  - id: c4
    claim: "Whoever has, to him more will be given; and whoever does not have, even what he seems to have will be taken from him."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.8:18'}]
    inference: null
  - id: c5
    claim: "His mother and brothers came to Him and could not approach Him because of the crowd."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.8:19'}]
    inference: null
  - id: c6
    claim: "Some told Him, Your mother and Your brothers are standing outside, desiring to see You."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.8:20'}]
    inference: null
  - id: c7
    claim: "He answered, My mother and My brothers are these who hear the word of God and do it."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.8:21'}]
    inference: null
  - id: c8
    claim: "Reading His mother and brothers as enemies of the word, or treating the covering vessel as the proverb's prescribed act, fails, because they are only desiring to see Him and the saying states that no one covers a lit lamp."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.8:16'}, {grade: OSB, ref: 'LUK.8:20'}]
    inference: "The over-read supplies hostility and a governing container the span does not enact."
  - id: c9
    claim: "No one, when he has lit a lamp, covers it with a vessel or puts it under a bed, but sets it out so those who enter may see the light."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.8:16'}]
    inference: null
  - id: c10
    claim: "The names mother and brothers are relocated from those standing outside to those who hear the word of God and do it."
    rating: derived
    evidence: [{grade: OSB, ref: 'LUK.8:20'}, {grade: OSB, ref: 'LUK.8:21'}]
    inference: "8:20 reports mother and brothers standing outside; 8:21 assigns those names to hearers-and-doers."
textDefects:
  - ref: LUK.8:16
    kind: split
    note: "stored alampstand glues the article to lampstand"
projection:
  status: approved
  note: "The names mother and brothers are relocated from those standing outside to those who hear the word of God and do it. No one lights a lamp and covers it with a vessel or puts it under a bed, but sets it out so those who enter may see the light (Luke 8:16). Nothing hidden will not come to light; take heed how you hear (Luke 8:17–18). His mother and brothers could not approach because of the crowd; He said, My mother and My brothers are these who hear the word of God and do it (Luke 8:19–21)."
  claimIds: [c2, c3, c4, c5, c6, c7, c9, c10]
  threadIds: [invert]
  threadClaims:
    invert: [c10]
---

# Luke 8:16–21 — Symbolic Lens

**Span:** LUK.8:16–LUK.8:21  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Jesus teaching-speech (lamp proverb and hearing rule) followed by a blocked family approach and His reply

**Actors and stated stakes:** Jesus; a generic lighter of a lamp; those who enter; hearers; whoever has and whoever does not have; His mother and brothers; the crowd; unnamed reporters

**Narrative or argumentative sequence:**

1. No one, when he has lit a lamp, covers it with a vessel or puts it under a bed, but sets it on a lampstand so those who enter may see the light.
2. nothing secret will not be revealed, nor anything hidden that will not be known and come to light.
3. therefore take heed how you hear.
4. whoever has, to him more will be given, and whoever does not have, even what he seems to have will be taken from him.
5. His mother and brothers come to Him and cannot approach Him because of the crowd.
6. some tell Him they are standing outside desiring to see Him.
7. He answers that His mother and brothers are these who hear the word of God and do it.

**Explicit norms and causes:** A lit lamp is not covered with a vessel or put under a bed but set on a lampstand so those who enter may see the light; nothing secret or hidden will fail to be revealed, known, and come to light; take heed how you hear; more is given to whoever has, and even what he seems to have is taken from whoever does not have; His mother and brothers are those who hear the word of God and do it

**Ending or unresolved state:** He answers the report by naming those who hear the word of God and do it as His mother and brothers; the span does not show the family entering, seeing Him, or hearing and doing, and it does not show the crowd parting

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Places a lit lamp on a lampstand rather than covering it with a vessel or putting it under a bed, declares that hidden things will come to light, and commands heed in hearing under a have-or-take measure | bound / contain; law = a lit lamp is set on a lampstand so those who enter may see the light; nothing hidden will not come to light; take heed how you hear | telos: that those who enter may see the light; boundedness: place: lampstand; refused coverings: vessel and bed; command: take heed how you hear; trajectory: ray; reference: undecided — the lamp is not presented as a copy of another source; seeming versus having is named without an enacted copy | LUK.8:16-LUK.8:18 |
| Answers a blocked family visit by naming as mother and brothers those who hear the word of God and do it | invert; law = My mother and My brothers are these who hear the word of God and do it | telos: to name as mother and brothers those who hear the word of God and do it; boundedness: place: standing outside, unable to approach because of the crowd; criterion: hear the word of God and do it; trajectory: undecided — they come and remain outside, and the span does not return them inside or send them away; reference: participation — hearers-and-doers receive the names mother and brothers without the answer erasing Him as the one they desire to see | LUK.8:19-LUK.8:21 |

## Philology notes

- **Term or formula:** light / come to light.
- **Root-family or textual relation:** LUK.8:16 see the light; LUK.8:17 come to light.
- **Grammatical work performed:** the lamp proverb's purpose clause is restated as a general disclosure rule for what is secret or hidden.
- **Translation gap and verification status:** none claimed from stored English; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not name the brothers, does not say whether the family later enters or hears and does the word, and does not state what more is given or what the one without only seems to have.
- **Counterevidence or residue:** The messengers are still calling them His mother and brothers as they stand outside, and He has not denied those names; covering with a vessel is the refused act, not the proverb's prescribed placement.
- **Failed scale port:** The proverb's purpose that those who enter may see the light is not holding at the family visit, where they are remaining outside, desiring to see Him, and receiving a hearing-and-doing identification instead of entry.
- **What would falsify or revise the reading:** The bound-contain reading would be revised if He covered the lamp, admitted the family as mother and brothers because they stood outside, or applied a trial question to a named hearer.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Nothing is secret that will not be revealed, nor anything hidden that will not be known and come to light. | attested | LUK.8:17 | Direct |
| He says, therefore take heed how you hear. | attested | LUK.8:18 | Direct |
| Whoever has, to him more will be given; and whoever does not have, even what he seems to have will be taken from him. | attested | LUK.8:18 | Direct |
| His mother and brothers came to Him and could not approach Him because of the crowd. | attested | LUK.8:19 | Direct |
| Some told Him, Your mother and Your brothers are standing outside, desiring to see You. | attested | LUK.8:20 | Direct |
| He answered, My mother and My brothers are these who hear the word of God and do it. | attested | LUK.8:21 | Direct |
| Reading His mother and brothers as enemies of the word, or treating the covering vessel as the proverb's prescribed act, fails, because they are only desiring to see Him and the saying states that no one covers a lit lamp. | speculative | LUK.8:16, LUK.8:20 | The over-read supplies hostility and a governing container the span does not enact. |
| No one, when he has lit a lamp, covers it with a vessel or puts it under a bed, but sets it out so those who enter may see the light. | attested | LUK.8:16 | Direct |
| The names mother and brothers are relocated from those standing outside to those who hear the word of God and do it. | derived | LUK.8:20, LUK.8:21 | 8:20 reports mother and brothers standing outside; 8:21 assigns those names to hearers-and-doers. |
