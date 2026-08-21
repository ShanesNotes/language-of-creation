---
schemaId: loc.lens-readout.v1
pericopeId: MAT.17:1-MAT.17:9
citation: Matthew 17:1–9
bookCode: MAT
chapterIds: [MAT.17]
historicalArc:
  genre: synoptic narrative; Transfiguration episode, including the descent
  actors: Jesus; Peter, James, and John his brother; Moses and Elijah; a voice from the cloud
  sequence: after six days Jesus leads the three up a high mountain by themselves; he is transfigured; Moses and Elijah appear talking with him; Peter offers three tabernacles if Jesus wishes; a bright cloud and a voice interrupt; the disciples fall afraid; Jesus touches them and says arise; they see Jesus only; coming down, he commands them to tell the vision to no one until the Son of Man is risen from the dead
  norms: the voice names the Son and commands that he be heard; the vision is not to be told until the rising
  ending: they come down the mountain under a command of silence until the Son of Man is risen; the rising is future
moves:
  - id: M1
    description: after six days, lead Peter, James, and John up a high mountain by themselves
    operator: bound-contain
    roles:
      formBearer: Jesus
      formServer: none named
      formDissolver: none named
      law: the mountain, the three, "by themselves"
    discriminators:
      telos: take the three apart
      boundedness: six-day notice; high mountain; by themselves
      trajectory: undecided
      reference: they go with him and remain the three
    witness: MAT.17:1
  - id: M2
    description: he is transfigured before them; face like the sun; clothes white as the light
    operator: bound-contain
    roles:
      formBearer: Jesus
      formServer: none named
      formDissolver: none named
      law: the transfiguration is "before them"
    discriminators:
      telos: the same person is transfigured, not replaced
      boundedness: before the three, on the mountain
      trajectory: undecided
      reference: participation — his face, his clothes
    witness: MAT.17:2
  - id: M3
    description: Moses and Elijah appear talking with him
    operator: test
    roles:
      formBearer: Jesus
      formServer: Moses and Elijah as speakers with him
      formDissolver: none named
      law: none stated for the content of the talk (unlike Luke, this span does not name the talk's subject)
    discriminators:
      telos: undecided — talk is stated, content is not
      boundedness: they appear to them, talking with him
      trajectory: undecided
      reference: two men with him, not named as sons
    witness: MAT.17:3
  - id: M4
    description: Peter offers three tabernacles if Jesus wishes
    operator: transgress
    roles:
      formBearer: Jesus as the one the voice will name
      formServer: none named
      formDissolver: the equal-dwelling offer
      law: the coming voice
    discriminators:
      telos: stay here ("it is good for us to be here") by housing three figures alike, if Jesus wishes
      boundedness: conditional on "if You wish"; not granted
      trajectory: closed-loop candidate — remain in three tents
      reference: conflation — one tabernacle each
    witness: MAT.17:4
  - id: M5
    description: while Peter is still speaking, a bright cloud overshadows them; a voice names the Son
    operator: bound-contain
    roles:
      formBearer: Jesus as beloved Son
      formServer: the voice from the cloud
      formDissolver: none named
      law: "This is My beloved Son, in whom I am well pleased. Hear Him"
    discriminators:
      telos: name one Son to be heard, interrupting the three-tabernacle speech
      boundedness: the bright cloud; the voice from the cloud
      trajectory: command to hear
      reference: participation — the voice names Jesus
    witness: MAT.17:5
  - id: M6
    description: the disciples fall on their faces afraid; Jesus touches them and says arise, do not be afraid; they see Jesus only
    operator: descend-return
    roles:
      formBearer: the three disciples
      formServer: Jesus, who comes, touches, and speaks
      formDissolver: none named
      law: "Arise, and do not be afraid"
    discriminators:
      telos: raise them from fear; restore sight to Jesus only
      boundedness: his coming, touch, and word
      trajectory: loop — fall, then arise; Moses and Elijah gone
      reference: they see no one but Jesus only
    witness: MAT.17:6-8
  - id: M7
    description: coming down the mountain, command to tell the vision to no one until the Son of Man is risen from the dead
    operator: bound-contain
    roles:
      formBearer: the vision
      formServer: the three, by not telling yet
      formDissolver: none named
      law: silence until the Son of Man is risen from the dead
    discriminators:
      telos: bind the telling of the vision to the rising
      boundedness: the command; the until-clause
      trajectory: the episode returns down the mountain; the rising remains future (ray)
      reference: the vision is not self-publishing
    witness: MAT.17:9
philology:
  - term: transfigured
    rootFamily: MAT.17:2 "He was transfigured before them"
    grammaticalWork: names the change as happening before the three
    translationGap: Greek metamorphoo not checked; English is sufficient for the event-claim
    status: attested as event-word
  - term: stored MAT.17:5 interpolation
    rootFamily: the app verse opens with a study sentence naming the Trinity, then the narrative of cloud and voice
    grammaticalWork: the interpolation is not Jesus' speech and is not used as a move
    translationGap: the stored text mixes study prose into the verse
    status: logged; not used as witness for a Trinity claim
scalePorts:
  - relation: mountain + cloud + a word from above, then descent
    otherScale: EXO.24:12-18 (ascent without return); LUK.9:28-36 (no explicit descent in-span)
    status: juxtaposition hypothesis; Matthew alone in this set narrates the coming-down and the until-rising bound
resistanceLog:
  unexpressed: The six-day notice stays chronological. The stored MAT.17:5 study interpolation naming the Trinity is not treated as a narrative act. Moses and Elijah's talk has no stated subject in this span (unlike Luke).
  counterevidence: Peter conditions the tents on "if You wish"; the text never says Jesus wished it. Fear and falling are answered by touch and "arise," not by remaining in the cloud.
  failedScalePort: Sun-face and white-as-light are not ported to other light texts. The interpolation's Trinity sentence is not ported as a discriminator. Descend-return is granted only for the disciples' fall/arise and the coming-down, not as Jesus dying and rising in this span.
  falsify: A command to publish the vision at once, or a close that left Moses and Elijah standing with Jesus, or a voice that named three sons, would revise the reading.
confidenceLedger:
  - id: c1
    claim: After six days Jesus took Peter, James, and John his brother up a high mountain by themselves.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.17:1}]
    inference: null
  - id: c2
    claim: He was transfigured before them; his face shone like the sun, and his clothes became as white as the light.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.17:2}]
    inference: null
  - id: c3
    claim: Moses and Elijah appeared to them, talking with him.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.17:3}]
    inference: null
  - id: c4
    claim: Peter offers three tabernacles, one each for Jesus, Moses, and Elijah, if Jesus wishes.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.17:4}]
    inference: null
  - id: c5
    claim: A voice from the cloud says, This is My beloved Son, in whom I am well pleased. Hear Him.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.17:5}]
    inference: null
  - id: c6
    claim: The disciples fell on their faces afraid; Jesus touched them and said, Arise, and do not be afraid; they saw no one but Jesus only.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.17:6}, {grade: OSB, ref: MAT.17:7}, {grade: OSB, ref: MAT.17:8}]
    inference: null
  - id: c7
    claim: Coming down from the mountain, Jesus commanded them to tell the vision to no one until the Son of Man is risen from the dead.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.17:9}]
    inference: null
  - id: c8
    claim: Peter's three tabernacles set Jesus, Moses, and Elijah on one plane of dwelling; the voice then names only the Son to be heard, so the equal-dwelling offer does not stand.
    rating: derived
    evidence: [{grade: OSB, ref: MAT.17:4}, {grade: OSB, ref: MAT.17:5}, {grade: OSB, ref: MAT.17:8}]
    inference: The voice interrupts while Peter is still speaking; the next sight is Jesus only.
  - id: c9
    claim: The telling of the vision is bound to a future rising of the Son of Man; the vision is not self-publishing.
    rating: derived
    evidence: [{grade: OSB, ref: MAT.17:9}]
    inference: The until-clause names the condition on which telling is later permitted.
  - id: c10
    claim: The stored study sentence in MAT.17:5 that the Holy Trinity is manifest is a narrative move of the gospel.
    rating: speculative
    evidence: [{grade: OSB, ref: MAT.17:5}]
    inference: The clause sits in the app verse as interpolation before the cloud-and-voice narrative; it is not used as a claim.
projection:
  status: approved
  note: "After six days Jesus takes Peter, James, and John up a mountain by themselves and is transfigured (Matthew 17:1–2). Moses and Elijah appear, talking with him (Matthew 17:3). Peter offers three tabernacles if Jesus wishes (Matthew 17:4). A voice from a bright cloud names Jesus the beloved Son and commands that he be heard (Matthew 17:5). The disciples fall afraid; Jesus touches them and says arise; they see Jesus only (Matthew 17:6–8). Coming down, he commands them to tell the vision to no one until the Son of Man is risen from the dead (Matthew 17:9). The three-tabernacle offer does not stand."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: [bound-contain, transgress, descend-return]
---

# Matthew 17:1–9 — Symbolic Lens

**Span:** MAT.17:1–MAT.17:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Synoptic narrative. After six days Jesus takes three disciples up a high mountain; he is transfigured; Moses and Elijah appear; a voice from a cloud speaks; the disciples fall and are raised; they come down under a command not to tell the vision until the Son of Man is risen.

**Actors and stated stakes:**
- **Jesus** — leads the three up; is transfigured; is addressed by the voice; touches the disciples; leads them down; commands silence until the rising.
- **Peter, James, and John his brother** — taken up by themselves; see the transfiguration; Peter speaks; they fall afraid; they see Jesus only; they receive the silence-command.
- **Moses and Elijah** — appear talking with him; are gone when the disciples lift their eyes.
- **A voice from the cloud** — "This is My beloved Son, in whom I am well pleased. Hear Him!"

**Narrative or argumentative sequence:**

1. After six days Jesus took Peter, James, and John his brother and led them up on a high mountain by themselves (17:1).
2. He was transfigured before them; his face shone like the sun, and his clothes became as white as the light (17:2).
3. Moses and Elijah appeared to them, talking with him (17:3). The subject of the talk is not stated in this span.
4. Peter said it was good to be here; if Jesus wishes, let us make three tabernacles, one for Jesus, one for Moses, and one for Elijah (17:4).
5. Stored MAT.17:5 in the app text opens with a study interpolation naming the Trinity, then the narrative: while Peter was still speaking, a bright cloud overshadowed them, and a voice from the cloud said, "This is My beloved Son, in whom I am well pleased. Hear Him!" The interpolation is not treated as Jesus' speech or as a narrative act.
6. When the disciples heard it, they fell on their faces and were greatly afraid (17:6).
7. Jesus came and touched them and said, "Arise, and do not be afraid" (17:7).
8. When they had lifted up their eyes, they saw no one but Jesus only (17:8).
9. As they came down from the mountain, Jesus commanded them, "Tell the vision to no one until the Son of Man is risen from the dead" (17:9).

**Explicit norms and causes:**
- The taking-up is "by themselves" (17:1).
- Peter's tents are offered "if You wish" (17:4); the wish is never granted in the span.
- The voice commands that the Son be heard (17:5).
- Telling is forbidden until the Son of Man is risen from the dead (17:9).

**Ending or unresolved state:** They are on the way down. The vision is not to be told yet. The rising named in 17:9 is future.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| after six days, lead the three up a high mountain by themselves | bound / contain; law = mountain, three, by themselves | telos: take them apart; boundedness: six-day notice, high mountain, by themselves; trajectory: undecided; reference: they remain the three | MAT.17:1 |
| transfigured before them; face like the sun; clothes white as the light | bound / contain; form-bearer = Jesus | telos: the same person is transfigured, not replaced; boundedness: before them, on the mountain; trajectory: undecided; reference: his face, his clothes | MAT.17:2 |
| Moses and Elijah appear talking with him | test; content of talk unstated | telos: undecided (talk named, subject not); boundedness: they appear to them; trajectory: undecided; reference: two with him, not named as sons | MAT.17:3 |
| Peter offers three tabernacles if Jesus wishes | transgress; form-dissolver = the equal-dwelling offer | telos: stay here by housing three figures alike; boundedness: "if You wish," not granted; trajectory: closed-loop candidate; reference: conflation — one tent each | MAT.17:4 |
| bright cloud; voice names the Son while Peter is still speaking | bound / contain; law = Hear Him | telos: name one Son to be heard, interrupting the speech; boundedness: cloud and voice; trajectory: command to hear; reference: the voice names Jesus | MAT.17:5 |
| disciples fall afraid; Jesus touches and says arise; they see Jesus only | descend / return; form-bearer = the three; form-server = Jesus by touch and word | telos: raise them from fear; boundedness: his coming, touch, and word; trajectory: loop (fall then arise); reference: no one but Jesus only | MAT.17:6-8 |
| coming down, tell the vision to no one until the Son of Man is risen | bound / contain; law = silence until the rising | telos: bind telling to the rising; boundedness: the until-clause; trajectory: down the mountain now; rising still future; reference: the vision is not self-publishing | MAT.17:9 |

## Philology notes

- **Term or formula:** "He was transfigured before them" (MAT.17:2).
- **Root-family or textual relation:** event-word for the change before the three.
- **Grammatical work performed:** locates the change as public to the three, not as a replacement of the person.
- **Translation gap and verification status:** Greek not checked; English suffices for the event-claim.

- **Term or formula:** stored MAT.17:5 interpolation naming the Trinity before the cloud-and-voice narrative.
- **Root-family or textual relation:** study prose mixed into the app verse.
- **Grammatical work performed:** none in the gospel move; logged so it is not used as a witness for a Trinity claim.
- **Translation gap and verification status:** text-family issue in the stored English, not a source-language etymology.

## Resistance log

- **Unexpressed detail or register:** Six days stay chronological. Moses and Elijah's talk has no stated subject here (Luke names a decease; this span does not). The Trinity interpolation is unexpressed as narrative.
- **Counterevidence or residue:** "If You wish" is never answered with a yes. Fear is answered by touch and "arise," not by remaining in the cloud. This span does not mention prayer or sleep (unlike Luke).
- **Failed scale port:** Sun and white-as-light are not ported to other light texts. Descend-return is not read as Jesus' death and rising inside this unit; 17:9 names that rising as still future. The interpolation is not a discriminator.
- **What would falsify or revise the reading:** A command to publish the vision at once; a close that left Moses and Elijah standing with Jesus; a voice that named three sons.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| After six days he took Peter, James, and John up a high mountain by themselves | attested | MAT.17:1 | Direct |
| He was transfigured; face like the sun; clothes white as the light | attested | MAT.17:2 | Direct |
| Moses and Elijah appeared, talking with him | attested | MAT.17:3 | Direct; subject unstated |
| Peter offers three tabernacles if Jesus wishes | attested | MAT.17:4 | Direct |
| A voice from the cloud names the beloved Son and says Hear Him | attested | MAT.17:5 | Narrative kernel of the stored verse |
| They fell afraid; he touched them, said arise; they saw Jesus only | attested | MAT.17:6-8 | Direct |
| Coming down, tell no one until the Son of Man is risen from the dead | attested | MAT.17:9 | Direct |
| Three tabernacles set three figures on one dwelling-plane; the voice names one Son, so the offer does not stand | derived | MAT.17:4-5, 8 | Interrupted speech; next sight is Jesus only |
| Telling of the vision is bound to a future rising | derived | MAT.17:9 | Until-clause |
| The stored Trinity sentence in MAT.17:5 is a gospel move | speculative | MAT.17:5 | Interpolation; capped out |
