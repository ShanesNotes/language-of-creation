---
schemaId: loc.lens-readout.v1
pericopeId: 1PE.2:11-1PE.2:24
citation: "1 Peter 2:11–24"
bookCode: 1PE
chapterIds: [1PE.2]
historicalArc:
  genre: "Letter exhortation: a plea for honorable sojourner conduct, submission to rulers and masters, and imitation of Christ's wrongful suffering."
  actors: "the speaker (I); the beloved addressed as sojourners and pilgrims, later as servants; Gentiles who speak against them as evildoers; the king as supreme; governors sent by him; God / the Lord; masters good, gentle, and harsh; Christ; Him who judges righteously"
  sequence: "the speaker begs the beloved as sojourners and pilgrims to abstain from fleshly lusts which war against the soul; they are to have honorable conduct among the Gentiles so that when those Gentiles speak against them as evildoers they may, by observing good works, glorify God in the day of visitation; therefore they submit to every ordinance of man for the Lord's sake, to the king as supreme and to governors sent by him to punish evildoers and praise those who do good; this is the will of God, that by doing good they put to silence the ignorance of foolish men; they are free, yet must not use liberty as a cloak for vice, but as bondservants of God; honor all people, love the brotherhood, fear God, honor the king; servants are to be submissive to masters with all fear, not only the good and gentle but also the harsh; it is commendable if, because of conscience toward God, one endures grief, suffering wrongfully; patient taking of a beating for faults has no credit, but doing good and suffering, taken patiently, is commendable before God; they were called to this because Christ also suffered for us, leaving an example that they should follow His steps; He committed no sin, nor was deceit found in His mouth; when He was reviled He did not revile in return, when He suffered He did not threaten, but committed Himself to Him who judges righteously; He bore our sins in His own body on the tree, that we, having died to sins, might live for righteousness, and by His stripes the addressees were healed"
  norms: "abstain from fleshly lusts; keep conduct honorable among the Gentiles; submit to every ordinance of man for the Lord's sake, to the king and to governors; do good to silence foolish ignorance, which is the will of God; do not use liberty as a cloak for vice, but live as bondservants of God; honor all people, love the brotherhood, fear God, honor the king; servants submit to masters with all fear, including the harsh; endure wrongful grief because of conscience toward God; patient suffering while doing good is commendable before God, unlike patience under a beating for faults; follow Christ's steps; He committed no sin and no deceit was found in His mouth; do not revile in return or threaten; live for righteousness after having died to sins"
  ending: "The span closes with Christ bearing sins in His own body on the tree, the purpose that we live for righteousness, and the statement that by His stripes you were healed; it does not show the day of visitation, Gentile glorifying as an event, servants' later outcomes, or Christ leaving the tree."
moves:
  - id: M1
    description: "beg sojourners and pilgrims to abstain from fleshly lusts that war against the soul and to keep honorable conduct among the Gentiles"
    operator: bound-contain
    roles:
      formBearer: "the soul warred against by fleshly lusts"
      formServer: "the beloved who abstain and keep honorable conduct"
      formDissolver: "fleshly lusts which war against the soul"
      law: "abstain from fleshly lusts; honorable conduct among the Gentiles"
    discriminators:
      telos: "that when Gentiles speak against them as evildoers they may, by observed good works, glorify God in the day of visitation"
      boundedness: "sojourners and pilgrims among the Gentiles; command to abstain"
      trajectory: "undecided"
      reference: "participation: observed good works lead to glorifying God rather than replacing God"
    witness: "1PE.2:11-1PE.2:12"
  - id: M2
    description: "submit to every ordinance of man for the Lord's sake, silence foolish ignorance by doing good, and refuse to use liberty as a cloak for vice as God's bondservants"
    operator: bound-contain
    roles:
      formBearer: "the addressees addressed as free"
      formServer: "bondservants of God who do good"
      formDissolver: "none named"
      law: "every ordinance of man for the Lord's sake; the will of God; bondservants of God"
    discriminators:
      telos: "for the Lord's sake; by doing good put to silence the ignorance of foolish men"
      boundedness: "king as supreme; governors sent by him for punishment and praise; bondservice to God"
      trajectory: "undecided"
      reference: "participation: free yet bondservants of God keeps distinction; liberty is not to be treated as vice"
    witness: "1PE.2:13-1PE.2:17"
  - id: M3
    description: "direct servants to submit even to harsh masters and ask what credit there is in a patient beating for faults versus patient suffering for doing good"
    operator: test
    roles:
      formBearer: "the servant who suffers"
      formServer: "none named"
      formDissolver: "none named"
      law: "conscience toward God; commendable before God is doing good and suffering patiently"
    discriminators:
      telos: "this is commendable before God"
      boundedness: "servant-master office; conscience toward God"
      trajectory: "undecided"
      reference: "participation: endurance is because of conscience toward God, not self-grounding"
    witness: "1PE.2:18-1PE.2:20"
  - id: M4
    description: "set forth Christ as the example who suffered without sin or deceit, did not revile or threaten in return, and committed Himself to the righteous judge"
    operator: test
    roles:
      formBearer: "Christ, whose mouth and conduct stay without sin or deceit under reviling"
      formServer: "none named"
      formDissolver: "none named"
      law: "no sin; no deceit found in His mouth; Him who judges righteously"
    discriminators:
      telos: "leaving an example that they should follow His steps"
      boundedness: "His steps; no sin and no deceit as the limit of mouth and deed"
      trajectory: "undecided"
      reference: "participation: they follow His steps; He remains the example, not a copy that replaces Him"
    witness: "1PE.2:21-1PE.2:23"
  - id: M5
    description: "bear our sins in His own body on the tree so that we, having died to sins, might live for righteousness, healed by His stripes"
    operator: descend-return
    roles:
      formBearer: "His own body"
      formServer: "Christ who bore our sins"
      formDissolver: "none named"
      law: "live for righteousness"
    discriminators:
      telos: "that we, having died to sins, might live for righteousness; by whose stripes you were healed"
      boundedness: "His own body on the tree"
      trajectory: "undecided"
      reference: "participation: He bore our sins in His body; the healed you remain distinct from that body"
    witness: "1PE.2:24"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The day of visitation is named as the Gentiles' future glorifying of God but never arrives in this span, and the king-governor ordinances stay in civic-legal register without a narrated court scene."
  counterevidence: "Patient taking of a beating for faults receives no credit, which blocks treating every endured grief as the same commendable suffering."
  failedScalePort: "Submit to the king and submit to a harsh master share a verb but do not display the same relation as bearing sins in a body on the tree."
  falsify: "A command in this span to refuse harsh masters or to use liberty against the king would revise the bound-contain reading of civic submission; a narrated return of Christ from the tree would revise the undecided trajectory of the sin-bearing move."
confidenceLedger:
  - id: c1
    claim: "The speaker begs the beloved as sojourners and pilgrims to abstain from fleshly lusts which war against the soul."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:11'}]
    inference: null
  - id: c2
    claim: "Honorable conduct among the Gentiles is so that when they speak against you as evildoers they may, by your good works which they observe, glorify God in the day of visitation."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:12'}]
    inference: null
  - id: c3
    claim: "They are to submit themselves to every ordinance of man for the Lord's sake, whether to the king as supreme or to governors sent by him for the punishment of evildoers and for the praise of those who do good."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:13'}, {grade: OSB, ref: '1PE.2:14'}]
    inference: null
  - id: c4
    claim: "This is the will of God, that by doing good they may put to silence the ignorance of foolish men."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:15'}]
    inference: null
  - id: c5
    claim: "They are addressed as free, yet not using liberty as a cloak for vice, but as bondservants of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:16'}]
    inference: null
  - id: c6
    claim: "Honor all people. Love the brotherhood. Fear God. Honor the king."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:17'}]
    inference: null
  - id: c7
    claim: "Servants are to be submissive to their masters with all fear, not only to the good and gentle but also to the harsh."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:18'}]
    inference: null
  - id: c8
    claim: "It is commendable if, because of conscience toward God, one endures grief, suffering wrongfully."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:19'}]
    inference: null
  - id: c9
    claim: "There is no credit if, when beaten for faults, one takes it patiently; but when one does good and suffers, taking it patiently, this is commendable before God."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:20'}]
    inference: null
  - id: c10
    claim: "To this they were called, because Christ also suffered for us, leaving us an example, that they should follow His steps."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:21'}]
    inference: null
  - id: c11
    claim: "He committed no sin, nor was deceit found in His mouth."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:22'}]
    inference: null
  - id: c12
    claim: "When He was reviled, He did not revile in return; when He suffered, He did not threaten, but committed Himself to Him who judges righteously."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:23'}]
    inference: null
  - id: c13
    claim: "He Himself bore our sins in His own body on the tree, that we, having died to sins, might live for righteousness; by whose stripes you were healed."
    rating: attested
    evidence: [{grade: OSB, ref: '1PE.2:24'}]
    inference: null
  - id: c15
    claim: "A cosmic return of Christ from the tree that heals the Gentiles at the day of visitation is not shown: sins are borne in His body and you were healed, but neither His return nor that day arrives, and Gentile glorifying of God remains a purpose clause."
    rating: speculative
    evidence: [{grade: OSB, ref: '1PE.2:12'}, {grade: OSB, ref: '1PE.2:24'}]
    inference: "The temptation is to close a descent-return loop from the tree to the visitation day; this span states healing by stripes and a purpose that Gentiles glorify God, without narrating either arrival."
textDefects:
  - ref: 1PE.2:24
    kind: mash
    note: "stored righteousness-by whose stripes glued"
projection:
  status: approved
  note: "He begs the beloved as sojourners and pilgrims to abstain from fleshly lusts which war against the soul (1 Peter 2:11). Honorable conduct among the Gentiles is so that when they speak against you as evildoers they may, by your good works which they observe, glorify God in the day of visitation (1 Peter 2:12). They are to submit themselves to every ordinance of man for the Lord's sake, whether to the king as supreme or to governors sent by him for the punishment of evildoers and for the praise of those who do good (1 Peter 2:13–14)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]
  threadIds: []
  threadClaims: {}
---

# 1 Peter 2:11–24 — Symbolic Lens

**Span:** 1PE.2:11–1PE.2:24  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Letter exhortation: a plea for honorable sojourner conduct, submission to rulers and masters, and imitation of Christ's wrongful suffering.

**Actors and stated stakes:** the speaker (I); the beloved addressed as sojourners and pilgrims, later as servants; Gentiles who speak against them as evildoers; the king as supreme; governors sent by him; God / the Lord; masters good, gentle, and harsh; Christ; Him who judges righteously

**Narrative or argumentative sequence:**

1. the speaker begs the beloved as sojourners and pilgrims to abstain from fleshly lusts which war against the soul.
2. they are to have honorable conduct among the Gentiles so that when those Gentiles speak against them as evildoers they may, by observing good works, glorify God in the day of visitation.
3. therefore they submit to every ordinance of man for the Lord's sake, to the king as supreme and to governors sent by him to punish evildoers and praise those who do good.
4. this is the will of God, that by doing good they put to silence the ignorance of foolish men.
5. they are free, yet must not use liberty as a cloak for vice, but as bondservants of God.
6. honor all people, love the brotherhood, fear God, honor the king.
7. servants are to be submissive to masters with all fear, not only the good and gentle but also the harsh.
8. it is commendable if, because of conscience toward God, one endures grief, suffering wrongfully.
9. patient taking of a beating for faults has no credit, but doing good and suffering, taken patiently, is commendable before God.
10. they were called to this because Christ also suffered for us, leaving an example that they should follow His steps.
11. He committed no sin, nor was deceit found in His mouth.
12. when He was reviled He did not revile in return, when He suffered He did not threaten, but committed Himself to Him who judges righteously.
13. He bore our sins in His own body on the tree, that we, having died to sins, might live for righteousness, and by His stripes the addressees were healed.

**Explicit norms and causes:** abstain from fleshly lusts; keep conduct honorable among the Gentiles; submit to every ordinance of man for the Lord's sake, to the king and to governors; do good to silence foolish ignorance, which is the will of God; do not use liberty as a cloak for vice, but live as bondservants of God; honor all people, love the brotherhood, fear God, honor the king; servants submit to masters with all fear, including the harsh; endure wrongful grief because of conscience toward God; patient suffering while doing good is commendable before God, unlike patience under a beating for faults; follow Christ's steps; He committed no sin and no deceit was found in His mouth; do not revile in return or threaten; live for righteousness after having died to sins

**Ending or unresolved state:** The span closes with Christ bearing sins in His own body on the tree, the purpose that we live for righteousness, and the statement that by His stripes you were healed; it does not show the day of visitation, Gentile glorifying as an event, servants' later outcomes, or Christ leaving the tree.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| beg sojourners and pilgrims to abstain from fleshly lusts that war against the soul and to keep honorable conduct among the Gentiles | bound / contain; law = abstain from fleshly lusts; honorable conduct among the Gentiles | telos: that when Gentiles speak against them as evildoers they may, by observed good works, glorify God in the day of visitation; boundedness: sojourners and pilgrims among the Gentiles; command to abstain; trajectory: undecided; reference: participation: observed good works lead to glorifying God rather than replacing God | 1PE.2:11-1PE.2:12 |
| submit to every ordinance of man for the Lord's sake, silence foolish ignorance by doing good, and refuse to use liberty as a cloak for vice as God's bondservants | bound / contain; law = every ordinance of man for the Lord's sake; the will of God; bondservants of God | telos: for the Lord's sake; by doing good put to silence the ignorance of foolish men; boundedness: king as supreme; governors sent by him for punishment and praise; bondservice to God; trajectory: undecided; reference: participation: free yet bondservants of God keeps distinction; liberty is not to be treated as vice | 1PE.2:13-1PE.2:17 |
| direct servants to submit even to harsh masters and ask what credit there is in a patient beating for faults versus patient suffering for doing good | test; law = conscience toward God; commendable before God is doing good and suffering patiently | telos: this is commendable before God; boundedness: servant-master office; conscience toward God; trajectory: undecided; reference: participation: endurance is because of conscience toward God, not self-grounding | 1PE.2:18-1PE.2:20 |
| set forth Christ as the example who suffered without sin or deceit, did not revile or threaten in return, and committed Himself to the righteous judge | test; law = no sin; no deceit found in His mouth; Him who judges righteously | telos: leaving an example that they should follow His steps; boundedness: His steps; no sin and no deceit as the limit of mouth and deed; trajectory: undecided; reference: participation: they follow His steps; He remains the example, not a copy that replaces Him | 1PE.2:21-1PE.2:23 |
| bear our sins in His own body on the tree so that we, having died to sins, might live for righteousness, healed by His stripes | descend / return; law = live for righteousness | telos: that we, having died to sins, might live for righteousness; by whose stripes you were healed; boundedness: His own body on the tree; trajectory: undecided; reference: participation: He bore our sins in His body; the healed you remain distinct from that body | 1PE.2:24 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The day of visitation is named as the Gentiles' future glorifying of God but never arrives in this span, and the king-governor ordinances stay in civic-legal register without a narrated court scene.
- **Counterevidence or residue:** Patient taking of a beating for faults receives no credit, which blocks treating every endured grief as the same commendable suffering.
- **Failed scale port:** Submit to the king and submit to a harsh master share a verb but do not display the same relation as bearing sins in a body on the tree.
- **What would falsify or revise the reading:** A command in this span to refuse harsh masters or to use liberty against the king would revise the bound-contain reading of civic submission; a narrated return of Christ from the tree would revise the undecided trajectory of the sin-bearing move.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The speaker begs the beloved as sojourners and pilgrims to abstain from fleshly lusts which war against the soul. | attested | 1PE.2:11 | Direct |
| Honorable conduct among the Gentiles is so that when they speak against you as evildoers they may, by your good works which they observe, glorify God in the day of visitation. | attested | 1PE.2:12 | Direct |
| They are to submit themselves to every ordinance of man for the Lord's sake, whether to the king as supreme or to governors sent by him for the punishment of evildoers and for the praise of those who do good. | attested | 1PE.2:13, 1PE.2:14 | Direct |
| This is the will of God, that by doing good they may put to silence the ignorance of foolish men. | attested | 1PE.2:15 | Direct |
| They are addressed as free, yet not using liberty as a cloak for vice, but as bondservants of God. | attested | 1PE.2:16 | Direct |
| Honor all people. Love the brotherhood. Fear God. Honor the king. | attested | 1PE.2:17 | Direct |
| Servants are to be submissive to their masters with all fear, not only to the good and gentle but also to the harsh. | attested | 1PE.2:18 | Direct |
| It is commendable if, because of conscience toward God, one endures grief, suffering wrongfully. | attested | 1PE.2:19 | Direct |
| There is no credit if, when beaten for faults, one takes it patiently; but when one does good and suffers, taking it patiently, this is commendable before God. | attested | 1PE.2:20 | Direct |
| To this they were called, because Christ also suffered for us, leaving us an example, that they should follow His steps. | attested | 1PE.2:21 | Direct |
| He committed no sin, nor was deceit found in His mouth. | attested | 1PE.2:22 | Direct |
| When He was reviled, He did not revile in return; when He suffered, He did not threaten, but committed Himself to Him who judges righteously. | attested | 1PE.2:23 | Direct |
| He Himself bore our sins in His own body on the tree, that we, having died to sins, might live for righteousness; by whose stripes you were healed. | attested | 1PE.2:24 | Direct |
| A cosmic return of Christ from the tree that heals the Gentiles at the day of visitation is not shown: sins are borne in His body and you were healed, but neither His return nor that day arrives, and Gentile glorifying of God remains a purpose clause. | speculative | 1PE.2:12, 1PE.2:24 | The temptation is to close a descent-return loop from the tree to the visitation day; this span states healing by stripes and a purpose that Gentiles glorify God, without narrating either arrival. |
