---
schemaId: loc.lens-readout.v1
pericopeId: HEB.11:8-HEB.11:16
citation: "Hebrews 11:8–16"
bookCode: HEB
chapterIds: [HEB.11]
historicalArc:
  genre: "Epistolary faith-catalogue: Abraham, Sarah, and their heirs as examples of going out, sojourning, conceiving, and dying without receiving the promises"
  actors: "Abraham, Sarah, Isaac, Jacob, the one man as good as dead, these all who died in faith, God as caller, promiser, builder and maker of the city, and their God"
  sequence: "Abraham is called to go out to a place he would receive as an inheritance and obeys, going out without knowing where he is going; he dwells in the land of promise as in a foreign country, in tents with Isaac and Jacob, the heirs with him of the same promise; he waits for the city which has foundations, whose builder and maker is God; Sarah receives strength to conceive seed and bears a child when past the age, because she judges Him faithful who had promised; from one man, and him as good as dead, are born as many as the stars of the sky and the sand by the seashore; these all die in faith, not having received the promises, but having seen them afar off are assured of them, embrace them, and confess they are strangers and pilgrims on the earth; those who say such things declare they seek a homeland; if they had called to mind the country from which they had come out, they would have had opportunity to return; they desire a better, heavenly country, and God is not ashamed to be called their God, for He has prepared a city for them"
  norms: "Faith is named as the cause of Abraham's obedience, of his dwelling, and of Sarah's strength to conceive; the call to go out toward an inheritance; the promise and the faithfulness of Him who promised; confession of stranger and pilgrim status on the earth; seeking a homeland rather than returning to the country left; God as builder and maker of the founded city and as not ashamed to be called their God"
  ending: "The span closes with their desire for a better heavenly country and with God having prepared a city for them; it does not show them receiving the promises, entering the city, or returning to the country they came out of"
moves:
  - id: M1
    description: "obey the call, go out without knowing the place, and dwell in the land of promise as a foreigner in tents while waiting for the city God builds"
    operator: bound-contain
    roles:
      formBearer: "Abraham, with Isaac and Jacob as co-heirs of the same promise"
      formServer: "none named"
      formDissolver: "none named"
      law: "the call to the inheritance-place and the same promise, with God as builder and maker of the city"
    discriminators:
      telos: "the place he would receive as an inheritance, and the city which has foundations, whose builder and maker is God"
      boundedness: "place: the land of promise inhabited as a foreign country, and tents; command: the call; the founded city is awaited, not occupied"
      trajectory: "ray"
      reference: "participation: Isaac and Jacob share the same promise; the present land is not treated as the founded city"
    witness: "HEB.11:8-HEB.11:10"
  - id: M2
    description: "receive strength to conceive past age and bring forth innumerable offspring from one man as good as dead"
    operator: invert
    roles:
      formBearer: "Sarah, and the one man as good as dead"
      formServer: "Sarah, who receives strength and judges Him faithful who had promised"
      formDissolver: "none named"
      law: "the promise; He who had promised is faithful"
    discriminators:
      telos: "conceive seed and innumerable birth from the one man"
      boundedness: "the promise remains the standard; time: she was past the age"
      trajectory: "ray"
      reference: "participation: Sarah judges Him faithful who promised; the births extend the one man rather than replace the promiser"
    witness: "HEB.11:11-HEB.11:12"
  - id: M3
    description: "die in faith without receiving the promises, forgo return to the country left, desire a better heavenly country, and God prepares a city for them"
    operator: bound-contain
    roles:
      formBearer: "these all who died in faith"
      formServer: "none named"
      formDissolver: "none named"
      law: "the promises held without receipt; God called their God"
    discriminators:
      telos: "a better, heavenly country; God is not ashamed to be called their God"
      boundedness: "place: the prepared city; they do not take the opportunity to return to the country they came out of"
      trajectory: "ray"
      reference: "participation: they see and embrace the promises without possessing them; God is called their God, and the city is prepared for them"
    witness: "HEB.11:13-HEB.11:16"
philology:
  - term: "a better, that is, a heavenly country"
    rootFamily: ""
    grammaticalWork: ""
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the country of origin, date the sojourn, number Sarah's years, or state the legal contents of the inheritance."
  counterevidence: "They already dwell in the land of promise, and verse 12 reports innumerable offspring, yet verse 13 says they died not having received the promises."
  failedScalePort: "The stars-and-sand multitude does not replay the stranger-to-prepared-city relation at another scale inside this span."
  falsify: "A wording that they received the promises, entered the city, or returned to the country they had come out of would revise the unreceived-ray reading."
confidenceLedger:
  - id: c1
    claim: "Abraham obeyed when he was called to go out to the place which he would receive as an inheritance, and he went out, not knowing where he was going."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:8'}]
    inference: null
  - id: c2
    claim: "By faith he dwelt in the land of promise as in a foreign country, dwelling in tents with Isaac and Jacob, the heirs with him of the same promise."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:9'}]
    inference: null
  - id: c3
    claim: "He waited for the city which has foundations, whose builder and maker is God."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:10'}]
    inference: null
  - id: c4
    claim: "By faith Sarah herself also received strength to conceive seed, and she bore a child when she was past the age, because she judged Him faithful who had promised."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:11'}]
    inference: null
  - id: c5
    claim: "From one man, and him as good as dead, were born as many as the stars of the sky in multitude, innumerable as the sand which is by the seashore."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:12'}]
    inference: null
  - id: c6
    claim: "These all died in faith, not having received the promises, but having seen them afar off were assured of them, embraced them and confessed that they were strangers and pilgrims on the earth."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:13'}]
    inference: null
  - id: c7
    claim: "Those who say such things declare plainly that they seek a homeland."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:14'}]
    inference: null
  - id: c8
    claim: "If they had called to mind that country from which they had come out, they would have had opportunity to return."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:15'}]
    inference: null
  - id: c9
    claim: "They desire a better, that is, a heavenly country; therefore God is not ashamed to be called their God, for He has prepared a city for them."
    rating: attested
    evidence: [{grade: OSB, ref: 'HEB.11:16'}]
    inference: null
textDefects:
  - ref: HEB.11:12
    kind: mash
    note: "glued words: multitudeinnumerable"
projection:
  status: approved
  note: "By faith he dwelt in the land of promise as in a foreign country, dwelling in tents with Isaac and Jacob, the heirs with him of the same promise (Hebrews 11:9). He waited for the city which has foundations, whose builder and maker is God (Hebrews 11:10). From one man, and him as good as dead, were born as many as the stars of the sky in multitude, innumerable as the sand which is by the seashore (Hebrews 11:12). They desire a better, that is, a heavenly country; therefore God is not ashamed to be called their God, for He has prepared a city for them (Hebrews 11:16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Hebrews 11:8–16 — Symbolic Lens

**Span:** HEB.11:8–HEB.11:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistolary faith-catalogue: Abraham, Sarah, and their heirs as examples of going out, sojourning, conceiving, and dying without receiving the promises

**Actors and stated stakes:** Abraham, Sarah, Isaac, Jacob, the one man as good as dead, these all who died in faith, God as caller, promiser, builder and maker of the city, and their God

**Narrative or argumentative sequence:**

1. Abraham is called to go out to a place he would receive as an inheritance and obeys, going out without knowing where he is going.
2. he dwells in the land of promise as in a foreign country, in tents with Isaac and Jacob, the heirs with him of the same promise.
3. he waits for the city which has foundations, whose builder and maker is God.
4. Sarah receives strength to conceive seed and bears a child when past the age, because she judges Him faithful who had promised.
5. from one man, and him as good as dead, are born as many as the stars of the sky and the sand by the seashore.
6. these all die in faith, not having received the promises, but having seen them afar off are assured of them, embrace them, and confess they are strangers and pilgrims on the earth.
7. those who say such things declare they seek a homeland.
8. if they had called to mind the country from which they had come out, they would have had opportunity to return.
9. they desire a better, heavenly country, and God is not ashamed to be called their God, for He has prepared a city for them.

**Explicit norms and causes:** Faith is named as the cause of Abraham's obedience, of his dwelling, and of Sarah's strength to conceive; the call to go out toward an inheritance; the promise and the faithfulness of Him who promised; confession of stranger and pilgrim status on the earth; seeking a homeland rather than returning to the country left; God as builder and maker of the founded city and as not ashamed to be called their God

**Ending or unresolved state:** The span closes with their desire for a better heavenly country and with God having prepared a city for them; it does not show them receiving the promises, entering the city, or returning to the country they came out of

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| obey the call, go out without knowing the place, and dwell in the land of promise as a foreigner in tents while waiting for the city God builds | bound / contain; law = the call to the inheritance-place and the same promise, with God as builder and maker of the city | telos: the place he would receive as an inheritance, and the city which has foundations, whose builder and maker is God; boundedness: place: the land of promise inhabited as a foreign country, and tents; command: the call; the founded city is awaited, not occupied; trajectory: ray; reference: participation: Isaac and Jacob share the same promise; the present land is not treated as the founded city | HEB.11:8-HEB.11:10 |
| receive strength to conceive past age and bring forth innumerable offspring from one man as good as dead | invert; law = the promise; He who had promised is faithful | telos: conceive seed and innumerable birth from the one man; boundedness: the promise remains the standard; time: she was past the age; trajectory: ray; reference: participation: Sarah judges Him faithful who promised; the births extend the one man rather than replace the promiser | HEB.11:11-HEB.11:12 |
| die in faith without receiving the promises, forgo return to the country left, desire a better heavenly country, and God prepares a city for them | bound / contain; law = the promises held without receipt; God called their God | telos: a better, heavenly country; God is not ashamed to be called their God; boundedness: place: the prepared city; they do not take the opportunity to return to the country they came out of; trajectory: ray; reference: participation: they see and embrace the promises without possessing them; God is called their God, and the city is prepared for them | HEB.11:13-HEB.11:16 |

## Philology notes

- **Term or formula:** a better, that is, a heavenly country.
- **Root-family or textual relation:** .
- **Grammatical work performed:** .
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not name the country of origin, date the sojourn, number Sarah's years, or state the legal contents of the inheritance.
- **Counterevidence or residue:** They already dwell in the land of promise, and verse 12 reports innumerable offspring, yet verse 13 says they died not having received the promises.
- **Failed scale port:** The stars-and-sand multitude does not replay the stranger-to-prepared-city relation at another scale inside this span.
- **What would falsify or revise the reading:** A wording that they received the promises, entered the city, or returned to the country they had come out of would revise the unreceived-ray reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Abraham obeyed when he was called to go out to the place which he would receive as an inheritance, and he went out, not knowing where he was going. | attested | HEB.11:8 | Direct |
| By faith he dwelt in the land of promise as in a foreign country, dwelling in tents with Isaac and Jacob, the heirs with him of the same promise. | attested | HEB.11:9 | Direct |
| He waited for the city which has foundations, whose builder and maker is God. | attested | HEB.11:10 | Direct |
| By faith Sarah herself also received strength to conceive seed, and she bore a child when she was past the age, because she judged Him faithful who had promised. | attested | HEB.11:11 | Direct |
| From one man, and him as good as dead, were born as many as the stars of the sky in multitude, innumerable as the sand which is by the seashore. | attested | HEB.11:12 | Direct |
| These all died in faith, not having received the promises, but having seen them afar off were assured of them, embraced them and confessed that they were strangers and pilgrims on the earth. | attested | HEB.11:13 | Direct |
| Those who say such things declare plainly that they seek a homeland. | attested | HEB.11:14 | Direct |
| If they had called to mind that country from which they had come out, they would have had opportunity to return. | attested | HEB.11:15 | Direct |
| They desire a better, that is, a heavenly country; therefore God is not ashamed to be called their God, for He has prepared a city for them. | attested | HEB.11:16 | Direct |
