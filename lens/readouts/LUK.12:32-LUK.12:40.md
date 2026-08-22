---
schemaId: loc.lens-readout.v1
pericopeId: LUK.12:32-LUK.12:40
citation: "Luke 12:32–40"
bookCode: LUK
chapterIds: [LUK.12]
historicalArc:
  genre: "spoken teaching: promise and commands, then servant-watch and house-thief comparisons"
  actors: "unnamed speaker, little flock / hearers, Father, thief, moth, wedding-returning master, servants, master of the house, Son of Man"
  sequence: "The speaker tells the little flock not to fear, because it is the Father's good pleasure to give them the kingdom; he commands them to sell what they have and give alms, and to provide money bags that do not grow old and a treasure in the heavens that does not fail, where no thief approaches nor moth destroys; he states that the heart will be where the treasure is; he commands girded waists and burning lamps, and likeness to men waiting for their master to return from the wedding so they open immediately when he knocks; he calls blessed the servants the master finds watching, even in the second or third watch, and says that master will gird himself, seat them to eat, and serve them; he says that if the master of the house had known the thief's hour, he would have watched and not allowed the house to be broken into; he therefore tells them to be ready, because the Son of Man is coming at an hour they do not expect."
  norms: "Do not fear; sell what you have and give alms; provide money bags that do not grow old and treasure in the heavens that does not fail; let the waist be girded and lamps burning; wait and open immediately; watch; be ready, for the Son of Man comes at an unexpected hour."
  ending: "The span closes with the command to be ready for the Son of Man's unexpected coming; it does not show the coming, the knock, the seating and serving, or any actual break-in."
moves:
  - id: M1
    description: "Tells the little flock not to fear, and commands them to sell, give alms, and keep unfailing treasure in the heavens"
    operator: bound-contain
    roles:
      formBearer: "the hearers' treasure"
      formServer: "the hearers who sell, give alms, and provide bags that do not grow old"
      formDissolver: "thief and moth"
      law: "a treasure in the heavens that does not fail; where the treasure is, the heart will be"
    discriminators:
      telos: "the Father is pleased to give the kingdom, and treasure is to be kept where it does not fail"
      boundedness: "money bags that do not grow old; treasure in the heavens where no thief approaches nor moth destroys"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.12:32-LUK.12:34"
  - id: M2
    description: "Commands girded waists, burning lamps, and likeness to men who open immediately when the master returns from the wedding and knocks"
    operator: bound-contain
    roles:
      formBearer: "the waiting hearers"
      formServer: "the hearers who keep girded waists and burning lamps"
      formDissolver: "none named"
      law: "when he comes and knocks they may open to him immediately"
    discriminators:
      telos: "that when he comes and knocks they may open to him immediately"
      boundedness: "girded waist; burning lamps; wait for the master from the wedding; open at the knock"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.12:35-LUK.12:36"
  - id: M3
    description: "Declares servants found watching blessed, even in the second or third watch, and has the arriving master gird himself, seat them, and serve them"
    operator: invert
    roles:
      formBearer: "the servants found watching"
      formServer: "the master who girds himself and serves them"
      formDissolver: "none named"
      law: "Blessed are those servants whom the master, when he comes, will find watching"
    discriminators:
      telos: "bless those found watching by seating them and serving them"
      boundedness: "the master's coming upon those found watching; second or third watch"
      trajectory: "undecided"
      reference: "participation"
    witness: "LUK.12:37-LUK.12:38"
  - id: M4
    description: "Warns that a house-master who knew the thief's hour would have watched and kept the house, and commands readiness for the Son of Man's unexpected coming"
    operator: bound-contain
    roles:
      formBearer: "the house"
      formServer: "the master of the house if he had watched"
      formDissolver: "the thief"
      law: "the Son of Man is coming at an hour you do not expect"
    discriminators:
      telos: "watch and not allow the house to be broken into; therefore be ready"
      boundedness: "the house; the unknown hour; the watch that would have kept the house"
      trajectory: "undecided"
      reference: "undecided"
    witness: "LUK.12:39-LUK.12:40"
philology:
  - term: "girded / gird himself"
    rootFamily: "none claimed from source language"
    grammaticalWork: "the English assigns girding first to the servants' waist, then to the master who serves"
    translationGap: "no source-language verification in this span"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The second and third watch remain a night schedule, and the wedding remains a social return, neither of which the operators convert into a descent or a numbered proof."
  counterevidence: "The master's serving can read as banquet hospitality rather than reversed household rank, and the treasure-heart line can read as a proverb rather than a kept vessel."
  failedScalePort: "The thief who cannot approach heavenly treasure and the thief who would break a house do not show one relation at two scales, because one scene excludes him by place and the other would admit him by an unknown hour."
  falsify: "If girding-and-serving were ordinary masterly hospitality, the invert move would drop, and if be-ready named only an attitude without keeping a house from being broken, the last bound-contain would drop."
confidenceLedger:
  - id: c1
    claim: "The speaker tells the little flock not to fear, for it is the Father's good pleasure to give them the kingdom."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:32'}]
    inference: null
  - id: c2
    claim: "The hearers are commanded to sell what they have and give alms, and to provide money bags that do not grow old and a treasure in the heavens that does not fail, where no thief approaches nor moth destroys."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:33'}]
    inference: null
  - id: c3
    claim: "Where their treasure is, there their heart will be also."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:34'}]
    inference: null
  - id: c4
    claim: "They are to have waists girded and lamps burning, and be like men who wait for their master returning from the wedding so they may open immediately when he knocks."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:35'}, {grade: OSB, ref: 'LUK.12:36'}]
    inference: null
  - id: c5
    claim: "Blessed are those servants whom the master, when he comes, finds watching; he will gird himself, have them sit down to eat, and come and serve them."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:37'}]
    inference: null
  - id: c6
    claim: "If he comes in the second watch or the third watch and finds them so, those servants are blessed."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:38'}]
    inference: null
  - id: c7
    claim: "If the master of the house had known what hour the thief would come, he would have watched and not allowed his house to be broken into."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:39'}]
    inference: null
  - id: c8
    claim: "They are to be ready, for the Son of Man is coming at an hour they do not expect."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.12:40'}]
    inference: null
  - id: c9
    claim: "The master takes up the servants' girding and serves them, reversing who serves whom at the table."
    rating: derived
    evidence: [{grade: OSB, ref: 'LUK.12:35'}, {grade: OSB, ref: 'LUK.12:37'}]
    inference: "The waist-girding required of the hearers is then performed by the master who seats them and serves them."
  - id: c11
    claim: "Reading the Son of Man as a thief-copy fails, because the comparison is limited to an hour that is not known in advance."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.12:39'}, {grade: OSB, ref: 'LUK.12:40'}]
    inference: "A parody operator would need a pliable copy used to displace the source; this span only uses the thief to illustrate unknown timing."
textDefects:
  []
projection:
  status: approved
  note: "The master takes up the servants' girding and serves them, reversing who serves whom at the table. The little flock is not to fear; the Father is pleased to give them the kingdom (Luke 12:32). They are to sell, give alms, and keep treasure in the heavens that does not fail (Luke 12:33). Servants are to be girded and watching for the master's return from the wedding; those found watching are blessed, and the master will gird himself and serve them (Luke 12:35–37). They are to be ready, for the Son of Man comes at an hour they do not expect (Luke 12:40)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: [invert]
  threadClaims:
    invert: [c9]
---

# Luke 12:32–40 — Symbolic Lens

**Span:** LUK.12:32–LUK.12:40  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** spoken teaching: promise and commands, then servant-watch and house-thief comparisons

**Actors and stated stakes:** unnamed speaker, little flock / hearers, Father, thief, moth, wedding-returning master, servants, master of the house, Son of Man

**Narrative or argumentative sequence:**

1. The speaker tells the little flock not to fear, because it is the Father's good pleasure to give them the kingdom.
2. he commands them to sell what they have and give alms, and to provide money bags that do not grow old and a treasure in the heavens that does not fail, where no thief approaches nor moth destroys.
3. he states that the heart will be where the treasure is.
4. he commands girded waists and burning lamps, and likeness to men waiting for their master to return from the wedding so they open immediately when he knocks.
5. he calls blessed the servants the master finds watching, even in the second or third watch, and says that master will gird himself, seat them to eat, and serve them.
6. he says that if the master of the house had known the thief's hour, he would have watched and not allowed the house to be broken into.
7. he therefore tells them to be ready, because the Son of Man is coming at an hour they do not expect.

**Explicit norms and causes:** Do not fear; sell what you have and give alms; provide money bags that do not grow old and treasure in the heavens that does not fail; let the waist be girded and lamps burning; wait and open immediately; watch; be ready, for the Son of Man comes at an unexpected hour.

**Ending or unresolved state:** The span closes with the command to be ready for the Son of Man's unexpected coming; it does not show the coming, the knock, the seating and serving, or any actual break-in.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Tells the little flock not to fear, and commands them to sell, give alms, and keep unfailing treasure in the heavens | bound / contain; law = a treasure in the heavens that does not fail; where the treasure is, the heart will be | telos: the Father is pleased to give the kingdom, and treasure is to be kept where it does not fail; boundedness: money bags that do not grow old; treasure in the heavens where no thief approaches nor moth destroys; trajectory: undecided; reference: participation | LUK.12:32-LUK.12:34 |
| Commands girded waists, burning lamps, and likeness to men who open immediately when the master returns from the wedding and knocks | bound / contain; law = when he comes and knocks they may open to him immediately | telos: that when he comes and knocks they may open to him immediately; boundedness: girded waist; burning lamps; wait for the master from the wedding; open at the knock; trajectory: undecided; reference: participation | LUK.12:35-LUK.12:36 |
| Declares servants found watching blessed, even in the second or third watch, and has the arriving master gird himself, seat them, and serve them | invert; law = Blessed are those servants whom the master, when he comes, will find watching | telos: bless those found watching by seating them and serving them; boundedness: the master's coming upon those found watching; second or third watch; trajectory: undecided; reference: participation | LUK.12:37-LUK.12:38 |
| Warns that a house-master who knew the thief's hour would have watched and kept the house, and commands readiness for the Son of Man's unexpected coming | bound / contain; law = the Son of Man is coming at an hour you do not expect | telos: watch and not allow the house to be broken into; therefore be ready; boundedness: the house; the unknown hour; the watch that would have kept the house; trajectory: undecided; reference: undecided | LUK.12:39-LUK.12:40 |

## Philology notes

- **Term or formula:** girded / gird himself.
- **Root-family or textual relation:** none claimed from source language.
- **Grammatical work performed:** the English assigns girding first to the servants' waist, then to the master who serves.
- **Translation gap and verification status:** no source-language verification in this span; attested.


## Resistance log

- **Unexpressed detail or register:** The second and third watch remain a night schedule, and the wedding remains a social return, neither of which the operators convert into a descent or a numbered proof.
- **Counterevidence or residue:** The master's serving can read as banquet hospitality rather than reversed household rank, and the treasure-heart line can read as a proverb rather than a kept vessel.
- **Failed scale port:** The thief who cannot approach heavenly treasure and the thief who would break a house do not show one relation at two scales, because one scene excludes him by place and the other would admit him by an unknown hour.
- **What would falsify or revise the reading:** If girding-and-serving were ordinary masterly hospitality, the invert move would drop, and if be-ready named only an attitude without keeping a house from being broken, the last bound-contain would drop.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker tells the little flock not to fear, for it is the Father's good pleasure to give them the kingdom. | attested | LUK.12:32 | Direct |
| The hearers are commanded to sell what they have and give alms, and to provide money bags that do not grow old and a treasure in the heavens that does not fail, where no thief approaches nor moth destroys. | attested | LUK.12:33 | Direct |
| Where their treasure is, there their heart will be also. | attested | LUK.12:34 | Direct |
| They are to have waists girded and lamps burning, and be like men who wait for their master returning from the wedding so they may open immediately when he knocks. | attested | LUK.12:35, LUK.12:36 | Direct |
| Blessed are those servants whom the master, when he comes, finds watching; he will gird himself, have them sit down to eat, and come and serve them. | attested | LUK.12:37 | Direct |
| If he comes in the second watch or the third watch and finds them so, those servants are blessed. | attested | LUK.12:38 | Direct |
| If the master of the house had known what hour the thief would come, he would have watched and not allowed his house to be broken into. | attested | LUK.12:39 | Direct |
| They are to be ready, for the Son of Man is coming at an hour they do not expect. | attested | LUK.12:40 | Direct |
| The master takes up the servants' girding and serves them, reversing who serves whom at the table. | derived | LUK.12:35, LUK.12:37 | The waist-girding required of the hearers is then performed by the master who seats them and serves them. |
| Reading the Son of Man as a thief-copy fails, because the comparison is limited to an hour that is not known in advance. | speculative | LUK.12:39, LUK.12:40 | A parody operator would need a pliable copy used to displace the source; this span only uses the thief to illustrate unknown timing. |
