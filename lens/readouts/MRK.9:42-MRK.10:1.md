---
schemaId: loc.lens-readout.v1
pericopeId: MRK.9:42-MRK.10:1
citation: "Mark 9:42–10:1"
bookCode: MRK
chapterIds: [MRK.9, MRK.10]
historicalArc:
  genre: "Instructional sayings on causing little ones to stumble, cutting off members that cause sin, and salt, closed by a travel-and-teaching notice."
  actors: "He (speaker of the sayings; the one who arises, travels, and teaches), whoever causes little ones who believe in Him to stumble, the addressed you of hand and foot and eye, little ones who believe in Him, everyone, every sacrifice, salt, one another, multitudes"
  sequence: "Whoever causes one of these little ones who believe in Him to stumble would be better with a millstone hung around his neck and thrown into the sea; if a hand causes sin it is to be cut off, better to enter life maimed than go with two hands into hell, into fire that shall never be quenched, where their worm does not die and the fire is not quenched; if a foot causes sin it is to be cut off, better to enter life lame than be cast with two feet into that hell; if an eye causes sin it is to be plucked out, better to enter the kingdom of God with one eye than be cast with two eyes into hell fire; everyone will be seasoned with fire, and every sacrifice will be seasoned with salt; salt is good, but if it loses its flavor it cannot be seasoned, and they are told to have salt in themselves and peace with one another; He then arose from there, came to the region of Judea by the other side of the Jordan, and as multitudes gathered to Him again He taught them again as He was accustomed"
  norms: "Causing little ones who believe in Him to stumble is ranked worse than millstone and sea; a hand, foot, or eye that causes sin is to be cut off or plucked out; it is better to enter life or the kingdom of God maimed than to go whole into unquenched hell; salt is good; have salt in yourselves and have peace with one another; everyone will be seasoned with fire and every sacrifice with salt."
  ending: "He arises from there, comes to Judea by the other side of the Jordan, multitudes gather, and He teaches them again as accustomed; no hearer reply is shown, and no millstone, cutting, or seasoning is enacted."
moves:
  - id: M1
    description: "Ranks a millstone around the neck and being thrown into the sea as better than causing a little one who believes in Him to stumble"
    operator: bound-contain
    roles:
      formBearer: "little ones who believe in Me"
      formServer: "none named"
      formDissolver: "whoever causes one of these little ones to stumble"
      law: "do not cause little ones who believe in Him to stumble"
    discriminators:
      telos: "keep little ones who believe in Him from being caused to stumble"
      boundedness: "the protected class is these little ones who believe in Me; millstone around the neck and throwing into the sea name the comparative fate of the causer"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.9:42"
  - id: M2
    description: "Commands cutting off or plucking out a hand, foot, or eye that causes sin, ranking maimed entry into life or the kingdom of God over going whole into unquenched hell"
    operator: bound-contain
    roles:
      formBearer: "you who may enter life or the kingdom of God, or go into hell"
      formServer: "none named"
      formDissolver: "hand, foot, or eye that causes you to sin"
      law: "better to enter life or the kingdom of God maimed than to go whole into hell whose fire is not quenched"
    discriminators:
      telos: "enter into life or the kingdom of God rather than be cast into hell fire that shall never be quenched"
      boundedness: "command to cut off or pluck out the causing member; hell's fire is not quenched"
      trajectory: "ray"
      reference: "undecided"
    witness: "MRK.9:43-MRK.9:48"
  - id: M3
    description: "Declares everyone seasoned with fire and every sacrifice seasoned with salt, then commands having salt in yourselves and peace with one another"
    operator: bound-contain
    roles:
      formBearer: "salt whose flavor may be lost; yourselves told to have salt and peace"
      formServer: "none named"
      formDissolver: "none named"
      law: "salt is good; have salt in yourselves, and have peace with one another"
    discriminators:
      telos: "keep salt's flavor and have peace with one another"
      boundedness: "salt in yourselves; peace with one another; flavor as what salt may lose and not recover"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.9:49-MRK.9:50"
philology:
  - term: "Their worm does not die And the fire is not quenched"
    rootFamily: ""
    grammaticalWork: ""
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the place He arose from, identify these little ones beyond those who believe in Him, or show any hearer response to the sayings."
  counterevidence: "After millstone drowning and unquenched hell, the same speech calls salt good and commands peace with one another, and the close is ordinary travel and teaching rather than fire or cutting."
  failedScalePort: "Causing a little one to stumble, with the whole causer ranked toward millstone and sea, does not carry the same relation as a body part causing sin, with the part cut so the person may enter life, and unquenched hell-fire does not share a stated relation with being seasoned with fire."
  falsify: "The bound-contain series would be revised if the millstone or the cuttings were enacted as a descent with return, or if the span identified hell-fire with the fire that seasons everyone."
confidenceLedger:
  - id: c1
    claim: "Whoever causes one of these little ones who believe in Him to stumble would be better if a millstone were hung around his neck and he were thrown into the sea."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:42'}]
    inference: null
  - id: c2
    claim: "If the hand, foot, or eye causes a person to sin, that member is to be cut off or plucked out."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:43'}, {grade: OSB, ref: 'MRK.9:45'}, {grade: OSB, ref: 'MRK.9:47'}]
    inference: null
  - id: c3
    claim: "It is better to enter life maimed or lame, or the kingdom of God with one eye, than to go or be cast into hell with two hands, two feet, or two eyes."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:43'}, {grade: OSB, ref: 'MRK.9:45'}, {grade: OSB, ref: 'MRK.9:47'}]
    inference: null
  - id: c4
    claim: "Hell is spoken as fire that shall never be quenched, where their worm does not die and the fire is not quenched."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:43'}, {grade: OSB, ref: 'MRK.9:44'}, {grade: OSB, ref: 'MRK.9:48'}]
    inference: null
  - id: c5
    claim: "Everyone will be seasoned with fire, and every sacrifice will be seasoned with salt."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:49'}]
    inference: null
  - id: c6
    claim: "Salt is good, but if the salt loses its flavor it cannot be seasoned; they are told to have salt in themselves and peace with one another."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.9:50'}]
    inference: null
  - id: c7
    claim: "He arose from there, came to the region of Judea by the other side of the Jordan; multitudes gathered to Him again, and He taught them again as He was accustomed."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.10:1'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Whoever causes one of these little ones who believe in Him to stumble would be better with a millstone hung around his neck and thrown into the sea (Mark 9:42). If hand, foot, or eye causes sin, it is to be cut off or plucked out; it is better to enter life maimed than to be cast into hell fire that is not quenched (Mark 9:43–48). Everyone will be seasoned with fire, and every sacrifice with salt; they are told to have salt in themselves and peace with one another (Mark 9:49–50). He came to Judea by the other side of the Jordan; multitudes gathered, and He taught them again (Mark 10:1)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Mark 9:42–10:1 — Symbolic Lens

**Span:** MRK.9:42–MRK.10:1  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Instructional sayings on causing little ones to stumble, cutting off members that cause sin, and salt, closed by a travel-and-teaching notice.

**Actors and stated stakes:** He (speaker of the sayings; the one who arises, travels, and teaches), whoever causes little ones who believe in Him to stumble, the addressed you of hand and foot and eye, little ones who believe in Him, everyone, every sacrifice, salt, one another, multitudes

**Narrative or argumentative sequence:**

1. Whoever causes one of these little ones who believe in Him to stumble would be better with a millstone hung around his neck and thrown into the sea.
2. if a hand causes sin it is to be cut off, better to enter life maimed than go with two hands into hell, into fire that shall never be quenched, where their worm does not die and the fire is not quenched.
3. if a foot causes sin it is to be cut off, better to enter life lame than be cast with two feet into that hell.
4. if an eye causes sin it is to be plucked out, better to enter the kingdom of God with one eye than be cast with two eyes into hell fire.
5. everyone will be seasoned with fire, and every sacrifice will be seasoned with salt.
6. salt is good, but if it loses its flavor it cannot be seasoned, and they are told to have salt in themselves and peace with one another.
7. He then arose from there, came to the region of Judea by the other side of the Jordan, and as multitudes gathered to Him again He taught them again as He was accustomed.

**Explicit norms and causes:** Causing little ones who believe in Him to stumble is ranked worse than millstone and sea; a hand, foot, or eye that causes sin is to be cut off or plucked out; it is better to enter life or the kingdom of God maimed than to go whole into unquenched hell; salt is good; have salt in yourselves and have peace with one another; everyone will be seasoned with fire and every sacrifice with salt.

**Ending or unresolved state:** He arises from there, comes to Judea by the other side of the Jordan, multitudes gather, and He teaches them again as accustomed; no hearer reply is shown, and no millstone, cutting, or seasoning is enacted.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Ranks a millstone around the neck and being thrown into the sea as better than causing a little one who believes in Him to stumble | bound / contain; law = do not cause little ones who believe in Him to stumble | telos: keep little ones who believe in Him from being caused to stumble; boundedness: the protected class is these little ones who believe in Me; millstone around the neck and throwing into the sea name the comparative fate of the causer; trajectory: undecided; reference: undecided | MRK.9:42 |
| Commands cutting off or plucking out a hand, foot, or eye that causes sin, ranking maimed entry into life or the kingdom of God over going whole into unquenched hell | bound / contain; law = better to enter life or the kingdom of God maimed than to go whole into hell whose fire is not quenched | telos: enter into life or the kingdom of God rather than be cast into hell fire that shall never be quenched; boundedness: command to cut off or pluck out the causing member; hell's fire is not quenched; trajectory: ray; reference: undecided | MRK.9:43-MRK.9:48 |
| Declares everyone seasoned with fire and every sacrifice seasoned with salt, then commands having salt in yourselves and peace with one another | bound / contain; law = salt is good; have salt in yourselves, and have peace with one another | telos: keep salt's flavor and have peace with one another; boundedness: salt in yourselves; peace with one another; flavor as what salt may lose and not recover; trajectory: undecided; reference: undecided | MRK.9:49-MRK.9:50 |

## Philology notes

- **Term or formula:** Their worm does not die And the fire is not quenched.
- **Root-family or textual relation:** .
- **Grammatical work performed:** .
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not name the place He arose from, identify these little ones beyond those who believe in Him, or show any hearer response to the sayings.
- **Counterevidence or residue:** After millstone drowning and unquenched hell, the same speech calls salt good and commands peace with one another, and the close is ordinary travel and teaching rather than fire or cutting.
- **Failed scale port:** Causing a little one to stumble, with the whole causer ranked toward millstone and sea, does not carry the same relation as a body part causing sin, with the part cut so the person may enter life, and unquenched hell-fire does not share a stated relation with being seasoned with fire.
- **What would falsify or revise the reading:** The bound-contain series would be revised if the millstone or the cuttings were enacted as a descent with return, or if the span identified hell-fire with the fire that seasons everyone.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Whoever causes one of these little ones who believe in Him to stumble would be better if a millstone were hung around his neck and he were thrown into the sea. | attested | MRK.9:42 | Direct |
| If the hand, foot, or eye causes a person to sin, that member is to be cut off or plucked out. | attested | MRK.9:43, MRK.9:45, MRK.9:47 | Direct |
| It is better to enter life maimed or lame, or the kingdom of God with one eye, than to go or be cast into hell with two hands, two feet, or two eyes. | attested | MRK.9:43, MRK.9:45, MRK.9:47 | Direct |
| Hell is spoken as fire that shall never be quenched, where their worm does not die and the fire is not quenched. | attested | MRK.9:43, MRK.9:44, MRK.9:48 | Direct |
| Everyone will be seasoned with fire, and every sacrifice will be seasoned with salt. | attested | MRK.9:49 | Direct |
| Salt is good, but if the salt loses its flavor it cannot be seasoned; they are told to have salt in themselves and peace with one another. | attested | MRK.9:50 | Direct |
| He arose from there, came to the region of Judea by the other side of the Jordan; multitudes gathered to Him again, and He taught them again as He was accustomed. | attested | MRK.10:1 | Direct |
