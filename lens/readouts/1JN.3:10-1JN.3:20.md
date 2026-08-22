---
schemaId: loc.lens-readout.v1
pericopeId: 1JN.3:10-1JN.3:20
citation: "1 John 3:10–20"
bookCode: 1JN
chapterIds: [1JN.3]
historicalArc:
  genre: "Epistle exhortation distinguishing children of God from children of the devil by righteousness and brother-love, with Cain as a negative example"
  actors: "children of God, children of the devil, the addressees (brethren and little children), Cain, Cain's brother, the world, He who laid down His life, whoever has this world's goods, the brother in need, our heart, God"
  sequence: "the children of God and the children of the devil are made manifest: whoever does not practice righteousness is not of God, nor is he who does not love his brother; the message heard from the beginning is that they should love one another; Cain, who was of the wicked one, murdered his brother because his works were evil and his brother's righteous; the brethren are told not to marvel if the world hates them; they know they have passed from death to life because they love the brethren, while the one who does not love his brother abides in death; whoever hates his brother is a murderer, and no murderer has eternal life abiding in him; they know love because He laid down His life for them, and they also ought to lay down their lives for the brethren; whoever has this world's goods, sees his brother in need, and shuts up his heart from him is asked how the love of God abides in him; they are told not to love in word or in tongue but in deed and in truth; by this they know they are of the truth and shall assure their hearts before Him; if the heart condemns them, God is greater than the heart and knows all things"
  norms: "practice righteousness; love the brother; the message from the beginning that they should love one another, not as Cain; do not marvel if the world hates you; ought to lay down lives for the brethren; love in deed and in truth, not in word or in tongue"
  ending: "the span closes with God greater than a condemning heart and knowing all things; it does not show a particular heart being assured, nor any present scene of murder, gift, or death"
moves:
  - id: M1
    description: "Manifest the children of God and the children of the devil by whether they practice righteousness and love the brother"
    operator: test
    roles:
      formBearer: "being of God, whose children are being manifested"
      formServer: "none named"
      formDissolver: "none named"
      law: "practice righteousness and love the brother; the beginning-message to love one another"
    discriminators:
      telos: "make the children of God and the children of the devil manifest; whoever does not practice righteousness is not of God"
      boundedness: "the beginning-message that they should love one another, and the criterion of practicing righteousness and loving the brother"
      trajectory: "undecided"
      reference: "participation"
    witness: "1JN.3:10-1JN.3:11"
  - id: M2
    description: "Set Cain, who was of the wicked one and murdered his brother, as the pattern not to love by, and tell the brethren not to marvel if the world hates them"
    operator: transgress
    roles:
      formBearer: "Cain's brother, whose works were righteous"
      formServer: "none named"
      formDissolver: "Cain, who was of the wicked one; the world that hates the brethren"
      law: "love one another, not as Cain; do not murder the brother"
    discriminators:
      telos: "Cain murdered his brother because his works were evil and his brother's righteous"
      boundedness: "Cain was of the wicked one; the murder crosses the command to love one another"
      trajectory: "ray"
      reference: "participation"
    witness: "1JN.3:12-1JN.3:13"
  - id: M3
    description: "Declare passage from death to life on the ground of loving the brethren, and identify brother-hatred as murder without eternal life"
    operator: descend-return
    roles:
      formBearer: "those who have passed from death to life"
      formServer: "those who love the brethren"
      formDissolver: "he who does not love his brother; whoever hates his brother"
      law: "love the brethren; no murderer has eternal life abiding in him"
    discriminators:
      telos: "they know they have passed from death to life because they love the brethren; the one who does not love abides in death"
      boundedness: "the person abides in death, or eternal life abides in the person"
      trajectory: "loop"
      reference: "participation"
    witness: "1JN.3:14-1JN.3:15"
  - id: M4
    description: "Identify love by His laying down His life, require the same for the brethren, and refuse a shut heart and love in word or tongue only"
    operator: descend-return
    roles:
      formBearer: "the brethren, and the brother in need"
      formServer: "He who laid down His life; those who love in deed and in truth"
      formDissolver: "whoever has this world's goods and shuts up his heart from the brother in need"
      law: "lay down our lives for the brethren; love in deed and in truth"
    discriminators:
      telos: "He laid down His life for us; they ought to lay down their lives for the brethren"
      boundedness: "for us and for the brethren; this world's goods and a heart that can be shut from the brother in need"
      trajectory: "ray"
      reference: "participation"
    witness: "1JN.3:16-1JN.3:18"
  - id: M5
    description: "Know they are of the truth, assure hearts before Him, and set God as greater than a condemning heart"
    operator: test
    roles:
      formBearer: "our heart"
      formServer: "none named"
      formDissolver: "none named"
      law: "God is greater than our heart and knows all things; they are of the truth"
    discriminators:
      telos: "know they are of the truth and assure the hearts before Him; God is greater than the condemning heart"
      boundedness: "before Him; God is greater than the heart and knows all things"
      trajectory: "undecided"
      reference: "participation"
    witness: "1JN.3:19-1JN.3:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not date the first hearing of the message from the beginning or show Cain's murder as a present scene."
  counterevidence: "Having this world's goods and shutting the heart from a brother in need is not the same act as laying down a life, so one descent operator cannot cover both without strain."
  failedScalePort: "Cain's murder of his brother does not reappear as the same relation at the scale of goods, the heart, or God's greater knowledge."
  falsify: "The descend-return tags would need revision if the span named only a duty to love and never a passage from death to life or a life laid down."
confidenceLedger:
  - id: c1
    claim: "The children of God and the children of the devil are made manifest: whoever does not practice righteousness is not of God, nor is he who does not love his brother."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.3:10'}]
    inference: null
  - id: c2
    claim: "The message heard from the beginning is that they should love one another."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.3:11'}]
    inference: null
  - id: c3
    claim: "Cain was of the wicked one and murdered his brother because his works were evil and his brother's righteous."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.3:12'}]
    inference: null
  - id: c4
    claim: "They know they have passed from death to life because they love the brethren; he who does not love his brother abides in death."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.3:14'}]
    inference: null
  - id: c5
    claim: "Whoever hates his brother is a murderer, and no murderer has eternal life abiding in him."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.3:15'}]
    inference: null
  - id: c6
    claim: "They know love because He laid down His life for them, and they also ought to lay down their lives for the brethren."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.3:16'}]
    inference: null
  - id: c7
    claim: "Whoever has this world's goods, sees his brother in need, and shuts up his heart from him is asked how the love of God abides in him."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.3:17'}]
    inference: null
  - id: c8
    claim: "They are told not to love in word or in tongue but in deed and in truth."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.3:18'}]
    inference: null
  - id: c9
    claim: "By this they know they are of the truth and shall assure their hearts before Him; if the heart condemns them, God is greater than the heart and knows all things."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.3:19'}, {grade: OSB, ref: '1JN.3:20'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "The children of God and the children of the devil are made manifest: whoever does not practice righteousness is not of God, nor is he who does not love his brother (1 John 3:10). The message heard from the beginning is that they should love one another (1 John 3:11). Cain was of the wicked one and murdered his brother because his works were evil and his brother's righteous (1 John 3:12). They know they have passed from death to life because they love the brethren; he who does not love his brother abides in death (1 John 3:14)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: []
  threadClaims: {}
---

# 1 John 3:10–20 — Symbolic Lens

**Span:** 1JN.3:10–1JN.3:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistle exhortation distinguishing children of God from children of the devil by righteousness and brother-love, with Cain as a negative example

**Actors and stated stakes:** children of God, children of the devil, the addressees (brethren and little children), Cain, Cain's brother, the world, He who laid down His life, whoever has this world's goods, the brother in need, our heart, God

**Narrative or argumentative sequence:**

1. the children of God and the children of the devil are made manifest: whoever does not practice righteousness is not of God, nor is he who does not love his brother.
2. the message heard from the beginning is that they should love one another.
3. Cain, who was of the wicked one, murdered his brother because his works were evil and his brother's righteous.
4. the brethren are told not to marvel if the world hates them.
5. they know they have passed from death to life because they love the brethren, while the one who does not love his brother abides in death.
6. whoever hates his brother is a murderer, and no murderer has eternal life abiding in him.
7. they know love because He laid down His life for them, and they also ought to lay down their lives for the brethren.
8. whoever has this world's goods, sees his brother in need, and shuts up his heart from him is asked how the love of God abides in him.
9. they are told not to love in word or in tongue but in deed and in truth.
10. by this they know they are of the truth and shall assure their hearts before Him.
11. if the heart condemns them, God is greater than the heart and knows all things.

**Explicit norms and causes:** practice righteousness; love the brother; the message from the beginning that they should love one another, not as Cain; do not marvel if the world hates you; ought to lay down lives for the brethren; love in deed and in truth, not in word or in tongue

**Ending or unresolved state:** the span closes with God greater than a condemning heart and knowing all things; it does not show a particular heart being assured, nor any present scene of murder, gift, or death

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Manifest the children of God and the children of the devil by whether they practice righteousness and love the brother | test; law = practice righteousness and love the brother; the beginning-message to love one another | telos: make the children of God and the children of the devil manifest; whoever does not practice righteousness is not of God; boundedness: the beginning-message that they should love one another, and the criterion of practicing righteousness and loving the brother; trajectory: undecided; reference: participation | 1JN.3:10-1JN.3:11 |
| Set Cain, who was of the wicked one and murdered his brother, as the pattern not to love by, and tell the brethren not to marvel if the world hates them | transgress; law = love one another, not as Cain; do not murder the brother | telos: Cain murdered his brother because his works were evil and his brother's righteous; boundedness: Cain was of the wicked one; the murder crosses the command to love one another; trajectory: ray; reference: participation | 1JN.3:12-1JN.3:13 |
| Declare passage from death to life on the ground of loving the brethren, and identify brother-hatred as murder without eternal life | descend / return; law = love the brethren; no murderer has eternal life abiding in him | telos: they know they have passed from death to life because they love the brethren; the one who does not love abides in death; boundedness: the person abides in death, or eternal life abides in the person; trajectory: loop; reference: participation | 1JN.3:14-1JN.3:15 |
| Identify love by His laying down His life, require the same for the brethren, and refuse a shut heart and love in word or tongue only | descend / return; law = lay down our lives for the brethren; love in deed and in truth | telos: He laid down His life for us; they ought to lay down their lives for the brethren; boundedness: for us and for the brethren; this world's goods and a heart that can be shut from the brother in need; trajectory: ray; reference: participation | 1JN.3:16-1JN.3:18 |
| Know they are of the truth, assure hearts before Him, and set God as greater than a condemning heart | test; law = God is greater than our heart and knows all things; they are of the truth | telos: know they are of the truth and assure the hearts before Him; God is greater than the condemning heart; boundedness: before Him; God is greater than the heart and knows all things; trajectory: undecided; reference: participation | 1JN.3:19-1JN.3:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not date the first hearing of the message from the beginning or show Cain's murder as a present scene.
- **Counterevidence or residue:** Having this world's goods and shutting the heart from a brother in need is not the same act as laying down a life, so one descent operator cannot cover both without strain.
- **Failed scale port:** Cain's murder of his brother does not reappear as the same relation at the scale of goods, the heart, or God's greater knowledge.
- **What would falsify or revise the reading:** The descend-return tags would need revision if the span named only a duty to love and never a passage from death to life or a life laid down.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The children of God and the children of the devil are made manifest: whoever does not practice righteousness is not of God, nor is he who does not love his brother. | attested | 1JN.3:10 | Direct |
| The message heard from the beginning is that they should love one another. | attested | 1JN.3:11 | Direct |
| Cain was of the wicked one and murdered his brother because his works were evil and his brother's righteous. | attested | 1JN.3:12 | Direct |
| They know they have passed from death to life because they love the brethren; he who does not love his brother abides in death. | attested | 1JN.3:14 | Direct |
| Whoever hates his brother is a murderer, and no murderer has eternal life abiding in him. | attested | 1JN.3:15 | Direct |
| They know love because He laid down His life for them, and they also ought to lay down their lives for the brethren. | attested | 1JN.3:16 | Direct |
| Whoever has this world's goods, sees his brother in need, and shuts up his heart from him is asked how the love of God abides in him. | attested | 1JN.3:17 | Direct |
| They are told not to love in word or in tongue but in deed and in truth. | attested | 1JN.3:18 | Direct |
| By this they know they are of the truth and shall assure their hearts before Him; if the heart condemns them, God is greater than the heart and knows all things. | attested | 1JN.3:19, 1JN.3:20 | Direct |
