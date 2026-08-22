---
schemaId: loc.lens-readout.v1
pericopeId: 1JN.2:7-1JN.2:17
citation: "1 John 2:7–17"
bookCode: 1JN
chapterIds: [1JN.2]
historicalArc:
  genre: "hortatory epistle: an old-and-new commandment, brother-love versus brother-hate, reasons for writing, and a ban on loving the world"
  actors: "the writer, the brethren, little children, fathers, young men, he who says he is in the light, he who loves his brother, he who hates his brother, Him who is from the beginning, the Father, God, the wicked one, anyone who loves the world, he who does the will of God"
  sequence: "the writer tells the brethren he writes no new commandment but an old commandment they have had from the beginning, and that this old commandment is the word they heard from the beginning; he then writes a new commandment, true in Him and in them, because the darkness is passing away and the true light is already shining; he says that the one who claims to be in the light and hates his brother is in darkness until now; the one who loves his brother abides in the light and has no cause for stumbling in him; the one who hates his brother is in darkness, walks in darkness, and does not know where he is going, because the darkness has blinded his eyes; he writes to little children because their sins are forgiven for His name's sake; he writes to fathers because they have known Him who is from the beginning, to young men because they have overcome the wicked one, and to little children because they have known the Father; he repeats that fathers have known Him who is from the beginning, and that young men are strong, have the word of God abiding in them, and have overcome the wicked one; he commands them not to love the world or the things in the world, and says that if anyone loves the world the love of the Father is not in him; he says all that is in the world — the lust of the flesh, the lust of the eyes, and the pride of life — is not of the Father but of the world; he closes that the world is passing away and the lust of it, but he who does the will of God abides forever"
  norms: "the old commandment is the word heard from the beginning; the new commandment is true in Him and in them; saying one is in the light while hating the brother leaves one in darkness; loving the brother matches abiding in the light with no cause for stumbling; do not love the world or the things in the world; love of the world means the love of the Father is not in that person; the lust of the flesh, the lust of the eyes, and the pride of life are not of the Father but of the world; doing the will of God is set against the world's passing"
  ending: "the world and the lust of it are passing away, while he who does the will of God abides forever; the span does not show whether any addressee loves the world or keeps the command, and it does not narrate the forgiving of sins or the fight with the wicked one beyond stating those as already true"
moves:
  - id: M1
    description: "identify the writing as the old commandment heard from the beginning, then call it new because darkness is passing and true light is shining"
    operator: bound-contain
    roles:
      formBearer: "the old commandment, the word they heard from the beginning"
      formServer: "none named"
      formDissolver: "none named"
      law: "the old commandment, the word which they heard from the beginning"
    discriminators:
      telos: "keep the writing as the word they have had from the beginning, while it is also true as a new commandment in Him and in them"
      boundedness: "from the beginning, and the word they heard from the beginning"
      trajectory: "undecided"
      reference: "the new commandment is true in Him and in you, sharing that truth without collapsing Him and them"
    witness: "1JN.2:7-1JN.2:8"
  - id: M2
    description: "measure a claim to be in the light against hatred or love of the brother"
    operator: test
    roles:
      formBearer: "he who says he is in the light"
      formServer: "he who loves his brother"
      formDissolver: "the darkness that has blinded the hater's eyes"
      law: "he who loves his brother abides in the light"
    discriminators:
      telos: "love of the brother serves abiding in the light with no cause for stumbling; hate of the brother leaves the claimer in darkness and blinded"
      boundedness: "in the light versus in darkness, and until now for the one who hates"
      trajectory: "undecided"
      reference: "brother-love abides in the light; saying one is in the light while hating does not place him in the light"
    witness: "1JN.2:9-1JN.2:11"
  - id: M3
    description: "address little children, fathers, and young men with already-given forgiveness, knowledge, strength, the word abiding, and victory over the wicked one"
    operator: bound-contain
    roles:
      formBearer: "the little children, fathers, and young men addressed"
      formServer: "none named"
      formDissolver: "the wicked one"
      law: "His name; the word of God that abides in the young men; Him who is from the beginning"
    discriminators:
      telos: "the writing rests on sins forgiven for His name's sake, knowledge of Him and of the Father, and overcoming the wicked one"
      boundedness: "for His name's sake, and the word of God abiding in the young men"
      trajectory: "undecided"
      reference: "they have known Him and the Father, and the word of God abides in the young men, without the text equating them with Him or with the word"
    witness: "1JN.2:12-1JN.2:14"
  - id: M4
    description: "forbid loving the world and its things, name world-lusts as not of the Father, and set the world's passing against the one who does God's will abiding forever"
    operator: bound-contain
    roles:
      formBearer: "anyone who loves the world, whose having the love of the Father is at issue"
      formServer: "he who does the will of God"
      formDissolver: "the world and the lust of it"
      law: "do not love the world or the things in the world; the will of God; the love of the Father"
    discriminators:
      telos: "keep the love of the Father and the doing of God's will; love of the world means the love of the Father is not in him, and the world with its lust is passing away"
      boundedness: "the command not to love the world; of the Father versus of the world"
      trajectory: "undecided"
      reference: "the lust of the flesh, the lust of the eyes, and the pride of life are of the world and not of the Father"
    witness: "1JN.2:15-1JN.2:17"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The address to little children, fathers, and young men, and the phrase from the beginning, stay in a pastoral and origin-time register that the operators do not turn into a descent or a ranked cosmic scale."
  counterevidence: "The writer both denies that the commandment is new and immediately calls it new, and darkness is already passing while the one who hates remains in darkness until now, so a single sealed bound does not cover the span."
  failedScalePort: "The passing of darkness with true light already shining does not get stated as the same relation as a person's walking in darkness or abiding in the light."
  falsify: "A distinction of new command-content from the word heard from the beginning, or a case in this span where love of the world still held the love of the Father, would revise the one-word identity and the world-exclusion."
confidenceLedger:
  - id: c1
    claim: "The writer writes no new commandment but an old commandment which they have had from the beginning, and that old commandment is the word which they heard from the beginning."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:7'}]
    inference: null
  - id: c2
    claim: "A new commandment is written, which is true in Him and in them, because the darkness is passing away and the true light is already shining."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:8'}]
    inference: null
  - id: c3
    claim: "He who says he is in the light, and hates his brother, is in darkness until now."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:9'}]
    inference: null
  - id: c4
    claim: "He who loves his brother abides in the light, and there is no cause for stumbling in him."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:10'}]
    inference: null
  - id: c5
    claim: "He who hates his brother is in darkness and walks in darkness, and does not know where he is going, because the darkness has blinded his eyes."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:11'}]
    inference: null
  - id: c6
    claim: "Little children's sins are forgiven them for His name's sake."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:12'}]
    inference: null
  - id: c7
    claim: "Fathers have known Him who is from the beginning; young men have overcome the wicked one; little children have known the Father."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:13'}]
    inference: null
  - id: c8
    claim: "Young men are strong, the word of God abides in them, and they have overcome the wicked one."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:14'}]
    inference: null
  - id: c9
    claim: "The writer commands them not to love the world or the things in the world, and says that if anyone loves the world, the love of the Father is not in him."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:15'}]
    inference: null
  - id: c10
    claim: "All that is in the world — the lust of the flesh, the lust of the eyes, and the pride of life — is not of the Father but is of the world."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:16'}]
    inference: null
  - id: c11
    claim: "The world is passing away, and the lust of it; but he who does the will of God abides forever."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.2:17'}]
    inference: null
textDefects:
  - ref: 1JN.2:16
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "The writer writes no new commandment but an old commandment which they have had from the beginning, and that old commandment is the word which they heard from the beginning (1 John 2:7). A new commandment is written, which is true in Him and in them, because the darkness is passing away and the true light is already shining (1 John 2:8). He who says he is in the light, and hates his brother, is in darkness until now (1 John 2:9). He who loves his brother abides in the light, and there is no cause for stumbling in him (1 John 2:10)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11]
  threadIds: []
  threadClaims: {}
---

# 1 John 2:7–17 — Symbolic Lens

**Span:** 1JN.2:7–1JN.2:17  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** hortatory epistle: an old-and-new commandment, brother-love versus brother-hate, reasons for writing, and a ban on loving the world

**Actors and stated stakes:** the writer, the brethren, little children, fathers, young men, he who says he is in the light, he who loves his brother, he who hates his brother, Him who is from the beginning, the Father, God, the wicked one, anyone who loves the world, he who does the will of God

**Narrative or argumentative sequence:**

1. the writer tells the brethren he writes no new commandment but an old commandment they have had from the beginning, and that this old commandment is the word they heard from the beginning.
2. he then writes a new commandment, true in Him and in them, because the darkness is passing away and the true light is already shining.
3. he says that the one who claims to be in the light and hates his brother is in darkness until now.
4. the one who loves his brother abides in the light and has no cause for stumbling in him.
5. the one who hates his brother is in darkness, walks in darkness, and does not know where he is going, because the darkness has blinded his eyes.
6. he writes to little children because their sins are forgiven for His name's sake.
7. he writes to fathers because they have known Him who is from the beginning, to young men because they have overcome the wicked one, and to little children because they have known the Father.
8. he repeats that fathers have known Him who is from the beginning, and that young men are strong, have the word of God abiding in them, and have overcome the wicked one.
9. he commands them not to love the world or the things in the world, and says that if anyone loves the world the love of the Father is not in him.
10. he says all that is in the world — the lust of the flesh, the lust of the eyes, and the pride of life — is not of the Father but of the world.
11. he closes that the world is passing away and the lust of it, but he who does the will of God abides forever.

**Explicit norms and causes:** the old commandment is the word heard from the beginning; the new commandment is true in Him and in them; saying one is in the light while hating the brother leaves one in darkness; loving the brother matches abiding in the light with no cause for stumbling; do not love the world or the things in the world; love of the world means the love of the Father is not in that person; the lust of the flesh, the lust of the eyes, and the pride of life are not of the Father but of the world; doing the will of God is set against the world's passing

**Ending or unresolved state:** the world and the lust of it are passing away, while he who does the will of God abides forever; the span does not show whether any addressee loves the world or keeps the command, and it does not narrate the forgiving of sins or the fight with the wicked one beyond stating those as already true

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| identify the writing as the old commandment heard from the beginning, then call it new because darkness is passing and true light is shining | bound / contain; law = the old commandment, the word which they heard from the beginning | telos: keep the writing as the word they have had from the beginning, while it is also true as a new commandment in Him and in them; boundedness: from the beginning, and the word they heard from the beginning; trajectory: undecided; reference: the new commandment is true in Him and in you, sharing that truth without collapsing Him and them | 1JN.2:7-1JN.2:8 |
| measure a claim to be in the light against hatred or love of the brother | test; law = he who loves his brother abides in the light | telos: love of the brother serves abiding in the light with no cause for stumbling; hate of the brother leaves the claimer in darkness and blinded; boundedness: in the light versus in darkness, and until now for the one who hates; trajectory: undecided; reference: brother-love abides in the light; saying one is in the light while hating does not place him in the light | 1JN.2:9-1JN.2:11 |
| address little children, fathers, and young men with already-given forgiveness, knowledge, strength, the word abiding, and victory over the wicked one | bound / contain; law = His name; the word of God that abides in the young men; Him who is from the beginning | telos: the writing rests on sins forgiven for His name's sake, knowledge of Him and of the Father, and overcoming the wicked one; boundedness: for His name's sake, and the word of God abiding in the young men; trajectory: undecided; reference: they have known Him and the Father, and the word of God abides in the young men, without the text equating them with Him or with the word | 1JN.2:12-1JN.2:14 |
| forbid loving the world and its things, name world-lusts as not of the Father, and set the world's passing against the one who does God's will abiding forever | bound / contain; law = do not love the world or the things in the world; the will of God; the love of the Father | telos: keep the love of the Father and the doing of God's will; love of the world means the love of the Father is not in him, and the world with its lust is passing away; boundedness: the command not to love the world; of the Father versus of the world; trajectory: undecided; reference: the lust of the flesh, the lust of the eyes, and the pride of life are of the world and not of the Father | 1JN.2:15-1JN.2:17 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The address to little children, fathers, and young men, and the phrase from the beginning, stay in a pastoral and origin-time register that the operators do not turn into a descent or a ranked cosmic scale.
- **Counterevidence or residue:** The writer both denies that the commandment is new and immediately calls it new, and darkness is already passing while the one who hates remains in darkness until now, so a single sealed bound does not cover the span.
- **Failed scale port:** The passing of darkness with true light already shining does not get stated as the same relation as a person's walking in darkness or abiding in the light.
- **What would falsify or revise the reading:** A distinction of new command-content from the word heard from the beginning, or a case in this span where love of the world still held the love of the Father, would revise the one-word identity and the world-exclusion.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The writer writes no new commandment but an old commandment which they have had from the beginning, and that old commandment is the word which they heard from the beginning. | attested | 1JN.2:7 | Direct |
| A new commandment is written, which is true in Him and in them, because the darkness is passing away and the true light is already shining. | attested | 1JN.2:8 | Direct |
| He who says he is in the light, and hates his brother, is in darkness until now. | attested | 1JN.2:9 | Direct |
| He who loves his brother abides in the light, and there is no cause for stumbling in him. | attested | 1JN.2:10 | Direct |
| He who hates his brother is in darkness and walks in darkness, and does not know where he is going, because the darkness has blinded his eyes. | attested | 1JN.2:11 | Direct |
| Little children's sins are forgiven them for His name's sake. | attested | 1JN.2:12 | Direct |
| Fathers have known Him who is from the beginning; young men have overcome the wicked one; little children have known the Father. | attested | 1JN.2:13 | Direct |
| Young men are strong, the word of God abides in them, and they have overcome the wicked one. | attested | 1JN.2:14 | Direct |
| The writer commands them not to love the world or the things in the world, and says that if anyone loves the world, the love of the Father is not in him. | attested | 1JN.2:15 | Direct |
| All that is in the world — the lust of the flesh, the lust of the eyes, and the pride of life — is not of the Father but is of the world. | attested | 1JN.2:16 | Direct |
| The world is passing away, and the lust of it; but he who does the will of God abides forever. | attested | 1JN.2:17 | Direct |
