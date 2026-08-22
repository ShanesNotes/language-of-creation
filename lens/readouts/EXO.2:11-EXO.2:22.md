---
schemaId: loc.lens-readout.v1
pericopeId: EXO.2:11-EXO.2:22
citation: "Exodus 2:11–22"
bookCode: EXO
chapterIds: [EXO.2]
historicalArc:
  genre: "Prose narrative: grown Moses kills an Egyptian, is exposed, flees to Midian, helps a priest's daughters at a well, marries, and names a son."
  actors: "Moses, an Egyptian beating a Hebrew, two Hebrew men (one who did the wrong), Pharaoh, the priest of Midian, Jethro, Reuel, seven daughters, shepherds, Zipporah, Gershom"
  sequence: "When Moses was grown he went out to his brethren, saw their burdens, and saw an Egyptian beating a Hebrew, one of his brethren of the sons of Israel; he looked this way and that, saw no one, killed the Egyptian, and hid him in the sand; the second day he saw two Hebrew men fighting and asked the one who did the wrong why he was hitting his neighbor; the man asked who made Moses a prince and a judge over them and whether he intended to kill him as he killed the Egyptian; Moses was alarmed that the thing was known; Pharaoh heard and sought to kill Moses; Moses fled from Pharaoh's face, dwelt in Midian, and sat down by a well; the priest of Midian had seven daughters who fed the sheep of their father Jethro, drew water, and filled the troughs; shepherds drove them away; Moses stood up, helped them, and watered the flock; they came to Reuel their father so soon and said an Egyptian delivered them from the shepherds and watered their sheep; Reuel told them to call the man that he may eat bread; Moses dwelt with the man and was given Zipporah; she bore a son whom Moses named Gershom, for he said he had been a sojourner in a foreign land"
  norms: "The striker is called the one who did the wrong for hitting his neighbor; princely and judicial standing is something one is made; Pharaoh seeks to kill Moses once he hears the killing; Reuel commands, Call him, that he may eat bread; Moses names the son because he has been a sojourner in a foreign land."
  ending: "Moses dwells with Reuel, receives Zipporah, and names the son Gershom for sojourning in a foreign land. The span does not show return to Egypt, Pharaoh's further pursuit, or what became of the beaten Hebrew or the two who fought."
moves:
  - id: M1
    description: "Moses goes out to his brethren, sees an Egyptian beating a Hebrew, kills the Egyptian, and hides him in the sand"
    operator: transgress
    roles:
      formBearer: "the beaten Hebrew, named as Moses' brother of the sons of Israel"
      formServer: "Moses, acting after he sees the beating"
      formDissolver: "the Egyptian beating the Hebrew"
      law: "the killing is hidden when Moses sees no one"
    discriminators:
      telos: "stop an Egyptian from beating a Hebrew brother while keeping the killing unseen"
      boundedness: "concealment by looking this way and that and hiding in the sand, which later fails"
      trajectory: "ray"
      reference: "undecided"
    witness: "EXO.2:11-EXO.2:12"
  - id: M2
    description: "Moses questions a Hebrew who hits his neighbor and is asked who made him prince and judge, then alarmed that the killing is known"
    operator: test
    roles:
      formBearer: "Moses' standing as one who may judge a neighbor"
      formServer: "Moses, naming the one who did the wrong"
      formDissolver: "the Hebrew who did the wrong"
      law: "hitting a neighbor is wrong; prince and judge is an office one is made"
    discriminators:
      telos: "the questions refuse Moses' correction and make the killing known"
      boundedness: "prince and judge as an office one is made; no maker is named"
      trajectory: "ray"
      reference: "the speaker conflates the neighbor-question with killing the Egyptian"
    witness: "EXO.2:13-EXO.2:14"
  - id: M3
    description: "Pharaoh seeks to kill Moses; Moses flees from Pharaoh's face, dwells in Midian, and sits by a well"
    operator: descend-return
    roles:
      formBearer: "Moses' life, which Pharaoh seeks to kill"
      formServer: "Moses, fleeing and dwelling"
      formDissolver: "Pharaoh seeking to kill Moses"
      law: "Pharaoh seeks to kill Moses once he hears the matter"
    discriminators:
      telos: "flight keeps Moses from Pharaoh's killing"
      boundedness: "from the face of Pharaoh; the land of Midian; a well"
      trajectory: "ray"
      reference: "undecided"
    witness: "EXO.2:15"
  - id: M4
    description: "Shepherds drive Jethro's daughters from the watering; Moses stands up, helps them, and waters the flock"
    operator: bound-contain
    roles:
      formBearer: "the seven daughters and their father's flock"
      formServer: "Moses, standing up, helping, and watering"
      formDissolver: "the shepherds who drove the daughters away"
      law: "the father's flock is to be watered from the well"
    discriminators:
      telos: "restore watering of the father's flock after the shepherds drive the daughters away"
      boundedness: "the well, the troughs, and the father's flock"
      trajectory: "undecided"
      reference: "the daughters call the helper an Egyptian while he waters their sheep"
    witness: "EXO.2:16-EXO.2:19"
  - id: M5
    description: "Reuel calls Moses to eat bread; Moses dwells with him, receives Zipporah, and names Gershom as a sojourner in a foreign land"
    operator: bound-contain
    roles:
      formBearer: "Moses as sojourner"
      formServer: "Reuel, calling him to bread and giving Zipporah"
      formDissolver: "none named"
      law: "I have been a sojourner in a foreign land"
    discriminators:
      telos: "bring the delivering man in to eat bread, dwell, marry, and name a sojourner-son"
      boundedness: "Reuel's household in the land Moses names foreign"
      trajectory: "ray"
      reference: "participation: Moses dwells and marries while Gershom's name keeps him a sojourner"
    witness: "EXO.2:20-EXO.2:22"
philology:
  - term: "Gershom"
    rootFamily: "the stored English glosses the name as sojourner in a foreign land"
    grammaticalWork: "Moses names the son and immediately gives the reason in speech"
    translationGap: "Hebrew root-play is not verified from this English; only the in-span gloss is used"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not state Moses' motive for the killing, the beaten Hebrew's fate, the fight's outcome, or why the daughters' father is named both Jethro and Reuel."
  counterevidence: "The daughters called Moses an Egyptian after he went out to his Hebrew brethren, and the hidden killing became known the next day."
  failedScalePort: "Egypt's beating and Midian's shepherds both show Moses intervening, but both remain personal episodes and do not establish the same relation at two scales."
  falsify: "A verse that made Moses prince and judge, kept the killing hidden, or returned him to Egypt in this span would revise the reading."
confidenceLedger:
  - id: c1
    claim: "When Moses was grown he went out to his brethren, saw their burdens, and saw an Egyptian beating a Hebrew, one of his brethren of the sons of Israel."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:11'}]
    inference: null
  - id: c2
    claim: "Moses looked this way and that, and when he saw no one, he killed the Egyptian and hid him in the sand."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:12'}]
    inference: null
  - id: c3
    claim: "On the second day Moses saw two Hebrew men fighting and asked the one who did the wrong why he was hitting his neighbor."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:13'}]
    inference: null
  - id: c4
    claim: "The man asked who made Moses a prince and a judge over them and whether Moses intended to kill him as he killed the Egyptian; Moses was alarmed and said, Surely this thing is known."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:14'}]
    inference: null
  - id: c5
    claim: "When Pharaoh heard this matter he sought to kill Moses; Moses fled from Pharaoh's face, dwelt in the land of Midian, and sat down by a well."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:15'}]
    inference: null
  - id: c7
    claim: "The priest of Midian had seven daughters who fed the sheep of their father Jethro, drew water, and filled the troughs to water their father's flock."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:16'}]
    inference: null
  - id: c8
    claim: "Shepherds drove the daughters away; Moses stood up and helped them and watered their flock."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:17'}]
    inference: null
  - id: c9
    claim: "When the daughters came to Reuel their father, he asked how they came so soon today."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:18'}]
    inference: null
  - id: c10
    claim: "They said an Egyptian delivered them from the shepherds and also drew enough water for them and watered their sheep."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:19'}]
    inference: null
  - id: c11
    claim: "Reuel asked where the man was and why they had left him, and told them to call him that he may eat bread."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:20'}]
    inference: null
  - id: c12
    claim: "Moses dwelt with the man, who gave Zipporah his daughter to Moses."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:21'}]
    inference: null
  - id: c13
    claim: "The woman conceived and bore Moses a son named Gershom, for Moses said, I have been a sojourner in a foreign land."
    rating: attested
    evidence: [{grade: OSB, ref: 'EXO.2:22'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "When Moses was grown he went out to his brethren, saw their burdens, and saw an Egyptian beating a Hebrew, one of his brethren of the sons of Israel (Exodus 2:11). Moses looked this way and that, and when he saw no one, he killed the Egyptian and hid him in the sand (Exodus 2:12). On the second day Moses saw two Hebrew men fighting and asked the one who did the wrong why he was hitting his neighbor (Exodus 2:13). When Pharaoh heard this matter he sought to kill Moses; Moses fled from Pharaoh's face, dwelt in the land of Midian, and sat down by a well (Exodus 2:15)."
  claimIds: [c1, c2, c3, c4, c5, c7, c8, c9, c10, c11, c12, c13]
  threadIds: []
  threadClaims: {}
---

# Exodus 2:11–22 — Symbolic Lens

**Span:** EXO.2:11–EXO.2:22  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Prose narrative: grown Moses kills an Egyptian, is exposed, flees to Midian, helps a priest's daughters at a well, marries, and names a son.

**Actors and stated stakes:** Moses, an Egyptian beating a Hebrew, two Hebrew men (one who did the wrong), Pharaoh, the priest of Midian, Jethro, Reuel, seven daughters, shepherds, Zipporah, Gershom

**Narrative or argumentative sequence:**

1. When Moses was grown he went out to his brethren, saw their burdens, and saw an Egyptian beating a Hebrew, one of his brethren of the sons of Israel.
2. he looked this way and that, saw no one, killed the Egyptian, and hid him in the sand.
3. the second day he saw two Hebrew men fighting and asked the one who did the wrong why he was hitting his neighbor.
4. the man asked who made Moses a prince and a judge over them and whether he intended to kill him as he killed the Egyptian.
5. Moses was alarmed that the thing was known.
6. Pharaoh heard and sought to kill Moses.
7. Moses fled from Pharaoh's face, dwelt in Midian, and sat down by a well.
8. the priest of Midian had seven daughters who fed the sheep of their father Jethro, drew water, and filled the troughs.
9. shepherds drove them away.
10. Moses stood up, helped them, and watered the flock.
11. they came to Reuel their father so soon and said an Egyptian delivered them from the shepherds and watered their sheep.
12. Reuel told them to call the man that he may eat bread.
13. Moses dwelt with the man and was given Zipporah.
14. she bore a son whom Moses named Gershom, for he said he had been a sojourner in a foreign land.

**Explicit norms and causes:** The striker is called the one who did the wrong for hitting his neighbor; princely and judicial standing is something one is made; Pharaoh seeks to kill Moses once he hears the killing; Reuel commands, Call him, that he may eat bread; Moses names the son because he has been a sojourner in a foreign land.

**Ending or unresolved state:** Moses dwells with Reuel, receives Zipporah, and names the son Gershom for sojourning in a foreign land. The span does not show return to Egypt, Pharaoh's further pursuit, or what became of the beaten Hebrew or the two who fought.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Moses goes out to his brethren, sees an Egyptian beating a Hebrew, kills the Egyptian, and hides him in the sand | transgress; law = the killing is hidden when Moses sees no one | telos: stop an Egyptian from beating a Hebrew brother while keeping the killing unseen; boundedness: concealment by looking this way and that and hiding in the sand, which later fails; trajectory: ray; reference: undecided | EXO.2:11-EXO.2:12 |
| Moses questions a Hebrew who hits his neighbor and is asked who made him prince and judge, then alarmed that the killing is known | test; law = hitting a neighbor is wrong; prince and judge is an office one is made | telos: the questions refuse Moses' correction and make the killing known; boundedness: prince and judge as an office one is made; no maker is named; trajectory: ray; reference: the speaker conflates the neighbor-question with killing the Egyptian | EXO.2:13-EXO.2:14 |
| Pharaoh seeks to kill Moses; Moses flees from Pharaoh's face, dwells in Midian, and sits by a well | descend / return; law = Pharaoh seeks to kill Moses once he hears the matter | telos: flight keeps Moses from Pharaoh's killing; boundedness: from the face of Pharaoh; the land of Midian; a well; trajectory: ray; reference: undecided | EXO.2:15 |
| Shepherds drive Jethro's daughters from the watering; Moses stands up, helps them, and waters the flock | bound / contain; law = the father's flock is to be watered from the well | telos: restore watering of the father's flock after the shepherds drive the daughters away; boundedness: the well, the troughs, and the father's flock; trajectory: undecided; reference: the daughters call the helper an Egyptian while he waters their sheep | EXO.2:16-EXO.2:19 |
| Reuel calls Moses to eat bread; Moses dwells with him, receives Zipporah, and names Gershom as a sojourner in a foreign land | bound / contain; law = I have been a sojourner in a foreign land | telos: bring the delivering man in to eat bread, dwell, marry, and name a sojourner-son; boundedness: Reuel's household in the land Moses names foreign; trajectory: ray; reference: participation: Moses dwells and marries while Gershom's name keeps him a sojourner | EXO.2:20-EXO.2:22 |

## Philology notes

- **Term or formula:** Gershom.
- **Root-family or textual relation:** the stored English glosses the name as sojourner in a foreign land.
- **Grammatical work performed:** Moses names the son and immediately gives the reason in speech.
- **Translation gap and verification status:** Hebrew root-play is not verified from this English; only the in-span gloss is used; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not state Moses' motive for the killing, the beaten Hebrew's fate, the fight's outcome, or why the daughters' father is named both Jethro and Reuel.
- **Counterevidence or residue:** The daughters called Moses an Egyptian after he went out to his Hebrew brethren, and the hidden killing became known the next day.
- **Failed scale port:** Egypt's beating and Midian's shepherds both show Moses intervening, but both remain personal episodes and do not establish the same relation at two scales.
- **What would falsify or revise the reading:** A verse that made Moses prince and judge, kept the killing hidden, or returned him to Egypt in this span would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| When Moses was grown he went out to his brethren, saw their burdens, and saw an Egyptian beating a Hebrew, one of his brethren of the sons of Israel. | attested | EXO.2:11 | Direct |
| Moses looked this way and that, and when he saw no one, he killed the Egyptian and hid him in the sand. | attested | EXO.2:12 | Direct |
| On the second day Moses saw two Hebrew men fighting and asked the one who did the wrong why he was hitting his neighbor. | attested | EXO.2:13 | Direct |
| The man asked who made Moses a prince and a judge over them and whether Moses intended to kill him as he killed the Egyptian; Moses was alarmed and said, Surely this thing is known. | attested | EXO.2:14 | Direct |
| When Pharaoh heard this matter he sought to kill Moses; Moses fled from Pharaoh's face, dwelt in the land of Midian, and sat down by a well. | attested | EXO.2:15 | Direct |
| The priest of Midian had seven daughters who fed the sheep of their father Jethro, drew water, and filled the troughs to water their father's flock. | attested | EXO.2:16 | Direct |
| Shepherds drove the daughters away; Moses stood up and helped them and watered their flock. | attested | EXO.2:17 | Direct |
| When the daughters came to Reuel their father, he asked how they came so soon today. | attested | EXO.2:18 | Direct |
| They said an Egyptian delivered them from the shepherds and also drew enough water for them and watered their sheep. | attested | EXO.2:19 | Direct |
| Reuel asked where the man was and why they had left him, and told them to call him that he may eat bread. | attested | EXO.2:20 | Direct |
| Moses dwelt with the man, who gave Zipporah his daughter to Moses. | attested | EXO.2:21 | Direct |
| The woman conceived and bore Moses a son named Gershom, for Moses said, I have been a sojourner in a foreign land. | attested | EXO.2:22 | Direct |
