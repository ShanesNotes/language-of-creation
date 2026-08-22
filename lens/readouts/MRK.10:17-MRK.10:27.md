---
schemaId: loc.lens-readout.v1
pericopeId: MRK.10:17-MRK.10:27
citation: "Mark 10:17–27"
bookCode: MRK
chapterIds: [MRK.10]
historicalArc:
  genre: "Gospel road encounter that becomes a saying to the disciples"
  actors: "Jesus, one man who runs and kneels, the disciples"
  sequence: "As Jesus is going out on the road, one comes running, kneels, and asks what he shall do to inherit eternal life; Jesus asks why the man calls Him good and says no one is good but One, God; Jesus names commandments the man knows; the man says he has kept them from his youth; Jesus looks at him, loves him, and tells him he lacks one thing: sell whatever he has, give to the poor, have treasure in heaven, take up the cross, and follow; the man is sad at that word and goes away sorrowful, for he had great possessions; Jesus tells the disciples how hard it is for those who have riches to enter the kingdom of God; they are astonished; He says again how hard it is for those who trust in riches to enter, and that a camel through a needle's eye is easier than a rich man entering; they are greatly astonished and ask among themselves who then can be saved; Jesus says with men it is impossible, but not with God, for with God all things are possible"
  norms: "No one is good but One, God; the named commandments (do not commit adultery, murder, steal, bear false witness, defraud; honor father and mother); sell whatever you have, give to the poor, take up the cross, follow Me; it is hard for those who have riches and those who trust in riches to enter the kingdom of God; with men it is impossible, with God all things are possible"
  ending: "The man has gone away sorrowful still having great possessions; Jesus' last word to the astonished disciples is that what is impossible with men is possible with God; the span does not show the man returning, anyone entering the kingdom, or a camel passing a needle"
moves:
  - id: M1
    description: "Jesus questions the kneeling man's title Good Teacher, names God as the only one who is good, recites the commandments the man knows, and hears that the man has kept them from his youth"
    operator: test
    roles:
      formBearer: "the man who asks what to do to inherit eternal life"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "No one is good but One, that is, God; the listed commandments"
    discriminators:
      telos: "place goodness in God alone and measure the man by the commandments he already knows"
      boundedness: "goodness limited to God; the listed commandments as the named standard"
      trajectory: "undecided"
      reference: "Jesus refuses to let good rest on the Teacher rather than on God"
    witness: "MRK.10:17-MRK.10:20"
  - id: M2
    description: "Jesus looks at the man, loves him, names one lack, and commands him to sell whatever he has, give to the poor, take up the cross, and follow; the man goes away sorrowful because he had great possessions"
    operator: test
    roles:
      formBearer: "the man whose one lack and possessions are at issue"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "Go your way, sell whatever you have and give to the poor; take up the cross and follow Me"
    discriminators:
      telos: "supply the one lack so the man will have treasure in heaven and follow"
      boundedness: "the command is spoken to this man and measured by whatever you have"
      trajectory: "ray"
      reference: "undecided"
    witness: "MRK.10:21-MRK.10:22"
  - id: M3
    description: "Jesus tells the astonished disciples that those who have riches and those who trust in riches enter the kingdom of God only with difficulty greater than a camel through a needle's eye, and answers who then can be saved by saying it is impossible with men and possible with God"
    operator: invert
    roles:
      formBearer: "those who have riches and those who trust in riches, whose entry is named"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "entering the kingdom of God; with men it is impossible, but not with God"
    discriminators:
      telos: "state that riches and trust in riches hinder entry, and that saving is impossible with men, possible with God"
      boundedness: "spoken to the disciples after the man has gone; possibility limited with men and located with God"
      trajectory: "undecided"
      reference: "men and God stay distinct as to possibility; camel and needle remain a comparison"
    witness: "MRK.10:23-MRK.10:27"
philology:
  - term: "astonished / greatly astonished"
    rootFamily: "repeated disciple response"
    grammaticalWork: "the second, greater astonishment follows the camel saying and opens Who then can be saved"
    translationGap: "stored English only; no source-language verification"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows whether the man later sold his goods, returned, or entered the kingdom."
  counterevidence: "Jesus loves the man and still lets him go away sorrowful, so love here does not complete the following or pass a dissolving verdict on the possessions."
  failedScalePort: "The camel and the needle stay a comparison about entry and never appear as a bodily, political, or cosmic crossing."
  falsify: "If the man had sold his goods and followed in this span, or if Jesus had called riches no hindrance to entering, the failed test and the reversed value of riches would not stand."
confidenceLedger:
  - id: c1
    claim: "One comes running, kneels before Jesus on the road, and asks, 'Good Teacher, what shall I do that I may inherit eternal life?'"
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:17'}]
    inference: null
  - id: c2
    claim: "Jesus asks why the man calls Him good and says no one is good but One, that is, God."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:18'}]
    inference: null
  - id: c3
    claim: "Jesus names commandments the man knows: do not commit adultery, murder, steal, bear false witness, or defraud, and honor father and mother."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:19'}]
    inference: null
  - id: c4
    claim: "The man answers that he has kept all these things from his youth."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:20'}]
    inference: null
  - id: c5
    claim: "Jesus looks at him, loves him, and says one thing he lacks: sell whatever he has, give to the poor, take up the cross, and follow Him, and he will have treasure in heaven."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:21'}]
    inference: null
  - id: c6
    claim: "The man is sad at this word and goes away sorrowful, for he had great possessions."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:22'}]
    inference: null
  - id: c7
    claim: "Jesus says how hard it is for those who have riches to enter the kingdom of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:23'}]
    inference: null
  - id: c8
    claim: "The disciples are astonished, and Jesus says again how hard it is for those who trust in riches to enter the kingdom of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:24'}]
    inference: null
  - id: c9
    claim: "Jesus says it is easier for a camel to go through the eye of a needle than for a rich man to enter the kingdom of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:25'}]
    inference: null
  - id: c10
    claim: "The disciples are greatly astonished, saying among themselves, 'Who then can be saved?'"
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:26'}]
    inference: null
  - id: c11
    claim: "Jesus says, 'With men it is impossible, but not with God; for with God all things are possible.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:27'}]
    inference: null
  - id: c15
    claim: "He told the man one thing he lacked: sell whatever he has, give to the poor, take up the cross, and follow; the man was sad at this word and went away sorrowful, for he had great possessions."
    rating: derived
    evidence: [{grade: OSB, ref: 'MRK.10:21'}, {grade: OSB, ref: 'MRK.10:22'}]
    inference: "10:21 names the command; 10:22 names the sorrowful departure the possessions explain."
textDefects:
  []
projection:
  status: approved
  note: "Jesus asks why the man calls Him good and says no one is good but One, that is, God (Mark 10:18). Jesus names commandments the man knows: do not commit adultery, murder, steal, bear false witness, or defraud, and honor father and mother (Mark 10:19). The man answers that he has kept all these things from his youth (Mark 10:20). The man is sad at this word and goes away sorrowful, for he had great possessions (Mark 10:22). Jesus says, 'With men it is impossible, but not with God; for with God all things are possible.' (Mark 10:27)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c15]
  threadIds: [test]
  threadClaims:
    test: [c15]
---

# Mark 10:17–27 — Symbolic Lens

**Span:** MRK.10:17–MRK.10:27  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel road encounter that becomes a saying to the disciples

**Actors and stated stakes:** Jesus, one man who runs and kneels, the disciples

**Narrative or argumentative sequence:**

1. As Jesus is going out on the road, one comes running, kneels, and asks what he shall do to inherit eternal life.
2. Jesus asks why the man calls Him good and says no one is good but One, God.
3. Jesus names commandments the man knows.
4. the man says he has kept them from his youth.
5. Jesus looks at him, loves him, and tells him he lacks one thing: sell whatever he has, give to the poor, have treasure in heaven, take up the cross, and follow.
6. the man is sad at that word and goes away sorrowful, for he had great possessions.
7. Jesus tells the disciples how hard it is for those who have riches to enter the kingdom of God.
8. they are astonished.
9. He says again how hard it is for those who trust in riches to enter, and that a camel through a needle's eye is easier than a rich man entering.
10. they are greatly astonished and ask among themselves who then can be saved.
11. Jesus says with men it is impossible, but not with God, for with God all things are possible.

**Explicit norms and causes:** No one is good but One, God; the named commandments (do not commit adultery, murder, steal, bear false witness, defraud; honor father and mother); sell whatever you have, give to the poor, take up the cross, follow Me; it is hard for those who have riches and those who trust in riches to enter the kingdom of God; with men it is impossible, with God all things are possible

**Ending or unresolved state:** The man has gone away sorrowful still having great possessions; Jesus' last word to the astonished disciples is that what is impossible with men is possible with God; the span does not show the man returning, anyone entering the kingdom, or a camel passing a needle

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Jesus questions the kneeling man's title Good Teacher, names God as the only one who is good, recites the commandments the man knows, and hears that the man has kept them from his youth | test; law = No one is good but One, that is, God; the listed commandments | telos: place goodness in God alone and measure the man by the commandments he already knows; boundedness: goodness limited to God; the listed commandments as the named standard; trajectory: undecided; reference: Jesus refuses to let good rest on the Teacher rather than on God | MRK.10:17-MRK.10:20 |
| Jesus looks at the man, loves him, names one lack, and commands him to sell whatever he has, give to the poor, take up the cross, and follow; the man goes away sorrowful because he had great possessions | test; law = Go your way, sell whatever you have and give to the poor; take up the cross and follow Me | telos: supply the one lack so the man will have treasure in heaven and follow; boundedness: the command is spoken to this man and measured by whatever you have; trajectory: ray; reference: undecided | MRK.10:21-MRK.10:22 |
| Jesus tells the astonished disciples that those who have riches and those who trust in riches enter the kingdom of God only with difficulty greater than a camel through a needle's eye, and answers who then can be saved by saying it is impossible with men and possible with God | invert; law = entering the kingdom of God; with men it is impossible, but not with God | telos: state that riches and trust in riches hinder entry, and that saving is impossible with men, possible with God; boundedness: spoken to the disciples after the man has gone; possibility limited with men and located with God; trajectory: undecided; reference: men and God stay distinct as to possibility; camel and needle remain a comparison | MRK.10:23-MRK.10:27 |

## Philology notes

- **Term or formula:** astonished / greatly astonished.
- **Root-family or textual relation:** repeated disciple response.
- **Grammatical work performed:** the second, greater astonishment follows the camel saying and opens Who then can be saved.
- **Translation gap and verification status:** stored English only; no source-language verification; attested.


## Resistance log

- **Unexpressed detail or register:** The span never shows whether the man later sold his goods, returned, or entered the kingdom.
- **Counterevidence or residue:** Jesus loves the man and still lets him go away sorrowful, so love here does not complete the following or pass a dissolving verdict on the possessions.
- **Failed scale port:** The camel and the needle stay a comparison about entry and never appear as a bodily, political, or cosmic crossing.
- **What would falsify or revise the reading:** If the man had sold his goods and followed in this span, or if Jesus had called riches no hindrance to entering, the failed test and the reversed value of riches would not stand.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| One comes running, kneels before Jesus on the road, and asks, 'Good Teacher, what shall I do that I may inherit eternal life?' | attested | MRK.10:17 | Direct |
| Jesus asks why the man calls Him good and says no one is good but One, that is, God. | attested | MRK.10:18 | Direct |
| Jesus names commandments the man knows: do not commit adultery, murder, steal, bear false witness, or defraud, and honor father and mother. | attested | MRK.10:19 | Direct |
| The man answers that he has kept all these things from his youth. | attested | MRK.10:20 | Direct |
| Jesus looks at him, loves him, and says one thing he lacks: sell whatever he has, give to the poor, take up the cross, and follow Him, and he will have treasure in heaven. | attested | MRK.10:21 | Direct |
| The man is sad at this word and goes away sorrowful, for he had great possessions. | attested | MRK.10:22 | Direct |
| Jesus says how hard it is for those who have riches to enter the kingdom of God. | attested | MRK.10:23 | Direct |
| The disciples are astonished, and Jesus says again how hard it is for those who trust in riches to enter the kingdom of God. | attested | MRK.10:24 | Direct |
| Jesus says it is easier for a camel to go through the eye of a needle than for a rich man to enter the kingdom of God. | attested | MRK.10:25 | Direct |
| The disciples are greatly astonished, saying among themselves, 'Who then can be saved?' | attested | MRK.10:26 | Direct |
| Jesus says, 'With men it is impossible, but not with God; for with God all things are possible.' | attested | MRK.10:27 | Direct |
| He told the man one thing he lacked: sell whatever he has, give to the poor, take up the cross, and follow; the man was sad at this word and went away sorrowful, for he had great possessions. | derived | MRK.10:21, MRK.10:22 | 10:21 names the command; 10:22 names the sorrowful departure the possessions explain. |
