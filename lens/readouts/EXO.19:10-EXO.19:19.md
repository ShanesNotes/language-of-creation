---
schemaId: loc.lens-readout.v1
pericopeId: EXO.19:10-EXO.19:19
citation: "Exodus 19:10–19"
bookCode: EXO
chapterIds: [EXO.19]
historicalArc:
  genre: "narrative of instruction, preparation, and the Lord's descent on Mount Sinai"
  actors: "the Lord, Moses, the people, God, man or beast named in the death rule"
  sequence: "The Lord tells Moses to go down, solemnly charge the people, sanctify them today and tomorrow, and let them wash their clothes; they are to be ready for the third day, when the Lord will descend upon Mount Sinai in the sight of all the people; Moses is to set bounds for the people all around, warning them not to go up to the mountain or touch its base, for whoever touches the mountain shall surely die; a hand shall not touch that one, who shall be stoned or shot with an arrow, whether man or beast, and shall not live; when the thunders, the trumpets, and the cloud depart from the mountain, they shall ascend the mountain; Moses went down from the mountain, sanctified the people, and they washed their clothes; he told them to be ready for the third day and not to come near their wives; on the third day in the morning there were thunderings and lightnings and a dark cloud on Sinai, the trumpet was very loud, and all the people in the camp trembled; Moses brought the people out of the camp to meet with God, and they stood at the foot of the mountain; Sinai was completely enveloped in smoke because God descended upon it in fire, its smoke ascended like the smoke of a furnace, and the people were exceedingly amazed; the blast of the trumpet sounded long and became louder and louder, Moses spoke, and God answered him by voice"
  norms: "sanctify the people today and tomorrow and let them wash their clothes; be ready for the third day; set bounds all around; do not go up to the mountain or touch its base; whoever touches the mountain shall surely die; not a hand shall touch him; he shall be stoned or shot with an arrow; whether man or beast, he shall not live; when the thunders, the trumpets, and the cloud depart, they shall ascend; do not come near your wives"
  ending: "The trumpet blast sounds long and grows louder; Moses speaks and God answers him by voice; the people stand at the foot of the mountain and have not ascended, and the cloud has not departed"
moves:
  - id: M1
    description: "Command Moses to go down, charge and sanctify the people, and have them wash for the third day"
    operator: bound-contain
    roles:
      formBearer: "the people"
      formServer: "Moses"
      formDissolver: "none named"
      law: "sanctify today and tomorrow; wash their clothes; be ready for the third day, when the Lord will descend upon Mount Sinai in the sight of all the people"
    discriminators:
      telos: "make the people sanctified and ready for the Lord's third-day descent in their sight"
      boundedness: "today and tomorrow; washing of clothes; the third day"
      trajectory: "undecided"
      reference: "participation"
    witness: "EXO.19:10-EXO.19:11"
  - id: M2
    description: "Set bounds around the mountain forbidding ascent or touch until the signs depart"
    operator: bound-contain
    roles:
      formBearer: "the people"
      formServer: "Moses"
      formDissolver: "none named"
      law: "set bounds all around; do not go up or touch the base; whoever touches the mountain shall surely die; not a hand shall touch him; stone or shoot, man or beast; they shall ascend when the thunders, the trumpets, and the cloud depart"
    discriminators:
      telos: "keep the people and beasts from going up or touching the mountain, and permit ascent only after the signs depart"
      boundedness: "bounds all around the people; the mountain and its base; death by stone or arrow without hand-touch; until thunders, trumpets, and cloud depart"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EXO.19:12-EXO.19:13"
  - id: M3
    description: "Go down, sanctify the people, wash their clothes, and forbid coming near their wives"
    operator: bound-contain
    roles:
      formBearer: "the people"
      formServer: "Moses"
      formDissolver: "none named"
      law: "sanctify; wash their clothes; be ready for the third day; do not come near your wives"
    discriminators:
      telos: "enact the charge so the people are sanctified, washed, and ready, including not coming near their wives"
      boundedness: "Moses gone down from the mountain to the people; washed clothes; the third-day readiness; the wives-nearness ban"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EXO.19:14-EXO.19:15"
  - id: M4
    description: "Descend in fire on the third day as the people stand at the foot and Moses and God speak"
    operator: descend-return
    roles:
      formBearer: "the people"
      formServer: "Moses"
      formDissolver: "none named"
      law: "on the third day the Lord will descend upon Mount Sinai in the sight of all the people; they stand at the foot and do not go up or touch"
    discriminators:
      telos: "God descends upon Sinai in the people's sight; they meet God at the foot; Moses speaks and God answers by voice"
      boundedness: "the third day in the morning; the people brought out of the camp and standing at the foot, not on the mountain"
      trajectory: "undecided"
      reference: "participation"
    witness: "EXO.19:16-EXO.19:19"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The third-day count and the stone-or-arrow execution rule remain calendar and technical-legal details the lens does not turn into an operator."
  counterevidence: "The same instructions that forbid going up also say they shall ascend when thunders, trumpets, and cloud depart, and those signs have not departed by the close."
  failedScalePort: "Clothes-washing, the wives-nearness ban, and the mountain bounds never show one relation at two scales; each limit stays local."
  falsify: "A living toucher of the mountain, or an ascent while the cloud still covers Sinai, would revise the bound-contain reading of the meeting."
confidenceLedger:
  - id: c1
    claim: "The Lord tells Moses to go down, solemnly charge the people, sanctify them today and tomorrow, and let them wash their clothes, to be ready for the third day, when the Lord will descend upon Mount Sinai in the sight of all the people."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.19:10'}, {grade: OSB, ref: 'EXO.19:11'}]
    inference: null
  - id: c2
    claim: "Moses is to set bounds for the people all around, warning them not to go up to the mountain or touch its base; whoever touches the mountain shall surely die, and a hand shall not touch him, but he shall be stoned or shot with an arrow, whether man or beast."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.19:12'}, {grade: OSB, ref: 'EXO.19:13'}]
    inference: null
  - id: c3
    claim: "When the thunders, the trumpets, and the cloud depart from the mountain, they shall ascend the mountain."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.19:13'}]
    inference: null
  - id: c4
    claim: "Moses went down from the mountain to the people and sanctified them; they washed their clothes; he told them to be ready for the third day and not to come near their wives."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.19:14'}, {grade: OSB, ref: 'EXO.19:15'}]
    inference: null
  - id: c5
    claim: "On the third day in the morning there were thunderings and lightnings and a dark cloud on Mount Sinai, the trumpet was very loud, all the people in the camp trembled, and Moses brought them out of the camp to meet with God; they stood at the foot of the mountain."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.19:16'}, {grade: OSB, ref: 'EXO.19:17'}]
    inference: null
  - id: c6
    claim: "Mount Sinai was completely enveloped in smoke because God descended upon it in fire; its smoke ascended like the smoke of a furnace; the people were exceedingly amazed; the trumpet blast sounded long and became louder, Moses spoke, and God answered him by voice."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.19:18'}, {grade: OSB, ref: 'EXO.19:19'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The Lord tells Moses to go down, solemnly charge the people, sanctify them today and tomorrow, and let them wash their clothes, to be ready for the third day, when the Lord will descend upon Mount Sinai in the sight of all the people (Exodus 19:10–11). Moses is to set bounds for the people all around, warning them not to go up to the mountain or touch its base; whoever touches the mountain shall surely die, and a hand shall not touch him, but he shall be stoned or shot with an arrow, whether man or beast (Exodus 19:12–13)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Exodus 19:10–19 — Symbolic Lens

**Span:** EXO.19:10–EXO.19:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** narrative of instruction, preparation, and the Lord's descent on Mount Sinai

**Actors and stated stakes:** the Lord, Moses, the people, God, man or beast named in the death rule

**Narrative or argumentative sequence:**

1. The Lord tells Moses to go down, solemnly charge the people, sanctify them today and tomorrow, and let them wash their clothes.
2. they are to be ready for the third day, when the Lord will descend upon Mount Sinai in the sight of all the people.
3. Moses is to set bounds for the people all around, warning them not to go up to the mountain or touch its base, for whoever touches the mountain shall surely die.
4. a hand shall not touch that one, who shall be stoned or shot with an arrow, whether man or beast, and shall not live.
5. when the thunders, the trumpets, and the cloud depart from the mountain, they shall ascend the mountain.
6. Moses went down from the mountain, sanctified the people, and they washed their clothes.
7. he told them to be ready for the third day and not to come near their wives.
8. on the third day in the morning there were thunderings and lightnings and a dark cloud on Sinai, the trumpet was very loud, and all the people in the camp trembled.
9. Moses brought the people out of the camp to meet with God, and they stood at the foot of the mountain.
10. Sinai was completely enveloped in smoke because God descended upon it in fire, its smoke ascended like the smoke of a furnace, and the people were exceedingly amazed.
11. the blast of the trumpet sounded long and became louder and louder, Moses spoke, and God answered him by voice.

**Explicit norms and causes:** sanctify the people today and tomorrow and let them wash their clothes; be ready for the third day; set bounds all around; do not go up to the mountain or touch its base; whoever touches the mountain shall surely die; not a hand shall touch him; he shall be stoned or shot with an arrow; whether man or beast, he shall not live; when the thunders, the trumpets, and the cloud depart, they shall ascend; do not come near your wives

**Ending or unresolved state:** The trumpet blast sounds long and grows louder; Moses speaks and God answers him by voice; the people stand at the foot of the mountain and have not ascended, and the cloud has not departed

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Command Moses to go down, charge and sanctify the people, and have them wash for the third day | bound / contain; law = sanctify today and tomorrow; wash their clothes; be ready for the third day, when the Lord will descend upon Mount Sinai in the sight of all the people | telos: make the people sanctified and ready for the Lord's third-day descent in their sight; boundedness: today and tomorrow; washing of clothes; the third day; trajectory: undecided; reference: participation | EXO.19:10-EXO.19:11 |
| Set bounds around the mountain forbidding ascent or touch until the signs depart | bound / contain; law = set bounds all around; do not go up or touch the base; whoever touches the mountain shall surely die; not a hand shall touch him; stone or shoot, man or beast; they shall ascend when the thunders, the trumpets, and the cloud depart | telos: keep the people and beasts from going up or touching the mountain, and permit ascent only after the signs depart; boundedness: bounds all around the people; the mountain and its base; death by stone or arrow without hand-touch; until thunders, trumpets, and cloud depart; trajectory: undecided; reference: undecided | EXO.19:12-EXO.19:13 |
| Go down, sanctify the people, wash their clothes, and forbid coming near their wives | bound / contain; law = sanctify; wash their clothes; be ready for the third day; do not come near your wives | telos: enact the charge so the people are sanctified, washed, and ready, including not coming near their wives; boundedness: Moses gone down from the mountain to the people; washed clothes; the third-day readiness; the wives-nearness ban; trajectory: undecided; reference: undecided | EXO.19:14-EXO.19:15 |
| Descend in fire on the third day as the people stand at the foot and Moses and God speak | descend / return; law = on the third day the Lord will descend upon Mount Sinai in the sight of all the people; they stand at the foot and do not go up or touch | telos: God descends upon Sinai in the people's sight; they meet God at the foot; Moses speaks and God answers by voice; boundedness: the third day in the morning; the people brought out of the camp and standing at the foot, not on the mountain; trajectory: undecided; reference: participation | EXO.19:16-EXO.19:19 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The third-day count and the stone-or-arrow execution rule remain calendar and technical-legal details the lens does not turn into an operator.
- **Counterevidence or residue:** The same instructions that forbid going up also say they shall ascend when thunders, trumpets, and cloud depart, and those signs have not departed by the close.
- **Failed scale port:** Clothes-washing, the wives-nearness ban, and the mountain bounds never show one relation at two scales; each limit stays local.
- **What would falsify or revise the reading:** A living toucher of the mountain, or an ascent while the cloud still covers Sinai, would revise the bound-contain reading of the meeting.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Lord tells Moses to go down, solemnly charge the people, sanctify them today and tomorrow, and let them wash their clothes, to be ready for the third day, when the Lord will descend upon Mount Sinai in the sight of all the people. | attested | EXO.19:10, EXO.19:11 | Direct |
| Moses is to set bounds for the people all around, warning them not to go up to the mountain or touch its base; whoever touches the mountain shall surely die, and a hand shall not touch him, but he shall be stoned or shot with an arrow, whether man or beast. | attested | EXO.19:12, EXO.19:13 | Direct |
| When the thunders, the trumpets, and the cloud depart from the mountain, they shall ascend the mountain. | attested | EXO.19:13 | Direct |
| Moses went down from the mountain to the people and sanctified them; they washed their clothes; he told them to be ready for the third day and not to come near their wives. | attested | EXO.19:14, EXO.19:15 | Direct |
| On the third day in the morning there were thunderings and lightnings and a dark cloud on Mount Sinai, the trumpet was very loud, all the people in the camp trembled, and Moses brought them out of the camp to meet with God; they stood at the foot of the mountain. | attested | EXO.19:16, EXO.19:17 | Direct |
| Mount Sinai was completely enveloped in smoke because God descended upon it in fire; its smoke ascended like the smoke of a furnace; the people were exceedingly amazed; the trumpet blast sounded long and became louder, Moses spoke, and God answered him by voice. | attested | EXO.19:18, EXO.19:19 | Direct |
