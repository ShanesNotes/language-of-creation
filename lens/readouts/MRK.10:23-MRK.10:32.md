---
schemaId: loc.lens-readout.v1
pericopeId: MRK.10:23-MRK.10:32
citation: "Mark 10:23–32"
bookCode: MRK
chapterIds: [MRK.10]
historicalArc:
  genre: "Gospel narrative teaching: Jesus addresses His disciples on riches and leaving all, then they travel the road up to Jerusalem."
  actors: "Jesus, His disciples, Peter, the twelve; those who have riches, those who trust in riches, and a rich man as subjects of the sayings; God as the one with whom all things are possible"
  sequence: "Jesus looked around and told His disciples how hard it is for those who have riches to enter the kingdom of God; the disciples were astonished at His words; He answered again, calling them children, that it is hard for those who trust in riches to enter; He said it is easier for a camel to go through the eye of a needle than for a rich man to enter; they were greatly astonished, saying among themselves who then can be saved; He looked at them and said that with men it is impossible, but not with God, for with God all things are possible; Peter began to say they have left all and followed Him; Jesus answered that no one who has left house or brothers or sisters or father or mother or wife or children or lands, for His sake and the gospel's, shall fail to receive a hundredfold now in this time — houses and brothers and sisters and mothers and children and lands, with persecutions — and in the age to come, eternal life; He said many who are first will be last, and the last first; they were on the road going up to Jerusalem, and Jesus was going before them; they were amazed, and as they followed they were afraid; He took the twelve aside again and began to tell them the things that would happen to Him"
  norms: "Entering the kingdom of God is hard for those who have riches and for those who trust in riches; with men it is impossible, but not with God, for with God all things are possible; no one who has left house, brothers, sisters, father, mother, wife, children, or lands for Jesus' sake and the gospel's shall fail to receive a hundredfold now in this time, with persecutions, and eternal life in the age to come; many who are first will be last, and the last first."
  ending: "The span closes on the road going up to Jerusalem, with Jesus going before them, the followers amazed and afraid, and Jesus taking the twelve aside again to begin telling them the things that would happen to Him; those things are not listed, and no one is shown entering the kingdom or receiving the hundredfold."
moves:
  - id: M1
    description: "Jesus tells the disciples how hard it is for the rich to enter the kingdom of God, restates it after their astonishment for those who trust in riches, compares a camel through a needle's eye, and they ask among themselves who then can be saved"
    operator: test
    roles:
      formBearer: "those who have riches, those who trust in riches, and a rich man"
      formServer: "none named"
      formDissolver: "none named"
      law: "how hard it is for those who have riches, and for those who trust in riches, to enter the kingdom of God"
    discriminators:
      telos: "the repeated hardness saying and the camel comparison press whether entering the kingdom of God remains thinkable for the rich, until the disciples ask who can be saved"
      boundedness: "spoken to His disciples; the kingdom of God is the named destination of entry; the eye of a needle is comparison, not a vessel in the scene"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.10:23-MRK.10:26"
  - id: M2
    description: "Jesus looks at the disciples and locates impossibility with men and possibility with God"
    operator: invert
    roles:
      formBearer: "men, as those with whom saving is impossible"
      formServer: "none named"
      formDissolver: "none named"
      law: "with men it is impossible, but not with God; for with God all things are possible"
    discriminators:
      telos: "impossibility named with men is denied with God, with whom all things are possible"
      boundedness: "the bound is the contrast with men versus with God; no time, place, or vessel is named"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.10:27"
  - id: M3
    description: "Peter says they have left all and followed, and Jesus names a hundredfold now with persecutions and eternal life in the age to come for those who have left house, kin, or lands for His sake and the gospel's"
    operator: descend-return
    roles:
      formBearer: "the one who has left house, brothers, sisters, father, mother, wife, children, or lands"
      formServer: "none named"
      formDissolver: "none named"
      law: "leaving for My sake and the gospel's; a hundredfold now in this time, with persecutions; eternal life in the age to come"
    discriminators:
      telos: "no one who has left those goods for Jesus' sake and the gospel's shall fail to receive a hundredfold now and eternal life in the age to come"
      boundedness: "purpose bound for My sake and the gospel's; time bound now in this time versus the age to come; the now-gift is accompanied by persecutions"
      trajectory: "loop"
      reference: "participation: received houses, brothers, sisters, mothers, children, and lands share the names of what was left without being identified as the original household"
    witness: "MRK.10:28-MRK.10:30"
  - id: M4
    description: "Jesus says many who are first will be last, and the last first"
    operator: invert
    roles:
      formBearer: "many who are first, and the last"
      formServer: "none named"
      formDissolver: "none named"
      law: "many who are first will be last, and the last first"
    discriminators:
      telos: "reverse the standing of many who are first and of the last"
      boundedness: "many, not all; future will be; still inside the same answer to Peter"
      trajectory: "ray"
      reference: "undecided"
    witness: "MRK.10:31"
  - id: M5
    description: "Jesus goes before them on the road up to Jerusalem while they follow amazed and afraid, then takes the twelve aside and begins to tell them the things that would happen to Him"
    operator: bound-contain
    roles:
      formBearer: "the twelve"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "He takes the twelve aside again to begin telling them the things that would happen to Him"
      boundedness: "the twelve as the limited hearers; the road going up to Jerusalem as the place; the telling is begun, not finished"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.10:32"
philology:
  - term: "how hard it is for those who have riches / those who trust in riches to enter the kingdom of God"
    rootFamily: "the hardness-to-enter formula is restated from having riches to trusting in riches"
    grammaticalWork: "after the disciples' astonishment, the second saying narrows the subject from possession of riches to trust in riches, and the camel comparison then names a rich man"
    translationGap: "English only; whether the underlying wording distinguishes have from trust is not verified here"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Verse 32 begins to tell the things that would happen to Him and does not name them, and the span never puts a rich man on stage, only sayings about such persons."
  counterevidence: "The receiving list omits father and wife from the leaving list and inserts persecutions inside the now-time gift, so the return is not a clean restoration of the same household; the disciples' astonishment never states that they had counted riches as an aid to entering."
  failedScalePort: "The camel-and-needle comparison stays analogical at one scale and is not shown as the same relation at a second scale; household leaving and kingdom entry remain adjacent topics, not a mapped port."
  falsify: "Tagging M1 as invert would need a named prior ranking of riches as an advantage; tagging v32 as descend-return would need the untold things that would happen to Him actually listed; the first-and-last invert would need revision if that saying were only a couplet contrast without the rank swap."
confidenceLedger:
  - id: c1
    claim: "Jesus looked around and said to His disciples how hard it is for those who have riches to enter the kingdom of God, and after they were astonished He answered again that it is hard for those who trust in riches to enter."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:23'}, {grade: OSB, ref: 'MRK.10:24'}]
    inference: null
  - id: c2
    claim: "He said it is easier for a camel to go through the eye of a needle than for a rich man to enter the kingdom of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:25'}]
    inference: null
  - id: c3
    claim: "They were greatly astonished, saying among themselves, Who then can be saved?"
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:26'}]
    inference: null
  - id: c4
    claim: "Jesus looked at them and said, With men it is impossible, but not with God; for with God all things are possible."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:27'}]
    inference: null
  - id: c5
    claim: "Peter began to say that they have left all and followed Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:28'}]
    inference: null
  - id: c6
    claim: "Jesus said there is no one who has left house or brothers or sisters or father or mother or wife or children or lands, for His sake and the gospel's, who shall not receive a hundredfold now in this time, houses and brothers and sisters and mothers and children and lands, with persecutions, and in the age to come, eternal life."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:29'}, {grade: OSB, ref: 'MRK.10:30'}]
    inference: null
  - id: c7
    claim: "He said many who are first will be last, and the last first."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:31'}]
    inference: null
  - id: c8
    claim: "They were on the road going up to Jerusalem, and Jesus was going before them; they were amazed, and as they followed they were afraid; He took the twelve aside again and began to tell them the things that would happen to Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:32'}]
    inference: null
textDefects:
  - ref: MRK.10:30
    kind: mash
    note: "Stored English glues time-houses and persecutions-and with hyphens and no spaces around the dashes."
projection:
  status: approved
  note: "He said it is easier for a camel to go through the eye of a needle than for a rich man to enter the kingdom of God (Mark 10:25). They were greatly astonished, saying among themselves, Who then can be saved? (Mark 10:26). Jesus looked at them and said, With men it is impossible, but not with God; for with God all things are possible (Mark 10:27). They were on the road going up to Jerusalem, and Jesus was going before them; they were amazed, and as they followed they were afraid; He took the twelve aside again and began to tell them the things that would happen to Him (Mark 10:32)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: [invert]
  threadClaims:
    invert: [c7]
---

# Mark 10:23–32 — Symbolic Lens

**Span:** MRK.10:23–MRK.10:32  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative teaching: Jesus addresses His disciples on riches and leaving all, then they travel the road up to Jerusalem.

**Actors and stated stakes:** Jesus, His disciples, Peter, the twelve; those who have riches, those who trust in riches, and a rich man as subjects of the sayings; God as the one with whom all things are possible

**Narrative or argumentative sequence:**

1. Jesus looked around and told His disciples how hard it is for those who have riches to enter the kingdom of God.
2. the disciples were astonished at His words.
3. He answered again, calling them children, that it is hard for those who trust in riches to enter.
4. He said it is easier for a camel to go through the eye of a needle than for a rich man to enter.
5. they were greatly astonished, saying among themselves who then can be saved.
6. He looked at them and said that with men it is impossible, but not with God, for with God all things are possible.
7. Peter began to say they have left all and followed Him.
8. Jesus answered that no one who has left house or brothers or sisters or father or mother or wife or children or lands, for His sake and the gospel's, shall fail to receive a hundredfold now in this time — houses and brothers and sisters and mothers and children and lands, with persecutions — and in the age to come, eternal life.
9. He said many who are first will be last, and the last first.
10. they were on the road going up to Jerusalem, and Jesus was going before them.
11. they were amazed, and as they followed they were afraid.
12. He took the twelve aside again and began to tell them the things that would happen to Him.

**Explicit norms and causes:** Entering the kingdom of God is hard for those who have riches and for those who trust in riches; with men it is impossible, but not with God, for with God all things are possible; no one who has left house, brothers, sisters, father, mother, wife, children, or lands for Jesus' sake and the gospel's shall fail to receive a hundredfold now in this time, with persecutions, and eternal life in the age to come; many who are first will be last, and the last first.

**Ending or unresolved state:** The span closes on the road going up to Jerusalem, with Jesus going before them, the followers amazed and afraid, and Jesus taking the twelve aside again to begin telling them the things that would happen to Him; those things are not listed, and no one is shown entering the kingdom or receiving the hundredfold.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Jesus tells the disciples how hard it is for the rich to enter the kingdom of God, restates it after their astonishment for those who trust in riches, compares a camel through a needle's eye, and they ask among themselves who then can be saved | test; law = how hard it is for those who have riches, and for those who trust in riches, to enter the kingdom of God | telos: the repeated hardness saying and the camel comparison press whether entering the kingdom of God remains thinkable for the rich, until the disciples ask who can be saved; boundedness: spoken to His disciples; the kingdom of God is the named destination of entry; the eye of a needle is comparison, not a vessel in the scene; trajectory: undecided; reference: undecided | MRK.10:23-MRK.10:26 |
| Jesus looks at the disciples and locates impossibility with men and possibility with God | invert; law = with men it is impossible, but not with God; for with God all things are possible | telos: impossibility named with men is denied with God, with whom all things are possible; boundedness: the bound is the contrast with men versus with God; no time, place, or vessel is named; trajectory: undecided; reference: undecided | MRK.10:27 |
| Peter says they have left all and followed, and Jesus names a hundredfold now with persecutions and eternal life in the age to come for those who have left house, kin, or lands for His sake and the gospel's | descend / return; law = leaving for My sake and the gospel's; a hundredfold now in this time, with persecutions; eternal life in the age to come | telos: no one who has left those goods for Jesus' sake and the gospel's shall fail to receive a hundredfold now and eternal life in the age to come; boundedness: purpose bound for My sake and the gospel's; time bound now in this time versus the age to come; the now-gift is accompanied by persecutions; trajectory: loop; reference: participation: received houses, brothers, sisters, mothers, children, and lands share the names of what was left without being identified as the original household | MRK.10:28-MRK.10:30 |
| Jesus says many who are first will be last, and the last first | invert; law = many who are first will be last, and the last first | telos: reverse the standing of many who are first and of the last; boundedness: many, not all; future will be; still inside the same answer to Peter; trajectory: ray; reference: undecided | MRK.10:31 |
| Jesus goes before them on the road up to Jerusalem while they follow amazed and afraid, then takes the twelve aside and begins to tell them the things that would happen to Him | bound / contain; law = none named | telos: He takes the twelve aside again to begin telling them the things that would happen to Him; boundedness: the twelve as the limited hearers; the road going up to Jerusalem as the place; the telling is begun, not finished; trajectory: undecided; reference: undecided | MRK.10:32 |

## Philology notes

- **Term or formula:** how hard it is for those who have riches / those who trust in riches to enter the kingdom of God.
- **Root-family or textual relation:** the hardness-to-enter formula is restated from having riches to trusting in riches.
- **Grammatical work performed:** after the disciples' astonishment, the second saying narrows the subject from possession of riches to trust in riches, and the camel comparison then names a rich man.
- **Translation gap and verification status:** English only; whether the underlying wording distinguishes have from trust is not verified here; attested.


## Resistance log

- **Unexpressed detail or register:** Verse 32 begins to tell the things that would happen to Him and does not name them, and the span never puts a rich man on stage, only sayings about such persons.
- **Counterevidence or residue:** The receiving list omits father and wife from the leaving list and inserts persecutions inside the now-time gift, so the return is not a clean restoration of the same household; the disciples' astonishment never states that they had counted riches as an aid to entering.
- **Failed scale port:** The camel-and-needle comparison stays analogical at one scale and is not shown as the same relation at a second scale; household leaving and kingdom entry remain adjacent topics, not a mapped port.
- **What would falsify or revise the reading:** Tagging M1 as invert would need a named prior ranking of riches as an advantage; tagging v32 as descend-return would need the untold things that would happen to Him actually listed; the first-and-last invert would need revision if that saying were only a couplet contrast without the rank swap.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus looked around and said to His disciples how hard it is for those who have riches to enter the kingdom of God, and after they were astonished He answered again that it is hard for those who trust in riches to enter. | attested | MRK.10:23, MRK.10:24 | Direct |
| He said it is easier for a camel to go through the eye of a needle than for a rich man to enter the kingdom of God. | attested | MRK.10:25 | Direct |
| They were greatly astonished, saying among themselves, Who then can be saved? | attested | MRK.10:26 | Direct |
| Jesus looked at them and said, With men it is impossible, but not with God; for with God all things are possible. | attested | MRK.10:27 | Direct |
| Peter began to say that they have left all and followed Him. | attested | MRK.10:28 | Direct |
| Jesus said there is no one who has left house or brothers or sisters or father or mother or wife or children or lands, for His sake and the gospel's, who shall not receive a hundredfold now in this time, houses and brothers and sisters and mothers and children and lands, with persecutions, and in the age to come, eternal life. | attested | MRK.10:29, MRK.10:30 | Direct |
| He said many who are first will be last, and the last first. | attested | MRK.10:31 | Direct |
| They were on the road going up to Jerusalem, and Jesus was going before them; they were amazed, and as they followed they were afraid; He took the twelve aside again and began to tell them the things that would happen to Him. | attested | MRK.10:32 | Direct |
