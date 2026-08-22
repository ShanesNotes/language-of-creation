---
schemaId: loc.lens-readout.v1
pericopeId: HEB.13:7-HEB.13:16
citation: Hebrews 13:7–16
bookCode: HEB
chapterIds: [HEB.13]
historicalArc:
  genre: epistle paraenesis; remember rulers, altar, going outside the camp
  actors: those who rule over you; Jesus Christ; those who serve the tabernacle; us who go forth; God pleased with such sacrifices
  sequence: "a mashed prior clause opens the stored 13:7; remember those who rule, who spoke the word, whose faith follow, considering the outcome of their conduct; Jesus Christ the same yesterday, today, and forever; do not be carried about with strange doctrines; the heart established by grace, not foods; we have an altar from which tabernacle-servers have no right to eat; animal bodies whose blood is brought into the sanctuary are burned outside the camp; Jesus suffered outside the gate to sanctify the people with His own blood; let us go forth to Him outside the camp, bearing His reproach; here we have no continuing city, we seek the one to come; offer sacrifice of praise, fruit of lips; do good and share"
  norms: follow their faith; heart by grace not foods; go forth to Him outside the camp; do good and share
  ending: such sacrifices please God; the city to come is still sought
moves:
  - id: M1
    description: remember those who rule and spoke the word; follow their faith; Jesus Christ is the same yesterday, today, and forever; do not be carried by strange doctrines
    operator: test
    roles:
      formBearer: the addressees
      formServer: those who rule, who spoke the word of God
      formDissolver: none named
      law: whose faith follow, considering the outcome of their conduct
    discriminators:
      telos: hold to their faith against strange doctrines
      boundedness: Jesus Christ the same yesterday, today, and forever
      trajectory: undecided
      reference: rulers are followed in faith, not fused with Christ who remains the same
    witness: HEB.13:7-9
  - id: M2
    description: we have an altar from which tabernacle-servers have no right to eat; those animals are burned outside the camp; Jesus suffered outside the gate; let us go forth to Him outside the camp, bearing His reproach
    operator: transgress
    roles:
      formBearer: us who go forth
      formServer: Jesus who suffered outside the gate
      formDissolver: none named
      law: let us go forth to Him, outside the camp, bearing His reproach
    discriminators:
      telos: leave the camp toward Him who suffered outside
      boundedness: outside the camp; outside the gate; the altar
      trajectory: ray out of the camp; the city to come is still sought
      reference: the altar is ours; tabernacle-servers have no right to eat — distinction held
    witness: HEB.13:10-14
  - id: M3
    description: offer sacrifice of praise, fruit of lips; do good and share, for with such sacrifices God is well pleased
    operator: invert
    roles:
      formBearer: the addressees as offerers
      formServer: none named
      formDissolver: none named
      law: with such sacrifices God is well pleased
    discriminators:
      telos: rank praise, good, and sharing as the pleasing sacrifice
      boundedness: the fruit of our lips; His name
      trajectory: undecided
      reference: the sacrifice is praise and sharing, not a return to the animal-blood circuit
    witness: HEB.13:15-16
philology:
  - term: "stored HEB.13:7 opening mash"
    rootFamily: "HEB.13:7"
    grammaticalWork: the verse opens with What can man do to me, then Remember those who rule
    translationGap: prior-unit glue in the app text
    status: logged as mash; the remember-clause is used, not the glued question
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: "Which rulers are not named. Foods in 13:9 are not a menu."
  counterevidence: Going outside is commanded, not shown as a march. No continuing city is present.
  failedScalePort: "Camp is not a cosmic fold by image. Altar is not automatically the Limits vessel: they leave the camp."
  falsify: "A close that kept them eating at the tabernacle-servers' right, or that forbade going outside, would revise the reading."
confidenceLedger:
  - id: c1
    claim: Remember those who rule over you, who have spoken the word of God to you, whose faith follow, considering the outcome of their conduct.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.13:7}]
    inference: null
  - id: c2
    claim: Jesus Christ is the same yesterday, today, and forever. Do not be carried about with various and strange doctrines.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.13:8}, {grade: OSB, ref: HEB.13:9}]
    inference: null
  - id: c3
    claim: We have an altar from which those who serve the tabernacle have no right to eat.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.13:10}]
    inference: null
  - id: c4
    claim: The bodies of those animals, whose blood is brought into the sanctuary by the high priest for sin, are burned outside the camp. Therefore Jesus also, that He might sanctify the people with His own blood, suffered outside the gate.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.13:11}, {grade: OSB, ref: HEB.13:12}]
    inference: null
  - id: c5
    claim: Therefore let us go forth to Him, outside the camp, bearing His reproach. For here we have no continuing city, but we seek the one to come.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.13:13}, {grade: OSB, ref: HEB.13:14}]
    inference: null
  - id: c6
    claim: By Him let us continually offer the sacrifice of praise to God, the fruit of our lips; do not forget to do good and to share, for with such sacrifices God is well pleased.
    rating: attested
    evidence: [{grade: OSB, ref: HEB.13:15}, {grade: OSB, ref: HEB.13:16}]
    inference: null
  - id: c7
    claim: "The animal-blood circuit ends outside; they are told to go out to Him there, not to claim the tabernacle-servers' eating-right."
    rating: derived
    evidence: [{grade: OSB, ref: HEB.13:10}, {grade: OSB, ref: HEB.13:12}, {grade: OSB, ref: HEB.13:13}]
    inference: "13:10 denies that eating-right; 13:12 locates Jesus outside the gate; 13:13 commands going forth to Him."
  - id: c8
    claim: Outside the camp is formlessness by image.
    rating: speculative
    evidence: [{grade: OSB, ref: HEB.13:13}]
    inference: A place of reproach and meeting Him, not a valence from wilderness-image; capped out.
textDefects:
  - ref: HEB.13:7
    kind: mash
    note: stored verse opens with What can man do to me glued onto Remember those who rule
projection:
  status: approved
  note: "The animal-blood circuit ends outside; they are told to go out to Him there, not to claim the tabernacle-servers' eating-right. Remember those who rule, who spoke the word of God; follow their faith (Hebrews 13:7). Jesus Christ is the same yesterday, today, and forever (Hebrews 13:8). We have an altar from which those who serve the tabernacle have no right to eat (Hebrews 13:10). Jesus suffered outside the gate; let us go forth to Him outside the camp, bearing His reproach (Hebrews 13:12–13). Here we have no continuing city; offer praise, do good, and share (Hebrews 13:14–16)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Hebrews 13:7–16 — Symbolic Lens

**Span:** HEB.13:7–HEB.13:16  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle paraenesis; remember rulers, altar, going outside the camp

**Actors and stated stakes:** those who rule over you; Jesus Christ; those who serve the tabernacle; us who go forth; God pleased with such sacrifices

**Narrative or argumentative sequence:**

1. a mashed prior clause opens the stored 13:7.
2. remember those who rule, who spoke the word, whose faith follow, considering the outcome of their conduct.
3. Jesus Christ the same yesterday, today, and forever.
4. do not be carried about with strange doctrines.
5. the heart established by grace, not foods.
6. we have an altar from which tabernacle-servers have no right to eat.
7. animal bodies whose blood is brought into the sanctuary are burned outside the camp.
8. Jesus suffered outside the gate to sanctify the people with His own blood.
9. let us go forth to Him outside the camp, bearing His reproach.
10. here we have no continuing city, we seek the one to come.
11. offer sacrifice of praise, fruit of lips.
12. do good and share.

**Explicit norms and causes:** follow their faith; heart by grace not foods; go forth to Him outside the camp; do good and share

**Ending or unresolved state:** such sacrifices please God; the city to come is still sought

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| remember those who rule and spoke the word; follow their faith; Jesus Christ is the same yesterday, today, and forever; do not be carried by strange doctrines | test; law = whose faith follow, considering the outcome of their conduct | telos: hold to their faith against strange doctrines; boundedness: Jesus Christ the same yesterday, today, and forever; trajectory: undecided; reference: rulers are followed in faith, not fused with Christ who remains the same | HEB.13:7-9 |
| we have an altar from which tabernacle-servers have no right to eat; those animals are burned outside the camp; Jesus suffered outside the gate; let us go forth to Him outside the camp, bearing His reproach | transgress; law = let us go forth to Him, outside the camp, bearing His reproach | telos: leave the camp toward Him who suffered outside; boundedness: outside the camp; outside the gate; the altar; trajectory: ray out of the camp; the city to come is still sought; reference: the altar is ours; tabernacle-servers have no right to eat — distinction held | HEB.13:10-14 |
| offer sacrifice of praise, fruit of lips; do good and share, for with such sacrifices God is well pleased | invert; law = with such sacrifices God is well pleased | telos: rank praise, good, and sharing as the pleasing sacrifice; boundedness: the fruit of our lips; His name; trajectory: undecided; reference: the sacrifice is praise and sharing, not a return to the animal-blood circuit | HEB.13:15-16 |

## Philology notes

- **Term or formula:** stored HEB.13:7 opening mash.
- **Root-family or textual relation:** HEB.13:7.
- **Grammatical work performed:** the verse opens with What can man do to me, then Remember those who rule.
- **Translation gap and verification status:** prior-unit glue in the app text; logged as mash; the remember-clause is used, not the glued question.

## Resistance log

- **Unexpressed detail or register:** Which rulers are not named. Foods in 13:9 are not a menu.
- **Counterevidence or residue:** Going outside is commanded, not shown as a march. No continuing city is present.
- **Failed scale port:** Camp is not a cosmic fold by image. Altar is not automatically the Limits vessel: they leave the camp.
- **What would falsify or revise the reading:** A close that kept them eating at the tabernacle-servers' right, or that forbade going outside, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Remember those who rule over you, who have spoken the word of God to you, whose faith follow, considering the outcome of their conduct. | attested | HEB.13:7 | Direct |
| Jesus Christ is the same yesterday, today, and forever. Do not be carried about with various and strange doctrines. | attested | HEB.13:8, HEB.13:9 | Direct |
| We have an altar from which those who serve the tabernacle have no right to eat. | attested | HEB.13:10 | Direct |
| The bodies of those animals, whose blood is brought into the sanctuary by the high priest for sin, are burned outside the camp. Therefore Jesus also, that He might sanctify the people with His own blood, suffered outside the gate. | attested | HEB.13:11, HEB.13:12 | Direct |
| Therefore let us go forth to Him, outside the camp, bearing His reproach. For here we have no continuing city, but we seek the one to come. | attested | HEB.13:13, HEB.13:14 | Direct |
| By Him let us continually offer the sacrifice of praise to God, the fruit of our lips; do not forget to do good and to share, for with such sacrifices God is well pleased. | attested | HEB.13:15, HEB.13:16 | Direct |
| The animal-blood circuit ends outside; they are told to go out to Him there, not to claim the tabernacle-servers' eating-right. | derived | HEB.13:10, HEB.13:12, HEB.13:13 | 13:10 denies that eating-right; 13:12 locates Jesus outside the gate; 13:13 commands going forth to Him. |
| Outside the camp is formlessness by image. | speculative | HEB.13:13 | A place of reproach and meeting Him, not a valence from wilderness-image; capped out. |
