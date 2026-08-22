---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.14:6-1CO.14:19
citation: "1 Corinthians 14:6–19"
bookCode: 1CO
chapterIds: [1CO.14]
historicalArc:
  genre: "epistle paraenesis on tongues versus understood speech in the assembly"
  actors: "Paul, the brethren addressed as you, the one who speaks in a tongue, the one who occupies the place of the uninformed, the other who is not edified"
  sequence: "Paul asks what he would profit the brethren if he came speaking with tongues unless he also spoke by revelation, knowledge, prophesying, or teaching; lifeless flute or harp cannot make known what is piped or played unless they make a distinction in the sounds; an uncertain trumpet leaves no one preparing for battle; likewise, unless they utter words easy to understand, what is spoken will not be known and they will be speaking into the air; there are many kinds of languages in the world and none is without significance; if he does not know the meaning of the language, he and the speaker are foreigners to each other; therefore, being zealous for spiritual gifts, they are to seek to excel for the edification of the church; the one who speaks in a tongue is to pray that he may interpret; if Paul prays in a tongue his spirit prays but his understanding is unfruitful; he will pray and sing with the spirit and also with the understanding; otherwise, blessing with the spirit leaves the one in the place of the uninformed unable to say Amen, since he does not understand; the speaker gives thanks well but the other is not edified; Paul thanks God he speaks with tongues more than they all; yet in the church he would rather speak five words with his understanding, that he may teach others also, than ten thousand words in a tongue"
  norms: "tongues profit only if joined to revelation, knowledge, prophesying, or teaching; distinction in sounds is required for piping, playing, or a battle-call to be known; words must be easy to understand; languages have significance through known meaning; excel for the edification of the church; the tongue-speaker is to pray that he may interpret; pray and sing with the spirit and with the understanding; the uninformed should be able to say Amen; the other should be edified; in the church five understood teaching words are preferred to ten thousand in a tongue"
  ending: "the span closes on Paul's preference, in the church, for five words with understanding that teach others over ten thousand words in a tongue; it does not define tongues, show a service in progress, or record whether the brethren change practice"
moves:
  - id: M1
    description: "Ask what profit coming with tongues brings unless he also speaks by revelation, knowledge, prophesying, or teaching"
    operator: bound-contain
    roles:
      formBearer: "the brethren who are to be profited"
      formServer: "speaking by revelation, knowledge, prophesying, or teaching"
      formDissolver: "none named"
      law: "tongues do not profit unless joined to revelation, knowledge, prophesying, or teaching"
    discriminators:
      telos: "what shall I profit you"
      boundedness: "the unless-condition of speaking by revelation, knowledge, prophesying, or teaching"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.14:6"
  - id: M2
    description: "Compare lifeless flute, harp, and uncertain trumpet to tongue-speech that is not easy to understand and goes into the air"
    operator: bound-contain
    roles:
      formBearer: "what is piped, played, or spoken"
      formServer: "distinction in the sounds; words easy to understand"
      formDissolver: "none named"
      law: "without distinction, the sound is not known; without words easy to understand, they speak into the air"
    discriminators:
      telos: "how will it be known what is piped, played, or spoken; who will prepare for battle"
      boundedness: "distinction in the sounds; words easy to understand"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1CO.14:7-1CO.14:9"
  - id: M3
    description: "Treat unknown language-meaning as making speaker and hearer foreigners, and tell the zealous to excel for the church's edification"
    operator: bound-contain
    roles:
      formBearer: "speaker and hearer relative to the church to be edified"
      formServer: "knowing the meaning of the language"
      formDissolver: "none named"
      law: "none of the languages is without significance; unknown meaning makes each a foreigner; excel for the edification of the church"
    discriminators:
      telos: "let it be for the edification of the church that you seek to excel"
      boundedness: "known meaning of the language; the church as the body to be edified"
      trajectory: "undecided"
      reference: "participation: knowing the meaning keeps speaker and hearer from becoming foreigners"
    witness: "1CO.14:10-1CO.14:12"
  - id: M4
    description: "Tell the tongue-speaker to pray that he may interpret, join prayer and song to understanding, and let the uninformed say Amen"
    operator: bound-contain
    roles:
      formBearer: "the uninformed in his place, and the other who is to be edified"
      formServer: "interpretation; praying and singing with the understanding"
      formDissolver: "none named"
      law: "let him who speaks in a tongue pray that he may interpret; pray and sing with the spirit and with the understanding"
    discriminators:
      telos: "that he may interpret; that the uninformed say Amen; that the other is edified"
      boundedness: "interpretation joining spirit-prayer to understanding so the uninformed in his place can assent"
      trajectory: "undecided"
      reference: "participation: the uninformed says Amen at thanksgiving only if he understands, remaining distinct from the speaker"
    witness: "1CO.14:13-1CO.14:17"
  - id: M5
    description: "Prefer five words with understanding in the church, to teach others, over ten thousand words in a tongue"
    operator: bound-contain
    roles:
      formBearer: "others in the church to be taught"
      formServer: "five words with understanding"
      formDissolver: "none named"
      law: "in the church, five words with understanding that teach others outrank ten thousand words in a tongue"
    discriminators:
      telos: "that I may teach others also"
      boundedness: "place: in the church"
      trajectory: "undecided"
      reference: "participation: five understood words teach others also"
    witness: "1CO.14:18-1CO.14:19"
philology:
  - term: "I will pray with the spirit, and I will also pray with the understanding; I will sing with the spirit, and I will also sing with the understanding"
    rootFamily: ""
    grammaticalWork: "the also-clauses join spirit and understanding instead of leaving understanding unfruitful"
    translationGap: "the English does not gloss spirit or understanding; Amen is left untranslated as the word the uninformed must be able to say"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never defines tongues or shows a gathered assembly using them."
  counterevidence: "Paul thanks God that he speaks with tongues more than they all, so the argument does not treat tongues themselves as the failure."
  failedScalePort: "The flute, harp, and trumpet remain comparisons of distinct sound to intelligible speech and do not enact a second scale of the same church event."
  falsify: "A scene in this span where uninterpreted tongues edify the uninformed, or where ten thousand tongue-words outrank five understood words in the church, would revise the reading."
confidenceLedger:
  - id: c1
    claim: "If Paul comes speaking with tongues, he does not profit the brethren unless he also speaks by revelation, by knowledge, by prophesying, or by teaching."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:6'}]
    inference: null
  - id: c2
    claim: "Unless flute or harp make a distinction in the sounds, what is piped or played will not be known."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:7'}]
    inference: null
  - id: c3
    claim: "If the trumpet makes an uncertain sound, no one will prepare for battle."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:8'}]
    inference: null
  - id: c4
    claim: "Unless they utter by the tongue words easy to understand, what is spoken will not be known, and they will be speaking into the air."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:9'}]
    inference: null
  - id: c5
    claim: "There are many kinds of languages in the world, and none of them is without significance."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:10'}]
    inference: null
  - id: c6
    claim: "If Paul does not know the meaning of the language, he shall be a foreigner to the speaker, and the speaker a foreigner to him."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:11'}]
    inference: null
  - id: c7
    claim: "Those zealous for spiritual gifts are to seek to excel for the edification of the church."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:12'}]
    inference: null
  - id: c8
    claim: "The one who speaks in a tongue is to pray that he may interpret."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:13'}]
    inference: null
  - id: c9
    claim: "If Paul prays in a tongue, his spirit prays, but his understanding is unfruitful."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:14'}]
    inference: null
  - id: c10
    claim: "Paul will pray with the spirit and with the understanding, and sing with the spirit and with the understanding."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:15'}]
    inference: null
  - id: c11
    claim: "If you bless with the spirit, he who occupies the place of the uninformed cannot say Amen, since he does not understand what you say."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:16'}]
    inference: null
  - id: c12
    claim: "The speaker gives thanks well, but the other is not edified."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:17'}]
    inference: null
  - id: c13
    claim: "Paul thanks God he speaks with tongues more than they all."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:18'}]
    inference: null
  - id: c14
    claim: "In the church Paul would rather speak five words with his understanding, that he may teach others also, than ten thousand words in a tongue."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.14:19'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Unless flute or harp make a distinction in the sounds, what is piped or played will not be known (1 Corinthians 14:7). If the trumpet makes an uncertain sound, no one will prepare for battle (1 Corinthians 14:8). Unless they utter by the tongue words easy to understand, what is spoken will not be known, and they will be speaking into the air (1 Corinthians 14:9). In the church Paul would rather speak five words with his understanding, that he may teach others also, than ten thousand words in a tongue (1 Corinthians 14:19)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 14:6–19 — Symbolic Lens

**Span:** 1CO.14:6–1CO.14:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle paraenesis on tongues versus understood speech in the assembly

**Actors and stated stakes:** Paul, the brethren addressed as you, the one who speaks in a tongue, the one who occupies the place of the uninformed, the other who is not edified

**Narrative or argumentative sequence:**

1. Paul asks what he would profit the brethren if he came speaking with tongues unless he also spoke by revelation, knowledge, prophesying, or teaching.
2. lifeless flute or harp cannot make known what is piped or played unless they make a distinction in the sounds.
3. an uncertain trumpet leaves no one preparing for battle.
4. likewise, unless they utter words easy to understand, what is spoken will not be known and they will be speaking into the air.
5. there are many kinds of languages in the world and none is without significance.
6. if he does not know the meaning of the language, he and the speaker are foreigners to each other.
7. therefore, being zealous for spiritual gifts, they are to seek to excel for the edification of the church.
8. the one who speaks in a tongue is to pray that he may interpret.
9. if Paul prays in a tongue his spirit prays but his understanding is unfruitful.
10. he will pray and sing with the spirit and also with the understanding.
11. otherwise, blessing with the spirit leaves the one in the place of the uninformed unable to say Amen, since he does not understand.
12. the speaker gives thanks well but the other is not edified.
13. Paul thanks God he speaks with tongues more than they all.
14. yet in the church he would rather speak five words with his understanding, that he may teach others also, than ten thousand words in a tongue.

**Explicit norms and causes:** tongues profit only if joined to revelation, knowledge, prophesying, or teaching; distinction in sounds is required for piping, playing, or a battle-call to be known; words must be easy to understand; languages have significance through known meaning; excel for the edification of the church; the tongue-speaker is to pray that he may interpret; pray and sing with the spirit and with the understanding; the uninformed should be able to say Amen; the other should be edified; in the church five understood teaching words are preferred to ten thousand in a tongue

**Ending or unresolved state:** the span closes on Paul's preference, in the church, for five words with understanding that teach others over ten thousand words in a tongue; it does not define tongues, show a service in progress, or record whether the brethren change practice

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Ask what profit coming with tongues brings unless he also speaks by revelation, knowledge, prophesying, or teaching | bound / contain; law = tongues do not profit unless joined to revelation, knowledge, prophesying, or teaching | telos: what shall I profit you; boundedness: the unless-condition of speaking by revelation, knowledge, prophesying, or teaching; trajectory: undecided; reference: undecided | 1CO.14:6 |
| Compare lifeless flute, harp, and uncertain trumpet to tongue-speech that is not easy to understand and goes into the air | bound / contain; law = without distinction, the sound is not known; without words easy to understand, they speak into the air | telos: how will it be known what is piped, played, or spoken; who will prepare for battle; boundedness: distinction in the sounds; words easy to understand; trajectory: undecided; reference: undecided | 1CO.14:7-1CO.14:9 |
| Treat unknown language-meaning as making speaker and hearer foreigners, and tell the zealous to excel for the church's edification | bound / contain; law = none of the languages is without significance; unknown meaning makes each a foreigner; excel for the edification of the church | telos: let it be for the edification of the church that you seek to excel; boundedness: known meaning of the language; the church as the body to be edified; trajectory: undecided; reference: participation: knowing the meaning keeps speaker and hearer from becoming foreigners | 1CO.14:10-1CO.14:12 |
| Tell the tongue-speaker to pray that he may interpret, join prayer and song to understanding, and let the uninformed say Amen | bound / contain; law = let him who speaks in a tongue pray that he may interpret; pray and sing with the spirit and with the understanding | telos: that he may interpret; that the uninformed say Amen; that the other is edified; boundedness: interpretation joining spirit-prayer to understanding so the uninformed in his place can assent; trajectory: undecided; reference: participation: the uninformed says Amen at thanksgiving only if he understands, remaining distinct from the speaker | 1CO.14:13-1CO.14:17 |
| Prefer five words with understanding in the church, to teach others, over ten thousand words in a tongue | bound / contain; law = in the church, five words with understanding that teach others outrank ten thousand words in a tongue | telos: that I may teach others also; boundedness: place: in the church; trajectory: undecided; reference: participation: five understood words teach others also | 1CO.14:18-1CO.14:19 |

## Philology notes

- **Term or formula:** I will pray with the spirit, and I will also pray with the understanding; I will sing with the spirit, and I will also sing with the understanding.
- **Root-family or textual relation:** .
- **Grammatical work performed:** the also-clauses join spirit and understanding instead of leaving understanding unfruitful.
- **Translation gap and verification status:** the English does not gloss spirit or understanding; Amen is left untranslated as the word the uninformed must be able to say; attested.


## Resistance log

- **Unexpressed detail or register:** The span never defines tongues or shows a gathered assembly using them.
- **Counterevidence or residue:** Paul thanks God that he speaks with tongues more than they all, so the argument does not treat tongues themselves as the failure.
- **Failed scale port:** The flute, harp, and trumpet remain comparisons of distinct sound to intelligible speech and do not enact a second scale of the same church event.
- **What would falsify or revise the reading:** A scene in this span where uninterpreted tongues edify the uninformed, or where ten thousand tongue-words outrank five understood words in the church, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If Paul comes speaking with tongues, he does not profit the brethren unless he also speaks by revelation, by knowledge, by prophesying, or by teaching. | attested | 1CO.14:6 | Direct |
| Unless flute or harp make a distinction in the sounds, what is piped or played will not be known. | attested | 1CO.14:7 | Direct |
| If the trumpet makes an uncertain sound, no one will prepare for battle. | attested | 1CO.14:8 | Direct |
| Unless they utter by the tongue words easy to understand, what is spoken will not be known, and they will be speaking into the air. | attested | 1CO.14:9 | Direct |
| There are many kinds of languages in the world, and none of them is without significance. | attested | 1CO.14:10 | Direct |
| If Paul does not know the meaning of the language, he shall be a foreigner to the speaker, and the speaker a foreigner to him. | attested | 1CO.14:11 | Direct |
| Those zealous for spiritual gifts are to seek to excel for the edification of the church. | attested | 1CO.14:12 | Direct |
| The one who speaks in a tongue is to pray that he may interpret. | attested | 1CO.14:13 | Direct |
| If Paul prays in a tongue, his spirit prays, but his understanding is unfruitful. | attested | 1CO.14:14 | Direct |
| Paul will pray with the spirit and with the understanding, and sing with the spirit and with the understanding. | attested | 1CO.14:15 | Direct |
| If you bless with the spirit, he who occupies the place of the uninformed cannot say Amen, since he does not understand what you say. | attested | 1CO.14:16 | Direct |
| The speaker gives thanks well, but the other is not edified. | attested | 1CO.14:17 | Direct |
| Paul thanks God he speaks with tongues more than they all. | attested | 1CO.14:18 | Direct |
| In the church Paul would rather speak five words with his understanding, that he may teach others also, than ten thousand words in a tongue. | attested | 1CO.14:19 | Direct |
