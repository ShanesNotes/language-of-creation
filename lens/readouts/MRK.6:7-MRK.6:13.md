---
schemaId: loc.lens-readout.v1
pericopeId: MRK.6:7-MRK.6:13
citation: "Mark 6:7–13"
bookCode: MRK
chapterIds: [MRK.6]
historicalArc:
  genre: "Gospel narrative of a sending: He commissions the twelve and they go out to preach, cast out demons, and heal."
  actors: "He, the twelve, whoever will not receive or hear them, people, demons, many who were sick"
  sequence: "He called the twelve to Himself; He began to send them out two by two and gave them power over unclean spirits; He commanded them to take nothing for the journey except a staff, no bag, no bread, no copper in their money belts; they were to wear sandals and not put on two tunics; He told them to stay in a house they entered till they departed from that place; if someone would not receive them nor hear them, they were to shake off the dust under their feet as a testimony against them, and that city would face a less tolerable judgment than Sodom and Gomorrah; they went out and preached that people should repent; they cast out many demons, anointed with oil many who were sick, and healed them."
  norms: "Take nothing except a staff; no bag, no bread, no copper in money belts; wear sandals; do not put on two tunics; stay in the entered house until departure; shake off the dust under the feet as a testimony against those who will not receive or hear; people should repent."
  ending: "They have gone out, preached repentance, cast out many demons, anointed many sick with oil, and healed them; the span does not show their return to Him, any named town's reception or refusal, or the day of judgment."
moves:
  - id: M1
    description: "He calls the twelve to Himself, sends them out two by two, and gives them power over unclean spirits"
    operator: bound-contain
    roles:
      formBearer: "the twelve"
      formServer: "He"
      formDissolver: "unclean spirits"
      law: "the power He gave them over unclean spirits"
    discriminators:
      telos: "send the twelve out able to overpower unclean spirits"
      boundedness: "two by two; power specified as over unclean spirits"
      trajectory: "ray"
      reference: "participation: He gives power and they receive it, distinction held"
    witness: "MRK.6:7"
  - id: M2
    description: "He commands them to take nothing except a staff, wear sandals and not two tunics, stay in the entered house until they depart that place, and shake off the dust as a testimony against whoever will not receive or hear them"
    operator: bound-contain
    roles:
      formBearer: "the twelve on the journey"
      formServer: "He"
      formDissolver: "none named"
      law: "stay there till you depart from that place; shake off the dust under your feet as a testimony against them"
    discriminators:
      telos: "keep lodging in one house until departure and mark non-reception by dust-testimony; that city will have a less tolerable judgment than Sodom and Gomorrah"
      boundedness: "the entered house until they depart from that place, and the dust under their feet at leaving; refused bag, bread, copper, and second tunic are not treated as containing vessels"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.6:8-MRK.6:11"
  - id: M3
    description: "They go out, preach that people should repent, cast out many demons, anoint many sick with oil, and heal them"
    operator: bound-contain
    roles:
      formBearer: "people called to repent, and the sick"
      formServer: "the twelve"
      formDissolver: "demons"
      law: "people should repent"
    discriminators:
      telos: "repentance, expulsion of many demons, and healing of the sick"
      boundedness: "they act under the sending in which He gave them power over unclean spirits; oil is the named medium on the sick"
      trajectory: "ray"
      reference: "participation: they enact the given power without becoming its source"
    witness: "MRK.6:12-MRK.6:13"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not show the twelve returning to Him, any named town receiving or refusing them, or Sodom and Gomorrah except as a spoken comparison."
  counterevidence: "They were commanded to take a staff and wear sandals, and they went out preaching, casting out many demons, and healing without a narrated dust-shaking or a rejecting city."
  failedScalePort: "The house-stay command, the dust under the feet, and the oil on the sick are not shown as one relation at lodging, city, and body scales."
  falsify: "A close that showed them taking bag or bread, or casting out demons by a power He had not given, or remaining in an unreceiving place without shaking dust, would revise the contained-mission reading."
confidenceLedger:
  - id: c1
    claim: "He called the twelve to Himself, began to send them out two by two, and gave them power over unclean spirits."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.6:7'}]
    inference: null
  - id: c2
    claim: "He commanded them to take nothing for the journey except a staff, no bag, no bread, no copper in their money belts, to wear sandals, and not to put on two tunics."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.6:8'}, {grade: OSB, ref: 'MRK.6:9'}]
    inference: null
  - id: c3
    claim: "He told them, in whatever place they enter a house, to stay there till they depart from that place."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.6:10'}]
    inference: null
  - id: c4
    claim: "He told them that whoever will not receive them nor hear them, when they depart, they are to shake off the dust under their feet as a testimony against them."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.6:11'}]
    inference: null
  - id: c5
    claim: "He said it will be more tolerable for Sodom and Gomorrah in the day of judgment than for that city."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.6:11'}]
    inference: null
  - id: c6
    claim: "They went out and preached that people should repent."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.6:12'}]
    inference: null
  - id: c7
    claim: "They cast out many demons, anointed with oil many who were sick, and healed them."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.6:13'}]
    inference: null
textDefects:
  - ref: MRK.6:8
    kind: mash
    note: "staff-no bag glued on a hyphen; trailing hyphen after money belts"
projection:
  status: approved
  note: "He commanded them to take nothing for the journey except a staff, no bag, no bread, no copper in their money belts, to wear sandals, and not to put on two tunics (Mark 6:8–9). He told them, in whatever place they enter a house, to stay there till they depart from that place (Mark 6:10). He told them that whoever will not receive them nor hear them, when they depart, they are to shake off the dust under their feet as a testimony against them (Mark 6:11). They cast out many demons, anointed with oil many who were sick, and healed them (Mark 6:13)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Mark 6:7–13 — Symbolic Lens

**Span:** MRK.6:7–MRK.6:13  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of a sending: He commissions the twelve and they go out to preach, cast out demons, and heal.

**Actors and stated stakes:** He, the twelve, whoever will not receive or hear them, people, demons, many who were sick

**Narrative or argumentative sequence:**

1. He called the twelve to Himself.
2. He began to send them out two by two and gave them power over unclean spirits.
3. He commanded them to take nothing for the journey except a staff, no bag, no bread, no copper in their money belts.
4. they were to wear sandals and not put on two tunics.
5. He told them to stay in a house they entered till they departed from that place.
6. if someone would not receive them nor hear them, they were to shake off the dust under their feet as a testimony against them, and that city would face a less tolerable judgment than Sodom and Gomorrah.
7. they went out and preached that people should repent.
8. they cast out many demons, anointed with oil many who were sick, and healed them.

**Explicit norms and causes:** Take nothing except a staff; no bag, no bread, no copper in money belts; wear sandals; do not put on two tunics; stay in the entered house until departure; shake off the dust under the feet as a testimony against those who will not receive or hear; people should repent.

**Ending or unresolved state:** They have gone out, preached repentance, cast out many demons, anointed many sick with oil, and healed them; the span does not show their return to Him, any named town's reception or refusal, or the day of judgment.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| He calls the twelve to Himself, sends them out two by two, and gives them power over unclean spirits | bound / contain; law = the power He gave them over unclean spirits | telos: send the twelve out able to overpower unclean spirits; boundedness: two by two; power specified as over unclean spirits; trajectory: ray; reference: participation: He gives power and they receive it, distinction held | MRK.6:7 |
| He commands them to take nothing except a staff, wear sandals and not two tunics, stay in the entered house until they depart that place, and shake off the dust as a testimony against whoever will not receive or hear them | bound / contain; law = stay there till you depart from that place; shake off the dust under your feet as a testimony against them | telos: keep lodging in one house until departure and mark non-reception by dust-testimony; that city will have a less tolerable judgment than Sodom and Gomorrah; boundedness: the entered house until they depart from that place, and the dust under their feet at leaving; refused bag, bread, copper, and second tunic are not treated as containing vessels; trajectory: undecided; reference: undecided | MRK.6:8-MRK.6:11 |
| They go out, preach that people should repent, cast out many demons, anoint many sick with oil, and heal them | bound / contain; law = people should repent | telos: repentance, expulsion of many demons, and healing of the sick; boundedness: they act under the sending in which He gave them power over unclean spirits; oil is the named medium on the sick; trajectory: ray; reference: participation: they enact the given power without becoming its source | MRK.6:12-MRK.6:13 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show the twelve returning to Him, any named town receiving or refusing them, or Sodom and Gomorrah except as a spoken comparison.
- **Counterevidence or residue:** They were commanded to take a staff and wear sandals, and they went out preaching, casting out many demons, and healing without a narrated dust-shaking or a rejecting city.
- **Failed scale port:** The house-stay command, the dust under the feet, and the oil on the sick are not shown as one relation at lodging, city, and body scales.
- **What would falsify or revise the reading:** A close that showed them taking bag or bread, or casting out demons by a power He had not given, or remaining in an unreceiving place without shaking dust, would revise the contained-mission reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He called the twelve to Himself, began to send them out two by two, and gave them power over unclean spirits. | attested | MRK.6:7 | Direct |
| He commanded them to take nothing for the journey except a staff, no bag, no bread, no copper in their money belts, to wear sandals, and not to put on two tunics. | attested | MRK.6:8, MRK.6:9 | Direct |
| He told them, in whatever place they enter a house, to stay there till they depart from that place. | attested | MRK.6:10 | Direct |
| He told them that whoever will not receive them nor hear them, when they depart, they are to shake off the dust under their feet as a testimony against them. | attested | MRK.6:11 | Direct |
| He said it will be more tolerable for Sodom and Gomorrah in the day of judgment than for that city. | attested | MRK.6:11 | Direct |
| They went out and preached that people should repent. | attested | MRK.6:12 | Direct |
| They cast out many demons, anointed with oil many who were sick, and healed them. | attested | MRK.6:13 | Direct |
