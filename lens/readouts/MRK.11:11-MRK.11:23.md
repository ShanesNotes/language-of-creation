---
schemaId: loc.lens-readout.v1
pericopeId: MRK.11:11-MRK.11:23
citation: "Mark 11:11–23"
bookCode: MRK
chapterIds: [MRK.11]
historicalArc:
  genre: "Gospel narrative spanning a late temple visit, a next-day fig tree, a temple driving-out, and a morning reply about faith."
  actors: "Jesus, the twelve, a fig tree, those who bought and sold in the temple, money changers, those who sold doves, scribes and chief priests, the people, Peter"
  sequence: "Jesus goes into Jerusalem and into the temple, looks around at all things, and because the hour is already late goes out to Bethany with the twelve; the next day they come out from Bethany and He is hungry; seeing from afar a fig tree having leaves, He goes to see if perhaps He would find something on it and finds nothing but leaves, for it was not the season for figs; in response He says to it, Let no one eat fruit from you ever again, and His disciples hear it; they come to Jerusalem; Jesus goes into the temple and begins to drive out those who bought and sold, overturns the tables of the money changers and the seats of those who sold doves, and will not allow anyone to carry wares through the temple; He teaches that it is written, My house shall be called a house of prayer for all nations, but they have made it a den of thieves; the scribes and chief priests hear it and seek how they might destroy Him, for they feared Him because all the people were astonished at His teaching; when evening has come He goes out of the city; in the morning as they pass by they see the fig tree dried up from the roots; Peter, remembering, says, Rabbi, look, the fig tree which You cursed has withered away; Jesus answers, Have faith in God; whoever says to this mountain, Be removed and be cast into the sea, and does not doubt in his heart but believes that those things he says will be done, he will have whatever he says."
  norms: "The writing cited is My house shall be called a house of prayer for all nations, set against making it a den of thieves; Jesus tells the tree, Let no one eat fruit from you ever again; He commands, Have faith in God, and states that undoubting speech to this mountain will be done."
  ending: "The span closes on the mountain-speech promise, which is not shown carried out; the scribes and chief priests have only sought how they might destroy Him, and the temple after the driving-out is not shown resumed."
moves:
  - id: M1
    description: "Jesus goes to a leafy fig tree to see if He would find something on it and finds nothing but leaves"
    operator: test
    roles:
      formBearer: "the fig tree"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "to see if perhaps He would find something on it"
      boundedness: "this tree, approached from afar then come to"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.11:12-MRK.11:13"
  - id: M2
    description: "Jesus tells the fig tree that no one is to eat fruit from it ever again"
    operator: bound-contain
    roles:
      formBearer: "the fig tree"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "Let no one eat fruit from you ever again"
    discriminators:
      telos: "that no one eat fruit from this tree ever again"
      boundedness: "this tree; the prohibition is spoken as ever again"
      trajectory: "ray"
      reference: "undecided"
    witness: "MRK.11:14"
  - id: M3
    description: "Jesus drives buyers and sellers from the temple, overturns money-changers' tables and dove-sellers' seats, blocks carrying wares through, and cites the house of prayer against a den of thieves"
    operator: transgress
    roles:
      formBearer: "the temple, named My house"
      formServer: "Jesus"
      formDissolver: "those who bought and sold, the money changers, and those who sold doves"
      law: "My house shall be called a house of prayer for all nations"
    discriminators:
      telos: "keep the house a house of prayer for all nations rather than a den of thieves"
      boundedness: "the temple; He would not allow anyone to carry wares through it"
      trajectory: "ray"
      reference: "participation: the house is kept under its written name, against being made a den of thieves"
    witness: "MRK.11:15-MRK.11:17"
  - id: M4
    description: "Passing by in the morning, they see the fig tree dried up from the roots, and Peter names it as the tree Jesus cursed, now withered"
    operator: test
    roles:
      formBearer: "the fig tree"
      formServer: "Peter, pointing to what the curse has done"
      formDissolver: "none named"
      law: "the prior word Peter names as a curse"
    discriminators:
      telos: "Peter calls them to look: the cursed tree has withered away"
      boundedness: "this fig tree, dried up from the roots"
      trajectory: "ray"
      reference: "undecided"
    witness: "MRK.11:20-MRK.11:21"
  - id: M5
    description: "Jesus commands faith in God and says that whoever tells this mountain to be removed and cast into the sea, without doubting in the heart, will have whatever he says"
    operator: bound-contain
    roles:
      formBearer: "this mountain"
      formServer: "whoever says the word and does not doubt in his heart"
      formDissolver: "none named"
      law: "Have faith in God; does not doubt in his heart"
    discriminators:
      telos: "he will have whatever he says"
      boundedness: "this mountain; the heart that does not doubt; faith in God"
      trajectory: "undecided"
      reference: "participation: speech is to be believed as done while faith remains in God"
    witness: "MRK.11:22-MRK.11:23"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the fig tree as the temple, the nations, or the leaders, and it never shows the mountain actually moving."
  counterevidence: "The narrator states it was not the season for figs, which resists treating the lack of fruit as a failure to keep a duty due at that hour."
  failedScalePort: "The tree-word and the temple driving-out sit in one sandwich, yet the text does not state the same relation at a second scale, so no tree-to-house port is claimed."
  falsify: "An in-span naming of the tree as the house, a requirement that figs were due out of season, or an enacted casting of this mountain into the sea would revise the reading."
confidenceLedger:
  - id: c1
    claim: "Jesus went into Jerusalem and into the temple, looked around at all things, and went out to Bethany with the twelve because the hour was already late."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:11'}]
    inference: null
  - id: c2
    claim: "The next day, hungry, He saw from afar a fig tree having leaves, went to see if perhaps He would find something on it, and found nothing but leaves, for it was not the season for figs."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:12'}, {grade: OSB, ref: 'MRK.11:13'}]
    inference: null
  - id: c3
    claim: "In response Jesus said to the tree, Let no one eat fruit from you ever again, and His disciples heard it."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:14'}, {grade: OSB, ref: 'MRK.11:15'}]
    inference: null
  - id: c4
    claim: "Jesus went into the temple and began to drive out those who bought and sold, and overturned the tables of the money changers and the seats of those who sold doves."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:15'}]
    inference: null
  - id: c5
    claim: "He would not allow anyone to carry wares through the temple."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:16'}]
    inference: null
  - id: c6
    claim: "He taught that it is written, My house shall be called a house of prayer for all nations, but they have made it a den of thieves."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:17'}]
    inference: null
  - id: c7
    claim: "The scribes and chief priests heard it and sought how they might destroy Him, for they feared Him because all the people were astonished at His teaching."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:18'}]
    inference: null
  - id: c8
    claim: "In the morning, as they passed by, they saw the fig tree dried up from the roots, and Peter, remembering, said the fig tree which He cursed has withered away."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:20'}, {grade: OSB, ref: 'MRK.11:21'}]
    inference: null
  - id: c9
    claim: "Jesus said, Have faith in God; whoever says to this mountain, Be removed and be cast into the sea, and does not doubt in his heart but believes that those things he says will be done, he will have whatever he says."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:22'}, {grade: OSB, ref: 'MRK.11:23'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "He taught that it is written, My house shall be called a house of prayer for all nations, but they have made it a den of thieves. In response Jesus said to the tree, Let no one eat fruit from you ever again, and His disciples heard it (Mark 11:14–15). He would not allow anyone to carry wares through the temple (Mark 11:16). Jesus said, Have faith in God; whoever says to this mountain, Be removed and be cast into the sea, and does not doubt in his heart but believes that those things he says will be done, he will have whatever he says (Mark 11:22–23)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: [transgress]
  threadClaims:
    transgress: [c6]
---

# Mark 11:11–23 — Symbolic Lens

**Span:** MRK.11:11–MRK.11:23  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative spanning a late temple visit, a next-day fig tree, a temple driving-out, and a morning reply about faith.

**Actors and stated stakes:** Jesus, the twelve, a fig tree, those who bought and sold in the temple, money changers, those who sold doves, scribes and chief priests, the people, Peter

**Narrative or argumentative sequence:**

1. Jesus goes into Jerusalem and into the temple, looks around at all things, and because the hour is already late goes out to Bethany with the twelve.
2. the next day they come out from Bethany and He is hungry.
3. seeing from afar a fig tree having leaves, He goes to see if perhaps He would find something on it and finds nothing but leaves, for it was not the season for figs.
4. in response He says to it, Let no one eat fruit from you ever again, and His disciples hear it.
5. they come to Jerusalem.
6. Jesus goes into the temple and begins to drive out those who bought and sold, overturns the tables of the money changers and the seats of those who sold doves, and will not allow anyone to carry wares through the temple.
7. He teaches that it is written, My house shall be called a house of prayer for all nations, but they have made it a den of thieves.
8. the scribes and chief priests hear it and seek how they might destroy Him, for they feared Him because all the people were astonished at His teaching.
9. when evening has come He goes out of the city.
10. in the morning as they pass by they see the fig tree dried up from the roots.
11. Peter, remembering, says, Rabbi, look, the fig tree which You cursed has withered away.
12. Jesus answers, Have faith in God.
13. whoever says to this mountain, Be removed and be cast into the sea, and does not doubt in his heart but believes that those things he says will be done, he will have whatever he says.

**Explicit norms and causes:** The writing cited is My house shall be called a house of prayer for all nations, set against making it a den of thieves; Jesus tells the tree, Let no one eat fruit from you ever again; He commands, Have faith in God, and states that undoubting speech to this mountain will be done.

**Ending or unresolved state:** The span closes on the mountain-speech promise, which is not shown carried out; the scribes and chief priests have only sought how they might destroy Him, and the temple after the driving-out is not shown resumed.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Jesus goes to a leafy fig tree to see if He would find something on it and finds nothing but leaves | test; law = none named | telos: to see if perhaps He would find something on it; boundedness: this tree, approached from afar then come to; trajectory: undecided; reference: undecided | MRK.11:12-MRK.11:13 |
| Jesus tells the fig tree that no one is to eat fruit from it ever again | bound / contain; law = Let no one eat fruit from you ever again | telos: that no one eat fruit from this tree ever again; boundedness: this tree; the prohibition is spoken as ever again; trajectory: ray; reference: undecided | MRK.11:14 |
| Jesus drives buyers and sellers from the temple, overturns money-changers' tables and dove-sellers' seats, blocks carrying wares through, and cites the house of prayer against a den of thieves | transgress; law = My house shall be called a house of prayer for all nations | telos: keep the house a house of prayer for all nations rather than a den of thieves; boundedness: the temple; He would not allow anyone to carry wares through it; trajectory: ray; reference: participation: the house is kept under its written name, against being made a den of thieves | MRK.11:15-MRK.11:17 |
| Passing by in the morning, they see the fig tree dried up from the roots, and Peter names it as the tree Jesus cursed, now withered | test; law = the prior word Peter names as a curse | telos: Peter calls them to look: the cursed tree has withered away; boundedness: this fig tree, dried up from the roots; trajectory: ray; reference: undecided | MRK.11:20-MRK.11:21 |
| Jesus commands faith in God and says that whoever tells this mountain to be removed and cast into the sea, without doubting in the heart, will have whatever he says | bound / contain; law = Have faith in God; does not doubt in his heart | telos: he will have whatever he says; boundedness: this mountain; the heart that does not doubt; faith in God; trajectory: undecided; reference: participation: speech is to be believed as done while faith remains in God | MRK.11:22-MRK.11:23 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names the fig tree as the temple, the nations, or the leaders, and it never shows the mountain actually moving.
- **Counterevidence or residue:** The narrator states it was not the season for figs, which resists treating the lack of fruit as a failure to keep a duty due at that hour.
- **Failed scale port:** The tree-word and the temple driving-out sit in one sandwich, yet the text does not state the same relation at a second scale, so no tree-to-house port is claimed.
- **What would falsify or revise the reading:** An in-span naming of the tree as the house, a requirement that figs were due out of season, or an enacted casting of this mountain into the sea would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus went into Jerusalem and into the temple, looked around at all things, and went out to Bethany with the twelve because the hour was already late. | attested | MRK.11:11 | Direct |
| The next day, hungry, He saw from afar a fig tree having leaves, went to see if perhaps He would find something on it, and found nothing but leaves, for it was not the season for figs. | attested | MRK.11:12, MRK.11:13 | Direct |
| In response Jesus said to the tree, Let no one eat fruit from you ever again, and His disciples heard it. | attested | MRK.11:14, MRK.11:15 | Direct |
| Jesus went into the temple and began to drive out those who bought and sold, and overturned the tables of the money changers and the seats of those who sold doves. | attested | MRK.11:15 | Direct |
| He would not allow anyone to carry wares through the temple. | attested | MRK.11:16 | Direct |
| He taught that it is written, My house shall be called a house of prayer for all nations, but they have made it a den of thieves. | attested | MRK.11:17 | Direct |
| The scribes and chief priests heard it and sought how they might destroy Him, for they feared Him because all the people were astonished at His teaching. | attested | MRK.11:18 | Direct |
| In the morning, as they passed by, they saw the fig tree dried up from the roots, and Peter, remembering, said the fig tree which He cursed has withered away. | attested | MRK.11:20, MRK.11:21 | Direct |
| Jesus said, Have faith in God; whoever says to this mountain, Be removed and be cast into the sea, and does not doubt in his heart but believes that those things he says will be done, he will have whatever he says. | attested | MRK.11:22, MRK.11:23 | Direct |
