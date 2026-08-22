---
schemaId: loc.lens-readout.v1
pericopeId: EPH.1:7-EPH.1:17
citation: "Ephesians 1:7–17"
bookCode: EPH
chapterIds: [EPH.1]
historicalArc:
  genre: "Epistle blessing of redemption and inheritance that turns to thanksgiving and a petition for knowledge"
  actors: "He / God / the Father of glory / the God of our Lord Jesus Christ; Christ / Him / the Lord Jesus; we who first trusted; you who heard and believed; the Holy Spirit of promise; I the speaker; all the saints"
  sequence: "In Him they have redemption through His blood and the forgiveness of sins according to the riches of His grace; that grace is made to abound toward them in all wisdom and prudence; He has made known the mystery of His will according to His good pleasure which He purposed in Himself; in the dispensation of the fullness of the times He might gather together in one all things in Christ, both in heaven and on earth, in Him; in Him they have also obtained an inheritance, being predestined according to the purpose of Him who works all things according to the counsel of His will; those who first trusted in Christ should be to the praise of His glory; the addressees also trusted after they heard the word of truth, the gospel of their salvation, and having believed were sealed with the Holy Spirit of promise; that Spirit is the guarantee of the inheritance until the redemption of the purchased possession, to the praise of His glory; after hearing of their faith in the Lord Jesus and love for all the saints, the speaker does not cease to give thanks and makes mention of them in his prayers; he asks that the God of our Lord Jesus Christ, the Father of glory, may give them the spirit of wisdom and revelation in the knowledge of Him"
  norms: "Redemption is through His blood and according to the riches of His grace; His will follows His good pleasure purposed in Himself; He works all things according to the counsel of His will; those who first trusted in Christ should be to the praise of His glory; sealing follows hearing the word of truth and believing; the Spirit guarantees the inheritance until the redemption of the purchased possession; thanksgiving answers their faith in the Lord Jesus and love for all the saints"
  ending: "The span closes with an unanswered prayer that they be given the spirit of wisdom and revelation in the knowledge of Him; it does not show that gift arriving, and it leaves the redemption of the purchased possession still future"
moves:
  - id: M1
    description: "grant redemption through His blood and forgiveness of sins according to the riches of His grace, made to abound in wisdom and prudence"
    operator: bound-contain
    roles:
      formBearer: "we who have redemption in Him"
      formServer: "He who made grace abound toward us"
      formDissolver: "none named"
      law: "redemption through His blood according to the riches of His grace"
    discriminators:
      telos: "redemption through His blood and the forgiveness of sins according to the riches of His grace"
      boundedness: "In Him; according to the riches of His grace; blood is named as means, not as a vessel shown holding at the close"
      trajectory: "undecided"
      reference: "participation: they have redemption in Him while He, His blood, and the forgiven remain distinct"
    witness: "EPH.1:7-EPH.1:8"
  - id: M2
    description: "make known the mystery of His will so as to gather together in one all things in Christ, both in heaven and on earth"
    operator: bound-contain
    roles:
      formBearer: "all things in heaven and on earth"
      formServer: "He who purposed the gathering in Himself"
      formDissolver: "none named"
      law: "the mystery of His will; His good pleasure which He purposed in Himself"
    discriminators:
      telos: "that in the dispensation of the fullness of the times He might gather together in one all things in Christ"
      boundedness: "the dispensation of the fullness of the times; in Christ / in Him; the gathering is purposed, not shown complete"
      trajectory: "undecided"
      reference: "participation: things in heaven and on earth remain distinct while gathered in one in Christ"
    witness: "EPH.1:9-EPH.1:10"
  - id: M3
    description: "grant an inheritance in Him to those predestined who first trusted in Christ, to the praise of His glory"
    operator: bound-contain
    roles:
      formBearer: "we who first trusted in Christ"
      formServer: "Him who works all things according to the counsel of His will"
      formDissolver: "none named"
      law: "the purpose of Him who works all things according to the counsel of His will"
    discriminators:
      telos: "that we who first trusted in Christ should be to the praise of His glory"
      boundedness: "In Him; predestined according to His purpose and the counsel of His will"
      trajectory: "undecided"
      reference: "participation: those who trusted in Christ are to the praise of His glory without replacing Him"
    witness: "EPH.1:11-EPH.1:12"
  - id: M4
    description: "seal the believing hearers with the Holy Spirit of promise as guarantee until the redemption of the purchased possession"
    operator: bound-contain
    roles:
      formBearer: "you who heard, believed, and were sealed; the purchased possession"
      formServer: "the Holy Spirit of promise"
      formDissolver: "none named"
      law: "the word of truth, the gospel of your salvation; the promise until the redemption of the purchased possession"
    discriminators:
      telos: "guarantee of the inheritance until the redemption of the purchased possession, to the praise of His glory"
      boundedness: "sealed with the Holy Spirit of promise until the redemption of the purchased possession; the seal still holds at the span's close"
      trajectory: "undecided"
      reference: "participation: the Spirit is guarantee of the inheritance, distinct from the inheritance it guarantees"
    witness: "EPH.1:13-EPH.1:14"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The closing thanksgiving and petition for a spirit of wisdom remain unanswered and do not enact a command, crossing, test, or descent in this span."
  counterevidence: "The blessing keeps naming location in Him, a future gathering, and a present seal while omitting any enacted descent, transgression, test, inversion, or parody."
  failedScalePort: "The future gathering of things in heaven and on earth does not display the same relation as the present seal of the hearers, because one is an uncompleted purpose and the other is a mark already given."
  falsify: "A showing that the gathering was already complete, or that the seal failed before the purchased possession was redeemed, would revise this reading."
confidenceLedger:
  - id: c1
    claim: "In Him we have redemption through His blood, the forgiveness of sins, according to the riches of His grace."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:7'}]
    inference: null
  - id: c2
    claim: "He made that grace abound toward us in all wisdom and prudence."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:8'}]
    inference: null
  - id: c3
    claim: "He made known the mystery of His will according to His good pleasure which He purposed in Himself."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:9'}]
    inference: null
  - id: c4
    claim: "In the dispensation of the fullness of the times He might gather together in one all things in Christ, both which are in heaven and which are on earth."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:10'}]
    inference: null
  - id: c5
    claim: "In Him they have obtained an inheritance, being predestined according to the purpose of Him who works all things according to the counsel of His will."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:11'}]
    inference: null
  - id: c6
    claim: "Those who first trusted in Christ should be to the praise of His glory."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:12'}]
    inference: null
  - id: c7
    claim: "After they heard the word of truth, the gospel of their salvation, and believed, they were sealed with the Holy Spirit of promise."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:13'}]
    inference: null
  - id: c8
    claim: "The Holy Spirit of promise is the guarantee of the inheritance until the redemption of the purchased possession, to the praise of His glory."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:14'}]
    inference: null
  - id: c9
    claim: "After hearing of their faith in the Lord Jesus and their love for all the saints, the speaker does not cease to give thanks, making mention of them in his prayers."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:15'}, {grade: OSB, ref: 'EPH.1:16'}]
    inference: null
  - id: c10
    claim: "He asks that the God of our Lord Jesus Christ, the Father of glory, may give them the spirit of wisdom and revelation in the knowledge of Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.1:17'}]
    inference: null
textDefects:
  - ref: EPH.1:10
    kind: mash
    note: "hyphen glues a clause boundary in 'earth-in Him'"
projection:
  status: approved
  note: "In Him we have redemption through His blood, the forgiveness of sins, according to the riches of His grace (Ephesians 1:7). He made that grace abound toward us in all wisdom and prudence (Ephesians 1:8). He made known the mystery of His will according to His good pleasure which He purposed in Himself (Ephesians 1:9). In the dispensation of the fullness of the times He might gather together in one all things in Christ, both which are in heaven and which are on earth (Ephesians 1:10). Those who first trusted in Christ should be to the praise of His glory (Ephesians 1:12)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# Ephesians 1:7–17 — Symbolic Lens

**Span:** EPH.1:7–EPH.1:17  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistle blessing of redemption and inheritance that turns to thanksgiving and a petition for knowledge

**Actors and stated stakes:** He / God / the Father of glory / the God of our Lord Jesus Christ; Christ / Him / the Lord Jesus; we who first trusted; you who heard and believed; the Holy Spirit of promise; I the speaker; all the saints

**Narrative or argumentative sequence:**

1. In Him they have redemption through His blood and the forgiveness of sins according to the riches of His grace.
2. that grace is made to abound toward them in all wisdom and prudence.
3. He has made known the mystery of His will according to His good pleasure which He purposed in Himself.
4. in the dispensation of the fullness of the times He might gather together in one all things in Christ, both in heaven and on earth, in Him.
5. in Him they have also obtained an inheritance, being predestined according to the purpose of Him who works all things according to the counsel of His will.
6. those who first trusted in Christ should be to the praise of His glory.
7. the addressees also trusted after they heard the word of truth, the gospel of their salvation, and having believed were sealed with the Holy Spirit of promise.
8. that Spirit is the guarantee of the inheritance until the redemption of the purchased possession, to the praise of His glory.
9. after hearing of their faith in the Lord Jesus and love for all the saints, the speaker does not cease to give thanks and makes mention of them in his prayers.
10. he asks that the God of our Lord Jesus Christ, the Father of glory, may give them the spirit of wisdom and revelation in the knowledge of Him.

**Explicit norms and causes:** Redemption is through His blood and according to the riches of His grace; His will follows His good pleasure purposed in Himself; He works all things according to the counsel of His will; those who first trusted in Christ should be to the praise of His glory; sealing follows hearing the word of truth and believing; the Spirit guarantees the inheritance until the redemption of the purchased possession; thanksgiving answers their faith in the Lord Jesus and love for all the saints

**Ending or unresolved state:** The span closes with an unanswered prayer that they be given the spirit of wisdom and revelation in the knowledge of Him; it does not show that gift arriving, and it leaves the redemption of the purchased possession still future

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| grant redemption through His blood and forgiveness of sins according to the riches of His grace, made to abound in wisdom and prudence | bound / contain; law = redemption through His blood according to the riches of His grace | telos: redemption through His blood and the forgiveness of sins according to the riches of His grace; boundedness: In Him; according to the riches of His grace; blood is named as means, not as a vessel shown holding at the close; trajectory: undecided; reference: participation: they have redemption in Him while He, His blood, and the forgiven remain distinct | EPH.1:7-EPH.1:8 |
| make known the mystery of His will so as to gather together in one all things in Christ, both in heaven and on earth | bound / contain; law = the mystery of His will; His good pleasure which He purposed in Himself | telos: that in the dispensation of the fullness of the times He might gather together in one all things in Christ; boundedness: the dispensation of the fullness of the times; in Christ / in Him; the gathering is purposed, not shown complete; trajectory: undecided; reference: participation: things in heaven and on earth remain distinct while gathered in one in Christ | EPH.1:9-EPH.1:10 |
| grant an inheritance in Him to those predestined who first trusted in Christ, to the praise of His glory | bound / contain; law = the purpose of Him who works all things according to the counsel of His will | telos: that we who first trusted in Christ should be to the praise of His glory; boundedness: In Him; predestined according to His purpose and the counsel of His will; trajectory: undecided; reference: participation: those who trusted in Christ are to the praise of His glory without replacing Him | EPH.1:11-EPH.1:12 |
| seal the believing hearers with the Holy Spirit of promise as guarantee until the redemption of the purchased possession | bound / contain; law = the word of truth, the gospel of your salvation; the promise until the redemption of the purchased possession | telos: guarantee of the inheritance until the redemption of the purchased possession, to the praise of His glory; boundedness: sealed with the Holy Spirit of promise until the redemption of the purchased possession; the seal still holds at the span's close; trajectory: undecided; reference: participation: the Spirit is guarantee of the inheritance, distinct from the inheritance it guarantees | EPH.1:13-EPH.1:14 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The closing thanksgiving and petition for a spirit of wisdom remain unanswered and do not enact a command, crossing, test, or descent in this span.
- **Counterevidence or residue:** The blessing keeps naming location in Him, a future gathering, and a present seal while omitting any enacted descent, transgression, test, inversion, or parody.
- **Failed scale port:** The future gathering of things in heaven and on earth does not display the same relation as the present seal of the hearers, because one is an uncompleted purpose and the other is a mark already given.
- **What would falsify or revise the reading:** A showing that the gathering was already complete, or that the seal failed before the purchased possession was redeemed, would revise this reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| In Him we have redemption through His blood, the forgiveness of sins, according to the riches of His grace. | attested | EPH.1:7 | Direct |
| He made that grace abound toward us in all wisdom and prudence. | attested | EPH.1:8 | Direct |
| He made known the mystery of His will according to His good pleasure which He purposed in Himself. | attested | EPH.1:9 | Direct |
| In the dispensation of the fullness of the times He might gather together in one all things in Christ, both which are in heaven and which are on earth. | attested | EPH.1:10 | Direct |
| In Him they have obtained an inheritance, being predestined according to the purpose of Him who works all things according to the counsel of His will. | attested | EPH.1:11 | Direct |
| Those who first trusted in Christ should be to the praise of His glory. | attested | EPH.1:12 | Direct |
| After they heard the word of truth, the gospel of their salvation, and believed, they were sealed with the Holy Spirit of promise. | attested | EPH.1:13 | Direct |
| The Holy Spirit of promise is the guarantee of the inheritance until the redemption of the purchased possession, to the praise of His glory. | attested | EPH.1:14 | Direct |
| After hearing of their faith in the Lord Jesus and their love for all the saints, the speaker does not cease to give thanks, making mention of them in his prayers. | attested | EPH.1:15, EPH.1:16 | Direct |
| He asks that the God of our Lord Jesus Christ, the Father of glory, may give them the spirit of wisdom and revelation in the knowledge of Him. | attested | EPH.1:17 | Direct |
