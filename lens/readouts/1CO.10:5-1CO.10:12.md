---
schemaId: loc.lens-readout.v1
pericopeId: 1CO.10:5-1CO.10:12
citation: "1 Corinthians 10:5–12"
bookCode: 1CO
chapterIds: [1CO.10]
historicalArc:
  genre: "Apostolic letter exhortation that turns wilderness deaths into written examples for present hearers."
  actors: "God; most of them; their bodies; we/us (the letter's hearers); some of them; the people in the written citation; Christ; serpents; the destroyer; him who thinks he stands"
  sequence: "God was not well pleased with most of them, and their bodies were scattered in the wilderness; these things became examples so that the hearers should not lust after evil things as they lusted; the hearers are told not to become idolaters as some of them were, and it is written that the people sat down to eat and drink and rose up to play; they are told not to commit sexual immorality as some of them did, and in one day twenty-three thousand fell; they are told not to tempt Christ as some of them tempted and were destroyed by serpents; they are told not to complain as some of them complained and were destroyed by the destroyer; all these things happened to them as examples and were written for the hearers' admonition, upon whom the ends of the ages have come; therefore the one who thinks he stands is to take heed lest he fall"
  norms: "Do not lust after evil things; do not become idolaters; do not commit sexual immorality; do not tempt Christ; do not complain; let him who thinks he stands take heed lest he fall. Cause of the scattering: God was not well pleased. Cause of the telling: these things became examples and were written for admonition."
  ending: "The span closes with a warning that the one who thinks he stands should take heed lest he fall; no hearer is shown falling, and the wilderness deaths remain past events used as examples."
moves:
  - id: M1
    description: "withhold God's pleasure from most of them and scatter their bodies in the wilderness after they lusted after evil things"
    operator: transgress
    roles:
      formBearer: "most of them, whose bodies were scattered"
      formServer: "none named"
      formDissolver: "lust after evil things"
      law: "God's being well pleased; do not lust after evil things"
    discriminators:
      telos: "their lust is after evil things; God scatters their bodies because He was not well pleased"
      boundedness: "the wilderness is the place of the scattering; the telling is aimed so the hearers should not lust"
      trajectory: "ray"
      reference: "participation: these things became our examples without collapsing the hearers into them"
    witness: "1CO.10:5-1CO.10:6"
  - id: M2
    description: "become idolaters, sitting down to eat and drink and rising up to play"
    operator: transgress
    roles:
      formBearer: "some of them; the people in the citation"
      formServer: "none named"
      formDissolver: "idolatry"
      law: "do not become idolaters"
    discriminators:
      telos: "becoming idolaters is forbidden; the written act is sitting to eat and drink and rising to play"
      boundedness: "the command not to become idolaters; the written citation"
      trajectory: "undecided"
      reference: "participation: as were some of them, as it is written"
    witness: "1CO.10:7"
  - id: M3
    description: "commit sexual immorality, so that twenty-three thousand fall in one day"
    operator: transgress
    roles:
      formBearer: "the twenty-three thousand who fell"
      formServer: "none named"
      formDissolver: "sexual immorality"
      law: "do not commit sexual immorality"
    discriminators:
      telos: "the named immorality does not keep them; they fell"
      boundedness: "in one day; the command not to commit sexual immorality"
      trajectory: "ray"
      reference: "participation: as some of them did"
    witness: "1CO.10:8"
  - id: M4
    description: "tempt Christ and be destroyed by serpents"
    operator: transgress
    roles:
      formBearer: "some of them who tempted Christ"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not tempt Christ"
    discriminators:
      telos: "tempting Christ is forbidden; those who tempted were destroyed by serpents"
      boundedness: "the command not to tempt Christ"
      trajectory: "ray"
      reference: "participation: as some of them also tempted"
    witness: "1CO.10:9"
  - id: M5
    description: "complain and be destroyed by the destroyer"
    operator: transgress
    roles:
      formBearer: "some of them who complained"
      formServer: "none named"
      formDissolver: "the destroyer"
      law: "do not complain"
    discriminators:
      telos: "complaining is paired with destruction by the destroyer"
      boundedness: "the command not to complain"
      trajectory: "ray"
      reference: "participation: as some of them also complained"
    witness: "1CO.10:10"
philology:
  - term: "destroyed / the destroyer"
    rootFamily: "stored English names the agent from the same stem as the verb"
    grammaticalWork: "those who complained were destroyed by the destroyer"
    translationGap: "Greek lemma not verified from this stored English"
    status: "attested in stored English only"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not further name the people whose bodies were scattered, the destroyer beyond that title, or what the ends of the ages are; the twenty-three thousand remains a one-day count."
  counterevidence: "Verse 5 states God's displeasure and the scattering before verse 6 names the lust; verse 7's eat-drink-play citation states no death; verse 12 warns of falling without showing any hearer fallen; Christ is tempted but is not shown failing."
  failedScalePort: "The example-relation from their wilderness deaths to present admonition stays on one past-to-present transfer and does not exhibit that relation at a second scale in this span."
  falsify: "Showing the hearers already fallen, treating the wilderness events as unrelated to the prohibitions, or stating that Christ failed when tempted would revise the reading."
confidenceLedger:
  - id: c1
    claim: "With most of them God was not well pleased, for their bodies were scattered in the wilderness."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:5'}]
    inference: null
  - id: c2
    claim: "These things became our examples, to the intent that we should not lust after evil things as they also lusted."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:6'}]
    inference: null
  - id: c3
    claim: "The hearers are told not to become idolaters as some of them were; it is written, \"The people sat down to eat and drink, and rose up to play.\""
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:7'}]
    inference: null
  - id: c4
    claim: "Some of them committed sexual immorality, and in one day twenty-three thousand fell."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:8'}]
    inference: null
  - id: c5
    claim: "Some of them tempted Christ and were destroyed by serpents."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:9'}]
    inference: null
  - id: c6
    claim: "Some of them complained and were destroyed by the destroyer."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:10'}]
    inference: null
  - id: c7
    claim: "All these things happened to them as examples, and they were written for our admonition, upon whom the ends of the ages have come."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:11'}]
    inference: null
  - id: c8
    claim: "Therefore let him who thinks he stands take heed lest he fall."
    rating: attested
    evidence: [{grade: OSB, ref: '1CO.10:12'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "These things became our examples, to the intent that we should not lust after evil things as they also lusted (1 Corinthians 10:6). The hearers are told not to become idolaters as some of them were; it is written, \"The people sat down to eat and drink, and rose up to play.\" (1 Corinthians 10:7). Some of them committed sexual immorality, and in one day twenty-three thousand fell (1 Corinthians 10:8). Therefore let him who thinks he stands take heed lest he fall (1 Corinthians 10:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 1 Corinthians 10:5–12 — Symbolic Lens

**Span:** 1CO.10:5–1CO.10:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic letter exhortation that turns wilderness deaths into written examples for present hearers.

**Actors and stated stakes:** God; most of them; their bodies; we/us (the letter's hearers); some of them; the people in the written citation; Christ; serpents; the destroyer; him who thinks he stands

**Narrative or argumentative sequence:**

1. God was not well pleased with most of them, and their bodies were scattered in the wilderness.
2. these things became examples so that the hearers should not lust after evil things as they lusted.
3. the hearers are told not to become idolaters as some of them were, and it is written that the people sat down to eat and drink and rose up to play.
4. they are told not to commit sexual immorality as some of them did, and in one day twenty-three thousand fell.
5. they are told not to tempt Christ as some of them tempted and were destroyed by serpents.
6. they are told not to complain as some of them complained and were destroyed by the destroyer.
7. all these things happened to them as examples and were written for the hearers' admonition, upon whom the ends of the ages have come.
8. therefore the one who thinks he stands is to take heed lest he fall.

**Explicit norms and causes:** Do not lust after evil things; do not become idolaters; do not commit sexual immorality; do not tempt Christ; do not complain; let him who thinks he stands take heed lest he fall. Cause of the scattering: God was not well pleased. Cause of the telling: these things became examples and were written for admonition.

**Ending or unresolved state:** The span closes with a warning that the one who thinks he stands should take heed lest he fall; no hearer is shown falling, and the wilderness deaths remain past events used as examples.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| withhold God's pleasure from most of them and scatter their bodies in the wilderness after they lusted after evil things | transgress; law = God's being well pleased; do not lust after evil things | telos: their lust is after evil things; God scatters their bodies because He was not well pleased; boundedness: the wilderness is the place of the scattering; the telling is aimed so the hearers should not lust; trajectory: ray; reference: participation: these things became our examples without collapsing the hearers into them | 1CO.10:5-1CO.10:6 |
| become idolaters, sitting down to eat and drink and rising up to play | transgress; law = do not become idolaters | telos: becoming idolaters is forbidden; the written act is sitting to eat and drink and rising to play; boundedness: the command not to become idolaters; the written citation; trajectory: undecided; reference: participation: as were some of them, as it is written | 1CO.10:7 |
| commit sexual immorality, so that twenty-three thousand fall in one day | transgress; law = do not commit sexual immorality | telos: the named immorality does not keep them; they fell; boundedness: in one day; the command not to commit sexual immorality; trajectory: ray; reference: participation: as some of them did | 1CO.10:8 |
| tempt Christ and be destroyed by serpents | transgress; law = do not tempt Christ | telos: tempting Christ is forbidden; those who tempted were destroyed by serpents; boundedness: the command not to tempt Christ; trajectory: ray; reference: participation: as some of them also tempted | 1CO.10:9 |
| complain and be destroyed by the destroyer | transgress; law = do not complain | telos: complaining is paired with destruction by the destroyer; boundedness: the command not to complain; trajectory: ray; reference: participation: as some of them also complained | 1CO.10:10 |

## Philology notes

- **Term or formula:** destroyed / the destroyer.
- **Root-family or textual relation:** stored English names the agent from the same stem as the verb.
- **Grammatical work performed:** those who complained were destroyed by the destroyer.
- **Translation gap and verification status:** Greek lemma not verified from this stored English; attested in stored English only.


## Resistance log

- **Unexpressed detail or register:** The span does not further name the people whose bodies were scattered, the destroyer beyond that title, or what the ends of the ages are; the twenty-three thousand remains a one-day count.
- **Counterevidence or residue:** Verse 5 states God's displeasure and the scattering before verse 6 names the lust; verse 7's eat-drink-play citation states no death; verse 12 warns of falling without showing any hearer fallen; Christ is tempted but is not shown failing.
- **Failed scale port:** The example-relation from their wilderness deaths to present admonition stays on one past-to-present transfer and does not exhibit that relation at a second scale in this span.
- **What would falsify or revise the reading:** Showing the hearers already fallen, treating the wilderness events as unrelated to the prohibitions, or stating that Christ failed when tempted would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| With most of them God was not well pleased, for their bodies were scattered in the wilderness. | attested | 1CO.10:5 | Direct |
| These things became our examples, to the intent that we should not lust after evil things as they also lusted. | attested | 1CO.10:6 | Direct |
| The hearers are told not to become idolaters as some of them were; it is written, "The people sat down to eat and drink, and rose up to play." | attested | 1CO.10:7 | Direct |
| Some of them committed sexual immorality, and in one day twenty-three thousand fell. | attested | 1CO.10:8 | Direct |
| Some of them tempted Christ and were destroyed by serpents. | attested | 1CO.10:9 | Direct |
| Some of them complained and were destroyed by the destroyer. | attested | 1CO.10:10 | Direct |
| All these things happened to them as examples, and they were written for our admonition, upon whom the ends of the ages have come. | attested | 1CO.10:11 | Direct |
| Therefore let him who thinks he stands take heed lest he fall. | attested | 1CO.10:12 | Direct |
