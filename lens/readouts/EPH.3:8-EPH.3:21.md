---
schemaId: loc.lens-readout.v1
pericopeId: EPH.3:8-EPH.3:21
citation: "Ephesians 3:8–21"
bookCode: EPH
chapterIds: [EPH.3]
historicalArc:
  genre: "Apostolic letter: a grace-commission to preach a hidden mystery, a request about tribulations, a kneeling petition for the addressees, and a closing ascription of glory"
  actors: "the speaker (I, me); the saints; the Gentiles; all; Christ, Christ Jesus, Jesus Christ, our Lord; God who created all things; the church; principalities and powers in the heavenly places; we who have access; you the addressees; the Father of our Lord Jesus Christ; the whole family in heaven and earth; His Spirit; all generations"
  sequence: "grace is given to the speaker, less than the least of all the saints, to preach among the Gentiles the unsearchable riches of Christ; he is to make all see the fellowship of the mystery which from the beginning of the ages has been hidden in God who created all things through Jesus Christ; the intent is that now the manifold wisdom of God might be made known by the church to the principalities and powers in the heavenly places; this is according to the eternal purpose which He accomplished in Christ Jesus our Lord, in whom they have boldness and access with confidence through faith in Him; therefore he asks that they do not lose heart at his tribulations for them, which is their glory; for this reason he bows his knees to the Father of our Lord Jesus Christ, from whom the whole family in heaven and earth is named; he asks that He grant them, according to the riches of His glory, to be strengthened with might through His Spirit in the inner man; that Christ may dwell in their hearts through faith; that they, being rooted and grounded in love, may comprehend with all the saints the width and length and depth and height; that they know the love of Christ which passes knowledge and be filled with all the fullness of God; he then names Him who is able to do exceedingly abundantly above all that they ask or think, according to the power that works in us, and ascribes glory to Him in the church by Christ Jesus to all generations, forever and ever, Amen"
  norms: "grace was given for preaching among the Gentiles; all are to see the fellowship of the mystery; the church is to make the manifold wisdom of God known to the principalities and powers in the heavenly places; the purpose is the eternal one accomplished in Christ Jesus our Lord; boldness and access come through faith in Him; they are not to lose heart at the speaker's tribulations for them; the asked grants are according to the riches of His glory, through His Spirit, and through faith; glory is to Him in the church by Christ Jesus to all generations, forever and ever"
  ending: "The span closes with Amen after ascribing glory to Him in the church by Christ Jesus to all generations, forever and ever. It does not show the addressees receiving the asked strengthening, dwelling, comprehension, or filling, and it does not show the principalities receiving the wisdom."
moves:
  - id: M1
    description: "preach among the Gentiles the unsearchable riches of Christ and make all see the mystery hidden in God, so the church now makes God's manifold wisdom known to the heavenly principalities"
    operator: bound-contain
    roles:
      formBearer: "the mystery and the unsearchable riches of Christ"
      formServer: "the speaker given grace to preach; the church making the wisdom known"
      formDissolver: "none named"
      law: "the mystery has been hidden in God who created all things through Jesus Christ; access is through faith in Him"
    discriminators:
      telos: "that all see the fellowship of the mystery, and that now the manifold wisdom of God be made known by the church to the principalities and powers in the heavenly places"
      boundedness: "place: hidden in God; among the Gentiles; in the heavenly places; in Christ Jesus our Lord through faith; time: from the beginning of the ages, now"
      trajectory: "ray"
      reference: "participation: the speaker and the church make the mystery and wisdom known without becoming those riches; unsearchable keeps the distinction"
    witness: "EPH.3:8-EPH.3:12"
  - id: M2
    description: "ask the addressees not to lose heart at his tribulations for them, named as their glory"
    operator: test
    roles:
      formBearer: "the addressees (their heart and glory)"
      formServer: "the speaker, whose tribulations are for them"
      formDissolver: "none named"
      law: "his tribulations for them are their glory"
    discriminators:
      telos: "that they do not lose heart; the tribulations counted as their glory"
      boundedness: "purpose: the tribulations are for you"
      trajectory: "undecided"
      reference: "participation: his tribulations are counted as their glory without erasing the persons"
    witness: "EPH.3:13"
  - id: M3
    description: "bow to the Father and ask strengthening of the inner man, Christ's dwelling in hearts, comprehension with the saints, and filling with God's fullness"
    operator: bound-contain
    roles:
      formBearer: "the addressees (inner man and hearts)"
      formServer: "the Father who would grant; His Spirit who would strengthen; Christ who would dwell"
      formDissolver: "none named"
      law: "the whole family in heaven and earth is named from the Father; the grant is according to the riches of His glory, through His Spirit and through faith"
    discriminators:
      telos: "that they be strengthened in the inner man, that Christ dwell in their hearts, that they comprehend with all the saints, know the love of Christ, and be filled with all the fullness of God"
      boundedness: "vessel: inner man and hearts; named from the Father; with all the saints; according to the riches of His glory"
      trajectory: "undecided"
      reference: "participation: Christ would dwell in their hearts; the love is to be known while it still passes knowledge"
    witness: "EPH.3:14-EPH.3:19"
  - id: M4
    description: "ascribe glory to Him in the church by Christ Jesus to all generations, above all asking or thinking"
    operator: bound-contain
    roles:
      formBearer: "Him whose glory is named in the church by Christ Jesus"
      formServer: "the church by Christ Jesus; the power that works in us"
      formDissolver: "none named"
      law: "glory is to Him in the church by Christ Jesus to all generations, forever and ever"
    discriminators:
      telos: "glory to Him in the church by Christ Jesus to all generations, forever and ever"
      boundedness: "place: in the church by Christ Jesus; according to the power that works in us; time: to all generations, forever and ever; the doing exceeds asking and thinking"
      trajectory: "ray"
      reference: "participation: glory is in the church by Christ Jesus; the church locates the glory and does not replace Him"
    witness: "EPH.3:20-EPH.3:21"
philology:
  []
scalePorts:
  - relation: "making known the hidden mystery / manifold wisdom of God"
    otherScale: "all / Gentiles as hearers, and principalities and powers in the heavenly places as hearers"
    status: "in-span pair: EPH.3:9 make all see the mystery; EPH.3:10 the church makes the wisdom known to heavenly powers"
resistanceLog:
  unexpressed: "The span does not show the addressees receiving the asked grants, and it does not show the principalities receiving the wisdom."
  counterevidence: "The riches are called unsearchable, and the love is described as passing knowledge, so disclosure is not completed."
  failedScalePort: "Filling the inner man, informing heavenly principalities, and locating glory in the church do not share one demonstrated relation at three scales."
  falsify: "A completed-event reading would fail if purpose-clauses and petitions were treated as enacted outcomes the span never narrates."
confidenceLedger:
  - id: c1
    claim: "To the speaker, who is less than the least of all the saints, grace was given to preach among the Gentiles the unsearchable riches of Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:8'}]
    inference: null
  - id: c2
    claim: "He is to make all see the fellowship of the mystery which from the beginning of the ages has been hidden in God who created all things through Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:9'}]
    inference: null
  - id: c3
    claim: "The intent is that now the manifold wisdom of God might be made known by the church to the principalities and powers in the heavenly places."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:10'}]
    inference: null
  - id: c4
    claim: "In Christ Jesus our Lord they have boldness and access with confidence through faith in Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:12'}]
    inference: null
  - id: c5
    claim: "The speaker asks that they do not lose heart at his tribulations for them, which is their glory."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:13'}]
    inference: null
  - id: c6
    claim: "He bows his knees to the Father of our Lord Jesus Christ, from whom the whole family in heaven and earth is named."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:14'}, {grade: OSB, ref: 'EPH.3:15'}]
    inference: null
  - id: c7
    claim: "He asks that they be strengthened with might through His Spirit in the inner man, and that Christ dwell in their hearts through faith."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:16'}, {grade: OSB, ref: 'EPH.3:17'}]
    inference: null
  - id: c8
    claim: "He asks that they be able to comprehend with all the saints what is the width and length and depth and height."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:18'}]
    inference: null
  - id: c9
    claim: "He asks that they know the love of Christ which passes knowledge, that they may be filled with all the fullness of God."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:19'}]
    inference: null
  - id: c10
    claim: "He is able to do exceedingly abundantly above all that they ask or think, according to the power that works in us; glory is to Him in the church by Christ Jesus to all generations, forever and ever."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.3:20'}, {grade: OSB, ref: 'EPH.3:21'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "To the speaker, who is less than the least of all the saints, grace was given to preach among the Gentiles the unsearchable riches of Christ (Ephesians 3:8). He is to make all see the fellowship of the mystery which from the beginning of the ages has been hidden in God who created all things through Jesus Christ (Ephesians 3:9). The intent is that now the manifold wisdom of God might be made known by the church to the principalities and powers in the heavenly places (Ephesians 3:10). In Christ Jesus our Lord they have boldness and access with confidence through faith in Him (Ephesians 3:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# Ephesians 3:8–21 — Symbolic Lens

**Span:** EPH.3:8–EPH.3:21  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Apostolic letter: a grace-commission to preach a hidden mystery, a request about tribulations, a kneeling petition for the addressees, and a closing ascription of glory

**Actors and stated stakes:** the speaker (I, me); the saints; the Gentiles; all; Christ, Christ Jesus, Jesus Christ, our Lord; God who created all things; the church; principalities and powers in the heavenly places; we who have access; you the addressees; the Father of our Lord Jesus Christ; the whole family in heaven and earth; His Spirit; all generations

**Narrative or argumentative sequence:**

1. grace is given to the speaker, less than the least of all the saints, to preach among the Gentiles the unsearchable riches of Christ.
2. he is to make all see the fellowship of the mystery which from the beginning of the ages has been hidden in God who created all things through Jesus Christ.
3. the intent is that now the manifold wisdom of God might be made known by the church to the principalities and powers in the heavenly places.
4. this is according to the eternal purpose which He accomplished in Christ Jesus our Lord, in whom they have boldness and access with confidence through faith in Him.
5. therefore he asks that they do not lose heart at his tribulations for them, which is their glory.
6. for this reason he bows his knees to the Father of our Lord Jesus Christ, from whom the whole family in heaven and earth is named.
7. he asks that He grant them, according to the riches of His glory, to be strengthened with might through His Spirit in the inner man.
8. that Christ may dwell in their hearts through faith.
9. that they, being rooted and grounded in love, may comprehend with all the saints the width and length and depth and height.
10. that they know the love of Christ which passes knowledge and be filled with all the fullness of God.
11. he then names Him who is able to do exceedingly abundantly above all that they ask or think, according to the power that works in us, and ascribes glory to Him in the church by Christ Jesus to all generations, forever and ever, Amen.

**Explicit norms and causes:** grace was given for preaching among the Gentiles; all are to see the fellowship of the mystery; the church is to make the manifold wisdom of God known to the principalities and powers in the heavenly places; the purpose is the eternal one accomplished in Christ Jesus our Lord; boldness and access come through faith in Him; they are not to lose heart at the speaker's tribulations for them; the asked grants are according to the riches of His glory, through His Spirit, and through faith; glory is to Him in the church by Christ Jesus to all generations, forever and ever

**Ending or unresolved state:** The span closes with Amen after ascribing glory to Him in the church by Christ Jesus to all generations, forever and ever. It does not show the addressees receiving the asked strengthening, dwelling, comprehension, or filling, and it does not show the principalities receiving the wisdom.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| preach among the Gentiles the unsearchable riches of Christ and make all see the mystery hidden in God, so the church now makes God's manifold wisdom known to the heavenly principalities | bound / contain; law = the mystery has been hidden in God who created all things through Jesus Christ; access is through faith in Him | telos: that all see the fellowship of the mystery, and that now the manifold wisdom of God be made known by the church to the principalities and powers in the heavenly places; boundedness: place: hidden in God; among the Gentiles; in the heavenly places; in Christ Jesus our Lord through faith; time: from the beginning of the ages, now; trajectory: ray; reference: participation: the speaker and the church make the mystery and wisdom known without becoming those riches; unsearchable keeps the distinction | EPH.3:8-EPH.3:12 |
| ask the addressees not to lose heart at his tribulations for them, named as their glory | test; law = his tribulations for them are their glory | telos: that they do not lose heart; the tribulations counted as their glory; boundedness: purpose: the tribulations are for you; trajectory: undecided; reference: participation: his tribulations are counted as their glory without erasing the persons | EPH.3:13 |
| bow to the Father and ask strengthening of the inner man, Christ's dwelling in hearts, comprehension with the saints, and filling with God's fullness | bound / contain; law = the whole family in heaven and earth is named from the Father; the grant is according to the riches of His glory, through His Spirit and through faith | telos: that they be strengthened in the inner man, that Christ dwell in their hearts, that they comprehend with all the saints, know the love of Christ, and be filled with all the fullness of God; boundedness: vessel: inner man and hearts; named from the Father; with all the saints; according to the riches of His glory; trajectory: undecided; reference: participation: Christ would dwell in their hearts; the love is to be known while it still passes knowledge | EPH.3:14-EPH.3:19 |
| ascribe glory to Him in the church by Christ Jesus to all generations, above all asking or thinking | bound / contain; law = glory is to Him in the church by Christ Jesus to all generations, forever and ever | telos: glory to Him in the church by Christ Jesus to all generations, forever and ever; boundedness: place: in the church by Christ Jesus; according to the power that works in us; time: to all generations, forever and ever; the doing exceeds asking and thinking; trajectory: ray; reference: participation: glory is in the church by Christ Jesus; the church locates the glory and does not replace Him | EPH.3:20-EPH.3:21 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not show the addressees receiving the asked grants, and it does not show the principalities receiving the wisdom.
- **Counterevidence or residue:** The riches are called unsearchable, and the love is described as passing knowledge, so disclosure is not completed.
- **Failed scale port:** Filling the inner man, informing heavenly principalities, and locating glory in the church do not share one demonstrated relation at three scales.
- **What would falsify or revise the reading:** A completed-event reading would fail if purpose-clauses and petitions were treated as enacted outcomes the span never narrates.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| To the speaker, who is less than the least of all the saints, grace was given to preach among the Gentiles the unsearchable riches of Christ. | attested | EPH.3:8 | Direct |
| He is to make all see the fellowship of the mystery which from the beginning of the ages has been hidden in God who created all things through Jesus Christ. | attested | EPH.3:9 | Direct |
| The intent is that now the manifold wisdom of God might be made known by the church to the principalities and powers in the heavenly places. | attested | EPH.3:10 | Direct |
| In Christ Jesus our Lord they have boldness and access with confidence through faith in Him. | attested | EPH.3:12 | Direct |
| The speaker asks that they do not lose heart at his tribulations for them, which is their glory. | attested | EPH.3:13 | Direct |
| He bows his knees to the Father of our Lord Jesus Christ, from whom the whole family in heaven and earth is named. | attested | EPH.3:14, EPH.3:15 | Direct |
| He asks that they be strengthened with might through His Spirit in the inner man, and that Christ dwell in their hearts through faith. | attested | EPH.3:16, EPH.3:17 | Direct |
| He asks that they be able to comprehend with all the saints what is the width and length and depth and height. | attested | EPH.3:18 | Direct |
| He asks that they know the love of Christ which passes knowledge, that they may be filled with all the fullness of God. | attested | EPH.3:19 | Direct |
| He is able to do exceedingly abundantly above all that they ask or think, according to the power that works in us; glory is to Him in the church by Christ Jesus to all generations, forever and ever. | attested | EPH.3:20, EPH.3:21 | Direct |
