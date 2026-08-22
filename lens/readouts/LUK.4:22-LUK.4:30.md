---
schemaId: loc.lens-readout.v1
pericopeId: LUK.4:22-LUK.4:30
citation: "Luke 4:22–30"
bookCode: LUK
chapterIds: [LUK.4]
historicalArc:
  genre: "Narrative synagogue scene of public speech, wrath, and attempted expulsion"
  actors: "all who bore witness, Him (called Joseph's son), those in the synagogue, Elijah, a widow at Zarephath in Sidon, Elisha the prophet, Naaman the Syrian"
  sequence: "All bear witness to Him and marvel at the gracious words from His mouth, then ask whether this is Joseph's son; He says they will surely speak the proverb Physician, heal yourself and demand that what was heard done in Capernaum be done also in His country; He says no prophet is accepted in his own country; He says that in Elijah's days, when heaven was shut three years and six months and famine filled the land, Elijah was sent to none of Israel's many widows except to a widow at Zarephath in Sidon; He says that in Elisha's time none of Israel's many lepers was cleansed except Naaman the Syrian; all those in the synagogue, hearing these things, are filled with wrath; they rise, thrust Him out of the city, and lead Him to the brow of the hill on which their city was built, that they might throw Him down over the cliff; passing through the midst of them, He goes His way"
  norms: "the proverb Physician, heal yourself; the demand to do in His country what was heard done in Capernaum; no prophet is accepted in his own country; Elijah sent only to the Sidonian widow; none of Israel's lepers cleansed except Naaman the Syrian"
  ending: "He passes through their midst and goes His way; the span does not show the throw completed, any further word from the crowd, or the Capernaum deeds themselves"
moves:
  - id: M1
    description: "The assembly bears witness, marvels at His gracious words, and asks whether this is Joseph's son"
    operator: test
    roles:
      formBearer: "Him, whose words and identity are under the question"
      formServer: "none named"
      formDissolver: "none named"
      law: "Joseph's son as the identity they name"
    discriminators:
      telos: "undecided — they marvel at gracious words and also ask if He is Joseph's son"
      boundedness: "the all who hear words from His mouth; no place named in this verse"
      trajectory: "undecided"
      reference: "they relate Him to Joseph as son; whether that keeps or erases the source of the gracious words is undecided"
    witness: "LUK.4:22"
  - id: M2
    description: "He says they will surely apply the physician proverb and demand Capernaum deeds in His country"
    operator: test
    roles:
      formBearer: "Him, addressed as physician and as of His country"
      formServer: "none named"
      formDissolver: "none named"
      law: "Physician, heal yourself, and do also here in Your country what was heard done in Capernaum"
    discriminators:
      telos: "He says they will demand that the physician heal himself and that heard Capernaum deeds be done in His country"
      boundedness: "Your country versus Capernaum; the proverb they will surely say"
      trajectory: "undecided"
      reference: "Capernaum deeds as the measure they would require here; copy versus source is not enacted, so undecided"
    witness: "LUK.4:23"
  - id: M3
    description: "He states that no prophet is accepted in his own country and cites Elijah sent only to a Sidonian widow and Elisha cleansing only Naaman the Syrian"
    operator: invert
    roles:
      formBearer: "the prophet in his own country; Israel's many widows and lepers as the expected recipients"
      formServer: "Elijah sent to the widow; Elisha cleansing Naaman"
      formDissolver: "none named"
      law: "no prophet is accepted in his own country"
    discriminators:
      telos: "He tells truly that sending and cleansing went to a Sidonian widow and a Syrian, serving the stated rule that no prophet is accepted in his own country"
      boundedness: "his own country; Israel against Zarephath in Sidon and Naaman the Syrian; Elijah's shut-heaven period and Elisha's time"
      trajectory: "ray"
      reference: "the hometown is set beside Elijah and Elisha as the same kind of non-acceptance; He is not named as those prophets, so participation in the pattern, not conflation of persons"
    witness: "LUK.4:24-LUK.4:27"
  - id: M4
    description: "Those in the synagogue fill with wrath, thrust Him out of the city, and lead Him to the cliff to throw Him down"
    operator: transgress
    roles:
      formBearer: "Him, whom they would throw down"
      formServer: "none named"
      formDissolver: "those in the synagogue"
      law: "none named"
    discriminators:
      telos: "wrath aims at thrusting Him out and throwing Him down the cliff, not at healing"
      boundedness: "the synagogue, the city, the brow of the hill on which their city was built, and the cliff; they move from hearing into expulsion"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.4:28-LUK.4:29"
  - id: M5
    description: "He passes through their midst and goes His way"
    operator: bound-contain
    roles:
      formBearer: "Him, going His way"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "He keeps His way through their midst and is not thrown"
      boundedness: "the midst of them as the press He passes through; His way as the path that continues"
      trajectory: "ray"
      reference: "undecided"
    witness: "LUK.4:30"
philology:
  []
scalePorts:
  - relation: "a prophet's own people do not receive the sending or cleansing that goes to an outsider instead"
    otherScale: "His country versus Capernaum, and Israel versus Zarephath in Sidon and Naaman the Syrian"
    status: "same relation named at hometown and Israel-and-foreign scales in this span"
resistanceLog:
  unexpressed: "The span does not show the Capernaum deeds, a spoken physician proverb from the crowd, or the place He goes after He went His way."
  counterevidence: "The same assembly first bears witness and marvels at gracious words, which blocks reading them as already wrathful before they hear the Elijah and Elisha examples."
  failedScalePort: "Heaven shut for three years and six months, famine, a widow's household, and a leper's cleansing remain cited history and do not reoccur as bodily events inside this synagogue scene."
  falsify: "Recording a completed fall over the cliff, or wrath before the Sidon and Syria examples, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "All bore witness to Him, marveled at the gracious words which proceeded out of His mouth, and said, 'Is this not Joseph's son?'"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:22'}]
    inference: null
  - id: c2
    claim: "He said they will surely say the proverb 'Physician, heal yourself' and 'Whatever we have heard done in Capernaum, do also here in Your country.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:23'}]
    inference: null
  - id: c3
    claim: "He said, 'Assuredly, I say to you, no prophet is accepted in his own country.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:24'}]
    inference: null
  - id: c4
    claim: "He said many widows were in Israel in the days of Elijah, when the heaven was shut up three years and six months and there was great famine throughout all the land, but Elijah was sent to none of them except to a widow at Zarephath in the region of Sidon."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:25'}, {grade: OSB, ref: 'LUK.4:26'}]
    inference: null
  - id: c5
    claim: "He said many lepers were in Israel in the time of Elisha the prophet, and none of them was cleansed except Naaman the Syrian."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:27'}]
    inference: null
  - id: c6
    claim: "All those in the synagogue, when they heard these things, were filled with wrath, rose up, thrust Him out of the city, and led Him to the brow of the hill on which their city was built, that they might throw Him down over the cliff."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:28'}, {grade: OSB, ref: 'LUK.4:29'}]
    inference: null
  - id: c7
    claim: "Passing through the midst of them, He went His way."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.4:30'}]
    inference: null
  - id: c9
    claim: "By thrusting Him out of the city they enact the unacceptance of a prophet in his own country that He had just stated."
    rating: derived
    evidence: [{grade: OSB, ref: 'LUK.4:24'}, {grade: OSB, ref: 'LUK.4:29'}]
    inference: "He names the rule in LUK.4:24; they then put Him outside the city in LUK.4:29, making the hometown a place that does not accept Him."
  - id: c10
    claim: "Reading the pass-through as a fall over the cliff and a return of the same body fails, because the span never records the throw and only states that He went His way."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.4:29'}, {grade: OSB, ref: 'LUK.4:30'}]
    inference: "The tempting descent-return mapping needs a completed throw this text does not give, so it stays a cap-out rather than a move."
textDefects:
  []
projection:
  status: approved
  note: "By thrusting Him out of the city they enact the unacceptance of a prophet in his own country that He had just stated. All marveled at His gracious words and said, Is this not Joseph's son (Luke 4:22). He said no prophet is accepted in his own country (Luke 4:24). Elijah was sent to a widow of Zarephath, and Elisha cleansed Naaman the Syrian, not the many in Israel (Luke 4:25–27). The synagogue, filled with wrath, thrust Him out of the city to the brow of the hill to throw Him down; passing through the midst of them, He went His way (Luke 4:28–30)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c9]
  threadIds: []
  threadClaims: {}
---

# Luke 4:22–30 — Symbolic Lens

**Span:** LUK.4:22–LUK.4:30  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Narrative synagogue scene of public speech, wrath, and attempted expulsion

**Actors and stated stakes:** all who bore witness, Him (called Joseph's son), those in the synagogue, Elijah, a widow at Zarephath in Sidon, Elisha the prophet, Naaman the Syrian

**Narrative or argumentative sequence:**

1. All bear witness to Him and marvel at the gracious words from His mouth, then ask whether this is Joseph's son.
2. He says they will surely speak the proverb Physician, heal yourself and demand that what was heard done in Capernaum be done also in His country.
3. He says no prophet is accepted in his own country.
4. He says that in Elijah's days, when heaven was shut three years and six months and famine filled the land, Elijah was sent to none of Israel's many widows except to a widow at Zarephath in Sidon.
5. He says that in Elisha's time none of Israel's many lepers was cleansed except Naaman the Syrian.
6. all those in the synagogue, hearing these things, are filled with wrath.
7. they rise, thrust Him out of the city, and lead Him to the brow of the hill on which their city was built, that they might throw Him down over the cliff.
8. passing through the midst of them, He goes His way.

**Explicit norms and causes:** the proverb Physician, heal yourself; the demand to do in His country what was heard done in Capernaum; no prophet is accepted in his own country; Elijah sent only to the Sidonian widow; none of Israel's lepers cleansed except Naaman the Syrian

**Ending or unresolved state:** He passes through their midst and goes His way; the span does not show the throw completed, any further word from the crowd, or the Capernaum deeds themselves

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| The assembly bears witness, marvels at His gracious words, and asks whether this is Joseph's son | test; law = Joseph's son as the identity they name | telos: undecided — they marvel at gracious words and also ask if He is Joseph's son; boundedness: the all who hear words from His mouth; no place named in this verse; trajectory: undecided; reference: they relate Him to Joseph as son; whether that keeps or erases the source of the gracious words is undecided | LUK.4:22 |
| He says they will surely apply the physician proverb and demand Capernaum deeds in His country | test; law = Physician, heal yourself, and do also here in Your country what was heard done in Capernaum | telos: He says they will demand that the physician heal himself and that heard Capernaum deeds be done in His country; boundedness: Your country versus Capernaum; the proverb they will surely say; trajectory: undecided; reference: Capernaum deeds as the measure they would require here; copy versus source is not enacted, so undecided | LUK.4:23 |
| He states that no prophet is accepted in his own country and cites Elijah sent only to a Sidonian widow and Elisha cleansing only Naaman the Syrian | invert; law = no prophet is accepted in his own country | telos: He tells truly that sending and cleansing went to a Sidonian widow and a Syrian, serving the stated rule that no prophet is accepted in his own country; boundedness: his own country; Israel against Zarephath in Sidon and Naaman the Syrian; Elijah's shut-heaven period and Elisha's time; trajectory: ray; reference: the hometown is set beside Elijah and Elisha as the same kind of non-acceptance; He is not named as those prophets, so participation in the pattern, not conflation of persons | LUK.4:24-LUK.4:27 |
| Those in the synagogue fill with wrath, thrust Him out of the city, and lead Him to the cliff to throw Him down | transgress; law = none named | telos: wrath aims at thrusting Him out and throwing Him down the cliff, not at healing; boundedness: the synagogue, the city, the brow of the hill on which their city was built, and the cliff; they move from hearing into expulsion; trajectory: ray; reference: undecided | LUK.4:28-LUK.4:29 |
| He passes through their midst and goes His way | bound / contain; law = none named | telos: He keeps His way through their midst and is not thrown; boundedness: the midst of them as the press He passes through; His way as the path that continues; trajectory: ray; reference: undecided | LUK.4:30 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show the Capernaum deeds, a spoken physician proverb from the crowd, or the place He goes after He went His way.
- **Counterevidence or residue:** The same assembly first bears witness and marvels at gracious words, which blocks reading them as already wrathful before they hear the Elijah and Elisha examples.
- **Failed scale port:** Heaven shut for three years and six months, famine, a widow's household, and a leper's cleansing remain cited history and do not reoccur as bodily events inside this synagogue scene.
- **What would falsify or revise the reading:** Recording a completed fall over the cliff, or wrath before the Sidon and Syria examples, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| All bore witness to Him, marveled at the gracious words which proceeded out of His mouth, and said, 'Is this not Joseph's son?' | attested | LUK.4:22 | Direct |
| He said they will surely say the proverb 'Physician, heal yourself' and 'Whatever we have heard done in Capernaum, do also here in Your country.' | attested | LUK.4:23 | Direct |
| He said, 'Assuredly, I say to you, no prophet is accepted in his own country.' | attested | LUK.4:24 | Direct |
| He said many widows were in Israel in the days of Elijah, when the heaven was shut up three years and six months and there was great famine throughout all the land, but Elijah was sent to none of them except to a widow at Zarephath in the region of Sidon. | attested | LUK.4:25, LUK.4:26 | Direct |
| He said many lepers were in Israel in the time of Elisha the prophet, and none of them was cleansed except Naaman the Syrian. | attested | LUK.4:27 | Direct |
| All those in the synagogue, when they heard these things, were filled with wrath, rose up, thrust Him out of the city, and led Him to the brow of the hill on which their city was built, that they might throw Him down over the cliff. | attested | LUK.4:28, LUK.4:29 | Direct |
| Passing through the midst of them, He went His way. | attested | LUK.4:30 | Direct |
| By thrusting Him out of the city they enact the unacceptance of a prophet in his own country that He had just stated. | derived | LUK.4:24, LUK.4:29 | He names the rule in LUK.4:24; they then put Him outside the city in LUK.4:29, making the hometown a place that does not accept Him. |
| Reading the pass-through as a fall over the cliff and a return of the same body fails, because the span never records the throw and only states that He went His way. | speculative | LUK.4:29, LUK.4:30 | The tempting descent-return mapping needs a completed throw this text does not give, so it stays a cap-out rather than a move. |
