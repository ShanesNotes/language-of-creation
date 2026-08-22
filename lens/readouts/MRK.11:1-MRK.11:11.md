---
schemaId: loc.lens-readout.v1
pericopeId: MRK.11:1-MRK.11:11
citation: "Mark 11:1–11"
bookCode: MRK
chapterIds: [MRK.11]
historicalArc:
  genre: "Gospel narrative of an approach to Jerusalem, a commanded fetching of a colt, a road-covering crowd with a blessing cry, and a late look inside the temple."
  actors: "Jesus, two of His disciples, some who stood by the colt, many who spread clothes and cut branches, those who went before and those who followed, the twelve"
  sequence: "They draw near Jerusalem, to Bethphage and Bethany, at the Mount of Olives, and He sends two of His disciples; He tells them to go into the village opposite, and that as soon as they have entered they will find a colt tied on which no one has sat; they are to loose it and bring it, and if anyone says why they are doing this, to say The Lord has need of it, and immediately he will send it here; they go, find the colt tied by the door outside on the street, and loose it; some who stand there ask what they are doing, loosing the colt; they speak just as Jesus had commanded, and those people let them go; they bring the colt to Jesus, throw their clothes on it, and He sits on it; many spread their clothes on the road, and others cut leafy branches from the trees and spread them on the road; those who go before and those who follow cry Hosanna, bless Him who comes in the name of the LORD, bless the kingdom of our father David that comes in the name of the Lord, and cry Hosanna in the highest; Jesus goes into Jerusalem and into the temple, looks around at all things, and as the hour is already late goes out to Bethany with the twelve"
  norms: "Jesus commands the two to go, find, loose, and bring the unused tied colt; the prescribed answer is The Lord has need of it; the disciples speak just as Jesus had commanded; the crowd blesses in the name of the LORD and of the Lord; the late hour is given as the reason He goes out."
  ending: "Jesus has looked around at all things in the temple and gone out to Bethany with the twelve; the span does not show a reply to the cry, an overnight stay in Jerusalem, or any further act in the temple."
moves:
  - id: M1
    description: "send two disciples to loose and bring an unused tied colt under the Lord's-need reply"
    operator: bound-contain
    roles:
      formBearer: "the tied colt on which no one has sat"
      formServer: "two of His disciples"
      formDissolver: "none named"
      law: "The Lord has need of it"
    discriminators:
      telos: "loose the colt and bring it because the Lord has need of it"
      boundedness: "the village opposite; a colt tied; on which no one has sat; the prescribed reply"
      trajectory: "ray"
      reference: "undecided"
    witness: "MRK.11:1-MRK.11:3"
  - id: M2
    description: "question the loosing, answer as commanded, and let the disciples go"
    operator: test
    roles:
      formBearer: "the loosing of the colt"
      formServer: "the two disciples"
      formDissolver: "none named"
      law: "just as Jesus had commanded"
    discriminators:
      telos: "the question presses the loosing; speaking as commanded is what lets them go"
      boundedness: "they speak just as Jesus had commanded; those who stood there then let them go"
      trajectory: "ray"
      reference: "participation"
    witness: "MRK.11:4-MRK.11:6"
  - id: M3
    description: "bring the colt, throw clothes on it, sit on it, and spread clothes and branches on the road"
    operator: bound-contain
    roles:
      formBearer: "Jesus"
      formServer: "the two disciples and many on the road"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "He sat on the colt; many marked the road with clothes and leafy branches"
      boundedness: "the colt; the road spread with clothes and branches"
      trajectory: "ray"
      reference: "undecided"
    witness: "MRK.11:7-MRK.11:8"
  - id: M4
    description: "cry Hosanna and bless the coming one and David's kingdom in the Lord's name"
    operator: bound-contain
    roles:
      formBearer: "He who comes in the name of the LORD"
      formServer: "those who went before and those who followed"
      formDissolver: "none named"
      law: "the name of the LORD"
    discriminators:
      telos: "they cry Hosanna and bless the coming one and the kingdom of our father David in the Lord's name"
      boundedness: "in the name of the LORD; in the name of the Lord; Hosanna in the highest"
      trajectory: "ray"
      reference: "participation"
    witness: "MRK.11:9-MRK.11:10"
  - id: M5
    description: "enter Jerusalem and the temple, look around at all things, and go out to Bethany with the twelve because the hour is late"
    operator: bound-contain
    roles:
      formBearer: "Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "the hour was already late"
    discriminators:
      telos: "He looked around at all things, then went out as the hour was already late"
      boundedness: "Jerusalem and the temple; the late hour; the twelve"
      trajectory: "loop"
      reference: "undecided"
    witness: "MRK.11:11"
philology:
  []
scalePorts:
  - relation: "coming located in the name of the Lord"
    otherScale: "the coming person and the coming kingdom of our father David"
    status: "in-span parallel in MRK.11:10; not claimed beyond this span"
resistanceLog:
  unexpressed: "The span names Bethphage, Bethany, the Mount of Olives, a door, and a street without giving those place-words a second register, and it never glosses Hosanna."
  counterevidence: "After Hosanna and the blessing of David's coming kingdom, Jesus only looks around the temple and leaves because the hour is late, so the span does not enact a taking of Jerusalem."
  failedScalePort: "Clothes thrown on the colt and clothes spread on the road repeat a covering image but do not show that covering-relation at a second scale inside this span."
  falsify: "If this span named the colt-taking as a violation of a stated property law, or showed Him remaining in the temple overnight, the licensed-taking and hour-bound withdrawal reading would have to be revised."
confidenceLedger:
  - id: c1
    claim: "As they drew near Jerusalem, to Bethphage and Bethany, at the Mount of Olives, He sent two of His disciples into the village opposite to loose and bring a tied colt on which no one has sat, answering any why with The Lord has need of it."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:1'}, {grade: OSB, ref: 'MRK.11:2'}, {grade: OSB, ref: 'MRK.11:3'}]
    inference: null
  - id: c2
    claim: "They found the colt tied by the door outside on the street and loosed it."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:4'}]
    inference: null
  - id: c3
    claim: "Some who stood there asked what they were doing, loosing the colt; they spoke just as Jesus had commanded, and those people let them go."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:5'}, {grade: OSB, ref: 'MRK.11:6'}]
    inference: null
  - id: c4
    claim: "They brought the colt to Jesus, threw their clothes on it, and He sat on it."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:7'}]
    inference: null
  - id: c5
    claim: "Many spread their clothes on the road, and others cut leafy branches from the trees and spread them on the road."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:8'}]
    inference: null
  - id: c6
    claim: "Those who went before and those who followed cried Hosanna, blessed He who comes in the name of the LORD, blessed the kingdom of our father David that comes in the name of the Lord, and cried Hosanna in the highest."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:9'}, {grade: OSB, ref: 'MRK.11:10'}]
    inference: null
  - id: c7
    claim: "Jesus went into Jerusalem and into the temple, looked around at all things, and as the hour was already late went out to Bethany with the twelve."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:11'}]
    inference: null
textDefects:
  - ref: MRK.11:10
    kind: mash
    note: "stored English glues LORD!'Blessed with no space after the first blessing"
projection:
  status: approved
  note: "They found the colt tied by the door outside on the street and loosed it (Mark 11:4). Some who stood there asked what they were doing, loosing the colt; they spoke just as Jesus had commanded, and those people let them go (Mark 11:5–6). They brought the colt to Jesus, threw their clothes on it, and He sat on it (Mark 11:7). Jesus went into Jerusalem and into the temple, looked around at all things, and as the hour was already late went out to Bethany with the twelve (Mark 11:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Mark 11:1–11 — Symbolic Lens

**Span:** MRK.11:1–MRK.11:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of an approach to Jerusalem, a commanded fetching of a colt, a road-covering crowd with a blessing cry, and a late look inside the temple.

**Actors and stated stakes:** Jesus, two of His disciples, some who stood by the colt, many who spread clothes and cut branches, those who went before and those who followed, the twelve

**Narrative or argumentative sequence:**

1. They draw near Jerusalem, to Bethphage and Bethany, at the Mount of Olives, and He sends two of His disciples.
2. He tells them to go into the village opposite, and that as soon as they have entered they will find a colt tied on which no one has sat.
3. they are to loose it and bring it, and if anyone says why they are doing this, to say The Lord has need of it, and immediately he will send it here.
4. they go, find the colt tied by the door outside on the street, and loose it.
5. some who stand there ask what they are doing, loosing the colt.
6. they speak just as Jesus had commanded, and those people let them go.
7. they bring the colt to Jesus, throw their clothes on it, and He sits on it.
8. many spread their clothes on the road, and others cut leafy branches from the trees and spread them on the road.
9. those who go before and those who follow cry Hosanna, bless Him who comes in the name of the LORD, bless the kingdom of our father David that comes in the name of the Lord, and cry Hosanna in the highest.
10. Jesus goes into Jerusalem and into the temple, looks around at all things, and as the hour is already late goes out to Bethany with the twelve.

**Explicit norms and causes:** Jesus commands the two to go, find, loose, and bring the unused tied colt; the prescribed answer is The Lord has need of it; the disciples speak just as Jesus had commanded; the crowd blesses in the name of the LORD and of the Lord; the late hour is given as the reason He goes out.

**Ending or unresolved state:** Jesus has looked around at all things in the temple and gone out to Bethany with the twelve; the span does not show a reply to the cry, an overnight stay in Jerusalem, or any further act in the temple.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| send two disciples to loose and bring an unused tied colt under the Lord's-need reply | bound / contain; law = The Lord has need of it | telos: loose the colt and bring it because the Lord has need of it; boundedness: the village opposite; a colt tied; on which no one has sat; the prescribed reply; trajectory: ray; reference: undecided | MRK.11:1-MRK.11:3 |
| question the loosing, answer as commanded, and let the disciples go | test; law = just as Jesus had commanded | telos: the question presses the loosing; speaking as commanded is what lets them go; boundedness: they speak just as Jesus had commanded; those who stood there then let them go; trajectory: ray; reference: participation | MRK.11:4-MRK.11:6 |
| bring the colt, throw clothes on it, sit on it, and spread clothes and branches on the road | bound / contain; law = none named | telos: He sat on the colt; many marked the road with clothes and leafy branches; boundedness: the colt; the road spread with clothes and branches; trajectory: ray; reference: undecided | MRK.11:7-MRK.11:8 |
| cry Hosanna and bless the coming one and David's kingdom in the Lord's name | bound / contain; law = the name of the LORD | telos: they cry Hosanna and bless the coming one and the kingdom of our father David in the Lord's name; boundedness: in the name of the LORD; in the name of the Lord; Hosanna in the highest; trajectory: ray; reference: participation | MRK.11:9-MRK.11:10 |
| enter Jerusalem and the temple, look around at all things, and go out to Bethany with the twelve because the hour is late | bound / contain; law = the hour was already late | telos: He looked around at all things, then went out as the hour was already late; boundedness: Jerusalem and the temple; the late hour; the twelve; trajectory: loop; reference: undecided | MRK.11:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span names Bethphage, Bethany, the Mount of Olives, a door, and a street without giving those place-words a second register, and it never glosses Hosanna.
- **Counterevidence or residue:** After Hosanna and the blessing of David's coming kingdom, Jesus only looks around the temple and leaves because the hour is late, so the span does not enact a taking of Jerusalem.
- **Failed scale port:** Clothes thrown on the colt and clothes spread on the road repeat a covering image but do not show that covering-relation at a second scale inside this span.
- **What would falsify or revise the reading:** If this span named the colt-taking as a violation of a stated property law, or showed Him remaining in the temple overnight, the licensed-taking and hour-bound withdrawal reading would have to be revised.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| As they drew near Jerusalem, to Bethphage and Bethany, at the Mount of Olives, He sent two of His disciples into the village opposite to loose and bring a tied colt on which no one has sat, answering any why with The Lord has need of it. | attested | MRK.11:1, MRK.11:2, MRK.11:3 | Direct |
| They found the colt tied by the door outside on the street and loosed it. | attested | MRK.11:4 | Direct |
| Some who stood there asked what they were doing, loosing the colt; they spoke just as Jesus had commanded, and those people let them go. | attested | MRK.11:5, MRK.11:6 | Direct |
| They brought the colt to Jesus, threw their clothes on it, and He sat on it. | attested | MRK.11:7 | Direct |
| Many spread their clothes on the road, and others cut leafy branches from the trees and spread them on the road. | attested | MRK.11:8 | Direct |
| Those who went before and those who followed cried Hosanna, blessed He who comes in the name of the LORD, blessed the kingdom of our father David that comes in the name of the Lord, and cried Hosanna in the highest. | attested | MRK.11:9, MRK.11:10 | Direct |
| Jesus went into Jerusalem and into the temple, looked around at all things, and as the hour was already late went out to Bethany with the twelve. | attested | MRK.11:11 | Direct |
