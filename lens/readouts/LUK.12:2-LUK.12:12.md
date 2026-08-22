---
schemaId: loc.lens-readout.v1
pericopeId: LUK.12:2-LUK.12:12
citation: "Luke 12:2–12"
bookCode: LUK
chapterIds: [LUK.12]
historicalArc:
  genre: "Instructional address to 'friends' on disclosure of speech, whom to fear, confession and denial, forgiveness of speech, and answering authorities."
  actors: "the speaker (I / Me), his friends (you), those who kill the body, Him who after killing has power to cast into hell, God, sparrows, men, the Son of Man, the angels of God, anyone who speaks word against the Son of Man, him who blasphemes against the Holy Spirit, those who bring the hearers to synagogues and magistrates and authorities, the Holy Spirit"
  sequence: "Nothing covered will not be revealed, nor hidden that will not be known; therefore whatever the hearers have spoken in the dark will be heard in the light, and what they have spoken in the ear in inner rooms will be proclaimed on the housetops; the speaker tells his friends not to be afraid of those who kill the body and after that have no more that they can do; he will show whom they should fear: Fear Him who, after He has killed, has power to cast into hell; five sparrows are sold for two copper coins, and not one of them is forgotten before God; the hairs of their head are all numbered, they are told not to fear therefore, and they are of more value than many sparrows; whoever confesses the speaker before men, the Son of Man will confess before the angels of God; he who denies the speaker before men will be denied before the angels of God; anyone who speaks word against the Son of Man will be forgiven, but to him who blasphemes against the Holy Spirit it will not be forgiven; when they bring the hearers to the synagogues and magistrates and authorities, they are not to worry about how or what they should answer or say; the Holy Spirit will teach them in that very hour what they ought to say."
  norms: "Do not be afraid of those who kill the body; fear Him who after killing has power to cast into hell; do not fear therefore, on the ground that hairs are numbered and the hearers are of more value than many sparrows; confess the speaker before men; do not worry about how or what to answer when brought to synagogues, magistrates, and authorities; word against the Son of Man will be forgiven; blasphemy against the Holy Spirit will not be forgiven."
  ending: "The span closes with the Holy Spirit teaching, in that very hour of being brought before authorities, what the hearers ought to say. It does not show a killing, a casting into hell, a confession or denial enacted, a trial, or any answer actually spoken."
moves:
  - id: M1
    description: "Declare that nothing covered or hidden will stay so, so speech in the dark and in inner rooms will be heard in the light and proclaimed on the housetops"
    operator: bound-contain
    roles:
      formBearer: "what is covered, hidden, or spoken in the dark and in inner rooms"
      formServer: "none named"
      formDissolver: "none named"
      law: "nothing covered will not be revealed, nor hidden that will not be known"
    discriminators:
      telos: "that covered and hidden speech be revealed, known, heard in the light, and proclaimed on the housetops"
      boundedness: "named places of origin and destination (dark, inner rooms, light, housetops) under the speaker's therefore"
      trajectory: "ray"
      reference: "participation"
    witness: "LUK.12:2-LUK.12:3"
  - id: M2
    description: "Tell friends not to fear those who kill the body and can do no more, but to fear Him who after killing can cast into hell, then command them not to fear because sparrows are not forgotten, hairs are numbered, and they are worth more than many sparrows"
    operator: invert
    roles:
      formBearer: "the friends"
      formServer: "the speaker who shows whom to fear; God who does not forget sparrows and numbers hairs"
      formDissolver: "none named"
      law: "those who kill the body have no more that they can do after that; fear Him who after killing has power to cast into hell; not one sparrow is forgotten before God; hairs are all numbered; the hearers are of more value than many sparrows"
    discriminators:
      telos: "that the friends fear Him who can cast into hell rather than body-killers, and not fear therefore because they are numbered and valued above sparrows"
      boundedness: "the limit after killing the body (no more that they can do); hell as named further power; numbering of hairs; five sparrows sold for two copper coins"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.12:4-LUK.12:7"
  - id: M3
    description: "Match confession of the speaker before men with the Son of Man's confession before the angels of God, and denial before men with being denied before the angels of God"
    operator: bound-contain
    roles:
      formBearer: "whoever confesses or denies the speaker before men"
      formServer: "the Son of Man who will confess the confessor before the angels of God"
      formDissolver: "none named"
      law: "whoever confesses the speaker before men, him the Son of Man will confess before the angels of God; he who denies the speaker before men will be denied before the angels of God"
    discriminators:
      telos: "that confession before men be answered by the Son of Man before the angels of God, and denial before men by denial before the angels of God"
      boundedness: "the named venues before men and before the angels of God"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.12:8-LUK.12:9"
  - id: M4
    description: "Promise forgiveness for speaking word against the Son of Man and withhold forgiveness for blasphemy against the Holy Spirit"
    operator: bound-contain
    roles:
      formBearer: "anyone who speaks word against the Son of Man; him who blasphemes against the Holy Spirit"
      formServer: "none named"
      formDissolver: "none named"
      law: "word against the Son of Man will be forgiven; blasphemy against the Holy Spirit will not be forgiven"
    discriminators:
      telos: "forgiveness for word against the Son of Man; unforgiveness for blasphemy against the Holy Spirit"
      boundedness: "the named distinction between speaking word against the Son of Man and blaspheming against the Holy Spirit"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.12:10"
  - id: M5
    description: "Forbid worry about how or what to answer when brought to synagogues, magistrates, and authorities, because the Holy Spirit will teach in that hour what to say"
    operator: bound-contain
    roles:
      formBearer: "the hearers brought to synagogues, magistrates, and authorities"
      formServer: "the Holy Spirit who will teach what they ought to say"
      formDissolver: "none named"
      law: "do not worry about how or what to answer or say; the Holy Spirit will teach in that very hour what they ought to say"
    discriminators:
      telos: "that the hearers not worry about how or what to say, because the Holy Spirit will teach them in that hour"
      boundedness: "that very hour of being brought to synagogues, magistrates, and authorities"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.12:11-LUK.12:12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows a killing, a casting into hell, a confession or denial enacted, or an answer spoken before authorities, and it never names who covered the things that will be revealed."
  counterevidence: "The speaker commands friends to fear Him who can cast into hell and then commands them not to fear therefore, so one fear-reversal cannot absorb both sentences without remainder."
  failedScalePort: "Speech moving from inner rooms to housetops republishes the hearers' own words, whereas confession before men is answered by the Son of Man confessing the person before angels, so the two do not show the same relation at two scales."
  falsify: "The disclosure reading would need revision if revealed and known named only private discovery rather than public hearing, and the confession-matching reading would fail if earthly confession or denial were not paired with a corresponding act before the angels of God."
confidenceLedger:
  - id: c1
    claim: "Nothing covered will not be revealed, nor hidden that will not be known."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:2'}]
    inference: null
  - id: c2
    claim: "Whatever the hearers have spoken in the dark will be heard in the light, and what they have spoken in the ear in inner rooms will be proclaimed on the housetops."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:3'}]
    inference: null
  - id: c3
    claim: "The speaker tells his friends not to be afraid of those who kill the body and after that have no more that they can do."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:4'}]
    inference: null
  - id: c4
    claim: "The friends should fear Him who, after He has killed, has power to cast into hell."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:5'}]
    inference: null
  - id: c5
    claim: "Not one of five sparrows sold for two copper coins is forgotten before God; the hairs of the hearers' head are all numbered; they are of more value than many sparrows and are told not to fear therefore."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:6'}, {grade: OSB, ref: 'LUK.12:7'}]
    inference: null
  - id: c6
    claim: "Whoever confesses the speaker before men, the Son of Man will confess before the angels of God; he who denies the speaker before men will be denied before the angels of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:8'}, {grade: OSB, ref: 'LUK.12:9'}]
    inference: null
  - id: c7
    claim: "Anyone who speaks word against the Son of Man will be forgiven; to him who blasphemes against the Holy Spirit it will not be forgiven."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:10'}]
    inference: null
  - id: c8
    claim: "When they bring the hearers to the synagogues and magistrates and authorities, the hearers are not to worry about how or what they should answer; the Holy Spirit will teach them in that very hour what they ought to say."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:11'}, {grade: OSB, ref: 'LUK.12:12'}]
    inference: null
  - id: c10
    claim: "Reading housetop proclamation and confession before the angels as one secret-to-public relation over-reads the span, because inner-room speech is republished as the same words while confession before men is answered by the Son of Man confessing the person."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.12:3'}, {grade: OSB, ref: 'LUK.12:8'}]
    inference: "LUK.12:3 keeps the hearers' spoken words and changes only the venue; LUK.12:8 changes who confesses and who is confessed."
textDefects:
  - ref: LUK.12:6
    kind: mash
    note: "stored ?And glues the question to the next sentence"
projection:
  status: approved
  note: "Nothing covered will not be revealed, nor hidden that will not be known (Luke 12:2). Do not fear those who kill the body; fear Him who, after He has killed, has power to cast into hell (Luke 12:4–5). Not one sparrow is forgotten; you are of more value than many sparrows (Luke 12:6–7). Whoever confesses Him before men, the Son of Man will confess before the angels of God (Luke 12:8). The Holy Spirit will teach them what to say when they are brought to synagogues and authorities (Luke 12:11–12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Luke 12:2–12 — Symbolic Lens

**Span:** LUK.12:2–LUK.12:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Instructional address to 'friends' on disclosure of speech, whom to fear, confession and denial, forgiveness of speech, and answering authorities.

**Actors and stated stakes:** the speaker (I / Me), his friends (you), those who kill the body, Him who after killing has power to cast into hell, God, sparrows, men, the Son of Man, the angels of God, anyone who speaks word against the Son of Man, him who blasphemes against the Holy Spirit, those who bring the hearers to synagogues and magistrates and authorities, the Holy Spirit

**Narrative or argumentative sequence:**

1. Nothing covered will not be revealed, nor hidden that will not be known.
2. therefore whatever the hearers have spoken in the dark will be heard in the light, and what they have spoken in the ear in inner rooms will be proclaimed on the housetops.
3. the speaker tells his friends not to be afraid of those who kill the body and after that have no more that they can do.
4. he will show whom they should fear: Fear Him who, after He has killed, has power to cast into hell.
5. five sparrows are sold for two copper coins, and not one of them is forgotten before God.
6. the hairs of their head are all numbered, they are told not to fear therefore, and they are of more value than many sparrows.
7. whoever confesses the speaker before men, the Son of Man will confess before the angels of God.
8. he who denies the speaker before men will be denied before the angels of God.
9. anyone who speaks word against the Son of Man will be forgiven, but to him who blasphemes against the Holy Spirit it will not be forgiven.
10. when they bring the hearers to the synagogues and magistrates and authorities, they are not to worry about how or what they should answer or say.
11. the Holy Spirit will teach them in that very hour what they ought to say.

**Explicit norms and causes:** Do not be afraid of those who kill the body; fear Him who after killing has power to cast into hell; do not fear therefore, on the ground that hairs are numbered and the hearers are of more value than many sparrows; confess the speaker before men; do not worry about how or what to answer when brought to synagogues, magistrates, and authorities; word against the Son of Man will be forgiven; blasphemy against the Holy Spirit will not be forgiven.

**Ending or unresolved state:** The span closes with the Holy Spirit teaching, in that very hour of being brought before authorities, what the hearers ought to say. It does not show a killing, a casting into hell, a confession or denial enacted, a trial, or any answer actually spoken.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Declare that nothing covered or hidden will stay so, so speech in the dark and in inner rooms will be heard in the light and proclaimed on the housetops | bound / contain; law = nothing covered will not be revealed, nor hidden that will not be known | telos: that covered and hidden speech be revealed, known, heard in the light, and proclaimed on the housetops; boundedness: named places of origin and destination (dark, inner rooms, light, housetops) under the speaker's therefore; trajectory: ray; reference: participation | LUK.12:2-LUK.12:3 |
| Tell friends not to fear those who kill the body and can do no more, but to fear Him who after killing can cast into hell, then command them not to fear because sparrows are not forgotten, hairs are numbered, and they are worth more than many sparrows | invert; law = those who kill the body have no more that they can do after that; fear Him who after killing has power to cast into hell; not one sparrow is forgotten before God; hairs are all numbered; the hearers are of more value than many sparrows | telos: that the friends fear Him who can cast into hell rather than body-killers, and not fear therefore because they are numbered and valued above sparrows; boundedness: the limit after killing the body (no more that they can do); hell as named further power; numbering of hairs; five sparrows sold for two copper coins; trajectory: ray; reference: undecided | LUK.12:4-LUK.12:7 |
| Match confession of the speaker before men with the Son of Man's confession before the angels of God, and denial before men with being denied before the angels of God | bound / contain; law = whoever confesses the speaker before men, him the Son of Man will confess before the angels of God; he who denies the speaker before men will be denied before the angels of God | telos: that confession before men be answered by the Son of Man before the angels of God, and denial before men by denial before the angels of God; boundedness: the named venues before men and before the angels of God; trajectory: undecided; reference: participation | LUK.12:8-LUK.12:9 |
| Promise forgiveness for speaking word against the Son of Man and withhold forgiveness for blasphemy against the Holy Spirit | bound / contain; law = word against the Son of Man will be forgiven; blasphemy against the Holy Spirit will not be forgiven | telos: forgiveness for word against the Son of Man; unforgiveness for blasphemy against the Holy Spirit; boundedness: the named distinction between speaking word against the Son of Man and blaspheming against the Holy Spirit; trajectory: undecided; reference: undecided | LUK.12:10 |
| Forbid worry about how or what to answer when brought to synagogues, magistrates, and authorities, because the Holy Spirit will teach in that hour what to say | bound / contain; law = do not worry about how or what to answer or say; the Holy Spirit will teach in that very hour what they ought to say | telos: that the hearers not worry about how or what to say, because the Holy Spirit will teach them in that hour; boundedness: that very hour of being brought to synagogues, magistrates, and authorities; trajectory: undecided; reference: undecided | LUK.12:11-LUK.12:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows a killing, a casting into hell, a confession or denial enacted, or an answer spoken before authorities, and it never names who covered the things that will be revealed.
- **Counterevidence or residue:** The speaker commands friends to fear Him who can cast into hell and then commands them not to fear therefore, so one fear-reversal cannot absorb both sentences without remainder.
- **Failed scale port:** Speech moving from inner rooms to housetops republishes the hearers' own words, whereas confession before men is answered by the Son of Man confessing the person before angels, so the two do not show the same relation at two scales.
- **What would falsify or revise the reading:** The disclosure reading would need revision if revealed and known named only private discovery rather than public hearing, and the confession-matching reading would fail if earthly confession or denial were not paired with a corresponding act before the angels of God.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Nothing covered will not be revealed, nor hidden that will not be known. | attested | LUK.12:2 | Direct |
| Whatever the hearers have spoken in the dark will be heard in the light, and what they have spoken in the ear in inner rooms will be proclaimed on the housetops. | attested | LUK.12:3 | Direct |
| The speaker tells his friends not to be afraid of those who kill the body and after that have no more that they can do. | attested | LUK.12:4 | Direct |
| The friends should fear Him who, after He has killed, has power to cast into hell. | attested | LUK.12:5 | Direct |
| Not one of five sparrows sold for two copper coins is forgotten before God; the hairs of the hearers' head are all numbered; they are of more value than many sparrows and are told not to fear therefore. | attested | LUK.12:6, LUK.12:7 | Direct |
| Whoever confesses the speaker before men, the Son of Man will confess before the angels of God; he who denies the speaker before men will be denied before the angels of God. | attested | LUK.12:8, LUK.12:9 | Direct |
| Anyone who speaks word against the Son of Man will be forgiven; to him who blasphemes against the Holy Spirit it will not be forgiven. | attested | LUK.12:10 | Direct |
| When they bring the hearers to the synagogues and magistrates and authorities, the hearers are not to worry about how or what they should answer; the Holy Spirit will teach them in that very hour what they ought to say. | attested | LUK.12:11, LUK.12:12 | Direct |
| Reading housetop proclamation and confession before the angels as one secret-to-public relation over-reads the span, because inner-room speech is republished as the same words while confession before men is answered by the Son of Man confessing the person. | speculative | LUK.12:3, LUK.12:8 | LUK.12:3 keeps the hearers' spoken words and changes only the venue; LUK.12:8 changes who confesses and who is confessed. |
