---
schemaId: loc.lens-readout.v1
pericopeId: JAS.3:1-JAS.3:10
citation: "James 3:1–10"
bookCode: JAS
chapterIds: [JAS.3]
historicalArc:
  genre: "hortatory epistle paragraph on teachers, stumbling in word, and the tongue"
  actors: "the speaker, the brethren, would-be teachers, a person who does not stumble in word, horses, ships driven by winds, a pilot, the tongue, mankind, beasts birds reptiles and sea-creatures, God and Father, men made in the similitude of God"
  sequence: "the speaker tells the brethren not to let many become teachers, knowing they shall receive a stricter judgment; he says all stumble in many things, and that anyone who does not stumble in word is a perfect man able also to bridle the whole body; he notes bits in horses' mouths that make them obey and turn their whole body; he points to large ships driven by fierce winds yet turned by a very small rudder wherever the pilot desires; even so the tongue is a little member and boasts great things; he asks how great a forest a little fire kindles, then says the tongue is a fire, a world of iniquity, set among the members so that it defiles the whole body, sets on fire the course of nature, and is set on fire by hell; every kind of beast and bird, of reptile and creature of the sea, is tamed and has been tamed by mankind, but no man can tame the tongue, an unruly evil full of deadly poison; with it they bless God and Father and curse men made in the similitude of God; blessing and cursing proceed from the same mouth, and he says these things ought not to be so"
  norms: "let not many become teachers; teachers shall receive a stricter judgment; not stumbling in word marks a perfect man able to bridle the whole body; blessing and cursing from the same mouth ought not to be so"
  ending: "the span closes by naming blessing and cursing from one mouth and saying these things ought not to be so; it does not show a judged teacher, a tamed tongue, or a perfect man who does not stumble in word"
moves:
  - id: M1
    description: "Warns the brethren not to let many become teachers, citing a stricter judgment"
    operator: bound-contain
    roles:
      formBearer: "the brethren as potential teachers, including the speaker"
      formServer: "none named"
      formDissolver: "none named"
      law: "teachers shall receive a stricter judgment, so not many should become teachers"
    discriminators:
      telos: "keep many from the teacher’s stricter judgment"
      boundedness: "the teacher office under stricter judgment"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JAS.3:1"
  - id: M2
    description: "Names not stumbling in word as ability to bridle the whole body, and compares bits and a ship’s rudder"
    operator: bound-contain
    roles:
      formBearer: "the whole body; the horse; the ship"
      formServer: "the one who does not stumble in word; bits; the small rudder and the pilot"
      formDissolver: "none named"
      law: "the one who does not stumble in word can bridle the whole body"
    discriminators:
      telos: "a perfect man able also to bridle the whole body"
      boundedness: "bits in horses’ mouths; a very small rudder; the tongue as a little member"
      trajectory: "undecided"
      reference: "participation"
    witness: "JAS.3:2-JAS.3:5"
  - id: M3
    description: "Calls the tongue a little fire that defiles the whole body and is set on fire by hell"
    operator: transgress
    roles:
      formBearer: "the whole body; the course of nature"
      formServer: "none named"
      formDissolver: "the tongue as a fire and a world of iniquity; hell"
      law: "the tongue is set among the members yet defiles the whole body"
    discriminators:
      telos: "the tongue defiles the whole body and sets on fire the course of nature"
      boundedness: "the tongue is set among the members but the fire reaches the whole body and the course of nature"
      trajectory: "ray"
      reference: "undecided"
    witness: "JAS.3:6"
  - id: M4
    description: "States that mankind tames every creature-kind but that no man can tame the tongue"
    operator: bound-contain
    roles:
      formBearer: "beast, bird, reptile, and sea-creature; the tongue"
      formServer: "mankind as tamers of those kinds"
      formDissolver: "the untamed tongue"
      law: "every creature-kind is tamed by mankind; the tongue is not"
    discriminators:
      telos: "the tongue remains an unruly evil full of deadly poison"
      boundedness: "taming holds for every named creature-kind and does not hold for the tongue"
      trajectory: "undecided"
      reference: "undecided"
    witness: "JAS.3:7-JAS.3:8"
  - id: M5
    description: "Reports blessing God and cursing men of God’s similitude from one mouth, and forbids that mixture"
    operator: transgress
    roles:
      formBearer: "men made in the similitude of God; the mouth"
      formServer: "none named"
      formDissolver: "the cursing issued with the same tongue that blesses"
      law: "blessing and cursing from the same mouth ought not to be so"
    discriminators:
      telos: "these things ought not to be so"
      boundedness: "one mouth; the command against blessing and cursing together"
      trajectory: "undecided"
      reference: "participation"
    witness: "JAS.3:9-JAS.3:10"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never presents a teacher under the stricter judgment, nor anyone who actually bridles or tames the tongue is logged."
  counterevidence: "The one who does not stumble in word is able to bridle the whole body, yet no man can tame the tongue."
  failedScalePort: "Horse, ship, forest, body, course of nature, and world of iniquity repeat small-to-great pictures without a second enacted scale of the same relation."
  falsify: "A clause that showed the tongue tamed, or that treated blessing and cursing as fitting the same mouth, would revise the untamable-tongue and mixed-speech reading."
confidenceLedger:
  - id: c1
    claim: "The speaker tells the brethren not to let many become teachers, knowing that they shall receive a stricter judgment."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:1'}]
    inference: null
  - id: c2
    claim: "All stumble in many things; if anyone does not stumble in word, he is a perfect man, able also to bridle the whole body."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:2'}]
    inference: null
  - id: c3
    claim: "Bits in horses' mouths make them obey and turn their whole body; large ships driven by fierce winds are turned by a very small rudder wherever the pilot desires."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:3'}, {grade: OSB, ref: 'JAS.3:4'}]
    inference: null
  - id: c4
    claim: "The tongue is a little member and boasts great things."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:5'}]
    inference: null
  - id: c5
    claim: "A little fire kindles a great forest; the tongue is a fire, a world of iniquity, set among the members so that it defiles the whole body, sets on fire the course of nature, and is set on fire by hell."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:6'}]
    inference: null
  - id: c6
    claim: "Every kind of beast and bird, of reptile and creature of the sea, is tamed and has been tamed by mankind, but no man can tame the tongue; it is an unruly evil, full of deadly poison."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:7'}, {grade: OSB, ref: 'JAS.3:8'}]
    inference: null
  - id: c7
    claim: "With the tongue they bless God and Father and curse men made in the similitude of God; out of the same mouth proceed blessing and cursing, which ought not to be so."
    rating: attested
    evidence: [{grade: OSB, ref: 'JAS.3:9'}, {grade: OSB, ref: 'JAS.3:10'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "All stumble in many things; if anyone does not stumble in word, he is a perfect man, able also to bridle the whole body (James 3:2). Bits in horses' mouths make them obey and turn their whole body; large ships driven by fierce winds are turned by a very small rudder wherever the pilot desires (James 3:3–4). The tongue is a little member and boasts great things (James 3:5). With the tongue they bless God and Father and curse men made in the similitude of God; out of the same mouth proceed blessing and cursing, which ought not to be so (James 3:9–10)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# James 3:1–10 — Symbolic Lens

**Span:** JAS.3:1–JAS.3:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** hortatory epistle paragraph on teachers, stumbling in word, and the tongue

**Actors and stated stakes:** the speaker, the brethren, would-be teachers, a person who does not stumble in word, horses, ships driven by winds, a pilot, the tongue, mankind, beasts birds reptiles and sea-creatures, God and Father, men made in the similitude of God

**Narrative or argumentative sequence:**

1. the speaker tells the brethren not to let many become teachers, knowing they shall receive a stricter judgment.
2. he says all stumble in many things, and that anyone who does not stumble in word is a perfect man able also to bridle the whole body.
3. he notes bits in horses' mouths that make them obey and turn their whole body.
4. he points to large ships driven by fierce winds yet turned by a very small rudder wherever the pilot desires.
5. even so the tongue is a little member and boasts great things.
6. he asks how great a forest a little fire kindles, then says the tongue is a fire, a world of iniquity, set among the members so that it defiles the whole body, sets on fire the course of nature, and is set on fire by hell.
7. every kind of beast and bird, of reptile and creature of the sea, is tamed and has been tamed by mankind, but no man can tame the tongue, an unruly evil full of deadly poison.
8. with it they bless God and Father and curse men made in the similitude of God.
9. blessing and cursing proceed from the same mouth, and he says these things ought not to be so.

**Explicit norms and causes:** let not many become teachers; teachers shall receive a stricter judgment; not stumbling in word marks a perfect man able to bridle the whole body; blessing and cursing from the same mouth ought not to be so

**Ending or unresolved state:** the span closes by naming blessing and cursing from one mouth and saying these things ought not to be so; it does not show a judged teacher, a tamed tongue, or a perfect man who does not stumble in word

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Warns the brethren not to let many become teachers, citing a stricter judgment | bound / contain; law = teachers shall receive a stricter judgment, so not many should become teachers | telos: keep many from the teacher’s stricter judgment; boundedness: the teacher office under stricter judgment; trajectory: undecided; reference: undecided | JAS.3:1 |
| Names not stumbling in word as ability to bridle the whole body, and compares bits and a ship’s rudder | bound / contain; law = the one who does not stumble in word can bridle the whole body | telos: a perfect man able also to bridle the whole body; boundedness: bits in horses’ mouths; a very small rudder; the tongue as a little member; trajectory: undecided; reference: participation | JAS.3:2-JAS.3:5 |
| Calls the tongue a little fire that defiles the whole body and is set on fire by hell | transgress; law = the tongue is set among the members yet defiles the whole body | telos: the tongue defiles the whole body and sets on fire the course of nature; boundedness: the tongue is set among the members but the fire reaches the whole body and the course of nature; trajectory: ray; reference: undecided | JAS.3:6 |
| States that mankind tames every creature-kind but that no man can tame the tongue | bound / contain; law = every creature-kind is tamed by mankind; the tongue is not | telos: the tongue remains an unruly evil full of deadly poison; boundedness: taming holds for every named creature-kind and does not hold for the tongue; trajectory: undecided; reference: undecided | JAS.3:7-JAS.3:8 |
| Reports blessing God and cursing men of God’s similitude from one mouth, and forbids that mixture | transgress; law = blessing and cursing from the same mouth ought not to be so | telos: these things ought not to be so; boundedness: one mouth; the command against blessing and cursing together; trajectory: undecided; reference: participation | JAS.3:9-JAS.3:10 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never presents a teacher under the stricter judgment, nor anyone who actually bridles or tames the tongue is logged.
- **Counterevidence or residue:** The one who does not stumble in word is able to bridle the whole body, yet no man can tame the tongue.
- **Failed scale port:** Horse, ship, forest, body, course of nature, and world of iniquity repeat small-to-great pictures without a second enacted scale of the same relation.
- **What would falsify or revise the reading:** A clause that showed the tongue tamed, or that treated blessing and cursing as fitting the same mouth, would revise the untamable-tongue and mixed-speech reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker tells the brethren not to let many become teachers, knowing that they shall receive a stricter judgment. | attested | JAS.3:1 | Direct |
| All stumble in many things; if anyone does not stumble in word, he is a perfect man, able also to bridle the whole body. | attested | JAS.3:2 | Direct |
| Bits in horses' mouths make them obey and turn their whole body; large ships driven by fierce winds are turned by a very small rudder wherever the pilot desires. | attested | JAS.3:3, JAS.3:4 | Direct |
| The tongue is a little member and boasts great things. | attested | JAS.3:5 | Direct |
| A little fire kindles a great forest; the tongue is a fire, a world of iniquity, set among the members so that it defiles the whole body, sets on fire the course of nature, and is set on fire by hell. | attested | JAS.3:6 | Direct |
| Every kind of beast and bird, of reptile and creature of the sea, is tamed and has been tamed by mankind, but no man can tame the tongue; it is an unruly evil, full of deadly poison. | attested | JAS.3:7, JAS.3:8 | Direct |
| With the tongue they bless God and Father and curse men made in the similitude of God; out of the same mouth proceed blessing and cursing, which ought not to be so. | attested | JAS.3:9, JAS.3:10 | Direct |
