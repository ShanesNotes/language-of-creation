---
schemaId: loc.lens-readout.v1
pericopeId: 2CO.2:14-2CO.3:3
citation: "2 Corinthians 2:14–3:3"
bookCode: 2CO
chapterIds: [2CO.2, 2CO.3]
historicalArc:
  genre: "Epistle thanksgiving and ministry defense: how the speakers handle the word of God and what commends them to the addressees"
  actors: "God, Christ, the speaking we, those being saved, those perishing, so many who peddle the word of God, some others who use letters of commendation, the addressed you, the Spirit of the living God"
  sequence: "God is thanked as the one who always leads us in triumph in Christ and who through us diffuses the fragrance of His knowledge in every place; the speakers are to God the fragrance of Christ among those being saved and those perishing; to one they are the aroma of death leading to death and to the other the aroma of life leading to life; they ask who is sufficient for these things; they deny peddling the word of God and say they speak as of sincerity, as from God, in the sight of God in Christ; they ask whether they begin again to commend themselves or need epistles of commendation to the addressees or letters of commendation from them; they say the addressees are their epistle written in their hearts, known and read by all men; they say the addressees are clearly an epistle of Christ, ministered by them, written not with ink but by the Spirit of the living God, not on tablets of stone but on tablets of flesh, that is, of the heart"
  norms: "Do not peddle the word of God; speak as of sincerity, as from God, in the sight of God in Christ; some others use letters of commendation; the epistle of Christ is written by the Spirit of the living God, not with ink, on tablets of flesh of the heart, not on tablets of stone"
  ending: "The span closes by identifying the addressees as an epistle of Christ on tablets of flesh of the heart; it does not answer who is sufficient, show the peddlers at work, deliver any ink letter, or show all men reading"
moves:
  - id: M1
    description: "lead the speakers in triumph in Christ and diffuse through them a fragrance that leads to death or to life; ask who is sufficient"
    operator: test
    roles:
      formBearer: "the speakers as the fragrance of Christ"
      formServer: "God who leads in triumph and diffuses the fragrance"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "thanks for always leading in triumph and diffusing His knowledge; the aroma leads some to death and others to life"
      boundedness: "led in Christ and channeled through us, yet diffused in every place; overall undecided"
      trajectory: "undecided"
      reference: "participation: they are the fragrance of Christ to God, not Christ himself"
    witness: "2CO.2:14-2CO.2:16"
  - id: M2
    description: "refuse to peddle the word of God and speak from sincerity in the sight of God in Christ"
    operator: bound-contain
    roles:
      formBearer: "the word of God"
      formServer: "the speakers who speak as from God"
      formDissolver: "none named"
      law: "not peddling the word of God; speak as of sincerity, as from God, in the sight of God in Christ"
    discriminators:
      telos: "keep the word from being peddled and speak from sincerity as from God"
      boundedness: "in the sight of God in Christ"
      trajectory: "undecided"
      reference: "participation: they speak as from God in Christ, not as a self-grounding source"
    witness: "2CO.2:17"
  - id: M3
    description: "refuse commendation letters and identify the addressees as Christ's epistle written by the Spirit on hearts of flesh"
    operator: bound-contain
    roles:
      formBearer: "the addressees as an epistle of Christ"
      formServer: "the Spirit of the living God as writer; the speakers as ministers"
      formDissolver: "none named"
      law: "written by the Spirit of the living God, not with ink; on tablets of flesh of the heart, not on tablets of stone"
    discriminators:
      telos: "the addressees themselves commend the speakers as an epistle known and read by all men"
      boundedness: "written in our hearts and on tablets of flesh of the heart, which still hold the writing at the close"
      trajectory: "undecided"
      reference: "participation: epistle of Christ, ministered by us, written by the Spirit; you are that epistle"
    witness: "2CO.3:1-2CO.3:3"
philology:
  - term: "tablets of flesh, that is, of the heart"
    rootFamily: "in-text English gloss only; source roots not checked"
    grammaticalWork: "identifies the flesh tablets with the heart as the writing surface"
    translationGap: "verification stops at the stored English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not narrate a journey, captivity, or return, and it does not show the peddlers at work or all men reading the heart-epistle."
  counterevidence: "The same fragrance is the aroma of death leading to death as well as the aroma of life leading to life, and the epistle is written in our hearts in 3:2 while 3:3 writes it on tablets of flesh of the heart, so one telos and one vessel do not cover the span."
  failedScalePort: "The stone-and-flesh tablet pair does not appear at a second narrative scale in these verses, so no scale port is claimed."
  falsify: "A sentence that answered who is sufficient, showed a return from death, or equated the human epistle with Christ without remainder would revise the open question and the participation reading."
confidenceLedger:
  - id: c1
    claim: "God always leads us in triumph in Christ and through us diffuses the fragrance of His knowledge in every place."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:14'}]
    inference: null
  - id: c2
    claim: "We are to God the fragrance of Christ among those who are being saved and among those who are perishing."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:15'}]
    inference: null
  - id: c3
    claim: "To the one we are the aroma of death leading to death, and to the other the aroma of life leading to life."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:16'}]
    inference: null
  - id: c4
    claim: "The speakers ask who is sufficient for these things."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:16'}]
    inference: null
  - id: c5
    claim: "The speakers are not, as so many, peddling the word of God, but speak as of sincerity, as from God, in the sight of God in Christ."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.2:17'}]
    inference: null
  - id: c6
    claim: "The speakers ask whether they begin again to commend themselves or need epistles of commendation to the addressees or letters of commendation from them."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:1'}]
    inference: null
  - id: c7
    claim: "The addressees are the speakers' epistle written in their hearts, known and read by all men."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:2'}]
    inference: null
  - id: c8
    claim: "The addressees are an epistle of Christ, ministered by the speakers, written not with ink but by the Spirit of the living God, not on tablets of stone but on tablets of flesh, that is, of the heart."
    rating: attested
    evidence: [{grade: OSB, ref: '2CO.3:3'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "God always leads us in triumph in Christ and through us diffuses the fragrance of His knowledge in every place (2 Corinthians 2:14). We are to God the fragrance of Christ among those who are being saved and among those who are perishing (2 Corinthians 2:15). To the one we are the aroma of death leading to death, and to the other the aroma of life leading to life (2 Corinthians 2:16). The speakers ask who is sufficient for these things (2 Corinthians 2:16). The addressees are the speakers' epistle written in their hearts, known and read by all men (2 Corinthians 3:2)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# 2 Corinthians 2:14–3:3 — Symbolic Lens

**Span:** 2CO.2:14–2CO.3:3  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistle thanksgiving and ministry defense: how the speakers handle the word of God and what commends them to the addressees

**Actors and stated stakes:** God, Christ, the speaking we, those being saved, those perishing, so many who peddle the word of God, some others who use letters of commendation, the addressed you, the Spirit of the living God

**Narrative or argumentative sequence:**

1. God is thanked as the one who always leads us in triumph in Christ and who through us diffuses the fragrance of His knowledge in every place.
2. the speakers are to God the fragrance of Christ among those being saved and those perishing.
3. to one they are the aroma of death leading to death and to the other the aroma of life leading to life.
4. they ask who is sufficient for these things.
5. they deny peddling the word of God and say they speak as of sincerity, as from God, in the sight of God in Christ.
6. they ask whether they begin again to commend themselves or need epistles of commendation to the addressees or letters of commendation from them.
7. they say the addressees are their epistle written in their hearts, known and read by all men.
8. they say the addressees are clearly an epistle of Christ, ministered by them, written not with ink but by the Spirit of the living God, not on tablets of stone but on tablets of flesh, that is, of the heart.

**Explicit norms and causes:** Do not peddle the word of God; speak as of sincerity, as from God, in the sight of God in Christ; some others use letters of commendation; the epistle of Christ is written by the Spirit of the living God, not with ink, on tablets of flesh of the heart, not on tablets of stone

**Ending or unresolved state:** The span closes by identifying the addressees as an epistle of Christ on tablets of flesh of the heart; it does not answer who is sufficient, show the peddlers at work, deliver any ink letter, or show all men reading

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| lead the speakers in triumph in Christ and diffuse through them a fragrance that leads to death or to life; ask who is sufficient | test; law = none named | telos: thanks for always leading in triumph and diffusing His knowledge; the aroma leads some to death and others to life; boundedness: led in Christ and channeled through us, yet diffused in every place; overall undecided; trajectory: undecided; reference: participation: they are the fragrance of Christ to God, not Christ himself | 2CO.2:14-2CO.2:16 |
| refuse to peddle the word of God and speak from sincerity in the sight of God in Christ | bound / contain; law = not peddling the word of God; speak as of sincerity, as from God, in the sight of God in Christ | telos: keep the word from being peddled and speak from sincerity as from God; boundedness: in the sight of God in Christ; trajectory: undecided; reference: participation: they speak as from God in Christ, not as a self-grounding source | 2CO.2:17 |
| refuse commendation letters and identify the addressees as Christ's epistle written by the Spirit on hearts of flesh | bound / contain; law = written by the Spirit of the living God, not with ink; on tablets of flesh of the heart, not on tablets of stone | telos: the addressees themselves commend the speakers as an epistle known and read by all men; boundedness: written in our hearts and on tablets of flesh of the heart, which still hold the writing at the close; trajectory: undecided; reference: participation: epistle of Christ, ministered by us, written by the Spirit; you are that epistle | 2CO.3:1-2CO.3:3 |

## Philology notes

- **Term or formula:** tablets of flesh, that is, of the heart.
- **Root-family or textual relation:** in-text English gloss only; source roots not checked.
- **Grammatical work performed:** identifies the flesh tablets with the heart as the writing surface.
- **Translation gap and verification status:** verification stops at the stored English; attested.


## Resistance log

- **Unexpressed detail or register:** The span does not narrate a journey, captivity, or return, and it does not show the peddlers at work or all men reading the heart-epistle.
- **Counterevidence or residue:** The same fragrance is the aroma of death leading to death as well as the aroma of life leading to life, and the epistle is written in our hearts in 3:2 while 3:3 writes it on tablets of flesh of the heart, so one telos and one vessel do not cover the span.
- **Failed scale port:** The stone-and-flesh tablet pair does not appear at a second narrative scale in these verses, so no scale port is claimed.
- **What would falsify or revise the reading:** A sentence that answered who is sufficient, showed a return from death, or equated the human epistle with Christ without remainder would revise the open question and the participation reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| God always leads us in triumph in Christ and through us diffuses the fragrance of His knowledge in every place. | attested | 2CO.2:14 | Direct |
| We are to God the fragrance of Christ among those who are being saved and among those who are perishing. | attested | 2CO.2:15 | Direct |
| To the one we are the aroma of death leading to death, and to the other the aroma of life leading to life. | attested | 2CO.2:16 | Direct |
| The speakers ask who is sufficient for these things. | attested | 2CO.2:16 | Direct |
| The speakers are not, as so many, peddling the word of God, but speak as of sincerity, as from God, in the sight of God in Christ. | attested | 2CO.2:17 | Direct |
| The speakers ask whether they begin again to commend themselves or need epistles of commendation to the addressees or letters of commendation from them. | attested | 2CO.3:1 | Direct |
| The addressees are the speakers' epistle written in their hearts, known and read by all men. | attested | 2CO.3:2 | Direct |
| The addressees are an epistle of Christ, ministered by the speakers, written not with ink but by the Spirit of the living God, not on tablets of stone but on tablets of flesh, that is, of the heart. | attested | 2CO.3:3 | Direct |
