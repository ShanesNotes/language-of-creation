---
schemaId: loc.lens-readout.v1
pericopeId: LUK.17:20-LUK.17:25
citation: "Luke 17:20–25"
bookCode: LUK
chapterIds: [LUK.17]
historicalArc:
  genre: "Gospel question-and-answer: Pharisees ask when the kingdom of God would come; Jesus answers them, then speaks to the disciples about the days of the Son of Man."
  actors: "Jesus (He), the Pharisees, the disciples, unnamed people who will say Look here or Look there, the Son of Man, this generation"
  sequence: "The Pharisees ask Jesus when the kingdom of God would come; He answers that it does not come with observation; they will not say See here or See there, for the kingdom of God is within you; He then tells the disciples that days will come when they will desire to see one of the days of the Son of Man and will not see it; people will say Look here or Look there; He commands the disciples not to go after them or follow them; as lightning flashes from one part under heaven to the other, so the Son of Man will be in His day; but first He must suffer many things and be rejected by this generation"
  norms: "The kingdom of God does not come with observation; the disciples must not go after or follow those who say Look here or Look there; first He must suffer many things and be rejected by this generation"
  ending: "The span closes on the necessity that He first suffer and be rejected by this generation; it does not show that suffering, the rejection, or the Son of Man in His day."
moves:
  - id: M1
    description: "Jesus answers the Pharisees' when-question by denying that the kingdom of God comes with observation or with See-here pointing, and by saying it is within you"
    operator: invert
    roles:
      formBearer: "the kingdom of God"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "The kingdom of God does not come with observation"
    discriminators:
      telos: "refuse coming-with-observation and locate the kingdom of God within you"
      boundedness: "within you; not with observation; they will not say See here or See there"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.17:20-LUK.17:21"
  - id: M2
    description: "Jesus warns the disciples they will desire to see one of the days of the Son of Man and will not see it, forbids them to go after those who say Look here or Look there, and likens the Son of Man in His day to lightning flashing from one part under heaven to the other"
    operator: bound-contain
    roles:
      formBearer: "the disciples"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "Do not go after them or follow them"
    discriminators:
      telos: "keep the disciples from going after Look-here claims, because the Son of Man will be in His day as lightning under heaven"
      boundedness: "the command not to go after them or follow them; the coming days of unfulfilled desire; His day"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.17:22-LUK.17:24"
  - id: M3
    description: "Jesus states that first He must suffer many things and be rejected by this generation"
    operator: descend-return
    roles:
      formBearer: "He (the Son of Man)"
      formServer: "none named"
      formDissolver: "none named"
      law: "first He must suffer many things and be rejected by this generation"
    discriminators:
      telos: "suffering and rejection must happen first"
      boundedness: "first, before His day; by this generation"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.17:25"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never glosses within you as inner conscience or as among you, and it never shows the suffering, the rejection, or the Son of Man in His day."
  counterevidence: "Jesus answers the Pharisees about the kingdom within you and then warns the disciples about the Son of Man's lightning-like day, so one invert-and-contain pattern has to stretch across two addressees and two names."
  failedScalePort: "The reading does not carry the within-you location of the kingdom onto the lightning flash under heaven as the same relation at another scale."
  falsify: "A wording that made the kingdom come with observation, or that treated Look-here guidance as the true path to His day, would overturn the invert and bound-contain moves."
confidenceLedger:
  - id: c1
    claim: "The Pharisees asked Jesus when the kingdom of God would come."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:20'}]
    inference: null
  - id: c2
    claim: "Jesus answered that the kingdom of God does not come with observation, and that they will not say See here or See there, for the kingdom of God is within you."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:20'}, {grade: OSB, ref: 'LUK.17:21'}]
    inference: null
  - id: c3
    claim: "Jesus told the disciples that days will come when they will desire to see one of the days of the Son of Man, and they will not see it."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:22'}]
    inference: null
  - id: c4
    claim: "Jesus said they will say Look here or Look there, and commanded the disciples not to go after them or follow them."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:23'}]
    inference: null
  - id: c5
    claim: "Jesus said that as the lightning flashes out of one part under heaven and shines to the other part under heaven, so also the Son of Man will be in His day."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:24'}]
    inference: null
  - id: c6
    claim: "Jesus said that first He must suffer many things and be rejected by this generation."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.17:25'}]
    inference: null
textDefects:
  - ref: LUK.17:21
    kind: mash
    note: "stored English glues 'See there!'For with no space after the closing quote"
  - ref: LUK.17:23
    kind: mash
    note: "stored English glues 'Look there!'Do with no space after the closing quote"
projection:
  status: approved
  note: "Jesus answered that the kingdom of God does not come with observation, and that they will not say See here or See there, for the kingdom of God is within you (Luke 17:20–21). Jesus told the disciples that days will come when they will desire to see one of the days of the Son of Man, and they will not see it (Luke 17:22). Jesus said they will say Look here or Look there, and commanded the disciples not to go after them or follow them (Luke 17:23). Jesus said that first He must suffer many things and be rejected by this generation (Luke 17:25)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Luke 17:20–25 — Symbolic Lens

**Span:** LUK.17:20–LUK.17:25  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel question-and-answer: Pharisees ask when the kingdom of God would come; Jesus answers them, then speaks to the disciples about the days of the Son of Man.

**Actors and stated stakes:** Jesus (He), the Pharisees, the disciples, unnamed people who will say Look here or Look there, the Son of Man, this generation

**Narrative or argumentative sequence:**

1. The Pharisees ask Jesus when the kingdom of God would come.
2. He answers that it does not come with observation.
3. they will not say See here or See there, for the kingdom of God is within you.
4. He then tells the disciples that days will come when they will desire to see one of the days of the Son of Man and will not see it.
5. people will say Look here or Look there.
6. He commands the disciples not to go after them or follow them.
7. as lightning flashes from one part under heaven to the other, so the Son of Man will be in His day.
8. but first He must suffer many things and be rejected by this generation.

**Explicit norms and causes:** The kingdom of God does not come with observation; the disciples must not go after or follow those who say Look here or Look there; first He must suffer many things and be rejected by this generation

**Ending or unresolved state:** The span closes on the necessity that He first suffer and be rejected by this generation; it does not show that suffering, the rejection, or the Son of Man in His day.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Jesus answers the Pharisees' when-question by denying that the kingdom of God comes with observation or with See-here pointing, and by saying it is within you | invert; law = The kingdom of God does not come with observation | telos: refuse coming-with-observation and locate the kingdom of God within you; boundedness: within you; not with observation; they will not say See here or See there; trajectory: undecided; reference: undecided | LUK.17:20-LUK.17:21 |
| Jesus warns the disciples they will desire to see one of the days of the Son of Man and will not see it, forbids them to go after those who say Look here or Look there, and likens the Son of Man in His day to lightning flashing from one part under heaven to the other | bound / contain; law = Do not go after them or follow them | telos: keep the disciples from going after Look-here claims, because the Son of Man will be in His day as lightning under heaven; boundedness: the command not to go after them or follow them; the coming days of unfulfilled desire; His day; trajectory: undecided; reference: undecided | LUK.17:22-LUK.17:24 |
| Jesus states that first He must suffer many things and be rejected by this generation | descend / return; law = first He must suffer many things and be rejected by this generation | telos: suffering and rejection must happen first; boundedness: first, before His day; by this generation; trajectory: undecided; reference: undecided | LUK.17:25 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never glosses within you as inner conscience or as among you, and it never shows the suffering, the rejection, or the Son of Man in His day.
- **Counterevidence or residue:** Jesus answers the Pharisees about the kingdom within you and then warns the disciples about the Son of Man's lightning-like day, so one invert-and-contain pattern has to stretch across two addressees and two names.
- **Failed scale port:** The reading does not carry the within-you location of the kingdom onto the lightning flash under heaven as the same relation at another scale.
- **What would falsify or revise the reading:** A wording that made the kingdom come with observation, or that treated Look-here guidance as the true path to His day, would overturn the invert and bound-contain moves.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Pharisees asked Jesus when the kingdom of God would come. | attested | LUK.17:20 | Direct |
| Jesus answered that the kingdom of God does not come with observation, and that they will not say See here or See there, for the kingdom of God is within you. | attested | LUK.17:20, LUK.17:21 | Direct |
| Jesus told the disciples that days will come when they will desire to see one of the days of the Son of Man, and they will not see it. | attested | LUK.17:22 | Direct |
| Jesus said they will say Look here or Look there, and commanded the disciples not to go after them or follow them. | attested | LUK.17:23 | Direct |
| Jesus said that as the lightning flashes out of one part under heaven and shines to the other part under heaven, so also the Son of Man will be in His day. | attested | LUK.17:24 | Direct |
| Jesus said that first He must suffer many things and be rejected by this generation. | attested | LUK.17:25 | Direct |
