---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.14:26-1CO.14:40
citation: "1 Corinthians 14:26–40"
bookCode: 1CO
chapterIds: [1CO.14]
historicalArc:
  genre: "Apostolic letter instruction on how a church gathering is to handle gifts and speech."
  actors: "Paul, the brethren, those who speak in a tongue, the interpreter, prophets, another who sits by, the others who judge, women, husbands, God, the churches of the saints, the Lord"
  sequence: "Paul asks how it is then among the brethren and names what each has when they come together — a psalm, a teaching, a tongue, a revelation, an interpretation — and commands that all things be done for edification; he limits tongue-speaking to two or at most three, each in turn, with one interpreter; if there is no interpreter, the speaker is to keep silent in church and speak to himself and to God; two or three prophets may speak and the others are to judge; if anything is revealed to another who sits by, the first is to keep silent; they can all prophesy one by one so that all may learn and all may be encouraged; the spirits of the prophets are subject to the prophets; God is not the author of confusion but of peace, as in all the churches of the saints; women are to keep silent in the churches, are not permitted to speak, and are to be submissive as the law also says; if they want to learn something, they are to ask their own husbands at home, for it is shameful for women to speak in church; Paul asks whether the word of God came originally from them or reached them only; anyone who thinks himself a prophet or spiritual is to acknowledge that the things Paul writes are the commandments of the Lord; if anyone is ignorant, let him be ignorant; therefore they are to desire earnestly to prophesy and not forbid speaking with tongues; all things are to be done decently and in order."
  norms: "All things be done for edification; tongues two or at most three, each in turn, with one interpreter; without an interpreter, silent in church and speaking to himself and to God; two or three prophets speak and the others judge; if another sitting by is revealed to, the first keeps silent; all may prophesy one by one that all may learn and be encouraged; the spirits of the prophets are subject to the prophets; God is not the author of confusion but of peace, as in all the churches of the saints; women keep silent in the churches, are not permitted to speak, and are to be submissive as the law also says; if they want to learn, they ask their own husbands at home; it is shameful for women to speak in church; the things Paul writes are the commandments of the Lord; desire earnestly to prophesy; do not forbid to speak with tongues; all things decently and in order."
  ending: "The span closes by commanding that all things be done decently and in order; it does not show a meeting taking place, whether Corinth obeys, or the wording of the law cited for women's silence."
moves:
  - id: M1
    description: "Direct every contribution brought to the gathering toward edification"
    operator: bound-contain
    roles:
      formBearer: "the brethren whenever they come together"
      formServer: "none named"
      formDissolver: "none named"
      law: "Let all things be done for edification"
    discriminators:
      telos: "all things done for edification"
      boundedness: "the coming-together; edification as the named purpose"
      trajectory: "undecided"
      reference: "participation: each has a distinct psalm, teaching, tongue, revelation, or interpretation under one end"
    witness: "1CO.14:26"
  - id: M2
    description: "Cap and sequence tongues and prophecy, requiring interpretation or judgment, and silence the speaker when those fail"
    operator: bound-contain
    roles:
      formBearer: "speech in church"
      formServer: "the interpreter; the others who judge"
      formDissolver: "none named"
      law: "two or at most three, each in turn, with one interpreter; two or three prophets, the others judge; silence if no interpreter or if another is revealed to"
    discriminators:
      telos: "interpretation in church; all may learn and all may be encouraged"
      boundedness: "numeric caps; turn-taking; one interpreter; others' judgment; church versus speaking to himself and to God"
      trajectory: "undecided"
      reference: "participation: tongue and prophecy remain, but church speech requires interpretation or judgment rather than standing in for them"
    witness: "1CO.14:27-1CO.14:31"
  - id: M3
    description: "Subject the prophets' spirits to the prophets because God authors peace, not confusion"
    operator: bound-contain
    roles:
      formBearer: "the prophets"
      formServer: "none named"
      formDissolver: "none named"
      law: "the spirits of the prophets are subject to the prophets; God is not the author of confusion but of peace"
    discriminators:
      telos: "peace rather than confusion, as in all the churches of the saints"
      boundedness: "spirits subject to the prophets; the churches of the saints as the shared pattern"
      trajectory: "undecided"
      reference: "participation: the spirits remain the prophets' while subject to them; God is named as author of peace, not of confusion"
    witness: "1CO.14:32-1CO.14:33"
  - id: M4
    description: "Command women to keep silent in the churches and to ask their husbands at home"
    operator: bound-contain
    roles:
      formBearer: "the churches"
      formServer: "none named"
      formDissolver: "none named"
      law: "women are not permitted to speak; they are to be submissive, as the law also says; it is shameful for women to speak in church"
    discriminators:
      telos: "submissiveness as the law also says; learning asked of their own husbands at home rather than speech called shameful in church"
      boundedness: "the churches versus home; an unnamed law; shame named as the church standard"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.14:34-1CO.14:35"
  - id: M5
    description: "Question whether the word originated from them and require self-styled prophets to acknowledge the writings as the Lord's commandments"
    operator: test
    roles:
      formBearer: "anyone who thinks himself to be a prophet or spiritual"
      formServer: "none named"
      formDissolver: "none named"
      law: "the things which I write to you are the commandments of the Lord"
    discriminators:
      telos: "acknowledgment that the written things are the Lord's commandments; otherwise let the ignorant be ignorant"
      boundedness: "the Lord's commandments as Paul writes them; the word of God not originating from them or reaching them only"
      trajectory: "undecided"
      reference: "participation: the writings are to be acknowledged as the Lord's commandments, not as a word that came originally from Corinth"
    witness: "1CO.14:36-1CO.14:38"
  - id: M6
    description: "Tell the brethren to desire prophecy, not forbid tongues, and do all decently and in order"
    operator: bound-contain
    roles:
      formBearer: "the brethren"
      formServer: "none named"
      formDissolver: "none named"
      law: "desire earnestly to prophesy; do not forbid to speak with tongues; let all things be done decently and in order"
    discriminators:
      telos: "prophecy earnestly desired; tongues not forbidden; all things done decently and in order"
      boundedness: "decency and order as the standing limit on permitted gifts"
      trajectory: "undecided"
      reference: "participation: prophecy and tongues remain distinct gifts kept under one demand of decency and order"
    witness: "1CO.14:39-1CO.14:40"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span cites the law for women's silence without quoting which command it means, and it never shows a gathering carrying these rules out."
  counterevidence: "The close still commands the brethren to desire prophecy and not to forbid tongues, which resists reading the silences as a ban on those gifts."
  failedScalePort: "Church versus home and church versus speaking to himself and to God stay changes of place and do not display the same relation at a second scale."
  falsify: "A sentence in this span that made uninterpreted tongues, simultaneous prophecy, or originating the word at Corinth the assembly's stated aim would revise the containing reading."
confidenceLedger:
  - id: c1
    claim: "Whenever they come together, each has a psalm, a teaching, a tongue, a revelation, or an interpretation, and all things are to be done for edification."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:26'}]
    inference: null
  - id: c2
    claim: "If anyone speaks in a tongue, there are to be two or at most three, each in turn, with one interpreter; if there is no interpreter, he is to keep silent in church and speak to himself and to God."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:27'}, {grade: OSB, ref: '1CO.14:28'}]
    inference: null
  - id: c3
    claim: "Two or three prophets may speak and the others judge; if anything is revealed to another who sits by, the first keeps silent; they can all prophesy one by one so that all may learn and all may be encouraged."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:29'}, {grade: OSB, ref: '1CO.14:30'}, {grade: OSB, ref: '1CO.14:31'}]
    inference: null
  - id: c4
    claim: "The spirits of the prophets are subject to the prophets, for God is not the author of confusion but of peace, as in all the churches of the saints."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:32'}, {grade: OSB, ref: '1CO.14:33'}]
    inference: null
  - id: c5
    claim: "Women are to keep silent in the churches, are not permitted to speak, and are to be submissive as the law also says; if they want to learn something, they are to ask their own husbands at home, for it is shameful for women to speak in church."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:34'}, {grade: OSB, ref: '1CO.14:35'}]
    inference: null
  - id: c6
    claim: "Paul asks whether the word of God came originally from them or reached them only; anyone who thinks himself a prophet or spiritual is to acknowledge that the things written to them are the commandments of the Lord; if anyone is ignorant, let him be ignorant."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:36'}, {grade: OSB, ref: '1CO.14:37'}, {grade: OSB, ref: '1CO.14:38'}]
    inference: null
  - id: c7
    claim: "The brethren are to desire earnestly to prophesy and not forbid speaking with tongues, and all things are to be done decently and in order."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:39'}, {grade: OSB, ref: '1CO.14:40'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "If anyone speaks in a tongue, there are to be two or at most three, each in turn, with one interpreter; if there is no interpreter, he is to keep silent in church and speak to himself and to God (1 Corinthians 14:27–28). The spirits of the prophets are subject to the prophets, for God is not the author of confusion but of peace, as in all the churches of the saints (1 Corinthians 14:32–33). The brethren are to desire earnestly to prophesy and not forbid speaking with tongues, and all things are to be done decently and in order (1 Corinthians 14:39–40)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 14:26–40 — Symbolic Lens

**Span:** 1CO.14:26–1CO.14:40  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic letter instruction on how a church gathering is to handle gifts and speech.

**Actors and stated stakes:** Paul, the brethren, those who speak in a tongue, the interpreter, prophets, another who sits by, the others who judge, women, husbands, God, the churches of the saints, the Lord

**Narrative or argumentative sequence:**

1. Paul asks how it is then among the brethren and names what each has when they come together — a psalm, a teaching, a tongue, a revelation, an interpretation — and commands that all things be done for edification.
2. he limits tongue-speaking to two or at most three, each in turn, with one interpreter.
3. if there is no interpreter, the speaker is to keep silent in church and speak to himself and to God.
4. two or three prophets may speak and the others are to judge.
5. if anything is revealed to another who sits by, the first is to keep silent.
6. they can all prophesy one by one so that all may learn and all may be encouraged.
7. the spirits of the prophets are subject to the prophets.
8. God is not the author of confusion but of peace, as in all the churches of the saints.
9. women are to keep silent in the churches, are not permitted to speak, and are to be submissive as the law also says.
10. if they want to learn something, they are to ask their own husbands at home, for it is shameful for women to speak in church.
11. Paul asks whether the word of God came originally from them or reached them only.
12. anyone who thinks himself a prophet or spiritual is to acknowledge that the things Paul writes are the commandments of the Lord.
13. if anyone is ignorant, let him be ignorant.
14. therefore they are to desire earnestly to prophesy and not forbid speaking with tongues.
15. all things are to be done decently and in order.

**Explicit norms and causes:** All things be done for edification; tongues two or at most three, each in turn, with one interpreter; without an interpreter, silent in church and speaking to himself and to God; two or three prophets speak and the others judge; if another sitting by is revealed to, the first keeps silent; all may prophesy one by one that all may learn and be encouraged; the spirits of the prophets are subject to the prophets; God is not the author of confusion but of peace, as in all the churches of the saints; women keep silent in the churches, are not permitted to speak, and are to be submissive as the law also says; if they want to learn, they ask their own husbands at home; it is shameful for women to speak in church; the things Paul writes are the commandments of the Lord; desire earnestly to prophesy; do not forbid to speak with tongues; all things decently and in order.

**Ending or unresolved state:** The span closes by commanding that all things be done decently and in order; it does not show a meeting taking place, whether Corinth obeys, or the wording of the law cited for women's silence.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Direct every contribution brought to the gathering toward edification | bound / contain; law = Let all things be done for edification | telos: all things done for edification; boundedness: the coming-together; edification as the named purpose; trajectory: undecided; reference: participation: each has a distinct psalm, teaching, tongue, revelation, or interpretation under one end | 1CO.14:26 |
| Cap and sequence tongues and prophecy, requiring interpretation or judgment, and silence the speaker when those fail | bound / contain; law = two or at most three, each in turn, with one interpreter; two or three prophets, the others judge; silence if no interpreter or if another is revealed to | telos: interpretation in church; all may learn and all may be encouraged; boundedness: numeric caps; turn-taking; one interpreter; others' judgment; church versus speaking to himself and to God; trajectory: undecided; reference: participation: tongue and prophecy remain, but church speech requires interpretation or judgment rather than standing in for them | 1CO.14:27-1CO.14:31 |
| Subject the prophets' spirits to the prophets because God authors peace, not confusion | bound / contain; law = the spirits of the prophets are subject to the prophets; God is not the author of confusion but of peace | telos: peace rather than confusion, as in all the churches of the saints; boundedness: spirits subject to the prophets; the churches of the saints as the shared pattern; trajectory: undecided; reference: participation: the spirits remain the prophets' while subject to them; God is named as author of peace, not of confusion | 1CO.14:32-1CO.14:33 |
| Command women to keep silent in the churches and to ask their husbands at home | bound / contain; law = women are not permitted to speak; they are to be submissive, as the law also says; it is shameful for women to speak in church | telos: submissiveness as the law also says; learning asked of their own husbands at home rather than speech called shameful in church; boundedness: the churches versus home; an unnamed law; shame named as the church standard; trajectory: undecided; reference: undecided | 1CO.14:34-1CO.14:35 |
| Question whether the word originated from them and require self-styled prophets to acknowledge the writings as the Lord's commandments | test; law = the things which I write to you are the commandments of the Lord | telos: acknowledgment that the written things are the Lord's commandments; otherwise let the ignorant be ignorant; boundedness: the Lord's commandments as Paul writes them; the word of God not originating from them or reaching them only; trajectory: undecided; reference: participation: the writings are to be acknowledged as the Lord's commandments, not as a word that came originally from Corinth | 1CO.14:36-1CO.14:38 |
| Tell the brethren to desire prophecy, not forbid tongues, and do all decently and in order | bound / contain; law = desire earnestly to prophesy; do not forbid to speak with tongues; let all things be done decently and in order | telos: prophecy earnestly desired; tongues not forbidden; all things done decently and in order; boundedness: decency and order as the standing limit on permitted gifts; trajectory: undecided; reference: participation: prophecy and tongues remain distinct gifts kept under one demand of decency and order | 1CO.14:39-1CO.14:40 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span cites the law for women's silence without quoting which command it means, and it never shows a gathering carrying these rules out.
- **Counterevidence or residue:** The close still commands the brethren to desire prophecy and not to forbid tongues, which resists reading the silences as a ban on those gifts.
- **Failed scale port:** Church versus home and church versus speaking to himself and to God stay changes of place and do not display the same relation at a second scale.
- **What would falsify or revise the reading:** A sentence in this span that made uninterpreted tongues, simultaneous prophecy, or originating the word at Corinth the assembly's stated aim would revise the containing reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Whenever they come together, each has a psalm, a teaching, a tongue, a revelation, or an interpretation, and all things are to be done for edification. | attested | 1CO.14:26 | Direct |
| If anyone speaks in a tongue, there are to be two or at most three, each in turn, with one interpreter; if there is no interpreter, he is to keep silent in church and speak to himself and to God. | attested | 1CO.14:27, 1CO.14:28 | Direct |
| Two or three prophets may speak and the others judge; if anything is revealed to another who sits by, the first keeps silent; they can all prophesy one by one so that all may learn and all may be encouraged. | attested | 1CO.14:29, 1CO.14:30, 1CO.14:31 | Direct |
| The spirits of the prophets are subject to the prophets, for God is not the author of confusion but of peace, as in all the churches of the saints. | attested | 1CO.14:32, 1CO.14:33 | Direct |
| Women are to keep silent in the churches, are not permitted to speak, and are to be submissive as the law also says; if they want to learn something, they are to ask their own husbands at home, for it is shameful for women to speak in church. | attested | 1CO.14:34, 1CO.14:35 | Direct |
| Paul asks whether the word of God came originally from them or reached them only; anyone who thinks himself a prophet or spiritual is to acknowledge that the things written to them are the commandments of the Lord; if anyone is ignorant, let him be ignorant. | attested | 1CO.14:36, 1CO.14:37, 1CO.14:38 | Direct |
| The brethren are to desire earnestly to prophesy and not forbid speaking with tongues, and all things are to be done decently and in order. | attested | 1CO.14:39, 1CO.14:40 | Direct |
