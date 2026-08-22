---
schemaId: loc.lens-readout.v1
pericopeId: 1JN.4:20-1JN.5:21
citation: "1 John 4:20–5:21"
bookCode: 1JN
chapterIds: [1JN.4, 1JN.5]
historicalArc:
  genre: "Closing stretch of a Johannine letter: claimed God-love measured by brother-love, birth of God and faith that overcomes the world, the coming of Jesus Christ by water and blood with witnesses, confidence in asking, sin that does or does not lead to death, and a last command to keep from idols."
  actors: "the writer, a speaker who says he loves God and hates his brother, God, Him who begot, him who is begotten of Him, those born of God, Jesus the Christ / the Son of God / Jesus Christ, the Spirit, the Father, the Word, the Holy Spirit, the water, the blood, men whose witness is received, a brother sinning a sin not leading to death, the wicked one, little children"
  sequence: "Someone who says he loves God and hates his brother is called a liar, because not loving the seen brother undercuts claimed love for the unseen God; the commandment from Him is that he who loves God must love his brother also; whoever believes that Jesus is the Christ is born of God, and love for the Begetter includes love for the one begotten of Him; love for the children of God is known by loving God and keeping His commandments, and love of God is keeping those commandments, which are not burdensome; whatever is born of God overcomes the world, and the victory that has overcome the world is faith, namely believing that Jesus is the Son of God; Jesus Christ came by water and blood, not by water only, and the Spirit bears witness because the Spirit is truth; three bear witness in heaven, the Father, the Word, and the Holy Spirit, and these three are one; three bear witness on earth, the Spirit, the water, and the blood, and these three agree as one; the witness of God concerning His Son is greater than the witness of men; the believer has the witness in himself, but the one who does not believe God has made Him a liar by not believing the testimony God has given of His Son; the testimony is that God has given eternal life and that this life is in His Son, so having the Son is having life and not having the Son of God is not having life; these things are written so that those who believe in the name of the Son of God may know they have eternal life and continue to believe; confidence is that asking according to His will is heard and the petitions are possessed; seeing a brother sinning a sin not leading to death, one will ask and He will give life, but there is sin leading to death and the writer does not say to pray about that, while all unrighteousness is sin and there is also sin not leading to death; whoever is born of God does not sin, but he who has been born of God keeps himself and the wicked one does not touch him; the addressees are of God, and the whole world lies under the wicked one's sway; the Son of God has come and given understanding so they may know Him who is true, and they are in Him who is true, in His Son Jesus Christ, the true God and eternal life; little children are told to keep themselves from idols; the span ends Amen."
  norms: "He who loves God must love his brother also; keep His commandments; believe that Jesus is the Christ and the Son of God; receive God's testimony of His Son; ask according to His will; ask life for a brother's sin not leading to death; the writer does not say to pray about sin leading to death; whoever is born of God does not sin and keeps himself; keep yourselves from idols."
  ending: "The span closes with 'Little children, keep yourselves from idols. Amen.' It does not define the sin leading to death, show a prayer granted or refused, depict the wicked one touching anyone, or narrate an encounter with idols."
moves:
  - id: M1
    description: "Expose as a liar the speaker who claims to love God while hating his brother, and command that whoever loves God love his brother also."
    operator: test
    roles:
      formBearer: "the claim 'I love God' whose integrity is at issue"
      formServer: "none named"
      formDissolver: "the one who hates his brother while saying he loves God"
      law: "he who loves God must love his brother also"
    discriminators:
      telos: "Unmask the liar and require that love of God include love of the seen brother."
      boundedness: "the commandment from Him; the brother who is seen versus God who is not seen"
      trajectory: "undecided"
      reference: "participation: love of the seen brother shares the commandment with love of unseen God without making the brother God"
    witness: "1JN.4:20-1JN.4:21"
  - id: M2
    description: "Name the believer as born of God, join love of the Begetter to love of the begotten and to keeping commandments, and name faith as the victory that has overcome the world."
    operator: bound-contain
    roles:
      formBearer: "whoever is born of God / the children of God"
      formServer: "none named"
      formDissolver: "none named"
      law: "keep His commandments; whoever believes that Jesus is the Christ is born of God"
    discriminators:
      telos: "Love the one begotten of Him, keep His commandments as the love of God, and overcome the world by faith."
      boundedness: "being born of God; His commandments, which are not burdensome"
      trajectory: "undecided"
      reference: "participation: love of the Begetter includes love of the begotten while Begetter and begotten remain distinct"
    witness: "1JN.5:1-1JN.5:5"
  - id: M3
    description: "Specify that Jesus Christ came by water and blood, not water only, and set three heavenly witnesses who are one beside three earthly witnesses who agree as one, with God's witness of His Son greater than men's."
    operator: bound-contain
    roles:
      formBearer: "Jesus Christ who came by water and blood / the witness God has given of His Son"
      formServer: "the Spirit who bears witness; the three that bear witness"
      formDissolver: "none named"
      law: "the Spirit is truth; these three are one / agree as one; God has testified of His Son"
    discriminators:
      telos: "Bear true witness of Jesus Christ who came by water and blood, not by water only."
      boundedness: "the coming is limited to water and blood together, not water only; three in heaven are one; three on earth agree as one; God's witness of His Son"
      trajectory: "undecided"
      reference: "participation: three remain three while they are one or agree as one; God testifies of His Son without erasing the Son"
    witness: "1JN.5:6-1JN.5:9"
  - id: M4
    description: "Divide those who believe the Son and have the witness and life from those who disbelieve and make God a liar and have no life, and write so believers may know they have eternal life."
    operator: test
    roles:
      formBearer: "the testimony God has given of His Son"
      formServer: "none named"
      formDissolver: "he who does not believe God and has made Him a liar"
      law: "eternal life is in His Son; he who has the Son has life"
    discriminators:
      telos: "Let those who believe in the name of the Son of God know they have eternal life; mark unbelief as making God a liar and as not having life."
      boundedness: "life is in His Son; written to those who believe in the name of the Son of God"
      trajectory: "undecided"
      reference: "participation: the believer has the witness in himself and has the Son; the unbeliever refuses the testimony"
    witness: "1JN.5:10-1JN.5:13"
  - id: M5
    description: "Ground heard petitions in asking according to His will, grant life for a brother's sin not leading to death, and refuse to say one should pray about sin leading to death."
    operator: bound-contain
    roles:
      formBearer: "the brother sinning a sin which does not lead to death"
      formServer: "the one who sees the brother and asks"
      formDissolver: "none named"
      law: "ask according to His will; there is sin leading to death, and the writer does not say to pray about that"
    discriminators:
      telos: "He hears what is asked according to His will and gives life for sin not leading to death."
      boundedness: "according to His will; sin leading to death versus sin not leading to death; prayer-instruction withheld for death-sin"
      trajectory: "undecided"
      reference: "undecided"
    witness: "1JN.5:14-1JN.5:17"
  - id: M6
    description: "Keep the one born of God from sin and from the wicked one's touch, contrast those of God with the world under the wicked one, name the Son as giving knowledge of Him who is true, and command little children to keep themselves from idols."
    operator: bound-contain
    roles:
      formBearer: "whoever is born of God / little children"
      formServer: "he who has been born of God keeps himself; the Son of God who has given understanding"
      formDissolver: "the wicked one"
      law: "whoever is born of God does not sin; keep yourselves from idols"
    discriminators:
      telos: "Keep those born of God from the wicked one's touch and from idols, and know Him who is true."
      boundedness: "born of God; the wicked one does not touch him; keep yourselves from idols; in Him who is true, in His Son Jesus Christ"
      trajectory: "undecided"
      reference: "participation: they are in Him who is true, in His Son Jesus Christ, while the True One and His Son are still named; idols are not described as copies"
    witness: "1JN.5:18-1JN.5:21"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span is naming a sin leading to death without defining that sin or showing a death or a refused prayer."
  counterevidence: "The writer is directing prayer toward a brother who is sinning after saying that whoever is born of God does not sin, so the no-sin sentence is not erasing the sinning brother."
  failedScalePort: "The two witness-triads are being placed in heaven and on earth as parallel lists and are not carrying a mapped relation from person to cosmos."
  falsify: "The sequence of test and containing limits would need revising if 4:20 did not pose the revealing question or if 5:16 did not refuse prayer-instruction for death-sin, and merging 5:18 into 5:16 would fail while both the sinning brother and the born-of-God does-not-sin claim are being kept."
confidenceLedger:
  - id: c1
    claim: "If someone says, 'I love God,' and hates his brother, he is a liar."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:20'}]
    inference: null
  - id: c2
    claim: "The commandment from Him is that he who loves God must love his brother also."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.4:21'}]
    inference: null
  - id: c3
    claim: "Whoever believes that Jesus is the Christ is born of God."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:1'}]
    inference: null
  - id: c4
    claim: "Everyone who loves Him who begot also loves him who is begotten of Him."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:1'}]
    inference: null
  - id: c5
    claim: "This is the love of God, that we keep His commandments, and His commandments are not burdensome."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:3'}]
    inference: null
  - id: c6
    claim: "Whatever is born of God overcomes the world, and the victory that has overcome the world is our faith."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:4'}]
    inference: null
  - id: c7
    claim: "Jesus Christ came by water and blood, not only by water, but by water and blood."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:6'}]
    inference: null
  - id: c8
    claim: "Three bear witness in heaven: the Father, the Word, and the Holy Spirit; and these three are one."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:7'}]
    inference: null
  - id: c9
    claim: "Three bear witness on earth: the Spirit, the water, and the blood; and these three agree as one."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:8'}]
    inference: null
  - id: c10
    claim: "The witness of God is greater than the witness of men; this is the witness of God which He has testified of His Son."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:9'}]
    inference: null
  - id: c11
    claim: "He who believes in the Son of God has the witness in himself; he who does not believe God has made Him a liar."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:10'}]
    inference: null
  - id: c12
    claim: "The testimony is that God has given eternal life, and this life is in His Son."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:11'}]
    inference: null
  - id: c13
    claim: "He who has the Son has life; he who does not have the Son of God does not have life."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:12'}]
    inference: null
  - id: c14
    claim: "If we ask anything according to His will, He hears us."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:14'}]
    inference: null
  - id: c15
    claim: "He will give life for those who commit sin not leading to death; there is sin leading to death, and the writer does not say that he should pray about that."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:16'}]
    inference: null
  - id: c16
    claim: "Whoever is born of God does not sin; he who has been born of God keeps himself, and the wicked one does not touch him."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:18'}]
    inference: null
  - id: c17
    claim: "We are of God, and the whole world lies under the sway of the wicked one."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:19'}]
    inference: null
  - id: c18
    claim: "The Son of God has come and has given an understanding, that we may know Him who is true; this is the true God and eternal life."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:20'}]
    inference: null
  - id: c19
    claim: "Little children are told to keep themselves from idols."
    rating: attested
    evidence: [{grade: OSB, ref: '1JN.5:21'}]
    inference: null
textDefects:
  - ref: 1JN.5:4
    kind: mash
    note: "hyphen glues a clause boundary"
  - ref: 1JN.5:6
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "If someone says, 'I love God,' and hates his brother, he is a liar (1 John 4:20). The commandment from Him is that he who loves God must love his brother also (1 John 4:21). Whoever believes that Jesus is the Christ is born of God (1 John 5:1). Everyone who loves Him who begot also loves him who is begotten of Him (1 John 5:1). This is the love of God, that we keep His commandments, and His commandments are not burdensome (1 John 5:3). Whatever is born of God overcomes the world, and the victory that has overcome the world is our faith (1 John 5:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19]
  threadIds: []
  threadClaims: {}
---

# 1 John 4:20–5:21 — Symbolic Lens

**Span:** 1JN.4:20–1JN.5:21  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Closing stretch of a Johannine letter: claimed God-love measured by brother-love, birth of God and faith that overcomes the world, the coming of Jesus Christ by water and blood with witnesses, confidence in asking, sin that does or does not lead to death, and a last command to keep from idols.

**Actors and stated stakes:** the writer, a speaker who says he loves God and hates his brother, God, Him who begot, him who is begotten of Him, those born of God, Jesus the Christ / the Son of God / Jesus Christ, the Spirit, the Father, the Word, the Holy Spirit, the water, the blood, men whose witness is received, a brother sinning a sin not leading to death, the wicked one, little children

**Narrative or argumentative sequence:**

1. Someone who says he loves God and hates his brother is called a liar, because not loving the seen brother undercuts claimed love for the unseen God.
2. the commandment from Him is that he who loves God must love his brother also.
3. whoever believes that Jesus is the Christ is born of God, and love for the Begetter includes love for the one begotten of Him.
4. love for the children of God is known by loving God and keeping His commandments, and love of God is keeping those commandments, which are not burdensome.
5. whatever is born of God overcomes the world, and the victory that has overcome the world is faith, namely believing that Jesus is the Son of God.
6. Jesus Christ came by water and blood, not by water only, and the Spirit bears witness because the Spirit is truth.
7. three bear witness in heaven, the Father, the Word, and the Holy Spirit, and these three are one.
8. three bear witness on earth, the Spirit, the water, and the blood, and these three agree as one.
9. the witness of God concerning His Son is greater than the witness of men.
10. the believer has the witness in himself, but the one who does not believe God has made Him a liar by not believing the testimony God has given of His Son.
11. the testimony is that God has given eternal life and that this life is in His Son, so having the Son is having life and not having the Son of God is not having life.
12. these things are written so that those who believe in the name of the Son of God may know they have eternal life and continue to believe.
13. confidence is that asking according to His will is heard and the petitions are possessed.
14. seeing a brother sinning a sin not leading to death, one will ask and He will give life, but there is sin leading to death and the writer does not say to pray about that, while all unrighteousness is sin and there is also sin not leading to death.
15. whoever is born of God does not sin, but he who has been born of God keeps himself and the wicked one does not touch him.
16. the addressees are of God, and the whole world lies under the wicked one's sway.
17. the Son of God has come and given understanding so they may know Him who is true, and they are in Him who is true, in His Son Jesus Christ, the true God and eternal life.
18. little children are told to keep themselves from idols.
19. the span ends Amen.

**Explicit norms and causes:** He who loves God must love his brother also; keep His commandments; believe that Jesus is the Christ and the Son of God; receive God's testimony of His Son; ask according to His will; ask life for a brother's sin not leading to death; the writer does not say to pray about sin leading to death; whoever is born of God does not sin and keeps himself; keep yourselves from idols.

**Ending or unresolved state:** The span closes with 'Little children, keep yourselves from idols. Amen.' It does not define the sin leading to death, show a prayer granted or refused, depict the wicked one touching anyone, or narrate an encounter with idols.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Expose as a liar the speaker who claims to love God while hating his brother, and command that whoever loves God love his brother also. | test; law = he who loves God must love his brother also | telos: Unmask the liar and require that love of God include love of the seen brother.; boundedness: the commandment from Him; the brother who is seen versus God who is not seen; trajectory: undecided; reference: participation: love of the seen brother shares the commandment with love of unseen God without making the brother God | 1JN.4:20-1JN.4:21 |
| Name the believer as born of God, join love of the Begetter to love of the begotten and to keeping commandments, and name faith as the victory that has overcome the world. | bound / contain; law = keep His commandments; whoever believes that Jesus is the Christ is born of God | telos: Love the one begotten of Him, keep His commandments as the love of God, and overcome the world by faith.; boundedness: being born of God; His commandments, which are not burdensome; trajectory: undecided; reference: participation: love of the Begetter includes love of the begotten while Begetter and begotten remain distinct | 1JN.5:1-1JN.5:5 |
| Specify that Jesus Christ came by water and blood, not water only, and set three heavenly witnesses who are one beside three earthly witnesses who agree as one, with God's witness of His Son greater than men's. | bound / contain; law = the Spirit is truth; these three are one / agree as one; God has testified of His Son | telos: Bear true witness of Jesus Christ who came by water and blood, not by water only.; boundedness: the coming is limited to water and blood together, not water only; three in heaven are one; three on earth agree as one; God's witness of His Son; trajectory: undecided; reference: participation: three remain three while they are one or agree as one; God testifies of His Son without erasing the Son | 1JN.5:6-1JN.5:9 |
| Divide those who believe the Son and have the witness and life from those who disbelieve and make God a liar and have no life, and write so believers may know they have eternal life. | test; law = eternal life is in His Son; he who has the Son has life | telos: Let those who believe in the name of the Son of God know they have eternal life; mark unbelief as making God a liar and as not having life.; boundedness: life is in His Son; written to those who believe in the name of the Son of God; trajectory: undecided; reference: participation: the believer has the witness in himself and has the Son; the unbeliever refuses the testimony | 1JN.5:10-1JN.5:13 |
| Ground heard petitions in asking according to His will, grant life for a brother's sin not leading to death, and refuse to say one should pray about sin leading to death. | bound / contain; law = ask according to His will; there is sin leading to death, and the writer does not say to pray about that | telos: He hears what is asked according to His will and gives life for sin not leading to death.; boundedness: according to His will; sin leading to death versus sin not leading to death; prayer-instruction withheld for death-sin; trajectory: undecided; reference: undecided | 1JN.5:14-1JN.5:17 |
| Keep the one born of God from sin and from the wicked one's touch, contrast those of God with the world under the wicked one, name the Son as giving knowledge of Him who is true, and command little children to keep themselves from idols. | bound / contain; law = whoever is born of God does not sin; keep yourselves from idols | telos: Keep those born of God from the wicked one's touch and from idols, and know Him who is true.; boundedness: born of God; the wicked one does not touch him; keep yourselves from idols; in Him who is true, in His Son Jesus Christ; trajectory: undecided; reference: participation: they are in Him who is true, in His Son Jesus Christ, while the True One and His Son are still named; idols are not described as copies | 1JN.5:18-1JN.5:21 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span is naming a sin leading to death without defining that sin or showing a death or a refused prayer.
- **Counterevidence or residue:** The writer is directing prayer toward a brother who is sinning after saying that whoever is born of God does not sin, so the no-sin sentence is not erasing the sinning brother.
- **Failed scale port:** The two witness-triads are being placed in heaven and on earth as parallel lists and are not carrying a mapped relation from person to cosmos.
- **What would falsify or revise the reading:** The sequence of test and containing limits would need revising if 4:20 did not pose the revealing question or if 5:16 did not refuse prayer-instruction for death-sin, and merging 5:18 into 5:16 would fail while both the sinning brother and the born-of-God does-not-sin claim are being kept.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| If someone says, 'I love God,' and hates his brother, he is a liar. | attested | 1JN.4:20 | Direct |
| The commandment from Him is that he who loves God must love his brother also. | attested | 1JN.4:21 | Direct |
| Whoever believes that Jesus is the Christ is born of God. | attested | 1JN.5:1 | Direct |
| Everyone who loves Him who begot also loves him who is begotten of Him. | attested | 1JN.5:1 | Direct |
| This is the love of God, that we keep His commandments, and His commandments are not burdensome. | attested | 1JN.5:3 | Direct |
| Whatever is born of God overcomes the world, and the victory that has overcome the world is our faith. | attested | 1JN.5:4 | Direct |
| Jesus Christ came by water and blood, not only by water, but by water and blood. | attested | 1JN.5:6 | Direct |
| Three bear witness in heaven: the Father, the Word, and the Holy Spirit; and these three are one. | attested | 1JN.5:7 | Direct |
| Three bear witness on earth: the Spirit, the water, and the blood; and these three agree as one. | attested | 1JN.5:8 | Direct |
| The witness of God is greater than the witness of men; this is the witness of God which He has testified of His Son. | attested | 1JN.5:9 | Direct |
| He who believes in the Son of God has the witness in himself; he who does not believe God has made Him a liar. | attested | 1JN.5:10 | Direct |
| The testimony is that God has given eternal life, and this life is in His Son. | attested | 1JN.5:11 | Direct |
| He who has the Son has life; he who does not have the Son of God does not have life. | attested | 1JN.5:12 | Direct |
| If we ask anything according to His will, He hears us. | attested | 1JN.5:14 | Direct |
| He will give life for those who commit sin not leading to death; there is sin leading to death, and the writer does not say that he should pray about that. | attested | 1JN.5:16 | Direct |
| Whoever is born of God does not sin; he who has been born of God keeps himself, and the wicked one does not touch him. | attested | 1JN.5:18 | Direct |
| We are of God, and the whole world lies under the sway of the wicked one. | attested | 1JN.5:19 | Direct |
| The Son of God has come and has given an understanding, that we may know Him who is true; this is the true God and eternal life. | attested | 1JN.5:20 | Direct |
| Little children are told to keep themselves from idols. | attested | 1JN.5:21 | Direct |
