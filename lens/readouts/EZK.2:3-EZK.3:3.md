---
schemaId: loc.lens-readout.v1
pericopeId: EZK.2:3-EZK.3:3
citation: "Ezekiel 2:3–3:3"
bookCode: EZK
chapterIds: [EZK.2, EZK.3]
historicalArc:
  genre: "prophetic commissioning speech and vision in which the Lord sends the son of man to Israel and has him eat a written scroll"
  actors: "He (the Lord), the son of man, the house of Israel (also called a rebellious house, a house of provocation, and the children of Israel), their fathers, a hand holding a roll of a book"
  sequence: "He sends the son of man to the house of Israel, to the ones provoking Him, they and their fathers, up to this very day; the son of man shall say to them, Thus says the Lord; whether they listen or are put off, they will know he is a prophet in their midst, for they are a rebellious house; he must not fear their looks or words, for they will swarm and sting him and crowd against him on every side, and he will live in the midst of scorpions; he shall speak the Lord's words whether they hear or are put off, because they are a house of provocation; he must listen to the One who speaks, not rebel like that house, but open his mouth wide and eat what is given; he looks, and a hand reaches out to him with the roll of a book; He unrolls it before him, written on the inside and the outside with words of lamentation and mourning and woe; He tells him to eat this scroll and go speak to the children of Israel; he opens his mouth and is fed the scroll; he is told his mouth shall eat and his stomach will be filled with this given scroll; he eats it, and it is in his mouth as sweet as honey"
  norms: "He is sent to the house of Israel; he shall say, Thus says the Lord; he must not fear their looks or words; he shall speak the Lord's words whether they hear or are put off; he must listen to the One who speaks and not rebel like the house of provocation; he must open his mouth and eat what is given; he must eat this scroll and go speak to the children of Israel; his mouth shall eat and his stomach will be filled with this given scroll"
  ending: "He eats the scroll, and it is in his mouth as sweet as honey; the commanded going to speak to Israel is not shown, nor whether the house listens or is put off, and the stomach filling is stated as what will happen, not as already done"
moves:
  - id: M1
    description: "sends the son of man to the provocative house of Israel to say Thus says the Lord, so they will know a prophet is in their midst whether they listen or are put off"
    operator: bound-contain
    roles:
      formBearer: "the son of man sent as prophet in their midst"
      formServer: "none named"
      formDissolver: "none named"
      law: "Thus says the Lord; he is sent to the house of Israel"
    discriminators:
      telos: "they will know he is a prophet in their midst, whether they listen or are put off"
      boundedness: "the sending is to the house of Israel and the speech is Thus says the Lord; the prophet-in-their-midst place is promised, not shown holding at the close"
      trajectory: "ray"
      reference: "participation: he is to say Thus says the Lord, uttering the Lord's speech without becoming the Lord"
    witness: "EZK.2:3-EZK.2:5"
  - id: M2
    description: "charges the son of man not to fear their looks or words while they swarm, sting, and crowd him, and to speak the Lord's words while living in the midst of scorpions"
    operator: descend-return
    roles:
      formBearer: "the son of man who must still speak"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not be afraid of their words or dismayed by their looks; You shall speak My words to them"
    discriminators:
      telos: "speak My words to them, whether they hear or are put off, because they are a house of provocation"
      boundedness: "he will live in the midst of scorpions and be crowded on every side; the fear-not command limits his response, but that midst is forecast, not a vessel shown holding at the close"
      trajectory: "ray"
      reference: "undecided"
    witness: "EZK.2:6-EZK.2:7"
  - id: M3
    description: "commands the son of man to listen, not to rebel like the house of provocation, and to open his mouth wide and eat what is given"
    operator: bound-contain
    roles:
      formBearer: "the son of man, who must not become a rebel like that house"
      formServer: "none named"
      formDissolver: "none named"
      law: "listen to the One who speaks; do not be one who rebels like the house of provocation; eat what I give you"
    discriminators:
      telos: "listen to the One who speaks; do not rebel like the house of provocation; eat what is given"
      boundedness: "eat what I give you sets the limit of what he may take in; the close later shows him eating that given scroll"
      trajectory: "undecided"
      reference: "participation: he must listen to the One who speaks and remain unlike the rebellious house"
    witness: "EZK.2:8"
  - id: M4
    description: "holds out a roll written inside and outside with lamentation, mourning, and woe, and feeds it to the son of man, who eats it and finds it sweet as honey in his mouth"
    operator: bound-contain
    roles:
      formBearer: "the son of man, whose mouth eats and whose stomach will be filled"
      formServer: "He who reaches out the roll and feeds him the scroll"
      formDissolver: "none named"
      law: "eat this scroll, and go and speak to the children of Israel; your mouth shall eat and your stomach will be filled with this scroll that is given you"
    discriminators:
      telos: "eat this scroll and go speak to the children of Israel; the mouth shall eat and the stomach will be filled with this given scroll"
      boundedness: "the roll holds writing on the inside and the outside, then the given scroll is eaten into the mouth; at the close it is in the mouth as honey, while the stomach filling is still promised"
      trajectory: "undecided"
      reference: "participation: the given scroll is eaten by the son of man, who remains the one told to go speak"
    witness: "EZK.2:9-EZK.3:3"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The commanded going to speak to Israel is not shown, and the long provocation of fathers up to this day stays in a chronological register the operators do not measure."
  counterevidence: "The scroll is written with lamentation, mourning, and woe, yet once eaten it is sweet as honey in the mouth, and the stomach filling is only promised."
  failedScalePort: "The prophet in their midst and the scroll in the mouth do not display the same relation at two scales, because one is a promised office among the house and the other is present eating."
  falsify: "A refusal of the scroll, an arrival among the house in this span, or a statement that the honey taste cancels the woe-writing would revise the reading."
confidenceLedger:
  - id: c1
    claim: "He sends the son of man to the house of Israel, to the ones provoking Him, they and their fathers, up to this very day."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.2:3'}]
    inference: null
  - id: c2
    claim: "The son of man shall say to them, 'Thus says the Lord.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.2:4'}]
    inference: null
  - id: c3
    claim: "If they listen or are put off, they will still know he is a prophet in their midst, for they are a rebellious house."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.2:5'}]
    inference: null
  - id: c4
    claim: "They will swarm and sting him and crowd against him on every side; he will live in the midst of scorpions and must not fear their words or looks, for they are a house of provocation."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.2:6'}]
    inference: null
  - id: c5
    claim: "He shall speak the Lord's words to them, whether they hear or are put off, because they are a house of provocation."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.2:7'}]
    inference: null
  - id: c6
    claim: "He must listen to the One who speaks, not be one who rebels like the house of provocation, but open his mouth wide and eat what is given."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.2:8'}]
    inference: null
  - id: c7
    claim: "A hand reaches out to him with the roll of a book, and He unrolls it before him with words of lamentation and mourning and woe written on the inside and the outside."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.2:9'}, {grade: OSB, ref: 'EZK.2:10'}]
    inference: null
  - id: c8
    claim: "He is told to eat this scroll and go and speak to the children of Israel."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.3:1'}]
    inference: null
  - id: c9
    claim: "He opened his mouth, and He fed him the scroll."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.3:2'}]
    inference: null
  - id: c10
    claim: "He ate the given scroll, and it was in his mouth as sweet as honey; he had been told his mouth shall eat and his stomach will be filled with it."
    rating: attested
    evidence: [{grade: OSB, ref: 'EZK.3:3'}]
    inference: null
textDefects:
  - ref: EZK.2:5
    kind: mash
    note: "hyphen glues put off to for at a clause boundary"
projection:
  status: approved
  note: "He sends the son of man to the house of Israel, to the ones provoking Him, they and their fathers, up to this very day (Ezekiel 2:3). The son of man shall say to them, 'Thus says the Lord.' (Ezekiel 2:4). If they listen or are put off, they will still know he is a prophet in their midst, for they are a rebellious house (Ezekiel 2:5). They will swarm and sting him and crowd against him on every side; he will live in the midst of scorpions and must not fear their words or looks, for they are a house of provocation (Ezekiel 2:6). He opened his mouth, and He fed him the scroll (Ezekiel 3:2)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# Ezekiel 2:3–3:3 — Symbolic Lens

**Span:** EZK.2:3–EZK.3:3  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** prophetic commissioning speech and vision in which the Lord sends the son of man to Israel and has him eat a written scroll

**Actors and stated stakes:** He (the Lord), the son of man, the house of Israel (also called a rebellious house, a house of provocation, and the children of Israel), their fathers, a hand holding a roll of a book

**Narrative or argumentative sequence:**

1. He sends the son of man to the house of Israel, to the ones provoking Him, they and their fathers, up to this very day.
2. the son of man shall say to them, Thus says the Lord.
3. whether they listen or are put off, they will know he is a prophet in their midst, for they are a rebellious house.
4. he must not fear their looks or words, for they will swarm and sting him and crowd against him on every side, and he will live in the midst of scorpions.
5. he shall speak the Lord's words whether they hear or are put off, because they are a house of provocation.
6. he must listen to the One who speaks, not rebel like that house, but open his mouth wide and eat what is given.
7. he looks, and a hand reaches out to him with the roll of a book.
8. He unrolls it before him, written on the inside and the outside with words of lamentation and mourning and woe.
9. He tells him to eat this scroll and go speak to the children of Israel.
10. he opens his mouth and is fed the scroll.
11. he is told his mouth shall eat and his stomach will be filled with this given scroll.
12. he eats it, and it is in his mouth as sweet as honey.

**Explicit norms and causes:** He is sent to the house of Israel; he shall say, Thus says the Lord; he must not fear their looks or words; he shall speak the Lord's words whether they hear or are put off; he must listen to the One who speaks and not rebel like the house of provocation; he must open his mouth and eat what is given; he must eat this scroll and go speak to the children of Israel; his mouth shall eat and his stomach will be filled with this given scroll

**Ending or unresolved state:** He eats the scroll, and it is in his mouth as sweet as honey; the commanded going to speak to Israel is not shown, nor whether the house listens or is put off, and the stomach filling is stated as what will happen, not as already done

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| sends the son of man to the provocative house of Israel to say Thus says the Lord, so they will know a prophet is in their midst whether they listen or are put off | bound / contain; law = Thus says the Lord; he is sent to the house of Israel | telos: they will know he is a prophet in their midst, whether they listen or are put off; boundedness: the sending is to the house of Israel and the speech is Thus says the Lord; the prophet-in-their-midst place is promised, not shown holding at the close; trajectory: ray; reference: participation: he is to say Thus says the Lord, uttering the Lord's speech without becoming the Lord | EZK.2:3-EZK.2:5 |
| charges the son of man not to fear their looks or words while they swarm, sting, and crowd him, and to speak the Lord's words while living in the midst of scorpions | descend / return; law = do not be afraid of their words or dismayed by their looks; You shall speak My words to them | telos: speak My words to them, whether they hear or are put off, because they are a house of provocation; boundedness: he will live in the midst of scorpions and be crowded on every side; the fear-not command limits his response, but that midst is forecast, not a vessel shown holding at the close; trajectory: ray; reference: undecided | EZK.2:6-EZK.2:7 |
| commands the son of man to listen, not to rebel like the house of provocation, and to open his mouth wide and eat what is given | bound / contain; law = listen to the One who speaks; do not be one who rebels like the house of provocation; eat what I give you | telos: listen to the One who speaks; do not rebel like the house of provocation; eat what is given; boundedness: eat what I give you sets the limit of what he may take in; the close later shows him eating that given scroll; trajectory: undecided; reference: participation: he must listen to the One who speaks and remain unlike the rebellious house | EZK.2:8 |
| holds out a roll written inside and outside with lamentation, mourning, and woe, and feeds it to the son of man, who eats it and finds it sweet as honey in his mouth | bound / contain; law = eat this scroll, and go and speak to the children of Israel; your mouth shall eat and your stomach will be filled with this scroll that is given you | telos: eat this scroll and go speak to the children of Israel; the mouth shall eat and the stomach will be filled with this given scroll; boundedness: the roll holds writing on the inside and the outside, then the given scroll is eaten into the mouth; at the close it is in the mouth as honey, while the stomach filling is still promised; trajectory: undecided; reference: participation: the given scroll is eaten by the son of man, who remains the one told to go speak | EZK.2:9-EZK.3:3 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The commanded going to speak to Israel is not shown, and the long provocation of fathers up to this day stays in a chronological register the operators do not measure.
- **Counterevidence or residue:** The scroll is written with lamentation, mourning, and woe, yet once eaten it is sweet as honey in the mouth, and the stomach filling is only promised.
- **Failed scale port:** The prophet in their midst and the scroll in the mouth do not display the same relation at two scales, because one is a promised office among the house and the other is present eating.
- **What would falsify or revise the reading:** A refusal of the scroll, an arrival among the house in this span, or a statement that the honey taste cancels the woe-writing would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He sends the son of man to the house of Israel, to the ones provoking Him, they and their fathers, up to this very day. | attested | EZK.2:3 | Direct |
| The son of man shall say to them, 'Thus says the Lord.' | attested | EZK.2:4 | Direct |
| If they listen or are put off, they will still know he is a prophet in their midst, for they are a rebellious house. | attested | EZK.2:5 | Direct |
| They will swarm and sting him and crowd against him on every side; he will live in the midst of scorpions and must not fear their words or looks, for they are a house of provocation. | attested | EZK.2:6 | Direct |
| He shall speak the Lord's words to them, whether they hear or are put off, because they are a house of provocation. | attested | EZK.2:7 | Direct |
| He must listen to the One who speaks, not be one who rebels like the house of provocation, but open his mouth wide and eat what is given. | attested | EZK.2:8 | Direct |
| A hand reaches out to him with the roll of a book, and He unrolls it before him with words of lamentation and mourning and woe written on the inside and the outside. | attested | EZK.2:9, EZK.2:10 | Direct |
| He is told to eat this scroll and go and speak to the children of Israel. | attested | EZK.3:1 | Direct |
| He opened his mouth, and He fed him the scroll. | attested | EZK.3:2 | Direct |
| He ate the given scroll, and it was in his mouth as sweet as honey; he had been told his mouth shall eat and his stomach will be filled with it. | attested | EZK.3:3 | Direct |
