---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.13:4-1CO.14:5
citation: "1 Corinthians 13:4–14:5"
bookCode: 1CO
chapterIds: [1CO.13, 1CO.14]
historicalArc:
  genre: "epistle exhortation on love’s conduct and on ranking prophecy over uninterpreted tongues"
  actors: "Paul as speaker, the addressed congregation, love as grammatical subject, those who speak in a tongue, those who prophesy"
  sequence: "Love is described as long-suffering and kind, and as refusing envy, display, puffing up, rudeness, self-seeking, provocation, and thinking evil; it does not rejoice in iniquity but rejoices in the truth, and it bears, believes, hopes, and endures all things; love is said never to fail while prophecies will fail, tongues will cease, and knowledge will vanish away; the speaker says we know in part and prophesy in part, and that when that which is perfect has come the partial will be done away; childhood speaking, understanding, and thinking are put away at manhood; now they see in a mirror dimly but then face to face, and now know in part but then will know as they are known; faith, hope, and love now abide, and the greatest of these is love; the hearers are told to pursue love and desire spiritual gifts, especially to prophesy; tongue-speech is said to address God, not men, because no one understands, though in the spirit the speaker speaks mysteries; prophecy speaks edification, exhortation, and comfort to men; a tongue edifies the speaker while prophecy edifies the church; the speaker wishes all spoke with tongues but even more that they prophesied, ranking the prophet greater unless the tongue is interpreted so the church may receive edification"
  norms: "Love’s listed refusals and endurance; the partial is done away when the perfect has come; childish things are put away at manhood; faith, hope, and love abide, and the greatest is love; pursue love and desire spiritual gifts, especially prophecy; church edification measures greatness, and tongues need interpretation for the church to receive it"
  ending: "The span closes by ranking prophecy above tongues unless interpretation lets the church receive edification; it does not show that which is perfect arriving, face-to-face knowing, or an interpreted tongue in practice"
moves:
  - id: M1
    description: "Love is catalogued as long-suffering and kind and as refusing envy, display, puffing up, rudeness, self-seeking, provocation, and evil-thinking, while bearing, believing, hoping, and enduring all things"
    operator: bound-contain
    roles:
      formBearer: "love"
      formServer: "none named"
      formDissolver: "none named"
      law: "love does not envy, parade itself, puff up, behave rudely, or seek its own; it rejoices in the truth and bears and endures all things"
    discriminators:
      telos: "love suffers long and is kind; it rejoices in the truth and endures all things"
      boundedness: "the listed refusals limit love’s conduct"
      trajectory: "undecided"
      reference: "love rejoices in the truth rather than in iniquity"
    witness: "1CO.13:4-1CO.13:7"
  - id: M2
    description: "Love is declared never-failing while prophecies, tongues, and knowledge are said to fail, cease, and vanish away"
    operator: bound-contain
    roles:
      formBearer: "love"
      formServer: "none named"
      formDissolver: "none named"
      law: "love never fails; prophecies will fail, tongues will cease, and knowledge will vanish away"
    discriminators:
      telos: "love never fails while the named gifts fail, cease, or vanish"
      boundedness: "prophecies, tongues, and knowledge are given an end"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.13:8"
  - id: M3
    description: "Partial knowing and prophesying are said to be done away when the perfect comes; childhood speech, understanding, and thought are put away at manhood; present dim mirror-seeing is set against then knowing face to face"
    operator: bound-contain
    roles:
      formBearer: "present partial knowing and prophesying"
      formServer: "none named"
      formDissolver: "none named"
      law: "when that which is perfect has come, that which is in part will be done away"
    discriminators:
      telos: "when that which is perfect has come, that which is in part will be done away"
      boundedness: "present knowing and prophesying remain in part until the perfect comes"
      trajectory: "undecided"
      reference: "the dim mirror is distinguished from later face-to-face knowing"
    witness: "1CO.13:9-1CO.13:12"
  - id: M4
    description: "Faith, hope, and love are said to abide, love is named the greatest of the three, and the hearers are told to pursue love and desire spiritual gifts especially prophecy"
    operator: bound-contain
    roles:
      formBearer: "faith, hope, and love"
      formServer: "the hearers told to pursue love"
      formDissolver: "none named"
      law: "the greatest of these is love; pursue love, and desire spiritual gifts, especially to prophesy"
    discriminators:
      telos: "the greatest of these is love; pursue love"
      boundedness: "gifts are desired under the command to pursue love"
      trajectory: "undecided"
      reference: "faith, hope, and love abide as three; love is greatest without erasing the others"
    witness: "1CO.13:13-1CO.14:1"
  - id: M5
    description: "Tongue-speech is contrasted with prophecy as God-directed mystery versus men-directed edification, and prophecy is ranked greater unless the tongue is interpreted so the church may receive edification"
    operator: bound-contain
    roles:
      formBearer: "the church"
      formServer: "the one who prophesies, and the interpreter"
      formDissolver: "none named"
      law: "he who prophesies is greater unless he interprets, that the church may receive edification"
    discriminators:
      telos: "that the church may receive edification"
      boundedness: "tongues edify the church only if interpreted"
      trajectory: "undecided"
      reference: "interpretation lets the church receive what was spoken; uninterpreted tongues remain unspoken to men"
    witness: "1CO.14:2-1CO.14:5"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The stored English leaves the coming of that which is perfect unshown and does not gloss the words love, tongues, perfect, or mirror."
  counterevidence: "Paul wishes they all spoke with tongues, so the ranking does not abolish tongue-speech as such."
  failedScalePort: "The child-to-man illustration restates putting away the partial but does not independently enact that relation at another scale."
  falsify: "The ranking of prophecy would need revision if the span treated uninterpreted tongues as already equal in church edification without the interpretation clause."
confidenceLedger:
  - id: c1
    claim: "Love suffers long and is kind; love does not envy, parade itself, or puff up."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:4'}]
    inference: null
  - id: c2
    claim: "Love does not rejoice in iniquity, but rejoices in the truth, and it bears, believes, hopes, and endures all things."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:6'}, {grade: OSB, ref: '1CO.13:7'}]
    inference: null
  - id: c3
    claim: "Love never fails; prophecies will fail, tongues will cease, and knowledge will vanish away."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:8'}]
    inference: null
  - id: c4
    claim: "We know in part and prophesy in part; when that which is perfect has come, that which is in part will be done away."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:9'}, {grade: OSB, ref: '1CO.13:10'}]
    inference: null
  - id: c5
    claim: "Now we see in a mirror, dimly, but then face to face."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:12'}]
    inference: null
  - id: c6
    claim: "Faith, hope, and love abide; the greatest of these is love."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.13:13'}]
    inference: null
  - id: c7
    claim: "Pursue love, and desire spiritual gifts, but especially that you may prophesy."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:1'}]
    inference: null
  - id: c8
    claim: "He who speaks in a tongue edifies himself, but he who prophesies edifies the church."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:4'}]
    inference: null
  - id: c9
    claim: "He who prophesies is greater than he who speaks with tongues, unless he interprets, that the church may receive edification."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:5'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Love never fails; prophecies will fail, tongues will cease, and knowledge will vanish away (1 Corinthians 13:8). We know in part and prophesy in part; when that which is perfect has come, that which is in part will be done away (1 Corinthians 13:9–10). Now we see in a mirror, dimly, but then face to face (1 Corinthians 13:12). He who prophesies is greater than he who speaks with tongues, unless he interprets, that the church may receive edification (1 Corinthians 14:5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 13:4–14:5 — Symbolic Lens

**Span:** 1CO.13:4–1CO.14:5  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle exhortation on love’s conduct and on ranking prophecy over uninterpreted tongues

**Actors and stated stakes:** Paul as speaker, the addressed congregation, love as grammatical subject, those who speak in a tongue, those who prophesy

**Narrative or argumentative sequence:**

1. Love is described as long-suffering and kind, and as refusing envy, display, puffing up, rudeness, self-seeking, provocation, and thinking evil.
2. it does not rejoice in iniquity but rejoices in the truth, and it bears, believes, hopes, and endures all things.
3. love is said never to fail while prophecies will fail, tongues will cease, and knowledge will vanish away.
4. the speaker says we know in part and prophesy in part, and that when that which is perfect has come the partial will be done away.
5. childhood speaking, understanding, and thinking are put away at manhood.
6. now they see in a mirror dimly but then face to face, and now know in part but then will know as they are known.
7. faith, hope, and love now abide, and the greatest of these is love.
8. the hearers are told to pursue love and desire spiritual gifts, especially to prophesy.
9. tongue-speech is said to address God, not men, because no one understands, though in the spirit the speaker speaks mysteries.
10. prophecy speaks edification, exhortation, and comfort to men.
11. a tongue edifies the speaker while prophecy edifies the church.
12. the speaker wishes all spoke with tongues but even more that they prophesied, ranking the prophet greater unless the tongue is interpreted so the church may receive edification.

**Explicit norms and causes:** Love’s listed refusals and endurance; the partial is done away when the perfect has come; childish things are put away at manhood; faith, hope, and love abide, and the greatest is love; pursue love and desire spiritual gifts, especially prophecy; church edification measures greatness, and tongues need interpretation for the church to receive it

**Ending or unresolved state:** The span closes by ranking prophecy above tongues unless interpretation lets the church receive edification; it does not show that which is perfect arriving, face-to-face knowing, or an interpreted tongue in practice

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Love is catalogued as long-suffering and kind and as refusing envy, display, puffing up, rudeness, self-seeking, provocation, and evil-thinking, while bearing, believing, hoping, and enduring all things | bound / contain; law = love does not envy, parade itself, puff up, behave rudely, or seek its own; it rejoices in the truth and bears and endures all things | telos: love suffers long and is kind; it rejoices in the truth and endures all things; boundedness: the listed refusals limit love’s conduct; trajectory: undecided; reference: love rejoices in the truth rather than in iniquity | 1CO.13:4-1CO.13:7 |
| Love is declared never-failing while prophecies, tongues, and knowledge are said to fail, cease, and vanish away | bound / contain; law = love never fails; prophecies will fail, tongues will cease, and knowledge will vanish away | telos: love never fails while the named gifts fail, cease, or vanish; boundedness: prophecies, tongues, and knowledge are given an end; trajectory: undecided; reference: undecided | 1CO.13:8 |
| Partial knowing and prophesying are said to be done away when the perfect comes; childhood speech, understanding, and thought are put away at manhood; present dim mirror-seeing is set against then knowing face to face | bound / contain; law = when that which is perfect has come, that which is in part will be done away | telos: when that which is perfect has come, that which is in part will be done away; boundedness: present knowing and prophesying remain in part until the perfect comes; trajectory: undecided; reference: the dim mirror is distinguished from later face-to-face knowing | 1CO.13:9-1CO.13:12 |
| Faith, hope, and love are said to abide, love is named the greatest of the three, and the hearers are told to pursue love and desire spiritual gifts especially prophecy | bound / contain; law = the greatest of these is love; pursue love, and desire spiritual gifts, especially to prophesy | telos: the greatest of these is love; pursue love; boundedness: gifts are desired under the command to pursue love; trajectory: undecided; reference: faith, hope, and love abide as three; love is greatest without erasing the others | 1CO.13:13-1CO.14:1 |
| Tongue-speech is contrasted with prophecy as God-directed mystery versus men-directed edification, and prophecy is ranked greater unless the tongue is interpreted so the church may receive edification | bound / contain; law = he who prophesies is greater unless he interprets, that the church may receive edification | telos: that the church may receive edification; boundedness: tongues edify the church only if interpreted; trajectory: undecided; reference: interpretation lets the church receive what was spoken; uninterpreted tongues remain unspoken to men | 1CO.14:2-1CO.14:5 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The stored English leaves the coming of that which is perfect unshown and does not gloss the words love, tongues, perfect, or mirror.
- **Counterevidence or residue:** Paul wishes they all spoke with tongues, so the ranking does not abolish tongue-speech as such.
- **Failed scale port:** The child-to-man illustration restates putting away the partial but does not independently enact that relation at another scale.
- **What would falsify or revise the reading:** The ranking of prophecy would need revision if the span treated uninterpreted tongues as already equal in church edification without the interpretation clause.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Love suffers long and is kind; love does not envy, parade itself, or puff up. | attested | 1CO.13:4 | Direct |
| Love does not rejoice in iniquity, but rejoices in the truth, and it bears, believes, hopes, and endures all things. | attested | 1CO.13:6, 1CO.13:7 | Direct |
| Love never fails; prophecies will fail, tongues will cease, and knowledge will vanish away. | attested | 1CO.13:8 | Direct |
| We know in part and prophesy in part; when that which is perfect has come, that which is in part will be done away. | attested | 1CO.13:9, 1CO.13:10 | Direct |
| Now we see in a mirror, dimly, but then face to face. | attested | 1CO.13:12 | Direct |
| Faith, hope, and love abide; the greatest of these is love. | attested | 1CO.13:13 | Direct |
| Pursue love, and desire spiritual gifts, but especially that you may prophesy. | attested | 1CO.14:1 | Direct |
| He who speaks in a tongue edifies himself, but he who prophesies edifies the church. | attested | 1CO.14:4 | Direct |
| He who prophesies is greater than he who speaks with tongues, unless he interprets, that the church may receive edification. | attested | 1CO.14:5 | Direct |
