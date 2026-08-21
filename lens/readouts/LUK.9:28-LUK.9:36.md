---
schemaId: loc.lens-readout.v1
pericopeId: LUK.9:28-LUK.9:36
citation: Luke 9:28–36
bookCode: LUK
chapterIds: [LUK.9]
historicalArc:
  genre: synoptic narrative; Transfiguration episode on a mountain
  actors: Jesus; Peter, John, and James; Moses and Elijah; a voice from the cloud
  sequence: Jesus takes the three up the mountain to pray; while he prays his appearance is altered; Moses and Elijah speak of his decease at Jerusalem; the three wake and see; Peter offers three tabernacles; a cloud and a voice interrupt; Jesus is found alone; they tell no one in those days
  norms: the voice commands that the Son be heard; the disciples keep silence in those days
  ending: Jesus is found alone; they told no one in those days; the decease at Jerusalem remains future
moves:
  - id: M1
    description: take the three up the mountain to pray
    operator: bound-contain
    roles:
      formBearer: Jesus, whose appearance will be altered
      formServer: none named
      formDissolver: none named
      law: the mountain setting and the choice of Peter, John, and James
    discriminators:
      telos: prayer on the mountain with three witnesses
      boundedness: mountain; three named disciples; about eight days after the prior sayings
      trajectory: undecided
      reference: participation — they go with him and remain distinct
    witness: LUK.9:28
  - id: M2
    description: alter appearance while praying; robe becomes white and glistening
    operator: bound-contain
    roles:
      formBearer: Jesus
      formServer: none named
      formDissolver: none named
      law: the alteration happens as he prayed
    discriminators:
      telos: the same person is seen altered, not replaced
      boundedness: during prayer, on the mountain
      trajectory: undecided
      reference: participation — glory of the same Jesus
    witness: LUK.9:29
  - id: M3
    description: Moses and Elijah appear in glory and speak of his decease at Jerusalem
    operator: test
    roles:
      formBearer: Jesus
      formServer: Moses and Elijah as speakers with him
      formDissolver: none named
      law: the decease which he was about to accomplish at Jerusalem
    discriminators:
      telos: the coming death is named as something to be accomplished, not avoided
      boundedness: the talk is of that decease at Jerusalem
      trajectory: ray — the death is still ahead
      reference: participation — Moses and Elijah talk with him; they are not named as sons
    witness: LUK.9:30-31
  - id: M4
    description: the three, heavy with sleep, wake and see his glory and the two men
    operator: test
    roles:
      formBearer: the three disciples as witnesses
      formServer: none named
      formDissolver: none named
      law: seeing follows full waking
    discriminators:
      telos: they see after they are fully awake
      boundedness: sleep, then waking
      trajectory: loop candidate (sleep then waking then sight)
      reference: they see his glory and the two men as distinct
    witness: LUK.9:32
  - id: M5
    description: Peter offers three tabernacles, not knowing what he said
    operator: transgress
    roles:
      formBearer: Jesus as the one whose identity the voice will name
      formServer: none named
      formDissolver: Peter's speech, which sets three equal dwellings
      law: the later voice, "This is My beloved Son. Hear Him"
    discriminators:
      telos: keep the moment ("it is good for us to be here") by housing three figures alike
      boundedness: the offer is not granted; the cloud interrupts while he is still speaking
      trajectory: closed-loop candidate — remain here in three tents
      reference: conflation — one tabernacle each for Jesus, Moses, and Elijah
    witness: LUK.9:33-34
  - id: M6
    description: a cloud overshadows them; they enter it afraid; a voice names the Son
    operator: bound-contain
    roles:
      formBearer: Jesus as beloved Son
      formServer: the voice from the cloud
      formDissolver: none named
      law: "This is My beloved Son. Hear Him"
    discriminators:
      telos: name one Son to be heard, interrupting the three-tabernacle speech
      boundedness: the cloud they enter; the voice from the cloud
      trajectory: the command to hear
      reference: participation — the voice names Jesus without replacing him
    witness: LUK.9:34-35
  - id: M7
    description: the voice ceases; Jesus is found alone; they tell no one in those days
    operator: bound-contain
    roles:
      formBearer: Jesus found alone
      formServer: the three, by keeping quiet
      formDissolver: none named
      law: silence in those days
    discriminators:
      telos: the vision is not published in those days
      boundedness: '"in those days"; Jesus alone'
      trajectory: loop of the episode (up the mountain, then Jesus-only and silence); the Jerusalem death remains open
      reference: Moses and Elijah are gone; Jesus is found alone
    witness: LUK.9:36
philology:
  - term: decease
    rootFamily: OSB "decease which He was about to accomplish at Jerusalem" (LUK.9:31)
    grammaticalWork: names the coming death as an accomplishment at a place
    translationGap: Greek exodos is a candidate behind "decease"; not verified here; no Exodus-port is claimed
    status: unverified
  - term: not knowing what he said
    rootFamily: in-text judgment on Peter's speech (LUK.9:33)
    grammaticalWork: the narrator marks the three-tabernacle offer as speech the speaker did not know
    translationGap: none required for that judgment
    status: attested
scalePorts:
  - relation: mountain + covering + a word from above
    otherScale: EXO.24:12-18 Sinai ascent for written tablets
    status: hypothesis only; purposes differ (tablets to teach vs Hear Him); not used as a shipped identity
resistanceLog:
  unexpressed: The eight-day notice and the unnamed mountain stay chronological and geographical; they are not converted into a count or a cosmic axis.
  counterevidence: The span never uses the word transfiguration; glory is seen, then Jesus is found alone, and the Jerusalem decease is spoken, not enacted.
  failedScalePort: White clothing is not ported to other white-garment texts; sleep is not read as death; the cloud is not read as formlessness by image.
  falsify: A voice that named Moses and Elijah as sons to hear, or a close that left three tabernacles standing, or a telling that published the vision at once, would revise this reading.
confidenceLedger:
  - id: c1
    claim: Jesus takes Peter, John, and James up the mountain to pray.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.9:28}]
    inference: null
  - id: c2
    claim: While he prayed, the appearance of his face was altered, and his robe became white and glistening.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.9:29}]
    inference: null
  - id: c3
    claim: Moses and Elijah appeared in glory and spoke of his decease which he was about to accomplish at Jerusalem.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.9:30}, {grade: OSB, ref: LUK.9:31}]
    inference: null
  - id: c4
    claim: Peter offers three tabernacles, one each for Jesus, Moses, and Elijah, not knowing what he said.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.9:33}]
    inference: null
  - id: c5
    claim: A voice from the cloud says, This is My beloved Son. Hear Him.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.9:35}]
    inference: null
  - id: c6
    claim: When the voice ceased, Jesus was found alone, and they told no one in those days.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.9:36}]
    inference: null
  - id: c7
    claim: Peter's three tabernacles set Jesus, Moses, and Elijah on one plane of dwelling; the voice then names only the Son to be heard, so the equal-dwelling offer does not stand.
    rating: derived
    evidence: [{grade: OSB, ref: LUK.9:33}, {grade: OSB, ref: LUK.9:34}, {grade: OSB, ref: LUK.9:35}, {grade: OSB, ref: LUK.9:36}]
    inference: If three tabernacles were accepted as the right housing of the vision, the voice would not interrupt the speech to name one Son, and the close would not find Jesus alone.
  - id: c8
    claim: The glory-talk names a death to be accomplished at Jerusalem rather than a remaining on the mountain.
    rating: derived
    evidence: [{grade: OSB, ref: LUK.9:31}, {grade: OSB, ref: LUK.9:33}]
    inference: The only stated content of the Moses-Elijah speech is the coming decease; Peter's "good to be here" runs against that destination.
  - id: c9
    claim: Sleep on the mountain is a death-rehearsal that returns as resurrection sight.
    rating: speculative
    evidence: [{grade: OSB, ref: LUK.9:32}]
    inference: The text says they were heavy with sleep and then saw; it does not name death or rising in this span.
  - id: c10
    claim: The white robe and the cloud are cosmic form and formlessness meeting on a heaven-earth mountain.
    rating: speculative
    evidence: [{grade: OSB, ref: LUK.9:29}, {grade: OSB, ref: LUK.9:34}]
    inference: Shared imagery without a second in-span relation; valence from clothing and cloud is refused.
projection:
  status: approved
  note: "Jesus takes Peter, John, and James up the mountain to pray (Luke 9:28). While he prays, his face is altered, and Moses and Elijah speak of his decease at Jerusalem (Luke 9:29–31). Peter offers three tabernacles, not knowing what he said (Luke 9:33). A cloud overshadows them; a voice names Jesus the beloved Son and commands that he be heard (Luke 9:34–35). When the voice ceases, Jesus is found alone, and they tell no one in those days (Luke 9:36). The three-tabernacle offer does not stand: the voice names one Son, and the scene closes on Jesus alone."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: [bound-contain, transgress]
---

# Luke 9:28–36 — Symbolic Lens

**Span:** LUK.9:28–LUK.9:36  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Synoptic narrative. Jesus takes three disciples up a mountain; his appearance is altered; Moses and Elijah appear; a voice from a cloud speaks; the scene closes with Jesus alone and with silence.

**Actors and stated stakes:**
- **Jesus** — takes the three to pray; appearance altered; spoken of as about to accomplish a decease at Jerusalem; found alone after the voice.
- **Peter, John, and James** — taken up; heavy with sleep; see his glory; Peter speaks; they enter the cloud afraid; they keep quiet afterward.
- **Moses and Elijah** — two men who talk with him, appearing in glory, speaking of his decease at Jerusalem; they are parting from him when Peter speaks.
- **A voice from the cloud** — names Jesus "My beloved Son" and commands "Hear Him."

**Narrative or argumentative sequence:**

1. About eight days after these sayings, Jesus takes Peter, John, and James up on the mountain to pray (9:28).
2. As he prayed, the appearance of his face was altered, and his robe became white and glistening (9:29).
3. Two men, Moses and Elijah, talked with him; they appeared in glory and spoke of his decease which he was about to accomplish at Jerusalem (9:30–31).
4. Peter and those with him were heavy with sleep; when fully awake they saw his glory and the two men who stood with him (9:32).
5. As the two were parting, Peter said it was good to be here and offered three tabernacles — one for Jesus, one for Moses, one for Elijah — not knowing what he said (9:33).
6. While he was saying this, a cloud overshadowed them; they were fearful as they entered the cloud (9:34).
7. A voice from the cloud said, "This is My beloved Son. Hear Him!" (9:35).
8. When the voice ceased, Jesus was found alone. They kept quiet and told no one in those days any of the things they had seen (9:36).

**Explicit norms and causes:**
- The going-up is for prayer (9:28).
- The Moses-Elijah speech is of a decease to be accomplished at Jerusalem (9:31).
- The narrator marks Peter's tabernacle offer as speech he did not know (9:33).
- The voice commands that the Son be heard (9:35).
- Silence holds "in those days" (9:36).

**Ending or unresolved state:** Jesus is found alone. They tell no one in those days. The decease at Jerusalem is named and not yet done. How long "those days" last is not closed in this span.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| take Peter, John, and James up the mountain to pray | bound / contain; form-bearer = Jesus; law = mountain setting and the three | telos: prayer with three witnesses; boundedness: mountain, three names, eight-day notice; trajectory: undecided; reference: they go with him and remain distinct | LUK.9:28 |
| appearance altered while he prayed; robe white and glistening | bound / contain; form-bearer = Jesus | telos: the same person is seen altered, not replaced; boundedness: during prayer; trajectory: undecided; reference: participation — glory of this Jesus | LUK.9:29 |
| Moses and Elijah appear in glory and speak of his decease at Jerusalem | test; form-bearer = Jesus; law = the decease to be accomplished | telos: the coming death is named as accomplishment; boundedness: the talk is of Jerusalem; trajectory: ray (death still ahead); reference: the two talk with him and are not named as sons | LUK.9:30-31 |
| the three, heavy with sleep, wake and see his glory and the two men | test; form-bearer = the three as witnesses | telos: sight after full waking; boundedness: sleep then waking; trajectory: loop candidate; reference: his glory and the two men kept distinct | LUK.9:32 |
| Peter offers three tabernacles, not knowing what he said | transgress; form-dissolver = the equal-dwelling speech; law = the coming voice | telos: stay here by housing three figures alike; boundedness: the offer is interrupted, not granted; trajectory: closed-loop candidate (remain in three tents); reference: conflation — one tent each | LUK.9:33-34 |
| cloud overshadows; they enter afraid; voice names the Son | bound / contain; form-bearer = Jesus as beloved Son; law = "Hear Him" | telos: name one Son to be heard, interrupting the three-tent speech; boundedness: cloud and voice; trajectory: command to hear; reference: the voice names Jesus without replacing him | LUK.9:34-35 |
| voice ceases; Jesus found alone; they tell no one in those days | bound / contain; law = silence in those days | telos: the vision is not published in those days; boundedness: "in those days," Jesus alone; trajectory: episode-loop to Jesus-only; Jerusalem death remains open; reference: the two are gone | LUK.9:36 |

## Philology notes

- **Term or formula:** "decease which He was about to accomplish at Jerusalem" (LUK.9:31).
- **Root-family or textual relation:** OSB "decease"; Greek *exodos* is a common candidate behind this line.
- **Grammatical work performed:** names the coming death as an accomplishment at a place.
- **Translation gap and verification status:** lexicon not used; no Exodus-book port is claimed from the English word.

- **Term or formula:** "not knowing what he said" (LUK.9:33).
- **Root-family or textual relation:** narrator's judgment on Peter's speech.
- **Grammatical work performed:** marks the three-tabernacle offer as unknown speech, not as a granted plan.
- **Translation gap and verification status:** attested in the stored English.

## Resistance log

- **Unexpressed detail or register:** The eight-day notice and the unnamed mountain stay chronological and geographical. They are not converted into a symbolic count or a cosmic axis.
- **Counterevidence or residue:** The span never uses the word transfiguration. Glory is seen, then Jesus is found alone. The Jerusalem decease is spoken, not enacted. Peter's fear in the cloud is not interpreted beyond the text's "fearful."
- **Failed scale port:** White clothing is not ported to other white-garment texts. Sleep is not read as death. The cloud is not read as formlessness by image. A Sinai identity with EXO.24 is a juxtaposition hypothesis, not a local identity-claim.
- **What would falsify or revise the reading:** A voice that named Moses and Elijah as sons to hear; a close that left three tabernacles standing; a telling that published the vision at once.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus takes Peter, John, and James up the mountain to pray | attested | LUK.9:28 | Direct |
| While he prayed, his face was altered; robe white and glistening | attested | LUK.9:29 | Direct |
| Moses and Elijah spoke of his decease to be accomplished at Jerusalem | attested | LUK.9:30-31 | Direct |
| Peter offers three tabernacles, not knowing what he said | attested | LUK.9:33 | Direct, with narrator's judgment |
| A voice from the cloud says, This is My beloved Son. Hear Him | attested | LUK.9:35 | Direct |
| Jesus was found alone; they told no one in those days | attested | LUK.9:36 | Direct |
| Three tabernacles set the three figures on one dwelling-plane; the voice names one Son, so the offer does not stand | derived | LUK.9:33-36 | Voice interrupts the speech; close is Jesus alone |
| Glory-talk names a death at Jerusalem rather than remaining on the mountain | derived | LUK.9:31, 33 | Only stated content of the two-man speech vs Peter's "good to be here" |
| Sleep on the mountain is a death-rehearsal | speculative | LUK.9:32 | Sleep and sight only; death/rising not named here |
| White robe and cloud as cosmic form/formlessness on a heaven-earth mountain | speculative | LUK.9:29, 34 | Imagery without a second in-span relation |
