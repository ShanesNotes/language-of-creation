---
schemaId: loc.lens-readout.v1
pericopeId: MAT.8:23-MAT.8:27
citation: "Matthew 8:23–27"
bookCode: MAT
chapterIds: [MAT.8]
historicalArc:
  genre: "Gospel narrative; a tempest on the sea and a rebuke of little faith"
  actors: "Jesus; His disciples; the winds and the sea"
  sequence: "He got into a boat, the disciples followed; a great tempest arose so the boat was covered with waves, but He was asleep; they awoke Him, Lord save us we are perishing; He said why are you fearful O you of little faith; He rebuked the winds and the sea, and there was great calm; the men marveled, who can this be that even winds and sea obey Him"
  norms: "the rebuke of little faith; winds and sea obey Him"
  ending: "great calm and the question of who He is; they are still in the boat"
moves:
  - id: M1
    description: "enter the boat, a tempest covers it with waves while He sleeps; they cry we are perishing"
    operator: descend-return
    roles:
      formBearer: "the disciples in the boat"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "undecided until the rebuke"
      boundedness: "the boat on the sea"
      trajectory: "loop begun into danger; calm is the next move"
      reference: "He sleeps; they are not fused with the waves"
    witness: "MAT.8:23-25"
  - id: M2
    description: "ask why they are fearful, name little faith, rebuke winds and sea into great calm"
    operator: test
    roles:
      formBearer: "the disciples"
      formServer: "Jesus who rebukes"
      formDissolver: "none named"
      law: "Why are you fearful, O you of little faith?"
    discriminators:
      telos: "disclose little faith and still the sea"
      boundedness: "the boat; the rebuke of winds and sea"
      trajectory: "the danger returns to calm"
      reference: "they marvel at who He is; they are not Him"
    witness: "MAT.8:26-27"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Which sea is unnamed beyond the boat-scene. How He slept through the covering waves is not explained."
  counterevidence: "Little faith is named; they still cry to Him and He stills the sea. The heading A Storm Calmed is a leak, not a verse."
  failedScalePort: "Boat is not a cosmic ark by image. Sleep is not death by image."
  falsify: "A close that left them perishing under the waves, or that omitted the little-faith question, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "When He got into a boat, His disciples followed Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.8:23'}]
    inference: null
  - id: c2
    claim: "A great tempest arose on the sea, so that the boat was covered with the waves, but He was asleep."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.8:24'}]
    inference: null
  - id: c3
    claim: "His disciples awoke Him, saying, Lord, save us! We are perishing!"
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.8:25'}]
    inference: null
  - id: c4
    claim: "He said, Why are you fearful, O you of little faith? Then He arose and rebuked the winds and the sea, and there was great calm."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.8:26'}]
    inference: null
  - id: c5
    claim: "The men marveled, saying, Who can this be, that even the winds and the sea obey Him?"
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.8:27'}]
    inference: null
  - id: c6
    claim: "The question Why are you fearful names little faith as what the tempest reveals in them, and He stills the sea."
    rating: derived
    evidence: [{grade: OSB, ref: 'MAT.8:26'}]
    inference: "8:26 applies the question and the verdict of little faith, then the rebuke that produces calm."
  - id: c7
    claim: "The boat contains them through a completed landing."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.8:23'}, {grade: OSB, ref: 'MAT.8:27'}]
    inference: "They are still at sea at the close; landing is not shown; capped out."
textDefects:
  - ref: MAT.8:23
    kind: mash
    note: "heading A Storm Calmed leaks before Now when He got into a boat"
projection:
  status: approved
  note: "The question Why are you fearful names little faith as what the tempest reveals in them, and He stills the sea. He got into a boat and the disciples followed; a great tempest covered the boat with waves while He slept (Matthew 8:23–24). They awoke Him, Lord, save us, we are perishing. He said, Why are you fearful, O you of little faith, then rebuked the winds and the sea, and there was great calm (Matthew 8:25–26). The men marveled that even winds and sea obey Him (Matthew 8:27)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [test]
  threadClaims:
    test: [c6]
---

# Matthew 8:23–27 — Symbolic Lens

**Span:** MAT.8:23–MAT.8:27  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative; a tempest on the sea and a rebuke of little faith

**Actors and stated stakes:** Jesus; His disciples; the winds and the sea

**Narrative or argumentative sequence:**

1. He got into a boat, the disciples followed.
2. a great tempest arose so the boat was covered with waves, but He was asleep.
3. they awoke Him, Lord save us we are perishing.
4. He said why are you fearful O you of little faith.
5. He rebuked the winds and the sea, and there was great calm.
6. the men marveled, who can this be that even winds and sea obey Him.

**Explicit norms and causes:** the rebuke of little faith; winds and sea obey Him

**Ending or unresolved state:** great calm and the question of who He is; they are still in the boat

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| enter the boat, a tempest covers it with waves while He sleeps; they cry we are perishing | descend / return; law = none named | telos: undecided until the rebuke; boundedness: the boat on the sea; trajectory: loop begun into danger; calm is the next move; reference: He sleeps; they are not fused with the waves | MAT.8:23-25 |
| ask why they are fearful, name little faith, rebuke winds and sea into great calm | test; law = Why are you fearful, O you of little faith? | telos: disclose little faith and still the sea; boundedness: the boat; the rebuke of winds and sea; trajectory: the danger returns to calm; reference: they marvel at who He is; they are not Him | MAT.8:26-27 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Which sea is unnamed beyond the boat-scene. How He slept through the covering waves is not explained.
- **Counterevidence or residue:** Little faith is named; they still cry to Him and He stills the sea. The heading A Storm Calmed is a leak, not a verse.
- **Failed scale port:** Boat is not a cosmic ark by image. Sleep is not death by image.
- **What would falsify or revise the reading:** A close that left them perishing under the waves, or that omitted the little-faith question, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When He got into a boat, His disciples followed Him. | attested | MAT.8:23 | Direct |
| A great tempest arose on the sea, so that the boat was covered with the waves, but He was asleep. | attested | MAT.8:24 | Direct |
| His disciples awoke Him, saying, Lord, save us! We are perishing! | attested | MAT.8:25 | Direct |
| He said, Why are you fearful, O you of little faith? Then He arose and rebuked the winds and the sea, and there was great calm. | attested | MAT.8:26 | Direct |
| The men marveled, saying, Who can this be, that even the winds and the sea obey Him? | attested | MAT.8:27 | Direct |
| The question Why are you fearful names little faith as what the tempest reveals in them, and He stills the sea. | derived | MAT.8:26 | 8:26 applies the question and the verdict of little faith, then the rebuke that produces calm. |
| The boat contains them through a completed landing. | speculative | MAT.8:23, MAT.8:27 | They are still at sea at the close; landing is not shown; capped out. |
