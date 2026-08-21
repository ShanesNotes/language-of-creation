---
schemaId: loc.lens-readout.v1
pericopeId: LUK.10:38-LUK.11:28
citation: Luke 10:38–11:28
bookCode: LUK
chapterIds: [LUK.10, LUK.11]
historicalArc:
  genre: "synoptic narrative plus teaching; Martha's house, the prayer, persistence, Beelzebub, return of a spirit, a womb-blessing answered"
  actors: Jesus; Martha; Mary; disciples; a friend at midnight; crowds; some who say Beelzebub; a woman from the crowd
  sequence: "stored 10:38 opens with a prior-unit mash then Martha welcomes Him into her house; Mary sits at His feet; Martha, distracted, asks Him to tell Mary to help; one thing is needed, Mary has chosen the good part; He is praying, teach us to pray; the prayer is stored with mashed lines; a midnight friend, door shut, persistence; ask, seek, knock; a son asking bread, fish, egg; the Father gives the Holy Spirit; a mute demon goes out; some say Beelzebub; others test Him for a sign; a kingdom divided falls; if by Beelzebub, by whom do your sons cast out; if by the finger of God, the kingdom has come; a strong man guards his palace until a stronger comes; who is not with Me scatters; an unclean spirit returns to a swept house with seven worse; a woman blesses the womb that bore Him; more than that, blessed are those who hear the word of God and keep it"
  norms: one thing needed; ask-seek-knock; hear the word and keep it
  ending: the blessing is relocated to hearers-and-keepers; the house-scenes are behind
moves:
  - id: M1
    description: "Martha welcomes Him into her house; Mary sits and hears; Martha asks that Mary help; one thing is needed, Mary's good part will not be taken"
    operator: test
    roles:
      formBearer: Martha and Mary
      formServer: Jesus who answers
      formDissolver: none named
      law: one thing is needed, and Mary has chosen that good part, which will not be taken away from her
    discriminators:
      telos: disclose the needed part against distracted serving
      boundedness: "Martha's house; His feet"
      trajectory: undecided — they do not remain in that house through later scenes
      reference: "the good part is Mary's choice, not fused with the serving"
    witness: LUK.10:38-42
  - id: M2
    description: teach us to pray; He gives the prayer; a midnight friend, door shut, rises because of persistence; ask, seek, knock; the Father gives the Holy Spirit
    operator: test
    roles:
      formBearer: the disciples who ask to be taught
      formServer: none named
      formDissolver: none named
      law: ask, and it will be given to you
    discriminators:
      telos: teach asking under a shut door that still opens to persistence
      boundedness: the shut door; midnight; the Father
      trajectory: loop of going to a shut door that then opens
      reference: the Father gives the Spirit; they are not the Father
    witness: LUK.11:1-13
  - id: M3
    description: a mute demon goes out; some say He casts out by Beelzebub; others test Him for a sign; He answers with divided kingdom, sons as judges, the finger of God
    operator: reflect-parody
    roles:
      formBearer: Jesus who casts out with the finger of God
      formServer: none named
      formDissolver: those who say Beelzebub, the ruler of the demons
      law: if I cast out demons with the finger of God, surely the kingdom of God has come upon you
    discriminators:
      telos: the Beelzebub-saying copies the casting-out onto the ruler of demons to displace the finger of God
      boundedness: the accusation; the test-for-a-sign
      trajectory: undecided
      reference: Beelzebub is named as their word, not granted as His source
    witness: LUK.11:14-20
  - id: M4
    description: a strong man guards his palace until a stronger comes; who is not with Me scatters; an unclean spirit returns to a swept house with seven worse
    operator: invert
    roles:
      formBearer: the man whose house is swept
      formServer: the stronger who overcomes
      formDissolver: the unclean spirit who returns with seven worse
      law: the last state of that man is worse than the first
    discriminators:
      telos: empty-swept order without remaining is reversed into a worse occupancy
      boundedness: the palace / the house from which the spirit came
      trajectory: loop of going out and returning worse
      reference: "the spirit's house-claim is its own return-speech, not the man's good"
    witness: LUK.11:21-26
  - id: M5
    description: a woman blesses the womb that bore Him and the breasts; He answers, more than that, blessed are those who hear the word of God and keep it
    operator: invert
    roles:
      formBearer: those who hear and keep the word
      formServer: none named
      formDissolver: none named
      law: blessed are those who hear the word of God and keep it
    discriminators:
      telos: rank hearing-and-keeping above the womb-blessing
      boundedness: the word of God
      trajectory: undecided
      reference: the womb is not denied; it is ranked under hearing and keeping
    witness: LUK.11:27-28
philology:
  - term: "stored mashes and splits in LUK.10:38–11:22"
    rootFamily: "LUK.10:38 asister; LUK.11:2-5 mashed prayer; LUK.11:11 ason/afish/aserpent; LUK.11:22 astronger"
    grammaticalWork: "the stored English glues a prior saying onto Martha's welcome and splits several articles"
    translationGap: app-text defects; sense used, wording not silently repaired
    status: logged
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: Five scenes sit in one appointed span. No one scene is made the whole. Calendar and counts (seven spirits) stay unconverted.
  counterevidence: "Martha's house does not contain through the close. The shut midnight door opens. The swept house is reoccupied worse."
  failedScalePort: Womb is not a cosmic container-thread here. Finger of God is not a Sinai-port. Seven spirits are not a creation-week.
  falsify: A close that granted the Beelzebub-source, or that made the womb-blessing the last ranking, would revise the reading.
confidenceLedger:
  - id: c1
    claim: He entered a village; Martha welcomed Him into her house; Mary sat at His feet and heard His word; Martha, distracted with serving, asked Him to tell Mary to help; He said one thing is needed, and Mary has chosen that good part, which will not be taken away from her.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.10:38}, {grade: OSB, ref: LUK.10:39}, {grade: OSB, ref: LUK.10:40}, {grade: OSB, ref: LUK.10:41}, {grade: OSB, ref: LUK.10:42}]
    inference: null
  - id: c2
    claim: "A disciple said, Teach us to pray; He gave them a prayer, then a midnight-friend saying: the door is shut, yet because of persistence he will rise and give as many as he needs; ask, seek, knock; the heavenly Father gives the Holy Spirit to those who ask Him."
    rating: attested
    evidence: [{grade: OSB, ref: LUK.11:1}, {grade: OSB, ref: LUK.11:5}, {grade: OSB, ref: LUK.11:8}, {grade: OSB, ref: LUK.11:9}, {grade: OSB, ref: LUK.11:13}]
    inference: null
  - id: c3
    claim: He was casting out a mute demon; when it had gone out the mute spoke. Some said, He casts out demons by Beelzebub. Others, testing Him, sought a sign from heaven.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.11:14}, {grade: OSB, ref: LUK.11:15}, {grade: OSB, ref: LUK.11:16}]
    inference: null
  - id: c4
    claim: If Satan is divided against himself, how will his kingdom stand. If I cast out demons with the finger of God, surely the kingdom of God has come upon you.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.11:18}, {grade: OSB, ref: LUK.11:20}]
    inference: null
  - id: c5
    claim: When a strong man, fully armed, guards his palace, his goods are in peace; when a stronger comes, he takes his armor and divides his spoils. When an unclean spirit goes out, it may return to a swept house with seven more wicked, and the last state is worse than the first.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.11:21}, {grade: OSB, ref: LUK.11:22}, {grade: OSB, ref: LUK.11:24}, {grade: OSB, ref: LUK.11:25}, {grade: OSB, ref: LUK.11:26}]
    inference: null
  - id: c6
    claim: A woman said, Blessed is the womb that bore You, and the breasts which nursed You. He said, More than that, blessed are those who hear the word of God and keep it.
    rating: attested
    evidence: [{grade: OSB, ref: LUK.11:27}, {grade: OSB, ref: LUK.11:28}]
    inference: null
  - id: c7
    claim: The Beelzebub-saying copies the casting-out onto the ruler of demons; He answers with division and with the finger of God, so the copy is not granted as source.
    rating: derived
    evidence: [{grade: OSB, ref: LUK.11:15}, {grade: OSB, ref: LUK.11:18}, {grade: OSB, ref: LUK.11:20}]
    inference: 15 names their attribution; 18 tests division; 20 names the finger of God.
  - id: c8
    claim: "Martha's house contains the form through the span's close."
    rating: speculative
    evidence: [{grade: OSB, ref: LUK.10:38}]
    inference: Later scenes leave that house; the tightened containing-through-close rule is not met.
textDefects:
  - ref: LUK.10:38
    kind: mash
    note: "stored verse opens with Go and do likewise then Martha's welcome"
  - ref: LUK.10:39
    kind: split
    note: stored asister
  - ref: LUK.11:2
    kind: mash
    note: stored heaven,Hallowed
  - ref: LUK.11:3
    kind: mash
    note: stored come.Your
  - ref: LUK.11:4
    kind: split
    note: stored forgiveevery
  - ref: LUK.11:5
    kind: mash
    note: prayer close glued onto the midnight-friend saying
  - ref: LUK.11:11
    kind: split
    note: stored ason, afish, aserpent
  - ref: LUK.11:22
    kind: split
    note: stored astronger
projection:
  status: approved
  note: "Martha welcomed Him into her house; Mary sat at His feet; one thing is needed, and Mary's good part will not be taken (Luke 10:38–42). He taught them to pray; a shut door still opens to persistence; the Father gives the Holy Spirit to those who ask (Luke 11:1–13). Some said He cast out demons by Beelzebub; if by the finger of God, the kingdom has come (Luke 11:15, 11:20). A swept house may be reoccupied worse (Luke 11:24–26). Blessed, more than the womb that bore Him, are those who hear the word of God and keep it (Luke 11:27–28)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: [invert, reflect-parody, test]
  threadClaims:
    invert: [c6]
    reflect-parody: [c7]
    test: [c3]
---

# Luke 10:38–11:28 — Symbolic Lens

**Span:** LUK.10:38–LUK.11:28  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** synoptic narrative plus teaching; Martha's house, the prayer, persistence, Beelzebub, return of a spirit, a womb-blessing answered

**Actors and stated stakes:** Jesus; Martha; Mary; disciples; a friend at midnight; crowds; some who say Beelzebub; a woman from the crowd

**Narrative or argumentative sequence:**

1. stored 10:38 opens with a prior-unit mash then Martha welcomes Him into her house.
2. Mary sits at His feet.
3. Martha, distracted, asks Him to tell Mary to help.
4. one thing is needed, Mary has chosen the good part.
5. He is praying, teach us to pray.
6. the prayer is stored with mashed lines.
7. a midnight friend, door shut, persistence.
8. ask, seek, knock.
9. a son asking bread, fish, egg.
10. the Father gives the Holy Spirit.
11. a mute demon goes out.
12. some say Beelzebub.
13. others test Him for a sign.
14. a kingdom divided falls.
15. if by Beelzebub, by whom do your sons cast out.
16. if by the finger of God, the kingdom has come.
17. a strong man guards his palace until a stronger comes.
18. who is not with Me scatters.
19. an unclean spirit returns to a swept house with seven worse.
20. a woman blesses the womb that bore Him.
21. more than that, blessed are those who hear the word of God and keep it.

**Explicit norms and causes:** one thing needed; ask-seek-knock; hear the word and keep it

**Ending or unresolved state:** the blessing is relocated to hearers-and-keepers; the house-scenes are behind

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Martha welcomes Him into her house; Mary sits and hears; Martha asks that Mary help; one thing is needed, Mary's good part will not be taken | test; law = one thing is needed, and Mary has chosen that good part, which will not be taken away from her | telos: disclose the needed part against distracted serving; boundedness: Martha's house; His feet; trajectory: undecided — they do not remain in that house through later scenes; reference: the good part is Mary's choice, not fused with the serving | LUK.10:38-42 |
| teach us to pray; He gives the prayer; a midnight friend, door shut, rises because of persistence; ask, seek, knock; the Father gives the Holy Spirit | test; law = ask, and it will be given to you | telos: teach asking under a shut door that still opens to persistence; boundedness: the shut door; midnight; the Father; trajectory: loop of going to a shut door that then opens; reference: the Father gives the Spirit; they are not the Father | LUK.11:1-13 |
| a mute demon goes out; some say He casts out by Beelzebub; others test Him for a sign; He answers with divided kingdom, sons as judges, the finger of God | reflect / parody; law = if I cast out demons with the finger of God, surely the kingdom of God has come upon you | telos: the Beelzebub-saying copies the casting-out onto the ruler of demons to displace the finger of God; boundedness: the accusation; the test-for-a-sign; trajectory: undecided; reference: Beelzebub is named as their word, not granted as His source | LUK.11:14-20 |
| a strong man guards his palace until a stronger comes; who is not with Me scatters; an unclean spirit returns to a swept house with seven worse | invert; law = the last state of that man is worse than the first | telos: empty-swept order without remaining is reversed into a worse occupancy; boundedness: the palace / the house from which the spirit came; trajectory: loop of going out and returning worse; reference: the spirit's house-claim is its own return-speech, not the man's good | LUK.11:21-26 |
| a woman blesses the womb that bore Him and the breasts; He answers, more than that, blessed are those who hear the word of God and keep it | invert; law = blessed are those who hear the word of God and keep it | telos: rank hearing-and-keeping above the womb-blessing; boundedness: the word of God; trajectory: undecided; reference: the womb is not denied; it is ranked under hearing and keeping | LUK.11:27-28 |

## Philology notes

- **Term or formula:** stored mashes and splits in LUK.10:38–11:22.
- **Root-family or textual relation:** LUK.10:38 asister; LUK.11:2-5 mashed prayer; LUK.11:11 ason/afish/aserpent; LUK.11:22 astronger.
- **Grammatical work performed:** the stored English glues a prior saying onto Martha's welcome and splits several articles.
- **Translation gap and verification status:** app-text defects; sense used, wording not silently repaired; logged.

## Resistance log

- **Unexpressed detail or register:** Five scenes sit in one appointed span. No one scene is made the whole. Calendar and counts (seven spirits) stay unconverted.
- **Counterevidence or residue:** Martha's house does not contain through the close. The shut midnight door opens. The swept house is reoccupied worse.
- **Failed scale port:** Womb is not a cosmic container-thread here. Finger of God is not a Sinai-port. Seven spirits are not a creation-week.
- **What would falsify or revise the reading:** A close that granted the Beelzebub-source, or that made the womb-blessing the last ranking, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He entered a village; Martha welcomed Him into her house; Mary sat at His feet and heard His word; Martha, distracted with serving, asked Him to tell Mary to help; He said one thing is needed, and Mary has chosen that good part, which will not be taken away from her. | attested | LUK.10:38, LUK.10:39, LUK.10:40, LUK.10:41, LUK.10:42 | Direct |
| A disciple said, Teach us to pray; He gave them a prayer, then a midnight-friend saying: the door is shut, yet because of persistence he will rise and give as many as he needs; ask, seek, knock; the heavenly Father gives the Holy Spirit to those who ask Him. | attested | LUK.11:1, LUK.11:5, LUK.11:8, LUK.11:9, LUK.11:13 | Direct |
| He was casting out a mute demon; when it had gone out the mute spoke. Some said, He casts out demons by Beelzebub. Others, testing Him, sought a sign from heaven. | attested | LUK.11:14, LUK.11:15, LUK.11:16 | Direct |
| If Satan is divided against himself, how will his kingdom stand. If I cast out demons with the finger of God, surely the kingdom of God has come upon you. | attested | LUK.11:18, LUK.11:20 | Direct |
| When a strong man, fully armed, guards his palace, his goods are in peace; when a stronger comes, he takes his armor and divides his spoils. When an unclean spirit goes out, it may return to a swept house with seven more wicked, and the last state is worse than the first. | attested | LUK.11:21, LUK.11:22, LUK.11:24, LUK.11:25, LUK.11:26 | Direct |
| A woman said, Blessed is the womb that bore You, and the breasts which nursed You. He said, More than that, blessed are those who hear the word of God and keep it. | attested | LUK.11:27, LUK.11:28 | Direct |
| The Beelzebub-saying copies the casting-out onto the ruler of demons; He answers with division and with the finger of God, so the copy is not granted as source. | derived | LUK.11:15, LUK.11:18, LUK.11:20 | 15 names their attribution; 18 tests division; 20 names the finger of God. |
| Martha's house contains the form through the span's close. | speculative | LUK.10:38 | Later scenes leave that house; the tightened containing-through-close rule is not met. |
