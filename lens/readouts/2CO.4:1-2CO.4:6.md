---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.4:1-2CO.4:6
citation: "2 Corinthians 4:1–6"
bookCode: 2CO
chapterIds: [2CO.4]
historicalArc:
  genre: "apostolic epistle paragraph on how the speakers hold their ministry and why some do not receive their gospel"
  actors: "we (speakers), God, every man's conscience, those who are perishing and do not believe, the god of this age, Christ Jesus the Lord, you (addressees)"
  sequence: "the speakers have this ministry and have received mercy, and so they do not lose heart; they have renounced the hidden things of shame, refusing craftiness and deceitful handling of the word of God; by making the truth plain they commend themselves to every man's conscience in the sight of God; they allow that if their gospel is veiled, it is veiled to those who are perishing; the god of this age has blinded the minds of those who do not believe, lest the light of the gospel of the glory of Christ should shine on them; Christ is named the image of God; the speakers do not preach themselves but Christ Jesus the Lord, and themselves the hearers' bondservants for Jesus' sake; the God who commanded light to shine out of darkness has shone in their hearts to give the light of the knowledge of the glory of God in the face of Jesus Christ"
  norms: "do not lose heart, because they have this ministry as they have received mercy; renounce the hidden things of shame; do not walk in craftiness; do not handle the word of God deceitfully; manifest the truth and commend oneself to every man's conscience in the sight of God; do not preach ourselves; preach Christ Jesus the Lord; be the hearers' bondservants for Jesus' sake"
  ending: "the span closes with God having shone in the speakers' hearts to give the light of the knowledge of God's glory in Jesus Christ's face; it does not show the perishing receiving that light, the blinding undone, or the addressees' reply"
moves:
  - id: M1
    description: "refuse to lose heart and renounce hidden shameful practice, commending themselves by making the truth plain to every conscience before God"
    operator: bound-contain
    roles:
      formBearer: "this ministry / the word of God"
      formServer: "we (speakers)"
      formDissolver: "none named"
      law: "do not handle the word of God deceitfully; manifestation of the truth in the sight of God"
    discriminators:
      telos: "keep this ministry without losing heart, by open truth rather than hidden shame or deceit"
      boundedness: "this ministry received with mercy; conducted in the sight of God toward every man's conscience"
      trajectory: "undecided"
      reference: "participation: they handle the word of God rather than substituting craftiness for it"
    witness: "2CO.4:1-2CO.4:2"
  - id: M2
    description: "concede that the gospel is veiled to those who are perishing, whose minds the god of this age has blinded so the gospel-light of Christ's glory does not shine on them"
    operator: bound-contain
    roles:
      formBearer: "our gospel / the light of the gospel of the glory of Christ"
      formServer: "none named"
      formDissolver: "the god of this age"
      law: "the light of the gospel of the glory of Christ, who is the image of God, is what the blinding prevents from shining"
    discriminators:
      telos: "keep that light from shining on those who do not believe"
      boundedness: "the veil is limited to those who are perishing / who do not believe"
      trajectory: "ray"
      reference: "participation: Christ is named the image of God; the god of this age is not named as that image"
    witness: "2CO.4:3-2CO.4:4"
  - id: M3
    description: "refuse to preach themselves; preach Christ Jesus the Lord and name themselves the hearers' bondservants for Jesus' sake"
    operator: bound-contain
    roles:
      formBearer: "Christ Jesus the Lord"
      formServer: "we (bondservants for Jesus' sake)"
      formDissolver: "none named"
      law: "do not preach ourselves; preach Christ Jesus the Lord; ourselves bondservants for Jesus' sake"
    discriminators:
      telos: "put Christ Jesus the Lord as the preached and the speakers as servants for Jesus' sake"
      boundedness: "office of bondservant; for Jesus' sake"
      trajectory: "undecided"
      reference: "participation: they distinguish themselves from the Lord they preach"
    witness: "2CO.4:5"
  - id: M4
    description: "shine in the speakers' hearts to give the light of the knowledge of God's glory in Jesus Christ's face, as the God who commanded light to shine out of darkness"
    operator: bound-contain
    roles:
      formBearer: "the light of the knowledge of the glory of God"
      formServer: "God"
      formDissolver: "none named"
      law: "God commanded light to shine out of darkness; that knowledge-light is given in the face of Jesus Christ"
    discriminators:
      telos: "give the light of the knowledge of the glory of God in the face of Jesus Christ"
      boundedness: "in our hearts; in the face of Jesus Christ"
      trajectory: "undecided"
      reference: "participation: the glory of God is known in the face of Jesus Christ, not as the speakers themselves"
    witness: "2CO.4:6"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not identify what this ministry was before the therefore, how the mercy was received, or what the hidden things of shame contained."
  counterevidence: "The speakers commend themselves to every conscience even while they refuse to preach themselves, so self-presentation and self-preaching are not the same act here."
  failedScalePort: "Calling God the one who commanded light to shine out of darkness and saying he has shone in our hearts shares light-language without restaging darkness or that command at heart-scale."
  falsify: "The reading would have to change if the speakers were shown as the veilers, if the god of this age were identified with the God who shines, or if the perishing received the light in this span."
confidenceLedger:
  - id: c1
    claim: "Since they have this ministry as they have received mercy, the speakers do not lose heart."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.4:1'}]
    inference: null
  - id: c2
    claim: "They have renounced the hidden things of shame, not walking in craftiness nor handling the word of God deceitfully, but by manifestation of the truth commending themselves to every man's conscience in the sight of God."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.4:2'}]
    inference: null
  - id: c3
    claim: "If their gospel is veiled, it is veiled to those who are perishing."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.4:3'}]
    inference: null
  - id: c4
    claim: "The god of this age has blinded the minds of those who do not believe, lest the light of the gospel of the glory of Christ should shine on them."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.4:4'}]
    inference: null
  - id: c5
    claim: "Christ is the image of God."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.4:4'}]
    inference: null
  - id: c6
    claim: "They do not preach themselves, but Christ Jesus the Lord, and themselves the addressees' bondservants for Jesus' sake."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.4:5'}]
    inference: null
  - id: c7
    claim: "The God who commanded light to shine out of darkness has shone in their hearts to give the light of the knowledge of the glory of God in the face of Jesus Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.4:6'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Since they have this ministry as they have received mercy, the speakers do not lose heart (2 Corinthians 4:1). They have renounced the hidden things of shame, not walking in craftiness nor handling the word of God deceitfully, but by manifestation of the truth commending themselves to every man's conscience in the sight of God (2 Corinthians 4:2). If their gospel is veiled, it is veiled to those who are perishing (2 Corinthians 4:3). Christ is the image of God (2 Corinthians 4:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 4:1–6 — Symbolic Lens

**Span:** 2CO.4:1–2CO.4:6  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** apostolic epistle paragraph on how the speakers hold their ministry and why some do not receive their gospel

**Actors and stated stakes:** we (speakers), God, every man's conscience, those who are perishing and do not believe, the god of this age, Christ Jesus the Lord, you (addressees)

**Narrative or argumentative sequence:**

1. the speakers have this ministry and have received mercy, and so they do not lose heart.
2. they have renounced the hidden things of shame, refusing craftiness and deceitful handling of the word of God.
3. by making the truth plain they commend themselves to every man's conscience in the sight of God.
4. they allow that if their gospel is veiled, it is veiled to those who are perishing.
5. the god of this age has blinded the minds of those who do not believe, lest the light of the gospel of the glory of Christ should shine on them.
6. Christ is named the image of God.
7. the speakers do not preach themselves but Christ Jesus the Lord, and themselves the hearers' bondservants for Jesus' sake.
8. the God who commanded light to shine out of darkness has shone in their hearts to give the light of the knowledge of the glory of God in the face of Jesus Christ.

**Explicit norms and causes:** do not lose heart, because they have this ministry as they have received mercy; renounce the hidden things of shame; do not walk in craftiness; do not handle the word of God deceitfully; manifest the truth and commend oneself to every man's conscience in the sight of God; do not preach ourselves; preach Christ Jesus the Lord; be the hearers' bondservants for Jesus' sake

**Ending or unresolved state:** the span closes with God having shone in the speakers' hearts to give the light of the knowledge of God's glory in Jesus Christ's face; it does not show the perishing receiving that light, the blinding undone, or the addressees' reply

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| refuse to lose heart and renounce hidden shameful practice, commending themselves by making the truth plain to every conscience before God | bound / contain; law = do not handle the word of God deceitfully; manifestation of the truth in the sight of God | telos: keep this ministry without losing heart, by open truth rather than hidden shame or deceit; boundedness: this ministry received with mercy; conducted in the sight of God toward every man's conscience; trajectory: undecided; reference: participation: they handle the word of God rather than substituting craftiness for it | 2CO.4:1-2CO.4:2 |
| concede that the gospel is veiled to those who are perishing, whose minds the god of this age has blinded so the gospel-light of Christ's glory does not shine on them | bound / contain; law = the light of the gospel of the glory of Christ, who is the image of God, is what the blinding prevents from shining | telos: keep that light from shining on those who do not believe; boundedness: the veil is limited to those who are perishing / who do not believe; trajectory: ray; reference: participation: Christ is named the image of God; the god of this age is not named as that image | 2CO.4:3-2CO.4:4 |
| refuse to preach themselves; preach Christ Jesus the Lord and name themselves the hearers' bondservants for Jesus' sake | bound / contain; law = do not preach ourselves; preach Christ Jesus the Lord; ourselves bondservants for Jesus' sake | telos: put Christ Jesus the Lord as the preached and the speakers as servants for Jesus' sake; boundedness: office of bondservant; for Jesus' sake; trajectory: undecided; reference: participation: they distinguish themselves from the Lord they preach | 2CO.4:5 |
| shine in the speakers' hearts to give the light of the knowledge of God's glory in Jesus Christ's face, as the God who commanded light to shine out of darkness | bound / contain; law = God commanded light to shine out of darkness; that knowledge-light is given in the face of Jesus Christ | telos: give the light of the knowledge of the glory of God in the face of Jesus Christ; boundedness: in our hearts; in the face of Jesus Christ; trajectory: undecided; reference: participation: the glory of God is known in the face of Jesus Christ, not as the speakers themselves | 2CO.4:6 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not identify what this ministry was before the therefore, how the mercy was received, or what the hidden things of shame contained.
- **Counterevidence or residue:** The speakers commend themselves to every conscience even while they refuse to preach themselves, so self-presentation and self-preaching are not the same act here.
- **Failed scale port:** Calling God the one who commanded light to shine out of darkness and saying he has shone in our hearts shares light-language without restaging darkness or that command at heart-scale.
- **What would falsify or revise the reading:** The reading would have to change if the speakers were shown as the veilers, if the god of this age were identified with the God who shines, or if the perishing received the light in this span.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Since they have this ministry as they have received mercy, the speakers do not lose heart. | attested | 2CO.4:1 | Direct |
| They have renounced the hidden things of shame, not walking in craftiness nor handling the word of God deceitfully, but by manifestation of the truth commending themselves to every man's conscience in the sight of God. | attested | 2CO.4:2 | Direct |
| If their gospel is veiled, it is veiled to those who are perishing. | attested | 2CO.4:3 | Direct |
| The god of this age has blinded the minds of those who do not believe, lest the light of the gospel of the glory of Christ should shine on them. | attested | 2CO.4:4 | Direct |
| Christ is the image of God. | attested | 2CO.4:4 | Direct |
| They do not preach themselves, but Christ Jesus the Lord, and themselves the addressees' bondservants for Jesus' sake. | attested | 2CO.4:5 | Direct |
| The God who commanded light to shine out of darkness has shone in their hearts to give the light of the knowledge of the glory of God in the face of Jesus Christ. | attested | 2CO.4:6 | Direct |
