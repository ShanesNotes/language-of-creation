---
schemaId: loc.lens-readout.v1
pericopeId: MRK.3:13-MRK.3:19
citation: "Mark 3:13–19"
bookCode: MRK
chapterIds: [MRK.3]
historicalArc:
  genre: "Gospel narrative of a mountain call, appointment of twelve, naming, roster, and house entry"
  actors: "He; those He Himself wanted; Simon, to whom He gave the name Peter; James the son of Zebedee; John the brother of James; Andrew; Philip; Bartholomew; Matthew; Thomas; James the son of Alphaeus; Thaddaeus; Simon the Cananite; Judas Iscariot"
  sequence: "He went up on the mountain and called to Him those He Himself wanted; they came to Him; He appointed twelve that they might be with Him and that He might send them out to preach, and to have power to heal sicknesses and to cast out demons; He gave Simon the name Peter; He gave James and John the name Boanerges, that is, 'Sons of Thunder'; Andrew, Philip, Bartholomew, Matthew, Thomas, James the son of Alphaeus, Thaddaeus, and Simon the Cananite are named; Judas Iscariot, who also betrayed Him, is named last; they went into a house"
  norms: "He Himself wanted those He called; the twelve are appointed that they might be with Him, that He might send them out to preach, and to have power to heal sicknesses and to cast out demons; He gives names to Simon and to James and John"
  ending: "They went into a house; the span does not show the sending, preaching, healing, casting-out, or the betrayal taking place"
moves:
  - id: M1
    description: "He goes up on the mountain and calls to Him those He Himself wanted; they come to Him"
    operator: bound-contain
    roles:
      formBearer: "those He Himself wanted"
      formServer: "He"
      formDissolver: "none named"
      law: "those He Himself wanted"
    discriminators:
      telos: "He calls to Himself those He Himself wanted, and they come to Him"
      boundedness: "the mountain; the set of those He Himself wanted"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.3:13"
  - id: M2
    description: "He appoints twelve that they might be with Him, that He might send them out to preach, and to have power to heal sicknesses and to cast out demons"
    operator: bound-contain
    roles:
      formBearer: "the twelve"
      formServer: "He"
      formDissolver: "none named"
      law: "appointment of twelve to be with Him, to be sent out to preach, and to have power to heal sicknesses and to cast out demons"
    discriminators:
      telos: "that they might be with Him and that He might send them out to preach, and to have power to heal sicknesses and to cast out demons"
      boundedness: "the appointed twelve; the stated purposes"
      trajectory: "undecided"
      reference: "participation: they are to be with Him and to be sent by Him, remaining those who receive power"
    witness: "MRK.3:14-MRK.3:15"
  - id: M3
    description: "He gives Simon the name Peter and James and John the name Boanerges, and the twelve are listed through Judas Iscariot who also betrayed Him"
    operator: bound-contain
    roles:
      formBearer: "the named twelve"
      formServer: "He"
      formDissolver: "none named"
      law: "the given names Peter and Boanerges, that is, 'Sons of Thunder'"
    discriminators:
      telos: "He gives names to Simon and to James and John and completes the roster, identifying Judas Iscariot as the one who also betrayed Him"
      boundedness: "the closed roster of twelve names"
      trajectory: "undecided"
      reference: "participation: Simon remains Simon while receiving Peter; James and John remain themselves while receiving Boanerges"
    witness: "MRK.3:16-MRK.3:19"
philology:
  - term: "Boanerges, that is, 'Sons of Thunder'"
    rootFamily: "in-text name gloss supplied by the narrator"
    grammaticalWork: "equates the given name Boanerges with Sons of Thunder for James and John"
    translationGap: "stored English already glosses the name; source-language etymology is not verified in this span"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Father-names, the Cananite label, and the unshown interior of the house remain in identifier and setting registers this span does not further explain."
  counterevidence: "Judas Iscariot stands inside the appointed twelve while the narrator already marks him as the one who also betrayed Him, so the numbered company is not shown as already purged."
  failedScalePort: "The span never restates the appointment-relation at another scale, so no scale port is claimed."
  falsify: "Enactment of the sending, healing, casting-out, or betrayal inside these verses, or a narration of the mountain as a descent into danger, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "He went up on the mountain and called to Him those He Himself wanted, and they came to Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.3:13'}]
    inference: null
  - id: c2
    claim: "He appointed twelve, that they might be with Him and that He might send them out to preach."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.3:14'}]
    inference: null
  - id: c3
    claim: "The twelve are appointed to have power to heal sicknesses and to cast out demons."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.3:15'}]
    inference: null
  - id: c4
    claim: "Simon is the one to whom He gave the name Peter."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.3:16'}]
    inference: null
  - id: c5
    claim: "He gave James the son of Zebedee and John the brother of James the name Boanerges, that is, 'Sons of Thunder'."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.3:17'}]
    inference: null
  - id: c6
    claim: "Andrew, Philip, Bartholomew, Matthew, Thomas, James the son of Alphaeus, Thaddaeus, and Simon the Cananite are named in the roster."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.3:18'}]
    inference: null
  - id: c7
    claim: "Judas Iscariot is named as the one who also betrayed Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.3:19'}]
    inference: null
  - id: c8
    claim: "They went into a house."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.3:19'}]
    inference: null
  - id: c10
    claim: "Reading the mountain as heaven, the twelve as a tribal body, the house as a sanctuary, or Judas as already dissolving the company fails, because this span states ascent, appointment, names, a betrayal-label, and house-entry without those identifications."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MRK.3:13'}, {grade: OSB, ref: 'MRK.3:14'}, {grade: OSB, ref: 'MRK.3:19'}]
    inference: "Those mappings would require identifications the stored English does not make, so the over-read is logged rather than promoted."
textDefects:
  []
projection:
  status: approved
  note: "He went up on the mountain and called to Him those He Himself wanted, and they came to Him (Mark 3:13). He appointed twelve, that they might be with Him and that He might send them out to preach (Mark 3:14). The twelve are appointed to have power to heal sicknesses and to cast out demons (Mark 3:15). Simon is the one to whom He gave the name Peter (Mark 3:16). He gave James the son of Zebedee and John the brother of James the name Boanerges, that is, 'Sons of Thunder' (Mark 3:17). Judas Iscariot is named as the one who also betrayed Him (Mark 3:19)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Mark 3:13–19 — Symbolic Lens

**Span:** MRK.3:13–MRK.3:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of a mountain call, appointment of twelve, naming, roster, and house entry

**Actors and stated stakes:** He; those He Himself wanted; Simon, to whom He gave the name Peter; James the son of Zebedee; John the brother of James; Andrew; Philip; Bartholomew; Matthew; Thomas; James the son of Alphaeus; Thaddaeus; Simon the Cananite; Judas Iscariot

**Narrative or argumentative sequence:**

1. He went up on the mountain and called to Him those He Himself wanted.
2. they came to Him.
3. He appointed twelve that they might be with Him and that He might send them out to preach, and to have power to heal sicknesses and to cast out demons.
4. He gave Simon the name Peter.
5. He gave James and John the name Boanerges, that is, 'Sons of Thunder'.
6. Andrew, Philip, Bartholomew, Matthew, Thomas, James the son of Alphaeus, Thaddaeus, and Simon the Cananite are named.
7. Judas Iscariot, who also betrayed Him, is named last.
8. they went into a house.

**Explicit norms and causes:** He Himself wanted those He called; the twelve are appointed that they might be with Him, that He might send them out to preach, and to have power to heal sicknesses and to cast out demons; He gives names to Simon and to James and John

**Ending or unresolved state:** They went into a house; the span does not show the sending, preaching, healing, casting-out, or the betrayal taking place

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| He goes up on the mountain and calls to Him those He Himself wanted; they come to Him | bound / contain; law = those He Himself wanted | telos: He calls to Himself those He Himself wanted, and they come to Him; boundedness: the mountain; the set of those He Himself wanted; trajectory: undecided; reference: undecided | MRK.3:13 |
| He appoints twelve that they might be with Him, that He might send them out to preach, and to have power to heal sicknesses and to cast out demons | bound / contain; law = appointment of twelve to be with Him, to be sent out to preach, and to have power to heal sicknesses and to cast out demons | telos: that they might be with Him and that He might send them out to preach, and to have power to heal sicknesses and to cast out demons; boundedness: the appointed twelve; the stated purposes; trajectory: undecided; reference: participation: they are to be with Him and to be sent by Him, remaining those who receive power | MRK.3:14-MRK.3:15 |
| He gives Simon the name Peter and James and John the name Boanerges, and the twelve are listed through Judas Iscariot who also betrayed Him | bound / contain; law = the given names Peter and Boanerges, that is, 'Sons of Thunder' | telos: He gives names to Simon and to James and John and completes the roster, identifying Judas Iscariot as the one who also betrayed Him; boundedness: the closed roster of twelve names; trajectory: undecided; reference: participation: Simon remains Simon while receiving Peter; James and John remain themselves while receiving Boanerges | MRK.3:16-MRK.3:19 |

## Philology notes

- **Term or formula:** Boanerges, that is, 'Sons of Thunder'.
- **Root-family or textual relation:** in-text name gloss supplied by the narrator.
- **Grammatical work performed:** equates the given name Boanerges with Sons of Thunder for James and John.
- **Translation gap and verification status:** stored English already glosses the name; source-language etymology is not verified in this span; attested.


## Resistance log

- **Unexpressed detail or register:** Father-names, the Cananite label, and the unshown interior of the house remain in identifier and setting registers this span does not further explain.
- **Counterevidence or residue:** Judas Iscariot stands inside the appointed twelve while the narrator already marks him as the one who also betrayed Him, so the numbered company is not shown as already purged.
- **Failed scale port:** The span never restates the appointment-relation at another scale, so no scale port is claimed.
- **What would falsify or revise the reading:** Enactment of the sending, healing, casting-out, or betrayal inside these verses, or a narration of the mountain as a descent into danger, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He went up on the mountain and called to Him those He Himself wanted, and they came to Him. | attested | MRK.3:13 | Direct |
| He appointed twelve, that they might be with Him and that He might send them out to preach. | attested | MRK.3:14 | Direct |
| The twelve are appointed to have power to heal sicknesses and to cast out demons. | attested | MRK.3:15 | Direct |
| Simon is the one to whom He gave the name Peter. | attested | MRK.3:16 | Direct |
| He gave James the son of Zebedee and John the brother of James the name Boanerges, that is, 'Sons of Thunder'. | attested | MRK.3:17 | Direct |
| Andrew, Philip, Bartholomew, Matthew, Thomas, James the son of Alphaeus, Thaddaeus, and Simon the Cananite are named in the roster. | attested | MRK.3:18 | Direct |
| Judas Iscariot is named as the one who also betrayed Him. | attested | MRK.3:19 | Direct |
| They went into a house. | attested | MRK.3:19 | Direct |
| Reading the mountain as heaven, the twelve as a tribal body, the house as a sanctuary, or Judas as already dissolving the company fails, because this span states ascent, appointment, names, a betrayal-label, and house-entry without those identifications. | speculative | MRK.3:13, MRK.3:14, MRK.3:19 | Those mappings would require identifications the stored English does not make, so the over-read is logged rather than promoted. |
