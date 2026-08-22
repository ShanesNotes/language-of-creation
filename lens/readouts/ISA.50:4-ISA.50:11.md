---
schemaId: loc.lens-readout.v1
pericopeId: ISA.50:4-ISA.50:11
citation: "Isaiah 50:4–11"
bookCode: ISA
chapterIds: [ISA.50]
historicalArc:
  genre: "First-person prophetic speech: an instructed speaker reports help under beating, challenges judges, then a voice addresses hearers who fear the Lord and hearers who kindle their own fire."
  actors: "the Lord, the first-person speaker, His Servant, whoever judges the speaker, those who fear the Lord, those who walk in darkness and have no light, those who kindle a fire and feed a flame"
  sequence: "The Lord gives the speaker the tongue of the learned so as to know when to speak a word at a fitting time, and causes the ear to listen each morning; the Lord's instruction opens the speaker's ears, and the speaker is not disobedient and does not contradict Him; the speaker gives the back to whips and the cheeks to blows and turns not the face from the shame of spitting; the Lord becomes the speaker's helper, so the speaker is not disgraced, makes the face like a solid rock, and knows not to be ashamed; He who pronounces the speaker righteous draws near, and the speaker asks who judges him and bids that one oppose and come near; the Lord will help the speaker; those addressed will grow old like a garment, and old age will devour them as a moth does a garment; a voice asks who fears the Lord and tells that one to listen to the voice of His Servant; those who walk in darkness and have no light are told to trust in the name of the Lord and rely upon God; those addressed kindle a fire and feed a flame, are told to walk in the light of their fire and the flame they kindled, and shall lie down in sorrow, which happened to them for the speaker's sake."
  norms: "A word at a fitting time; morning listening; not disobedient; not contradicting the Lord's instruction; fear the Lord; listen to the voice of His Servant; those without light are to trust in the name of the Lord and rely upon God. Named causes: the Lord gives the tongue and causes the ear; the Lord's instruction opens the ears; the Lord became helper, therefore the speaker was not disgraced; He who pronounces the speaker righteous draws near; the Lord will help; this happened to the fire-kindlers for the speaker's sake."
  ending: "The fire-kindlers are told to walk in their own flame and shall lie down in sorrow; the span does not show anyone leaving that sorrow, and it does not show whether those walking in darkness trust the Lord."
moves:
  - id: M1
    description: "Give the speaker a learned tongue and opened ears for a fitting word; the speaker does not disobey or contradict"
    operator: bound-contain
    roles:
      formBearer: "the speaker's tongue and ear"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "the Lord's instruction; a word at a fitting time; do not contradict Him"
    discriminators:
      telos: "know when to speak a word at a fitting time and listen without disobedience"
      boundedness: "a fitting time; each morning; the Lord's instruction"
      trajectory: "undecided"
      reference: "participation: the speaker receives instruction and does not contradict the Lord"
    witness: "ISA.50:4-ISA.50:5"
  - id: M2
    description: "Give the back, cheeks, and face to whip, blow, and spit; with the Lord as helper, make the face like rock and not be disgraced"
    operator: descend-return
    roles:
      formBearer: "the speaker's back, cheeks, and face"
      formServer: "the Lord as helper"
      formDissolver: "none named"
      law: "the Lord as helper; the speaker turned not away the face"
    discriminators:
      telos: "not be disgraced or ashamed, the Lord having become helper"
      boundedness: "the Lord's help; the face made like a solid rock"
      trajectory: "loop"
      reference: "participation: the helper remains distinct from the speaker who is not disgraced"
    witness: "ISA.50:6-ISA.50:7"
  - id: M3
    description: "Challenge whoever judges the speaker to come near while the one who pronounces him righteous draws near; the addressees will age like a moth-eaten garment"
    operator: test
    roles:
      formBearer: "the speaker whom He pronounces righteous"
      formServer: "He who pronounces the speaker righteous; the Lord who will help"
      formDissolver: "whoever judges or would harm the speaker"
      law: "the Lord's pronouncement of righteousness and help"
    discriminators:
      telos: "the speaker stands as pronounced righteous; those addressed grow old and are moth-devoured"
      boundedness: "the Lord drawing near; opposition at the same time"
      trajectory: "ray"
      reference: "participation: the one who pronounces righteous draws near as distinct from the speaker and from those who judge"
    witness: "ISA.50:8-ISA.50:9"
  - id: M4
    description: "Ask who fears the Lord to listen to His Servant, and tell those walking in darkness to trust the Lord's name"
    operator: test
    roles:
      formBearer: "those who fear the Lord; those who walk in darkness and have no light"
      formServer: "His Servant; God whose name is to be trusted"
      formDissolver: "none named"
      law: "fear the Lord; listen to the voice of His Servant; trust in the name of the Lord and rely upon God"
    discriminators:
      telos: "listen to the Servant and trust the Lord's name rather than remain without light"
      boundedness: "the name of the Lord; the Servant's voice"
      trajectory: "undecided"
      reference: "participation: the Servant is His, and those in darkness are told to rely upon God"
    witness: "ISA.50:10"
  - id: M5
    description: "Kindle and feed a flame, walk in that fire's light, and lie down in sorrow"
    operator: transgress
    roles:
      formBearer: "those who kindle and feed a flame"
      formServer: "none named"
      formDissolver: "those who kindle and feed a flame"
      law: "trust in the name of the Lord and rely upon God"
    discriminators:
      telos: "this happened for the speaker's sake; they shall lie down in sorrow"
      boundedness: "the light of their own fire and the flame they kindled"
      trajectory: "closed-loop"
      reference: "conflation: they walk in a flame they kindled as light rather than relying upon God"
    witness: "ISA.50:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The first-person speaker of verses 4–9 is never named, and the span does not say who holds the whips or whether that speaker is the Servant of verse 10."
  counterevidence: "Verse 11 commands the addressees to walk in the light of their fire, so the flame-path is an announced sentence and not only a stealthy crossing of the trust-command."
  failedScalePort: "The Lord's gift of an instructed ear and tongue to one speaker and the later command that others listen to His Servant share a hearing-theme but do not display the same relation at a second scale."
  falsify: "Wording that made the first-person speaker disobedient, or that showed the fire-kindlers rising from sorrow by the Lord's name, would revise the obedience and sorrow-without-return claims."
confidenceLedger:
  - id: c1
    claim: "The Lord gives the speaker the tongue of the learned so as to know when to speak a word at a fitting time, and causes the ear to listen each morning."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.50:4'}]
    inference: null
  - id: c2
    claim: "The Lord's instruction opens the speaker's ears, and the speaker is not disobedient nor contradicts Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.50:5'}]
    inference: null
  - id: c3
    claim: "The speaker gave the back to whips and the cheeks to blows, and turned not away the face from the shame of spitting."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.50:6'}]
    inference: null
  - id: c4
    claim: "The Lord became the speaker's helper; therefore the speaker was not disgraced, made the face like a solid rock, and knew not to be ashamed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.50:7'}]
    inference: null
  - id: c5
    claim: "He who pronounces the speaker righteous draws near; the speaker asks who judges him and tells that one to oppose and come near."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.50:8'}]
    inference: null
  - id: c6
    claim: "The Lord will help the speaker; those addressed will grow old like a garment, and old age will devour them as a moth does a garment."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.50:9'}]
    inference: null
  - id: c7
    claim: "Whoever fears the Lord is told to listen to the voice of His Servant; those who walk in darkness and have no light are told to trust in the name of the Lord and rely upon God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.50:10'}]
    inference: null
  - id: c8
    claim: "Those addressed kindle a fire and feed a flame, are told to walk in the light of their fire and the flame they kindled, this happened to them for the speaker's sake, and they shall lie down in sorrow."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.50:11'}]
    inference: null
  - id: c10
    claim: "The kindled fire parodies a divine light by copying it into a pliable flame that displaces the Lord."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ISA.50:10'}, {grade: OSB, ref: 'ISA.50:11'}]
    inference: "The span never shows a source-light being copied; it says the addressees have no light and then kindle a fire of their own."
textDefects:
  []
projection:
  status: approved
  note: "The Lord gives the speaker the tongue of the learned so as to know when to speak a word at a fitting time, and causes the ear to listen each morning (Isaiah 50:4). The Lord's instruction opens the speaker's ears, and the speaker is not disobedient nor contradicts Him (Isaiah 50:5). He gave the back to whips and the cheeks to blows, and turned not away the face from the shame of spitting (Isaiah 50:6). The Lord became the speaker's helper; therefore the speaker was not disgraced, made the face like a solid rock, and knew not to be ashamed (Isaiah 50:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Isaiah 50:4–11 — Symbolic Lens

**Span:** ISA.50:4–ISA.50:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** First-person prophetic speech: an instructed speaker reports help under beating, challenges judges, then a voice addresses hearers who fear the Lord and hearers who kindle their own fire.

**Actors and stated stakes:** the Lord, the first-person speaker, His Servant, whoever judges the speaker, those who fear the Lord, those who walk in darkness and have no light, those who kindle a fire and feed a flame

**Narrative or argumentative sequence:**

1. The Lord gives the speaker the tongue of the learned so as to know when to speak a word at a fitting time, and causes the ear to listen each morning.
2. the Lord's instruction opens the speaker's ears, and the speaker is not disobedient and does not contradict Him.
3. the speaker gives the back to whips and the cheeks to blows and turns not the face from the shame of spitting.
4. the Lord becomes the speaker's helper, so the speaker is not disgraced, makes the face like a solid rock, and knows not to be ashamed.
5. He who pronounces the speaker righteous draws near, and the speaker asks who judges him and bids that one oppose and come near.
6. the Lord will help the speaker.
7. those addressed will grow old like a garment, and old age will devour them as a moth does a garment.
8. a voice asks who fears the Lord and tells that one to listen to the voice of His Servant.
9. those who walk in darkness and have no light are told to trust in the name of the Lord and rely upon God.
10. those addressed kindle a fire and feed a flame, are told to walk in the light of their fire and the flame they kindled, and shall lie down in sorrow, which happened to them for the speaker's sake.

**Explicit norms and causes:** A word at a fitting time; morning listening; not disobedient; not contradicting the Lord's instruction; fear the Lord; listen to the voice of His Servant; those without light are to trust in the name of the Lord and rely upon God. Named causes: the Lord gives the tongue and causes the ear; the Lord's instruction opens the ears; the Lord became helper, therefore the speaker was not disgraced; He who pronounces the speaker righteous draws near; the Lord will help; this happened to the fire-kindlers for the speaker's sake.

**Ending or unresolved state:** The fire-kindlers are told to walk in their own flame and shall lie down in sorrow; the span does not show anyone leaving that sorrow, and it does not show whether those walking in darkness trust the Lord.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Give the speaker a learned tongue and opened ears for a fitting word; the speaker does not disobey or contradict | bound / contain; law = the Lord's instruction; a word at a fitting time; do not contradict Him | telos: know when to speak a word at a fitting time and listen without disobedience; boundedness: a fitting time; each morning; the Lord's instruction; trajectory: undecided; reference: participation: the speaker receives instruction and does not contradict the Lord | ISA.50:4-ISA.50:5 |
| Give the back, cheeks, and face to whip, blow, and spit; with the Lord as helper, make the face like rock and not be disgraced | descend / return; law = the Lord as helper; the speaker turned not away the face | telos: not be disgraced or ashamed, the Lord having become helper; boundedness: the Lord's help; the face made like a solid rock; trajectory: loop; reference: participation: the helper remains distinct from the speaker who is not disgraced | ISA.50:6-ISA.50:7 |
| Challenge whoever judges the speaker to come near while the one who pronounces him righteous draws near; the addressees will age like a moth-eaten garment | test; law = the Lord's pronouncement of righteousness and help | telos: the speaker stands as pronounced righteous; those addressed grow old and are moth-devoured; boundedness: the Lord drawing near; opposition at the same time; trajectory: ray; reference: participation: the one who pronounces righteous draws near as distinct from the speaker and from those who judge | ISA.50:8-ISA.50:9 |
| Ask who fears the Lord to listen to His Servant, and tell those walking in darkness to trust the Lord's name | test; law = fear the Lord; listen to the voice of His Servant; trust in the name of the Lord and rely upon God | telos: listen to the Servant and trust the Lord's name rather than remain without light; boundedness: the name of the Lord; the Servant's voice; trajectory: undecided; reference: participation: the Servant is His, and those in darkness are told to rely upon God | ISA.50:10 |
| Kindle and feed a flame, walk in that fire's light, and lie down in sorrow | transgress; law = trust in the name of the Lord and rely upon God | telos: this happened for the speaker's sake; they shall lie down in sorrow; boundedness: the light of their own fire and the flame they kindled; trajectory: closed-loop; reference: conflation: they walk in a flame they kindled as light rather than relying upon God | ISA.50:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The first-person speaker of verses 4–9 is never named, and the span does not say who holds the whips or whether that speaker is the Servant of verse 10.
- **Counterevidence or residue:** Verse 11 commands the addressees to walk in the light of their fire, so the flame-path is an announced sentence and not only a stealthy crossing of the trust-command.
- **Failed scale port:** The Lord's gift of an instructed ear and tongue to one speaker and the later command that others listen to His Servant share a hearing-theme but do not display the same relation at a second scale.
- **What would falsify or revise the reading:** Wording that made the first-person speaker disobedient, or that showed the fire-kindlers rising from sorrow by the Lord's name, would revise the obedience and sorrow-without-return claims.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Lord gives the speaker the tongue of the learned so as to know when to speak a word at a fitting time, and causes the ear to listen each morning. | attested | ISA.50:4 | Direct |
| The Lord's instruction opens the speaker's ears, and the speaker is not disobedient nor contradicts Him. | attested | ISA.50:5 | Direct |
| The speaker gave the back to whips and the cheeks to blows, and turned not away the face from the shame of spitting. | attested | ISA.50:6 | Direct |
| The Lord became the speaker's helper; therefore the speaker was not disgraced, made the face like a solid rock, and knew not to be ashamed. | attested | ISA.50:7 | Direct |
| He who pronounces the speaker righteous draws near; the speaker asks who judges him and tells that one to oppose and come near. | attested | ISA.50:8 | Direct |
| The Lord will help the speaker; those addressed will grow old like a garment, and old age will devour them as a moth does a garment. | attested | ISA.50:9 | Direct |
| Whoever fears the Lord is told to listen to the voice of His Servant; those who walk in darkness and have no light are told to trust in the name of the Lord and rely upon God. | attested | ISA.50:10 | Direct |
| Those addressed kindle a fire and feed a flame, are told to walk in the light of their fire and the flame they kindled, this happened to them for the speaker's sake, and they shall lie down in sorrow. | attested | ISA.50:11 | Direct |
| The kindled fire parodies a divine light by copying it into a pliable flame that displaces the Lord. | speculative | ISA.50:10, ISA.50:11 | The span never shows a source-light being copied; it says the addressees have no light and then kindle a fire of their own. |
