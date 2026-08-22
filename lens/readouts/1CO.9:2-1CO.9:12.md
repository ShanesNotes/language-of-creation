---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.9:2-1CO.9:12
citation: "1 Corinthians 9:2–12"
bookCode: 1CO
chapterIds: [1CO.9]
historicalArc:
  genre: "epistle argument; apostolic defense of support-rights under examination"
  actors: "Paul, the Corinthian addressees, those who examine him, other apostles, the brothers of the Lord, Cephas, Barnabas, God, Moses' law, an ox treading grain, one who plows, one who threshes, unnamed other partakers of the right"
  sequence: "Paul says that if he is not an apostle to others, he is still apostle to the Corinthians, who are the seal of his apostleship in the Lord; he names what follows as his defense to those who examine him; he asks whether they have no right to eat and drink; he asks whether they have no right to take along a believing wife as other apostles, the brothers of the Lord, and Cephas do; he asks whether only he and Barnabas have no right to refrain from working; he asks who goes to war at his own expense, who plants a vineyard and does not eat of its fruit, or who tends a flock and does not drink of the milk of the flock; he asks whether he says these things as a mere man or whether the law says the same; he quotes the law of Moses, You shall not muzzle an ox while it treads out the grain, and asks whether God is concerned about oxen; he says this is written for our sakes, that he who plows should plow in hope and he who threshes in hope should be partaker of his hope; he asks whether sowing spiritual things for them makes reaping their material things a great thing; he asks whether, if others are partakers of this right over them, he and his company are not even more."
  norms: "The law of Moses commands, You shall not muzzle an ox while it treads out the grain; apostleship is in the Lord; other apostles, the brothers of the Lord, and Cephas take along a believing wife; a soldier is not expected to go at his own expense; a planter eats fruit and a shepherd drinks milk; plow and thresh should work in hope of partaking; others already partake of a right over the addressees."
  ending: "The span closes by asking whether Paul and his company are not even more partakers of this right over the Corinthians than others; it does not show whether they take the right, refuse it, or how the examiners answer."
moves:
  - id: M1
    description: "Asserts apostleship to the addressees as sealed in the Lord and opens a defense to examiners"
    operator: test
    roles:
      formBearer: "Paul's apostleship toward the Corinthians"
      formServer: "none named"
      formDissolver: "none named"
      law: "apostleship in the Lord"
    discriminators:
      telos: "defend that he is apostle to them, with them as the seal of that apostleship in the Lord"
      boundedness: "the office is named as apostle to you, in the Lord"
      trajectory: "undecided"
      reference: "participation: they are the seal of his apostleship and are not identified as the apostle"
    witness: "1CO.9:2-1CO.9:3"
  - id: M2
    description: "Asks whether he and Barnabas lack rights to food, a believing wife, and rest from work, and compares soldier, vineyard, and flock that live from their labor"
    operator: test
    roles:
      formBearer: "Paul and Barnabas as workers claiming rights"
      formServer: "none named"
      formDissolver: "none named"
      law: "the right to eat and drink, take along a believing wife, and refrain from working"
    discriminators:
      telos: "press whether apostolic workers may eat, be accompanied, and not fund the work from themselves alone"
      boundedness: "the named right, measured against other apostles, the brothers of the Lord, Cephas, and Barnabas"
      trajectory: "undecided"
      reference: "participation: soldier, planter, and shepherd stay distinct images of living from one's work"
    witness: "1CO.9:4-1CO.9:7"
  - id: M3
    description: "Appeals from mere human speech to Moses' command not to muzzle a treading ox and reads the writing as for those who plow and thresh in hope of partaking"
    operator: bound-contain
    roles:
      formBearer: "the ox that treads grain, then he who plows and he who threshes"
      formServer: "none named"
      formDissolver: "none named"
      law: "You shall not muzzle an ox while it treads out the grain"
    discriminators:
      telos: "keep the worker unmuzzled so that plow and thresh may be partaker of hope"
      boundedness: "the law of Moses; the time of treading, plowing, and threshing"
      trajectory: "undecided"
      reference: "participation: the ox remains the law's named subject while the same partaking is claimed for our sakes"
    witness: "1CO.9:8-1CO.9:10"
  - id: M4
    description: "Asks whether sowing spiritual things warrants reaping material things and whether he and his company have even more of this right than other partakers"
    operator: bound-contain
    roles:
      formBearer: "Paul and his company as those who have sown spiritual things"
      formServer: "none named"
      formDissolver: "none named"
      law: "this right over you"
    discriminators:
      telos: "material reaping after spiritual sowing is not a great thing; a greater share of the right than other partakers"
      boundedness: "this right over the addressees"
      trajectory: "undecided"
      reference: "participation: others and we partake of one right; spiritual things and material things stay distinguished"
    witness: "1CO.9:11-1CO.9:12"
philology:
  []
scalePorts:
  - relation: "a worker partakes of the yield of the work while the work proceeds"
    otherScale: "ox treading grain; plow and thresh in hope; spiritual sowing and material reaping"
    status: "in-span"
resistanceLog:
  unexpressed: "The span does not show whether Paul and Barnabas take food, wages, or a wife, or how those who examine him answer."
  counterevidence: "The question whether God is concerned about oxen can be read as setting the animal aside, which resists treating the muzzle command as still about ox-labor without remainder."
  failedScalePort: "The right to take along a believing wife does not share the worker-yield relation of vineyard, flock, ox, plow, thresh, and sowing."
  falsify: "A wording that denied the writing is for our sakes, or that treated the apostolic right as absent, would revise the bound-contain reading of the law's application."
confidenceLedger:
  - id: c1
    claim: "Paul says that if he is not an apostle to others, he is to the addressees, who are the seal of his apostleship in the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:2'}]
    inference: null
  - id: c2
    claim: "He names what follows as his defense to those who examine him."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:3'}]
    inference: null
  - id: c3
    claim: "He asks whether they have no right to eat and drink, to take along a believing wife as other apostles, the brothers of the Lord, and Cephas do, and whether only he and Barnabas have no right to refrain from working."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:4'}, {grade: OSB, ref: '1CO.9:5'}, {grade: OSB, ref: '1CO.9:6'}]
    inference: null
  - id: c4
    claim: "He asks who goes to war at his own expense, who plants a vineyard and does not eat of its fruit, or who tends a flock and does not drink of the milk of the flock."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:7'}]
    inference: null
  - id: c5
    claim: "He asks whether he says these things as a mere man, or whether the law says the same also, and quotes, You shall not muzzle an ox while it treads out the grain."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:8'}, {grade: OSB, ref: '1CO.9:9'}]
    inference: null
  - id: c6
    claim: "He asks whether God is concerned about oxen, and says this is written for our sakes, that he who plows should plow in hope and he who threshes in hope should be partaker of his hope."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:9'}, {grade: OSB, ref: '1CO.9:10'}]
    inference: null
  - id: c7
    claim: "He asks whether, if they have sown spiritual things for the addressees, it is a great thing if they reap material things."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:11'}]
    inference: null
  - id: c8
    claim: "He asks whether, if others are partakers of this right over the addressees, he and his company are not even more."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.9:12'}]
    inference: null
textDefects:
  - ref: 1CO.9:9
    kind: mash
    note: "punctuation glued to next word"
projection:
  status: approved
  note: "Paul says that if he is not an apostle to others, he is to the addressees, who are the seal of his apostleship in the Lord (1 Corinthians 9:2). He names what follows as his defense to those who examine him (1 Corinthians 9:3). He asks whether they have no right to eat and drink, to take along a believing wife as other apostles, the brothers of the Lord, and Cephas do, and whether only he and Barnabas have no right to refrain from working (1 Corinthians 9:4–6). He asks whether, if others are partakers of this right over the addressees, he and his company are not even more (1 Corinthians 9:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 9:2–12 — Symbolic Lens

**Span:** 1CO.9:2–1CO.9:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle argument; apostolic defense of support-rights under examination

**Actors and stated stakes:** Paul, the Corinthian addressees, those who examine him, other apostles, the brothers of the Lord, Cephas, Barnabas, God, Moses' law, an ox treading grain, one who plows, one who threshes, unnamed other partakers of the right

**Narrative or argumentative sequence:**

1. Paul says that if he is not an apostle to others, he is still apostle to the Corinthians, who are the seal of his apostleship in the Lord.
2. he names what follows as his defense to those who examine him.
3. he asks whether they have no right to eat and drink.
4. he asks whether they have no right to take along a believing wife as other apostles, the brothers of the Lord, and Cephas do.
5. he asks whether only he and Barnabas have no right to refrain from working.
6. he asks who goes to war at his own expense, who plants a vineyard and does not eat of its fruit, or who tends a flock and does not drink of the milk of the flock.
7. he asks whether he says these things as a mere man or whether the law says the same.
8. he quotes the law of Moses, You shall not muzzle an ox while it treads out the grain, and asks whether God is concerned about oxen.
9. he says this is written for our sakes, that he who plows should plow in hope and he who threshes in hope should be partaker of his hope.
10. he asks whether sowing spiritual things for them makes reaping their material things a great thing.
11. he asks whether, if others are partakers of this right over them, he and his company are not even more.

**Explicit norms and causes:** The law of Moses commands, You shall not muzzle an ox while it treads out the grain; apostleship is in the Lord; other apostles, the brothers of the Lord, and Cephas take along a believing wife; a soldier is not expected to go at his own expense; a planter eats fruit and a shepherd drinks milk; plow and thresh should work in hope of partaking; others already partake of a right over the addressees.

**Ending or unresolved state:** The span closes by asking whether Paul and his company are not even more partakers of this right over the Corinthians than others; it does not show whether they take the right, refuse it, or how the examiners answer.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Asserts apostleship to the addressees as sealed in the Lord and opens a defense to examiners | test; law = apostleship in the Lord | telos: defend that he is apostle to them, with them as the seal of that apostleship in the Lord; boundedness: the office is named as apostle to you, in the Lord; trajectory: undecided; reference: participation: they are the seal of his apostleship and are not identified as the apostle | 1CO.9:2-1CO.9:3 |
| Asks whether he and Barnabas lack rights to food, a believing wife, and rest from work, and compares soldier, vineyard, and flock that live from their labor | test; law = the right to eat and drink, take along a believing wife, and refrain from working | telos: press whether apostolic workers may eat, be accompanied, and not fund the work from themselves alone; boundedness: the named right, measured against other apostles, the brothers of the Lord, Cephas, and Barnabas; trajectory: undecided; reference: participation: soldier, planter, and shepherd stay distinct images of living from one's work | 1CO.9:4-1CO.9:7 |
| Appeals from mere human speech to Moses' command not to muzzle a treading ox and reads the writing as for those who plow and thresh in hope of partaking | bound / contain; law = You shall not muzzle an ox while it treads out the grain | telos: keep the worker unmuzzled so that plow and thresh may be partaker of hope; boundedness: the law of Moses; the time of treading, plowing, and threshing; trajectory: undecided; reference: participation: the ox remains the law's named subject while the same partaking is claimed for our sakes | 1CO.9:8-1CO.9:10 |
| Asks whether sowing spiritual things warrants reaping material things and whether he and his company have even more of this right than other partakers | bound / contain; law = this right over you | telos: material reaping after spiritual sowing is not a great thing; a greater share of the right than other partakers; boundedness: this right over the addressees; trajectory: undecided; reference: participation: others and we partake of one right; spiritual things and material things stay distinguished | 1CO.9:11-1CO.9:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show whether Paul and Barnabas take food, wages, or a wife, or how those who examine him answer.
- **Counterevidence or residue:** The question whether God is concerned about oxen can be read as setting the animal aside, which resists treating the muzzle command as still about ox-labor without remainder.
- **Failed scale port:** The right to take along a believing wife does not share the worker-yield relation of vineyard, flock, ox, plow, thresh, and sowing.
- **What would falsify or revise the reading:** A wording that denied the writing is for our sakes, or that treated the apostolic right as absent, would revise the bound-contain reading of the law's application.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul says that if he is not an apostle to others, he is to the addressees, who are the seal of his apostleship in the Lord. | attested | 1CO.9:2 | Direct |
| He names what follows as his defense to those who examine him. | attested | 1CO.9:3 | Direct |
| He asks whether they have no right to eat and drink, to take along a believing wife as other apostles, the brothers of the Lord, and Cephas do, and whether only he and Barnabas have no right to refrain from working. | attested | 1CO.9:4, 1CO.9:5, 1CO.9:6 | Direct |
| He asks who goes to war at his own expense, who plants a vineyard and does not eat of its fruit, or who tends a flock and does not drink of the milk of the flock. | attested | 1CO.9:7 | Direct |
| He asks whether he says these things as a mere man, or whether the law says the same also, and quotes, You shall not muzzle an ox while it treads out the grain. | attested | 1CO.9:8, 1CO.9:9 | Direct |
| He asks whether God is concerned about oxen, and says this is written for our sakes, that he who plows should plow in hope and he who threshes in hope should be partaker of his hope. | attested | 1CO.9:9, 1CO.9:10 | Direct |
| He asks whether, if they have sown spiritual things for the addressees, it is a great thing if they reap material things. | attested | 1CO.9:11 | Direct |
| He asks whether, if others are partakers of this right over the addressees, he and his company are not even more. | attested | 1CO.9:12 | Direct |
