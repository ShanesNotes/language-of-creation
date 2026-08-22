---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.7:10-2CO.7:16
citation: "2 Corinthians 7:10–16"
bookCode: 2CO
chapterIds: [2CO.7]
historicalArc:
  genre: "epistle: Paul contrasts two sorrows by their products, lists the Corinthians’ fruits after godly sorrow, states why he wrote, and reports comfort with Titus and his own confidence"
  actors: "Paul (I/we), the Corinthian addressees (you), Titus, him who had done the wrong, him who suffered wrong, God (named as the sight of God)"
  sequence: "Paul names godly sorrow as producing repentance that leads to salvation and is not regretted, and the sorrow of the world as producing death; he tells them to observe that they sorrowed in a godly manner and that it produced diligence, clearing of themselves, indignation, fear, vehement desire, zeal, and vindication, and that they proved themselves clear in this matter; he says he wrote not for the one who did wrong nor for the one who suffered wrong, but so that their care for the Corinthians might appear to them in the sight of God; he says they have been comforted in the Corinthians’ comfort and rejoiced still more for Titus’s joy because the Corinthians refreshed Titus’s spirit; he says he is not ashamed of his boast to Titus, because as they spoke all things to the Corinthians in truth, the boast was found true; Titus’s affections are greater as he remembers their obedience and how they received him with fear and trembling; Paul rejoices that he has confidence in them in everything"
  norms: "Godly sorrow produces repentance leading to salvation, not to be regretted; the sorrow of the world produces death; they are to observe the fruits of their godly sorrow; the writing’s purpose is that apostolic care appear in the sight of God; they spoke all things in truth; obedience and receiving with fear and trembling are remembered"
  ending: "The span closes with Paul rejoicing that he has confidence in them in everything. It does not show the original wrong, the letter’s wording, the identities of the wrongdoer and the wronged, or any later outworking of the salvation or death named in the opening contrast"
moves:
  - id: M1
    description: "distinguishes godly sorrow’s production of repentance leading to salvation from the world’s sorrow producing death"
    operator: bound-contain
    roles:
      formBearer: "those addressed, toward salvation or death"
      formServer: "godly sorrow"
      formDissolver: "the sorrow of the world"
      law: "godly sorrow produces repentance leading to salvation, not to be regretted; the sorrow of the world produces death"
    discriminators:
      telos: "repentance leading to salvation, not to be regretted; the sorrow of the world produces death"
      boundedness: "command: two named productions of sorrow"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.7:10"
  - id: M2
    description: "observes that their godly sorrow produced diligence, clearing, indignation, fear, vehement desire, zeal, and vindication, and that they proved themselves clear in the matter"
    operator: test
    roles:
      formBearer: "the Corinthians in this matter"
      formServer: "godly sorrow"
      formDissolver: "none named"
      law: "they proved themselves to be clear in this matter"
    discriminators:
      telos: "in all things you proved yourselves to be clear in this matter"
      boundedness: "this matter"
      trajectory: "undecided"
      reference: "undecided"
    witness: "2CO.7:11"
  - id: M3
    description: "limits the writing’s purpose: not for the wrongdoer or the wronged, but that apostolic care appear to them in God’s sight"
    operator: bound-contain
    roles:
      formBearer: "the Corinthians as those to whom care should appear"
      formServer: "Paul’s writing"
      formDissolver: "none named"
      law: "the letter’s purpose is that care for them appear in the sight of God"
    discriminators:
      telos: "that our care for you in the sight of God might appear to you"
      boundedness: "in the sight of God"
      trajectory: "ray"
      reference: "participation"
    witness: "2CO.7:12"
  - id: M4
    description: "reports being comforted in their comfort and rejoicing more for Titus’s joy because his spirit has been refreshed by them all"
    operator: descend-return
    roles:
      formBearer: "the apostolic party’s comfort; Titus’s spirit"
      formServer: "the Corinthians (you all)"
      formDissolver: "none named"
      law: "comforted in your comfort; his spirit has been refreshed by you all"
    discriminators:
      telos: "we have been comforted in your comfort; his spirit has been refreshed by you all"
      boundedness: "by you all"
      trajectory: "loop"
      reference: "participation"
    witness: "2CO.7:13"
  - id: M5
    description: "finds the boast to Titus true, records their obedience and fearful reception, and rejoices in confidence in them in everything"
    operator: test
    roles:
      formBearer: "the boast about the Corinthians"
      formServer: "speaking in truth; their obedience and reception"
      formDissolver: "none named"
      law: "we spoke all things to you in truth; our boasting to Titus was found true"
    discriminators:
      telos: "our boasting to Titus was found true; I have confidence in you in everything"
      boundedness: "undecided"
      trajectory: "undecided"
      reference: "participation"
    witness: "2CO.7:14-2CO.7:16"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not identify the original wrong, the letter’s wording, or how the named salvation and death are later carried out."
  counterevidence: "Paul names him who had done the wrong and him who suffered wrong only to deny that the letter was written for their sake, which blocks a reading centered on that transgression."
  failedScalePort: "The sorrow-to-comfort relation stays among Paul, the Corinthians, and Titus and is not shown at a second scale."
  falsify: "Evidence that their sorrow was the sorrow of the world, or that Paul wrote primarily for the wrongdoer, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "Godly sorrow produces repentance leading to salvation, not to be regretted, but the sorrow of the world produces death."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:10'}]
    inference: null
  - id: c2
    claim: "They sorrowed in a godly manner, and it produced diligence, clearing of themselves, indignation, fear, vehement desire, zeal, and vindication; in all things they proved themselves to be clear in this matter."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:11'}]
    inference: null
  - id: c3
    claim: "Paul wrote not for the sake of him who had done the wrong, nor for the sake of him who suffered wrong, but that their care for the Corinthians in the sight of God might appear to them."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:12'}]
    inference: null
  - id: c4
    claim: "They have been comforted in the Corinthians’ comfort, and they rejoiced exceedingly more for the joy of Titus because his spirit has been refreshed by them all."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:13'}]
    inference: null
  - id: c5
    claim: "As they spoke all things to the Corinthians in truth, even so their boasting to Titus was found true, and Paul is not ashamed of that boast."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:14'}]
    inference: null
  - id: c6
    claim: "Titus’s affections are greater for them as he remembers the obedience of them all, how with fear and trembling they received him."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:15'}]
    inference: null
  - id: c7
    claim: "Paul rejoices that he has confidence in them in everything."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.7:16'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Godly sorrow produces repentance leading to salvation, not to be regretted, but the sorrow of the world produces death (2 Corinthians 7:10). They sorrowed in a godly manner, and it produced diligence, clearing of themselves, indignation, fear, vehement desire, zeal, and vindication; in all things they proved themselves to be clear in this matter (2 Corinthians 7:11). Paul wrote not for the sake of him who had done the wrong, nor for the sake of him who suffered wrong, but that their care for the Corinthians in the sight of God might appear to them (2 Corinthians 7:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 7:10–16 — Symbolic Lens

**Span:** 2CO.7:10–2CO.7:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle: Paul contrasts two sorrows by their products, lists the Corinthians’ fruits after godly sorrow, states why he wrote, and reports comfort with Titus and his own confidence

**Actors and stated stakes:** Paul (I/we), the Corinthian addressees (you), Titus, him who had done the wrong, him who suffered wrong, God (named as the sight of God)

**Narrative or argumentative sequence:**

1. Paul names godly sorrow as producing repentance that leads to salvation and is not regretted, and the sorrow of the world as producing death.
2. he tells them to observe that they sorrowed in a godly manner and that it produced diligence, clearing of themselves, indignation, fear, vehement desire, zeal, and vindication, and that they proved themselves clear in this matter.
3. he says he wrote not for the one who did wrong nor for the one who suffered wrong, but so that their care for the Corinthians might appear to them in the sight of God.
4. he says they have been comforted in the Corinthians’ comfort and rejoiced still more for Titus’s joy because the Corinthians refreshed Titus’s spirit.
5. he says he is not ashamed of his boast to Titus, because as they spoke all things to the Corinthians in truth, the boast was found true.
6. Titus’s affections are greater as he remembers their obedience and how they received him with fear and trembling.
7. Paul rejoices that he has confidence in them in everything.

**Explicit norms and causes:** Godly sorrow produces repentance leading to salvation, not to be regretted; the sorrow of the world produces death; they are to observe the fruits of their godly sorrow; the writing’s purpose is that apostolic care appear in the sight of God; they spoke all things in truth; obedience and receiving with fear and trembling are remembered

**Ending or unresolved state:** The span closes with Paul rejoicing that he has confidence in them in everything. It does not show the original wrong, the letter’s wording, the identities of the wrongdoer and the wronged, or any later outworking of the salvation or death named in the opening contrast

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| distinguishes godly sorrow’s production of repentance leading to salvation from the world’s sorrow producing death | bound / contain; law = godly sorrow produces repentance leading to salvation, not to be regretted; the sorrow of the world produces death | telos: repentance leading to salvation, not to be regretted; the sorrow of the world produces death; boundedness: command: two named productions of sorrow; trajectory: undecided; reference: undecided | 2CO.7:10 |
| observes that their godly sorrow produced diligence, clearing, indignation, fear, vehement desire, zeal, and vindication, and that they proved themselves clear in the matter | test; law = they proved themselves to be clear in this matter | telos: in all things you proved yourselves to be clear in this matter; boundedness: this matter; trajectory: undecided; reference: undecided | 2CO.7:11 |
| limits the writing’s purpose: not for the wrongdoer or the wronged, but that apostolic care appear to them in God’s sight | bound / contain; law = the letter’s purpose is that care for them appear in the sight of God | telos: that our care for you in the sight of God might appear to you; boundedness: in the sight of God; trajectory: ray; reference: participation | 2CO.7:12 |
| reports being comforted in their comfort and rejoicing more for Titus’s joy because his spirit has been refreshed by them all | descend / return; law = comforted in your comfort; his spirit has been refreshed by you all | telos: we have been comforted in your comfort; his spirit has been refreshed by you all; boundedness: by you all; trajectory: loop; reference: participation | 2CO.7:13 |
| finds the boast to Titus true, records their obedience and fearful reception, and rejoices in confidence in them in everything | test; law = we spoke all things to you in truth; our boasting to Titus was found true | telos: our boasting to Titus was found true; I have confidence in you in everything; boundedness: undecided; trajectory: undecided; reference: participation | 2CO.7:14-2CO.7:16 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not identify the original wrong, the letter’s wording, or how the named salvation and death are later carried out.
- **Counterevidence or residue:** Paul names him who had done the wrong and him who suffered wrong only to deny that the letter was written for their sake, which blocks a reading centered on that transgression.
- **Failed scale port:** The sorrow-to-comfort relation stays among Paul, the Corinthians, and Titus and is not shown at a second scale.
- **What would falsify or revise the reading:** Evidence that their sorrow was the sorrow of the world, or that Paul wrote primarily for the wrongdoer, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Godly sorrow produces repentance leading to salvation, not to be regretted, but the sorrow of the world produces death. | attested | 2CO.7:10 | Direct |
| They sorrowed in a godly manner, and it produced diligence, clearing of themselves, indignation, fear, vehement desire, zeal, and vindication; in all things they proved themselves to be clear in this matter. | attested | 2CO.7:11 | Direct |
| Paul wrote not for the sake of him who had done the wrong, nor for the sake of him who suffered wrong, but that their care for the Corinthians in the sight of God might appear to them. | attested | 2CO.7:12 | Direct |
| They have been comforted in the Corinthians’ comfort, and they rejoiced exceedingly more for the joy of Titus because his spirit has been refreshed by them all. | attested | 2CO.7:13 | Direct |
| As they spoke all things to the Corinthians in truth, even so their boasting to Titus was found true, and Paul is not ashamed of that boast. | attested | 2CO.7:14 | Direct |
| Titus’s affections are greater for them as he remembers the obedience of them all, how with fear and trembling they received him. | attested | 2CO.7:15 | Direct |
| Paul rejoices that he has confidence in them in everything. | attested | 2CO.7:16 | Direct |
