---
schemaId: loc.lens-readout.v1
pericopeId: MRK.8:30-MRK.8:34
citation: "Mark 8:30–34"
bookCode: MRK
chapterIds: [MRK.8]
historicalArc:
  genre: "Gospel narrative: confession, secrecy warning, passion teaching, exchanged rebukes, and a public follow-command"
  actors: "Peter, Jesus, them (those warned), His disciples, elders and chief priests and scribes (named, not speaking), Satan (as address), the people"
  sequence: "Peter answered and said to Him, You are the Christ; He strictly warned them that they should tell no one about Him; He began to teach them that the Son of Man must suffer many things, be rejected by the elders and chief priests and scribes, be killed, and after three days rise again; He spoke this word openly; Peter took Him aside and began to rebuke Him; when He had turned around and looked at His disciples, He rebuked Peter, saying Get behind Me, Satan, for you are not mindful of the things of God but the things of men; He called the people to Himself with His disciples also and said, Whoever desires to come after Me, let him deny himself, and take up his cross, and follow Me"
  norms: "they should tell no one about Him; the Son of Man must suffer, be rejected, be killed, and after three days rise again; this word is spoken openly; be mindful of the things of God, not the things of men; Get behind Me; whoever desires to come after Him must deny himself, take up his cross, and follow Him"
  ending: "The span closes on that follow-command to the people and disciples; Peter is rebuked and is not shown answering; the predicted killing and rising are taught, not undergone; the question Peter answered is outside this span"
moves:
  - id: M1
    description: "warn them to tell no one about Him after Peter names Him the Christ"
    operator: bound-contain
    roles:
      formBearer: "Him, named the Christ by Peter"
      formServer: "Jesus issuing the warning"
      formDissolver: "none named"
      law: "they should tell no one about Him"
    discriminators:
      telos: "they should tell no one about Him"
      boundedness: "the strict warning binds them not to speak about Him"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.8:30"
  - id: M2
    description: "teach that the Son of Man must suffer, be rejected, be killed, and after three days rise, speaking this word openly"
    operator: descend-return
    roles:
      formBearer: "the Son of Man"
      formServer: "Jesus teaching the must-suffer-and-rise sequence"
      formDissolver: "none named"
      law: "the Son of Man must suffer many things, be rejected, be killed, and after three days rise again"
    discriminators:
      telos: "the Son of Man must suffer, be rejected, be killed, and after three days rise again"
      boundedness: "after three days limits the killed state; He spoke this word openly"
      trajectory: "loop"
      reference: "the one who suffers and is killed is the one who rises"
    witness: "MRK.8:31-MRK.8:32"
  - id: M3
    description: "take Him aside and begin to rebuke Him"
    operator: transgress
    roles:
      formBearer: "Jesus as speaker of the open word"
      formServer: "none named"
      formDissolver: "none named"
      law: "this word spoken openly"
    discriminators:
      telos: "undecided"
      boundedness: "Peter takes Him aside, away from the open speaking"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.8:32"
  - id: M4
    description: "turn, look at the disciples, and rebuke Peter as Satan for minding the things of men rather than of God"
    operator: invert
    roles:
      formBearer: "the place behind Jesus"
      formServer: "Jesus, who rebukes and commands Get behind Me"
      formDissolver: "Peter, addressed as Satan for the things of men"
      law: "the things of God rather than the things of men; Get behind Me"
    discriminators:
      telos: "Get behind Me; mindfulness of the things of God rather than the things of men"
      boundedness: "the rebuke is spoken after He looks at His disciples; behind Me names a place"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.8:33"
  - id: M5
    description: "call the people with the disciples and command self-denial, cross-taking, and following"
    operator: bound-contain
    roles:
      formBearer: "whoever desires to come after Me"
      formServer: "Jesus stating the conditions for coming after Him"
      formDissolver: "none named"
      law: "deny himself, take up his cross, and follow Me"
    discriminators:
      telos: "come after Me and follow Me by denying himself and taking up his cross"
      boundedness: "the saying is addressed to the people called with His disciples; coming after is conditioned by deny, cross, follow"
      trajectory: "ray"
      reference: "whoever remains distinct from Me while coming after and following"
    witness: "MRK.8:34"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span withholds Peter's rebuke wording, and the three-day rising is taught as a must without being undergone here."
  counterevidence: "He strictly warned them to tell no one about Him and then spoke the suffering-and-rising word openly, which blocks treating disclosure as one uniform seal."
  failedScalePort: "The whoever-follows command does not mention rising after three days, so the Son of Man's death-and-rising relation does not port onto the crowd in this span."
  falsify: "Quoted wording from Peter that accepted the must-suffer teaching would remove the transgression reading of his rebuke."
confidenceLedger:
  - id: c1
    claim: "Peter answered and said to Him, You are the Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:30'}]
    inference: null
  - id: c2
    claim: "He strictly warned them that they should tell no one about Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:30'}]
    inference: null
  - id: c3
    claim: "He taught that the Son of Man must suffer many things, be rejected by the elders and chief priests and scribes, be killed, and after three days rise again."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:31'}]
    inference: null
  - id: c4
    claim: "He spoke this word openly."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:32'}]
    inference: null
  - id: c5
    claim: "Peter took Him aside and began to rebuke Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:32'}]
    inference: null
  - id: c6
    claim: "He rebuked Peter, saying, Get behind Me, Satan."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:33'}]
    inference: null
  - id: c7
    claim: "He said Peter is not mindful of the things of God, but the things of men."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:33'}]
    inference: null
  - id: c8
    claim: "He called the people with His disciples and said whoever desires to come after Him must deny himself, take up his cross, and follow Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.8:34'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Peter said to Him, You are the Christ. He strictly warned them to tell no one about Him (Mark 8:30). He taught that the Son of Man must suffer, be rejected, be killed, and after three days rise again, and He spoke this word openly (Mark 8:31–32). Peter took Him aside and began to rebuke Him (Mark 8:32). He rebuked Peter, Get behind Me, Satan; you are not mindful of the things of God, but the things of men (Mark 8:33). He called the people with His disciples and said, whoever desires to come after Me, let him deny himself, take up his cross, and follow Me (Mark 8:34)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Mark 8:30–34 — Symbolic Lens

**Span:** MRK.8:30–MRK.8:34  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative: confession, secrecy warning, passion teaching, exchanged rebukes, and a public follow-command

**Actors and stated stakes:** Peter, Jesus, them (those warned), His disciples, elders and chief priests and scribes (named, not speaking), Satan (as address), the people

**Narrative or argumentative sequence:**

1. Peter answered and said to Him, You are the Christ.
2. He strictly warned them that they should tell no one about Him.
3. He began to teach them that the Son of Man must suffer many things, be rejected by the elders and chief priests and scribes, be killed, and after three days rise again.
4. He spoke this word openly.
5. Peter took Him aside and began to rebuke Him.
6. when He had turned around and looked at His disciples, He rebuked Peter, saying Get behind Me, Satan, for you are not mindful of the things of God but the things of men.
7. He called the people to Himself with His disciples also and said, Whoever desires to come after Me, let him deny himself, and take up his cross, and follow Me.

**Explicit norms and causes:** they should tell no one about Him; the Son of Man must suffer, be rejected, be killed, and after three days rise again; this word is spoken openly; be mindful of the things of God, not the things of men; Get behind Me; whoever desires to come after Him must deny himself, take up his cross, and follow Him

**Ending or unresolved state:** The span closes on that follow-command to the people and disciples; Peter is rebuked and is not shown answering; the predicted killing and rising are taught, not undergone; the question Peter answered is outside this span

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| warn them to tell no one about Him after Peter names Him the Christ | bound / contain; law = they should tell no one about Him | telos: they should tell no one about Him; boundedness: the strict warning binds them not to speak about Him; trajectory: undecided; reference: undecided | MRK.8:30 |
| teach that the Son of Man must suffer, be rejected, be killed, and after three days rise, speaking this word openly | descend / return; law = the Son of Man must suffer many things, be rejected, be killed, and after three days rise again | telos: the Son of Man must suffer, be rejected, be killed, and after three days rise again; boundedness: after three days limits the killed state; He spoke this word openly; trajectory: loop; reference: the one who suffers and is killed is the one who rises | MRK.8:31-MRK.8:32 |
| take Him aside and begin to rebuke Him | transgress; law = this word spoken openly | telos: undecided; boundedness: Peter takes Him aside, away from the open speaking; trajectory: undecided; reference: undecided | MRK.8:32 |
| turn, look at the disciples, and rebuke Peter as Satan for minding the things of men rather than of God | invert; law = the things of God rather than the things of men; Get behind Me | telos: Get behind Me; mindfulness of the things of God rather than the things of men; boundedness: the rebuke is spoken after He looks at His disciples; behind Me names a place; trajectory: undecided; reference: undecided | MRK.8:33 |
| call the people with the disciples and command self-denial, cross-taking, and following | bound / contain; law = deny himself, take up his cross, and follow Me | telos: come after Me and follow Me by denying himself and taking up his cross; boundedness: the saying is addressed to the people called with His disciples; coming after is conditioned by deny, cross, follow; trajectory: ray; reference: whoever remains distinct from Me while coming after and following | MRK.8:34 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span withholds Peter's rebuke wording, and the three-day rising is taught as a must without being undergone here.
- **Counterevidence or residue:** He strictly warned them to tell no one about Him and then spoke the suffering-and-rising word openly, which blocks treating disclosure as one uniform seal.
- **Failed scale port:** The whoever-follows command does not mention rising after three days, so the Son of Man's death-and-rising relation does not port onto the crowd in this span.
- **What would falsify or revise the reading:** Quoted wording from Peter that accepted the must-suffer teaching would remove the transgression reading of his rebuke.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Peter answered and said to Him, You are the Christ. | attested | MRK.8:30 | Direct |
| He strictly warned them that they should tell no one about Him. | attested | MRK.8:30 | Direct |
| He taught that the Son of Man must suffer many things, be rejected by the elders and chief priests and scribes, be killed, and after three days rise again. | attested | MRK.8:31 | Direct |
| He spoke this word openly. | attested | MRK.8:32 | Direct |
| Peter took Him aside and began to rebuke Him. | attested | MRK.8:32 | Direct |
| He rebuked Peter, saying, Get behind Me, Satan. | attested | MRK.8:33 | Direct |
| He said Peter is not mindful of the things of God, but the things of men. | attested | MRK.8:33 | Direct |
| He called the people with His disciples and said whoever desires to come after Him must deny himself, take up his cross, and follow Him. | attested | MRK.8:34 | Direct |
