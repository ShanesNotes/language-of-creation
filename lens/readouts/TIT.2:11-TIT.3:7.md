---
schemaId: loc.lens-readout.v1
pericopeId: TIT.2:11-TIT.3:7
citation: "Titus 2:11–3:7"
bookCode: TIT
chapterIds: [TIT.2, TIT.3]
historicalArc:
  genre: "pastoral instruction: appeared saving grace, present-age conduct, a speech-charge, civic subjection, and mercy-based salvation"
  actors: "the grace of God, God our Savior, Jesus Christ, the Holy Spirit, we/us, the addressee told to speak, them (those reminded), rulers and authorities, all men"
  sequence: "the grace of God that brings salvation has appeared to all men; it teaches that, denying ungodliness and worldly lusts, we should live soberly, righteously, and godly in the present age; they look for the blessed hope and glorious appearing of our great God and Savior Jesus Christ; he gave himself for us to redeem us from every lawless deed and purify for himself his own special people, zealous for good works; the addressee is told to speak these things, exhort, and rebuke with all authority, and to let no one despise him; they are to be subject to rulers and authorities, obey, and be ready for every good work; they are to speak evil of no one and be peaceable, gentle, and humble to all men; we ourselves were once foolish, disobedient, deceived, serving various lusts and pleasures, living in malice and envy, hateful and hating one another; the kindness and the love of God our Savior toward man appeared; he saved us not by works of righteousness which we have done but according to his mercy, through the washing of regeneration and renewing of the Holy Spirit; he poured out the Spirit on us abundantly through Jesus Christ our Savior; having been justified by his grace we should become heirs according to the hope of eternal life"
  norms: "deny ungodliness and worldly lusts; live soberly, righteously, and godly in the present age; speak, exhort, and rebuke with all authority; let no one despise the speaker; be subject to rulers and authorities and obey; be ready for every good work; speak evil of no one; be peaceable, gentle, and humble to all men; he saved us according to his mercy, not by works of righteousness which we have done"
  ending: "the span closes with justification by grace and becoming heirs according to the hope of eternal life; it does not show the glorious appearing, the washing as a narrated scene, or whether the commanded life is now kept"
moves:
  - id: M1
    description: "appears as saving grace and teaches denial of ungodliness while Christ gives Himself to redeem and purify a people"
    operator: bound-contain
    roles:
      formBearer: "His own special people (us)"
      formServer: "the grace of God that teaches; Jesus Christ who gave Himself"
      formDissolver: "none named"
      law: "denying ungodliness and worldly lusts, live soberly, righteously, and godly in the present age"
    discriminators:
      telos: "grace brings salvation; He gave Himself to redeem from every lawless deed and purify a people zealous for good works"
      boundedness: "the present age; denial of ungodliness and worldly lusts; His own special people"
      trajectory: "undecided"
      reference: "participation"
    witness: "TIT.2:11-TIT.2:14"
  - id: M2
    description: "charges the addressee to exhort with authority and to remind them to submit to rulers and live peaceably"
    operator: bound-contain
    roles:
      formBearer: "them (those to be reminded)"
      formServer: "the addressee who speaks, exhorts, rebukes, and reminds"
      formDissolver: "none named"
      law: "rebuke with all authority; be subject to rulers and authorities; speak evil of no one"
    discriminators:
      telos: "these things spoken with authority; subjection, readiness for every good work, peaceable humility toward all"
      boundedness: "the speaker's authority; rulers and authorities; the command to speak evil of no one"
      trajectory: "undecided"
      reference: "undecided"
    witness: "TIT.2:15-TIT.3:2"
  - id: M3
    description: "recalls former foolish lust-service, then saves the same we by mercy through washing and Spirit-renewing into heirship"
    operator: descend-return
    roles:
      formBearer: "we/us"
      formServer: "God our Savior (kindness, love, mercy); the Holy Spirit poured out through Jesus Christ"
      formDissolver: "various lusts and pleasures (past service), with deception and mutual hatred"
      law: "not by works of righteousness which we have done, but according to His mercy"
    discriminators:
      telos: "He saved us according to His mercy so that, justified by grace, we should become heirs according to the hope of eternal life"
      boundedness: "the washing of regeneration; mercy rather than works done; the Spirit poured out through Jesus Christ our Savior"
      trajectory: "loop"
      reference: "participation"
    witness: "TIT.3:3-TIT.3:7"
philology:
  - term: "appeared / appearing"
    rootFamily: "English appear-"
    grammaticalWork: "the same English family marks a past arrival of saving grace (TIT.2:11) and of kindness and love (TIT.3:4), and a still-future glorious appearing being looked for (TIT.2:13)"
    translationGap: "English repetition only; this file supplies no Greek control"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never stages the washing or the glorious appearing as events in view; it only states the means of having been saved and the hope still being looked for."
  counterevidence: "Zeal for good works, readiness for every good work, and the denial that works of righteousness saved us stand together without the text dropping the command to do good."
  failedScalePort: "Grace appearing to all men does not reappear as a mapped civic or cosmic duplicate; rulers and authorities remain ordinary offices to obey."
  falsify: "The loop reading of TIT.3:3-7 would fail if the saved heirs were a different group from the formerly foolish we, or if the glorious appearing were narrated as already complete in the washing."
confidenceLedger:
  - id: c1
    claim: "The grace of God that brings salvation has appeared to all men."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.2:11'}]
    inference: null
  - id: c2
    claim: "That grace teaches that, denying ungodliness and worldly lusts, we should live soberly, righteously, and godly in the present age."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.2:12'}]
    inference: null
  - id: c3
    claim: "They are looking for the blessed hope and glorious appearing of our great God and Savior Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.2:13'}]
    inference: null
  - id: c4
    claim: "He gave Himself for us, that He might redeem us from every lawless deed and purify for Himself His own special people, zealous for good works."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.2:14'}]
    inference: null
  - id: c5
    claim: "The addressee is told to speak these things, exhort, and rebuke with all authority, and to let no one despise him."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.2:15'}]
    inference: null
  - id: c6
    claim: "They are to be subject to rulers and authorities, to obey, to be ready for every good work, to speak evil of no one, and to be peaceable, gentle, and humble toward all men."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.3:1'}, {grade: OSB, ref: 'TIT.3:2'}]
    inference: null
  - id: c7
    claim: "We ourselves were also once foolish, disobedient, deceived, serving various lusts and pleasures, living in malice and envy, hateful and hating one another."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.3:3'}]
    inference: null
  - id: c8
    claim: "When the kindness and the love of God our Savior toward man appeared, He saved us not by works of righteousness which we have done, but according to His mercy, through the washing of regeneration and renewing of the Holy Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.3:4'}, {grade: OSB, ref: 'TIT.3:5'}]
    inference: null
  - id: c9
    claim: "He poured out the Holy Spirit on us abundantly through Jesus Christ our Savior."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.3:6'}]
    inference: null
  - id: c10
    claim: "Having been justified by His grace we should become heirs according to the hope of eternal life."
    rating: attested
    evidence: [{grade: OSB, ref: 'TIT.3:7'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The grace of God that brings salvation has appeared to all men, teaching a denial of ungodliness and a sober, righteous, godly life in the present age (Titus 2:11–12). They look for the appearing of our great God and Savior Jesus Christ, who gave Himself to redeem them from every lawless deed (Titus 2:13–14). They were once foolish; He saved them according to His mercy, through the washing of regeneration and renewing of the Holy Spirit (Titus 3:3–5). Having been justified by His grace they should become heirs according to the hope of eternal life (Titus 3:7)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# Titus 2:11–3:7 — Symbolic Lens

**Span:** TIT.2:11–TIT.3:7  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** pastoral instruction: appeared saving grace, present-age conduct, a speech-charge, civic subjection, and mercy-based salvation

**Actors and stated stakes:** the grace of God, God our Savior, Jesus Christ, the Holy Spirit, we/us, the addressee told to speak, them (those reminded), rulers and authorities, all men

**Narrative or argumentative sequence:**

1. the grace of God that brings salvation has appeared to all men.
2. it teaches that, denying ungodliness and worldly lusts, we should live soberly, righteously, and godly in the present age.
3. they look for the blessed hope and glorious appearing of our great God and Savior Jesus Christ.
4. he gave himself for us to redeem us from every lawless deed and purify for himself his own special people, zealous for good works.
5. the addressee is told to speak these things, exhort, and rebuke with all authority, and to let no one despise him.
6. they are to be subject to rulers and authorities, obey, and be ready for every good work.
7. they are to speak evil of no one and be peaceable, gentle, and humble to all men.
8. we ourselves were once foolish, disobedient, deceived, serving various lusts and pleasures, living in malice and envy, hateful and hating one another.
9. the kindness and the love of God our Savior toward man appeared.
10. he saved us not by works of righteousness which we have done but according to his mercy, through the washing of regeneration and renewing of the Holy Spirit.
11. he poured out the Spirit on us abundantly through Jesus Christ our Savior.
12. having been justified by his grace we should become heirs according to the hope of eternal life.

**Explicit norms and causes:** deny ungodliness and worldly lusts; live soberly, righteously, and godly in the present age; speak, exhort, and rebuke with all authority; let no one despise the speaker; be subject to rulers and authorities and obey; be ready for every good work; speak evil of no one; be peaceable, gentle, and humble to all men; he saved us according to his mercy, not by works of righteousness which we have done

**Ending or unresolved state:** the span closes with justification by grace and becoming heirs according to the hope of eternal life; it does not show the glorious appearing, the washing as a narrated scene, or whether the commanded life is now kept

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| appears as saving grace and teaches denial of ungodliness while Christ gives Himself to redeem and purify a people | bound / contain; law = denying ungodliness and worldly lusts, live soberly, righteously, and godly in the present age | telos: grace brings salvation; He gave Himself to redeem from every lawless deed and purify a people zealous for good works; boundedness: the present age; denial of ungodliness and worldly lusts; His own special people; trajectory: undecided; reference: participation | TIT.2:11-TIT.2:14 |
| charges the addressee to exhort with authority and to remind them to submit to rulers and live peaceably | bound / contain; law = rebuke with all authority; be subject to rulers and authorities; speak evil of no one | telos: these things spoken with authority; subjection, readiness for every good work, peaceable humility toward all; boundedness: the speaker's authority; rulers and authorities; the command to speak evil of no one; trajectory: undecided; reference: undecided | TIT.2:15-TIT.3:2 |
| recalls former foolish lust-service, then saves the same we by mercy through washing and Spirit-renewing into heirship | descend / return; law = not by works of righteousness which we have done, but according to His mercy | telos: He saved us according to His mercy so that, justified by grace, we should become heirs according to the hope of eternal life; boundedness: the washing of regeneration; mercy rather than works done; the Spirit poured out through Jesus Christ our Savior; trajectory: loop; reference: participation | TIT.3:3-TIT.3:7 |

## Philology notes

- **Term or formula:** appeared / appearing.
- **Root-family or textual relation:** English appear-.
- **Grammatical work performed:** the same English family marks a past arrival of saving grace (TIT.2:11) and of kindness and love (TIT.3:4), and a still-future glorious appearing being looked for (TIT.2:13).
- **Translation gap and verification status:** English repetition only; this file supplies no Greek control; attested.


## Resistance log

- **Unexpressed detail or register:** The span never stages the washing or the glorious appearing as events in view; it only states the means of having been saved and the hope still being looked for.
- **Counterevidence or residue:** Zeal for good works, readiness for every good work, and the denial that works of righteousness saved us stand together without the text dropping the command to do good.
- **Failed scale port:** Grace appearing to all men does not reappear as a mapped civic or cosmic duplicate; rulers and authorities remain ordinary offices to obey.
- **What would falsify or revise the reading:** The loop reading of TIT.3:3-7 would fail if the saved heirs were a different group from the formerly foolish we, or if the glorious appearing were narrated as already complete in the washing.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The grace of God that brings salvation has appeared to all men. | attested | TIT.2:11 | Direct |
| That grace teaches that, denying ungodliness and worldly lusts, we should live soberly, righteously, and godly in the present age. | attested | TIT.2:12 | Direct |
| They are looking for the blessed hope and glorious appearing of our great God and Savior Jesus Christ. | attested | TIT.2:13 | Direct |
| He gave Himself for us, that He might redeem us from every lawless deed and purify for Himself His own special people, zealous for good works. | attested | TIT.2:14 | Direct |
| The addressee is told to speak these things, exhort, and rebuke with all authority, and to let no one despise him. | attested | TIT.2:15 | Direct |
| They are to be subject to rulers and authorities, to obey, to be ready for every good work, to speak evil of no one, and to be peaceable, gentle, and humble toward all men. | attested | TIT.3:1, TIT.3:2 | Direct |
| We ourselves were also once foolish, disobedient, deceived, serving various lusts and pleasures, living in malice and envy, hateful and hating one another. | attested | TIT.3:3 | Direct |
| When the kindness and the love of God our Savior toward man appeared, He saved us not by works of righteousness which we have done, but according to His mercy, through the washing of regeneration and renewing of the Holy Spirit. | attested | TIT.3:4, TIT.3:5 | Direct |
| He poured out the Holy Spirit on us abundantly through Jesus Christ our Savior. | attested | TIT.3:6 | Direct |
| Having been justified by His grace we should become heirs according to the hope of eternal life. | attested | TIT.3:7 | Direct |
