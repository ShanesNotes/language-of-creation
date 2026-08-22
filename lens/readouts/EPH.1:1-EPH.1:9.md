---
schemaId: loc.lens-readout.v1
pericopeId: EPH.1:1-EPH.1:9
citation: "Ephesians 1:1–9"
bookCode: EPH
chapterIds: [EPH.1]
historicalArc:
  genre: "Pauline letter opening: apostolic greeting followed by a blessing of God that recites His prior acts toward the addressees"
  actors: "Paul; God the Father; the Lord Jesus Christ (the Beloved); the saints in Ephesus who are faithful in Christ Jesus (us)"
  sequence: "Paul names himself an apostle of Jesus Christ by the will of God and writes to the saints in Ephesus who are faithful in Christ Jesus; he sends grace and peace from God our Father and the Lord Jesus Christ; he blesses the God and Father of our Lord Jesus Christ, who has blessed us with every spiritual blessing in the heavenly places in Christ; God chose us in Him before the foundation of the world, that we should be holy and without blame before Him in love; God predestined us to adoption as sons by Jesus Christ to Himself, according to the good pleasure of His will; this is to the praise of the glory of His grace, by which He made us accepted in the Beloved; in Him we have redemption through His blood, the forgiveness of sins, according to the riches of His grace; He made that grace abound toward us in all wisdom and prudence; He made known to us the mystery of His will, according to His good pleasure which He purposed in Himself"
  norms: "Paul is apostle by the will of God; grace and peace are from God our Father and the Lord Jesus Christ; they should be holy and without blame before Him in love; adoption, acceptance, redemption, and the making-known of the mystery follow the good pleasure of His will and the riches of His grace"
  ending: "The wording stops after God has made known the mystery of His will, purposed in Himself; it does not name what that mystery contains or any reply from the addressees"
moves:
  - id: M1
    description: "identify Paul as apostle of Jesus Christ by the will of God and address the saints in Ephesus who are faithful in Christ Jesus, sending grace and peace from the Father and the Lord"
    operator: bound-contain
    roles:
      formBearer: "the saints in Ephesus who are faithful in Christ Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "the will of God by which Paul is apostle"
    discriminators:
      telos: "grace and peace from God our Father and the Lord Jesus Christ"
      boundedness: "apostolic office by the will of God; addressees located in Ephesus and faithful in Christ Jesus"
      trajectory: "undecided"
      reference: "participation: the addressees remain in Ephesus while being faithful in Christ Jesus"
    witness: "EPH.1:1-EPH.1:2"
  - id: M2
    description: "bless the God and Father of the Lord Jesus Christ who has blessed us with every spiritual blessing in the heavenly places in Christ"
    operator: bound-contain
    roles:
      formBearer: "us who receive every spiritual blessing"
      formServer: "none named"
      formDissolver: "none named"
      law: "every spiritual blessing located in the heavenly places in Christ"
    discriminators:
      telos: "God is blessed as the one who has already blessed us"
      boundedness: "in the heavenly places in Christ"
      trajectory: "undecided"
      reference: "participation: the blessing is in Christ; the blessed remain us"
    witness: "EPH.1:3"
  - id: M3
    description: "choose us in Him before the foundation of the world to be holy and without blame, predestine us to adoption as sons by Jesus Christ to Himself, and make us accepted in the Beloved"
    operator: bound-contain
    roles:
      formBearer: "us, to be holy and without blame and adopted as sons"
      formServer: "Jesus Christ, named as the means of adoption to Himself"
      formDissolver: "none named"
      law: "the good pleasure of His will; that we should be holy and without blame before Him in love"
    discriminators:
      telos: "holiness and blamelessness before Him in love; adoption as sons to Himself; praise of the glory of His grace"
      boundedness: "in Him; before the foundation of the world; according to the good pleasure of His will; accepted in the Beloved"
      trajectory: "undecided"
      reference: "participation: they are chosen in Him and accepted in the Beloved without being named as the Beloved"
    witness: "EPH.1:4-EPH.1:6"
  - id: M4
    description: "give redemption through His blood and forgiveness of sins in Him, make grace abound in wisdom and prudence, and make known the mystery of His will purposed in Himself"
    operator: bound-contain
    roles:
      formBearer: "us who have redemption and receive the mystery"
      formServer: "none named"
      formDissolver: "none named"
      law: "the riches of His grace; His good pleasure which He purposed in Himself"
    discriminators:
      telos: "redemption through His blood and forgiveness of sins; making known the mystery of His will"
      boundedness: "in Him; through His blood; according to the riches of His grace; purposed in Himself"
      trajectory: "undecided"
      reference: "participation: His will is made known to us while remaining purposed in Himself"
    witness: "EPH.1:7-EPH.1:9"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "This opening is praising God for already-given blessing, choosing, adoption, redemption, and disclosure, and it is leaving the mystery's content and any addressee reply unnamed."
  counterevidence: "The wording is locating gifts in Christ and is not describing a vessel being closed against flood, a descent being entered, a law being crossed, a test being applied, a hierarchy being reversed, or a copy being made."
  failedScalePort: "The saints are located in Ephesus and the blessings are located in the heavenly places in Christ, yet the letter is not showing those placements as one relation working at two scales."
  falsify: "A sentence placing blessing, choosing, acceptance, or redemption beside Christ rather than in Him would revise the bound-contain reading."
confidenceLedger:
  - id: c1
    claim: "Paul, an apostle of Jesus Christ by the will of God, writes to the saints who are in Ephesus, and faithful in Christ Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:1'}]
    inference: null
  - id: c2
    claim: "Grace and peace are from God our Father and the Lord Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:2'}]
    inference: null
  - id: c3
    claim: "The God and Father of our Lord Jesus Christ has blessed us with every spiritual blessing in the heavenly places in Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:3'}]
    inference: null
  - id: c4
    claim: "He chose us in Him before the foundation of the world, that we should be holy and without blame before Him in love."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:4'}]
    inference: null
  - id: c5
    claim: "He predestined us to adoption as sons by Jesus Christ to Himself, according to the good pleasure of His will."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:5'}]
    inference: null
  - id: c6
    claim: "He made us accepted in the Beloved, to the praise of the glory of His grace."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:6'}]
    inference: null
  - id: c7
    claim: "In Him we have redemption through His blood, the forgiveness of sins, according to the riches of His grace."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:7'}]
    inference: null
  - id: c8
    claim: "He made that grace abound toward us in all wisdom and prudence."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:8'}]
    inference: null
  - id: c9
    claim: "He made known to us the mystery of His will, according to His good pleasure which He purposed in Himself."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:9'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Paul, an apostle of Jesus Christ by the will of God, writes to the saints who are in Ephesus, and faithful in Christ Jesus (Ephesians 1:1). Grace and peace are from God our Father and the Lord Jesus Christ (Ephesians 1:2). The God and Father of our Lord Jesus Christ has blessed us with every spiritual blessing in the heavenly places in Christ (Ephesians 1:3). He chose us in Him before the foundation of the world, that we should be holy and without blame before Him in love (Ephesians 1:4). He made us accepted in the Beloved, to the praise of the glory of His grace (Ephesians 1:6)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# Ephesians 1:1–9 — Symbolic Lens

**Span:** EPH.1:1–EPH.1:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline letter opening: apostolic greeting followed by a blessing of God that recites His prior acts toward the addressees

**Actors and stated stakes:** Paul; God the Father; the Lord Jesus Christ (the Beloved); the saints in Ephesus who are faithful in Christ Jesus (us)

**Narrative or argumentative sequence:**

1. Paul names himself an apostle of Jesus Christ by the will of God and writes to the saints in Ephesus who are faithful in Christ Jesus.
2. he sends grace and peace from God our Father and the Lord Jesus Christ.
3. he blesses the God and Father of our Lord Jesus Christ, who has blessed us with every spiritual blessing in the heavenly places in Christ.
4. God chose us in Him before the foundation of the world, that we should be holy and without blame before Him in love.
5. God predestined us to adoption as sons by Jesus Christ to Himself, according to the good pleasure of His will.
6. this is to the praise of the glory of His grace, by which He made us accepted in the Beloved.
7. in Him we have redemption through His blood, the forgiveness of sins, according to the riches of His grace.
8. He made that grace abound toward us in all wisdom and prudence.
9. He made known to us the mystery of His will, according to His good pleasure which He purposed in Himself.

**Explicit norms and causes:** Paul is apostle by the will of God; grace and peace are from God our Father and the Lord Jesus Christ; they should be holy and without blame before Him in love; adoption, acceptance, redemption, and the making-known of the mystery follow the good pleasure of His will and the riches of His grace

**Ending or unresolved state:** The wording stops after God has made known the mystery of His will, purposed in Himself; it does not name what that mystery contains or any reply from the addressees

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| identify Paul as apostle of Jesus Christ by the will of God and address the saints in Ephesus who are faithful in Christ Jesus, sending grace and peace from the Father and the Lord | bound / contain; law = the will of God by which Paul is apostle | telos: grace and peace from God our Father and the Lord Jesus Christ; boundedness: apostolic office by the will of God; addressees located in Ephesus and faithful in Christ Jesus; trajectory: undecided; reference: participation: the addressees remain in Ephesus while being faithful in Christ Jesus | EPH.1:1-EPH.1:2 |
| bless the God and Father of the Lord Jesus Christ who has blessed us with every spiritual blessing in the heavenly places in Christ | bound / contain; law = every spiritual blessing located in the heavenly places in Christ | telos: God is blessed as the one who has already blessed us; boundedness: in the heavenly places in Christ; trajectory: undecided; reference: participation: the blessing is in Christ; the blessed remain us | EPH.1:3 |
| choose us in Him before the foundation of the world to be holy and without blame, predestine us to adoption as sons by Jesus Christ to Himself, and make us accepted in the Beloved | bound / contain; law = the good pleasure of His will; that we should be holy and without blame before Him in love | telos: holiness and blamelessness before Him in love; adoption as sons to Himself; praise of the glory of His grace; boundedness: in Him; before the foundation of the world; according to the good pleasure of His will; accepted in the Beloved; trajectory: undecided; reference: participation: they are chosen in Him and accepted in the Beloved without being named as the Beloved | EPH.1:4-EPH.1:6 |
| give redemption through His blood and forgiveness of sins in Him, make grace abound in wisdom and prudence, and make known the mystery of His will purposed in Himself | bound / contain; law = the riches of His grace; His good pleasure which He purposed in Himself | telos: redemption through His blood and forgiveness of sins; making known the mystery of His will; boundedness: in Him; through His blood; according to the riches of His grace; purposed in Himself; trajectory: undecided; reference: participation: His will is made known to us while remaining purposed in Himself | EPH.1:7-EPH.1:9 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** This opening is praising God for already-given blessing, choosing, adoption, redemption, and disclosure, and it is leaving the mystery's content and any addressee reply unnamed.
- **Counterevidence or residue:** The wording is locating gifts in Christ and is not describing a vessel being closed against flood, a descent being entered, a law being crossed, a test being applied, a hierarchy being reversed, or a copy being made.
- **Failed scale port:** The saints are located in Ephesus and the blessings are located in the heavenly places in Christ, yet the letter is not showing those placements as one relation working at two scales.
- **What would falsify or revise the reading:** A sentence placing blessing, choosing, acceptance, or redemption beside Christ rather than in Him would revise the bound-contain reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Paul, an apostle of Jesus Christ by the will of God, writes to the saints who are in Ephesus, and faithful in Christ Jesus. | attested | EPH.1:1 | Direct |
| Grace and peace are from God our Father and the Lord Jesus Christ. | attested | EPH.1:2 | Direct |
| The God and Father of our Lord Jesus Christ has blessed us with every spiritual blessing in the heavenly places in Christ. | attested | EPH.1:3 | Direct |
| He chose us in Him before the foundation of the world, that we should be holy and without blame before Him in love. | attested | EPH.1:4 | Direct |
| He predestined us to adoption as sons by Jesus Christ to Himself, according to the good pleasure of His will. | attested | EPH.1:5 | Direct |
| He made us accepted in the Beloved, to the praise of the glory of His grace. | attested | EPH.1:6 | Direct |
| In Him we have redemption through His blood, the forgiveness of sins, according to the riches of His grace. | attested | EPH.1:7 | Direct |
| He made that grace abound toward us in all wisdom and prudence. | attested | EPH.1:8 | Direct |
| He made known to us the mystery of His will, according to His good pleasure which He purposed in Himself. | attested | EPH.1:9 | Direct |
