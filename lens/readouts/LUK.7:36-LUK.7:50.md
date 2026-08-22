---
schemaId: loc.lens-readout.v1
pericopeId: LUK.7:36-LUK.7:50
citation: "Luke 7:36–50"
bookCode: LUK
chapterIds: [LUK.7]
historicalArc:
  genre: "Gospel meal narrative with a two-debtor comparison and a spoken forgiveness"
  actors: "Jesus, one of the Pharisees later named Simon, a woman in the city who was a sinner, those who sat at the table with Him, a creditor and two debtors in Jesus' comparison"
  sequence: "One of the Pharisees asked Jesus to eat with him, and Jesus went to the Pharisee's house and sat down to eat; a woman in the city who was a sinner, knowing that Jesus sat at the table in the Pharisee's house, brought an alabaster flask of fragrant oil; she stood at His feet behind Him weeping, washed His feet with her tears, wiped them with the hair of her head, kissed His feet, and anointed them with the fragrant oil; the Pharisee who had invited Him spoke to himself that if this Man were a prophet He would know who and what manner of woman was touching Him, for she is a sinner; Jesus answered Simon that He had something to say to him, and Simon said, Teacher, say it; Jesus told of a creditor who had two debtors, one owing five hundred denarii and the other fifty, and when they had nothing with which to repay, the creditor freely forgave them both, then asked which of them will love him more; Simon supposed the one whom he forgave more; Jesus said he had rightly judged, turned to the woman, and asked Simon whether he saw this woman; Jesus said He entered Simon's house and received no water for His feet, no kiss, and no oil on His head, while she washed His feet with her tears, wiped them with the hair of her head, had not ceased to kiss His feet since He came in, and anointed His feet with fragrant oil; Jesus said her sins, which are many, are forgiven, for she loved much, but to whom little is forgiven, the same loves little; He said to her, Your sins are forgiven; those who sat at the table began to say to themselves, Who is this who even forgives sins; He said to the woman, Your faith has saved you, Go in peace."
  norms: "Simon's spoken standard is that a prophet would know who and what manner of woman is touching Him, for she is a sinner; the comparison's stated cause is that the debtors had nothing with which to repay, so the creditor freely forgave them both, and the question is which will love him more, which Simon answers as the one forgiven more and Jesus names a right judgment; Jesus names water for feet, a kiss, and oil on the head as what Simon did not give; He states that her sins, which are many, are forgiven, for she loved much, and that to whom little is forgiven, the same loves little; He tells her, Your sins are forgiven, then Your faith has saved you, Go in peace."
  ending: "The span closes with Jesus telling the woman that her faith has saved her and to go in peace; it does not show her leaving, does not record Simon's reply to the hospitality contrast, and does not answer those at table who ask who this is who even forgives sins."
moves:
  - id: M1
    description: "A sinner-woman, knowing Jesus sits at the Pharisee's table, brings fragrant oil and weeps at His feet, washing, wiping, kissing, and anointing them"
    operator: descend-return
    roles:
      formBearer: "Jesus, whose feet are washed, kissed, and anointed"
      formServer: "the woman, using tears, hair, and oil on His feet"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "wash His feet with her tears, wipe them with her hair, kiss them, and anoint them with fragrant oil"
      boundedness: "the Pharisee's house and His feet"
      trajectory: "ray"
      reference: "participation"
    witness: "LUK.7:37-LUK.7:38"
  - id: M2
    description: "The inviting Pharisee says to himself that if this Man were a prophet He would know the woman touching Him is a sinner"
    operator: test
    roles:
      formBearer: "Jesus as 'this Man' under a prophet-criterion"
      formServer: "none named"
      formDissolver: "the Pharisee in interior speech, withholding prophet-status if He does not know her manner"
      law: "a prophet would know who and what manner of woman this is who is touching Him, for she is a sinner"
    discriminators:
      telos: "deny that this Man is a prophet if He does not know the woman touching Him is a sinner"
      boundedness: "interior speech and the prophet-office if-clause"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.7:39"
  - id: M3
    description: "Jesus tells Simon of two debtors freely forgiven and asks which will love more; Simon answers the one forgiven more; Jesus says he has rightly judged"
    operator: test
    roles:
      formBearer: "Simon, whose judgment is asked and then named right"
      formServer: "Jesus, putting the creditor comparison as a question"
      formDissolver: "none named"
      law: "the one forgiven more will love more"
    discriminators:
      telos: "have Simon say which debtor will love the creditor more, then confirm that judgment as right"
      boundedness: "the spoken comparison and the command Tell Me, therefore, which of them will love him more"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.7:40-LUK.7:44"
  - id: M4
    description: "Jesus turns toward the woman, contrasts Simon's missing water, kiss, and head-oil with her tears, kisses, and foot-oil, and states that her many sins are forgiven for she loved much, while little forgiven loves little"
    operator: invert
    roles:
      formBearer: "the woman, whose many sins and much love Jesus names"
      formServer: "the woman as Jesus recounts her washing, kissing, and anointing"
      formDissolver: "none named"
      law: "her sins, which are many, are forgiven, for she loved much; to whom little is forgiven, the same loves little"
    discriminators:
      telos: "declare her many sins forgiven for much love and rank the one forgiven little as loving little"
      boundedness: "Simon's house and the named host-gifts of water for feet, a kiss, and oil on the head"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.7:44-LUK.7:47"
  - id: M5
    description: "Jesus tells the woman her sins are forgiven; those at table ask who even forgives sins; He tells her her faith has saved her and to go in peace"
    operator: descend-return
    roles:
      formBearer: "the woman addressed as forgiven, saved, and sent in peace"
      formServer: "Jesus speaking forgiveness, salvation, and peace to her"
      formDissolver: "none named"
      law: "Your sins are forgiven; Your faith has saved you; Go in peace"
    discriminators:
      telos: "forgive her sins, name her faith as having saved her, and send her in peace"
      boundedness: "His spoken words to her, including Go in peace"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.7:48-LUK.7:50"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows Simon answering the hospitality contrast or the table companions receiving a reply to Who is this who even forgives sins, and it never defines sinner beyond the Pharisee's label and Jesus' her sins, which are many."
  counterevidence: "Jesus says Simon has rightly judged the two-debtor question, so a reading that treats Simon only as dissolving Jesus' prophet-status has to hold that same mouth's correct ranking of who will love more."
  failedScalePort: "The five-hundred and fifty denarii comparison stays a table-side story about two persons and does not open a civic or cosmic scale for the same forgive-to-love relation."
  falsify: "The ranking-reversal would need revision if Jesus had not contrasted Simon's missing water, kiss, and head-oil with her tears, kisses, and foot-oil, or if He had accepted Simon's rule that a prophet must refuse a sinner's touch."
confidenceLedger:
  - id: c1
    claim: "One of the Pharisees asked Jesus to eat with him, and Jesus went to the Pharisee's house and sat down to eat."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:36'}]
    inference: null
  - id: c2
    claim: "A woman in the city who was a sinner, when she knew that Jesus sat at the table in the Pharisee's house, brought an alabaster flask of fragrant oil."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:37'}]
    inference: null
  - id: c3
    claim: "She stood at His feet behind Him weeping, washed His feet with her tears, wiped them with the hair of her head, kissed His feet, and anointed them with the fragrant oil."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:38'}]
    inference: null
  - id: c4
    claim: "The Pharisee who had invited Him spoke to himself that if this Man were a prophet He would know who and what manner of woman this is who is touching Him, for she is a sinner."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:39'}]
    inference: null
  - id: c5
    claim: "Jesus told of a creditor who had two debtors, one of five hundred denarii and the other fifty; when they had nothing with which to repay, he freely forgave them both, and Jesus asked which of them will love him more."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:41'}, {grade: OSB, ref: 'LUK.7:42'}]
    inference: null
  - id: c6
    claim: "Simon supposed the one whom the creditor forgave more, and Jesus said he had rightly judged."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:43'}, {grade: OSB, ref: 'LUK.7:44'}]
    inference: null
  - id: c7
    claim: "Jesus said He entered Simon's house and Simon gave Him no water for His feet, no kiss, and no oil on His head, while the woman washed His feet with her tears, wiped them with her hair, had not ceased to kiss His feet since He came in, and anointed His feet with fragrant oil."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:44'}, {grade: OSB, ref: 'LUK.7:45'}, {grade: OSB, ref: 'LUK.7:46'}]
    inference: null
  - id: c8
    claim: "Jesus said her sins, which are many, are forgiven, for she loved much; but to whom little is forgiven, the same loves little."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:47'}]
    inference: null
  - id: c9
    claim: "Jesus said to her, Your sins are forgiven."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:48'}]
    inference: null
  - id: c10
    claim: "Those who sat at the table with Him began to say to themselves, Who is this who even forgives sins?"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:49'}]
    inference: null
  - id: c11
    claim: "Jesus said to the woman, Your faith has saved you. Go in peace."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:50'}]
    inference: null
  - id: c12
    claim: "The Pharisee's ranking that a sinner's touch counts against a prophet is reversed when Jesus ranks that same woman's touching, washing, kissing, and anointing as the much love of the one forgiven much."
    rating: derived
    evidence: [{grade: OSB, ref: 'LUK.7:39'}, {grade: OSB, ref: 'LUK.7:44'}, {grade: OSB, ref: 'LUK.7:45'}, {grade: OSB, ref: 'LUK.7:46'}, {grade: OSB, ref: 'LUK.7:47'}]
    inference: "Verse 39 treats her touching as what a prophet would know and refuse, while verse 47, after the host-gift contrast, treats her acts as much love tied to many sins forgiven."
  - id: c13
    claim: "A reading that the alabaster flask, tears, and hair contain cosmic waters, or that the Pharisee's house is a higher/lower vessel, overreaches this meal's named host-gifts, denarii, sins, love, faith, and peace."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.7:37'}, {grade: OSB, ref: 'LUK.7:46'}]
    inference: "The flask, tears, and house appear only as meal-objects and places of omitted or given hospitality, with no second scale stated for them."
textDefects:
  []
projection:
  status: approved
  note: "The Pharisee's ranking that a sinner's touch counts against a prophet is reversed when Jesus ranks that same woman's touching, washing, kissing, and anointing as the much love of the one forgiven much. One of the Pharisees asked Jesus to eat with him, and Jesus went to the Pharisee's house and sat down to eat (Luke 7:36). A woman in the city who was a sinner, when she knew that Jesus sat at the table in the Pharisee's house, brought an alabaster flask of fragrant oil (Luke 7:37). Simon supposed the one whom the creditor forgave more, and Jesus said he had rightly judged (Luke 7:43–44)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
  threadIds: [invert]
  threadClaims:
    invert: [c12]
---

# Luke 7:36–50 — Symbolic Lens

**Span:** LUK.7:36–LUK.7:50  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel meal narrative with a two-debtor comparison and a spoken forgiveness

**Actors and stated stakes:** Jesus, one of the Pharisees later named Simon, a woman in the city who was a sinner, those who sat at the table with Him, a creditor and two debtors in Jesus' comparison

**Narrative or argumentative sequence:**

1. One of the Pharisees asked Jesus to eat with him, and Jesus went to the Pharisee's house and sat down to eat.
2. a woman in the city who was a sinner, knowing that Jesus sat at the table in the Pharisee's house, brought an alabaster flask of fragrant oil.
3. she stood at His feet behind Him weeping, washed His feet with her tears, wiped them with the hair of her head, kissed His feet, and anointed them with the fragrant oil.
4. the Pharisee who had invited Him spoke to himself that if this Man were a prophet He would know who and what manner of woman was touching Him, for she is a sinner.
5. Jesus answered Simon that He had something to say to him, and Simon said, Teacher, say it.
6. Jesus told of a creditor who had two debtors, one owing five hundred denarii and the other fifty, and when they had nothing with which to repay, the creditor freely forgave them both, then asked which of them will love him more.
7. Simon supposed the one whom he forgave more.
8. Jesus said he had rightly judged, turned to the woman, and asked Simon whether he saw this woman.
9. Jesus said He entered Simon's house and received no water for His feet, no kiss, and no oil on His head, while she washed His feet with her tears, wiped them with the hair of her head, had not ceased to kiss His feet since He came in, and anointed His feet with fragrant oil.
10. Jesus said her sins, which are many, are forgiven, for she loved much, but to whom little is forgiven, the same loves little.
11. He said to her, Your sins are forgiven.
12. those who sat at the table began to say to themselves, Who is this who even forgives sins.
13. He said to the woman, Your faith has saved you, Go in peace.

**Explicit norms and causes:** Simon's spoken standard is that a prophet would know who and what manner of woman is touching Him, for she is a sinner; the comparison's stated cause is that the debtors had nothing with which to repay, so the creditor freely forgave them both, and the question is which will love him more, which Simon answers as the one forgiven more and Jesus names a right judgment; Jesus names water for feet, a kiss, and oil on the head as what Simon did not give; He states that her sins, which are many, are forgiven, for she loved much, and that to whom little is forgiven, the same loves little; He tells her, Your sins are forgiven, then Your faith has saved you, Go in peace.

**Ending or unresolved state:** The span closes with Jesus telling the woman that her faith has saved her and to go in peace; it does not show her leaving, does not record Simon's reply to the hospitality contrast, and does not answer those at table who ask who this is who even forgives sins.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| A sinner-woman, knowing Jesus sits at the Pharisee's table, brings fragrant oil and weeps at His feet, washing, wiping, kissing, and anointing them | descend / return; law = none named | telos: wash His feet with her tears, wipe them with her hair, kiss them, and anoint them with fragrant oil; boundedness: the Pharisee's house and His feet; trajectory: ray; reference: participation | LUK.7:37-LUK.7:38 |
| The inviting Pharisee says to himself that if this Man were a prophet He would know the woman touching Him is a sinner | test; law = a prophet would know who and what manner of woman this is who is touching Him, for she is a sinner | telos: deny that this Man is a prophet if He does not know the woman touching Him is a sinner; boundedness: interior speech and the prophet-office if-clause; trajectory: undecided; reference: undecided | LUK.7:39 |
| Jesus tells Simon of two debtors freely forgiven and asks which will love more; Simon answers the one forgiven more; Jesus says he has rightly judged | test; law = the one forgiven more will love more | telos: have Simon say which debtor will love the creditor more, then confirm that judgment as right; boundedness: the spoken comparison and the command Tell Me, therefore, which of them will love him more; trajectory: undecided; reference: participation | LUK.7:40-LUK.7:44 |
| Jesus turns toward the woman, contrasts Simon's missing water, kiss, and head-oil with her tears, kisses, and foot-oil, and states that her many sins are forgiven for she loved much, while little forgiven loves little | invert; law = her sins, which are many, are forgiven, for she loved much; to whom little is forgiven, the same loves little | telos: declare her many sins forgiven for much love and rank the one forgiven little as loving little; boundedness: Simon's house and the named host-gifts of water for feet, a kiss, and oil on the head; trajectory: undecided; reference: participation | LUK.7:44-LUK.7:47 |
| Jesus tells the woman her sins are forgiven; those at table ask who even forgives sins; He tells her her faith has saved her and to go in peace | descend / return; law = Your sins are forgiven; Your faith has saved you; Go in peace | telos: forgive her sins, name her faith as having saved her, and send her in peace; boundedness: His spoken words to her, including Go in peace; trajectory: undecided; reference: participation | LUK.7:48-LUK.7:50 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows Simon answering the hospitality contrast or the table companions receiving a reply to Who is this who even forgives sins, and it never defines sinner beyond the Pharisee's label and Jesus' her sins, which are many.
- **Counterevidence or residue:** Jesus says Simon has rightly judged the two-debtor question, so a reading that treats Simon only as dissolving Jesus' prophet-status has to hold that same mouth's correct ranking of who will love more.
- **Failed scale port:** The five-hundred and fifty denarii comparison stays a table-side story about two persons and does not open a civic or cosmic scale for the same forgive-to-love relation.
- **What would falsify or revise the reading:** The ranking-reversal would need revision if Jesus had not contrasted Simon's missing water, kiss, and head-oil with her tears, kisses, and foot-oil, or if He had accepted Simon's rule that a prophet must refuse a sinner's touch.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| One of the Pharisees asked Jesus to eat with him, and Jesus went to the Pharisee's house and sat down to eat. | attested | LUK.7:36 | Direct |
| A woman in the city who was a sinner, when she knew that Jesus sat at the table in the Pharisee's house, brought an alabaster flask of fragrant oil. | attested | LUK.7:37 | Direct |
| She stood at His feet behind Him weeping, washed His feet with her tears, wiped them with the hair of her head, kissed His feet, and anointed them with the fragrant oil. | attested | LUK.7:38 | Direct |
| The Pharisee who had invited Him spoke to himself that if this Man were a prophet He would know who and what manner of woman this is who is touching Him, for she is a sinner. | attested | LUK.7:39 | Direct |
| Jesus told of a creditor who had two debtors, one of five hundred denarii and the other fifty; when they had nothing with which to repay, he freely forgave them both, and Jesus asked which of them will love him more. | attested | LUK.7:41, LUK.7:42 | Direct |
| Simon supposed the one whom the creditor forgave more, and Jesus said he had rightly judged. | attested | LUK.7:43, LUK.7:44 | Direct |
| Jesus said He entered Simon's house and Simon gave Him no water for His feet, no kiss, and no oil on His head, while the woman washed His feet with her tears, wiped them with her hair, had not ceased to kiss His feet since He came in, and anointed His feet with fragrant oil. | attested | LUK.7:44, LUK.7:45, LUK.7:46 | Direct |
| Jesus said her sins, which are many, are forgiven, for she loved much; but to whom little is forgiven, the same loves little. | attested | LUK.7:47 | Direct |
| Jesus said to her, Your sins are forgiven. | attested | LUK.7:48 | Direct |
| Those who sat at the table with Him began to say to themselves, Who is this who even forgives sins? | attested | LUK.7:49 | Direct |
| Jesus said to the woman, Your faith has saved you. Go in peace. | attested | LUK.7:50 | Direct |
| The Pharisee's ranking that a sinner's touch counts against a prophet is reversed when Jesus ranks that same woman's touching, washing, kissing, and anointing as the much love of the one forgiven much. | derived | LUK.7:39, LUK.7:44, LUK.7:45, LUK.7:46, LUK.7:47 | Verse 39 treats her touching as what a prophet would know and refuse, while verse 47, after the host-gift contrast, treats her acts as much love tied to many sins forgiven. |
| A reading that the alabaster flask, tears, and hair contain cosmic waters, or that the Pharisee's house is a higher/lower vessel, overreaches this meal's named host-gifts, denarii, sins, love, faith, and peace. | speculative | LUK.7:37, LUK.7:46 | The flask, tears, and house appear only as meal-objects and places of omitted or given hospitality, with no second scale stated for them. |
