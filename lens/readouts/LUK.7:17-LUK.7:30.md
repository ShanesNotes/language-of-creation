---
schemaId: loc.lens-readout.v1
pericopeId: LUK.7:17-LUK.7:30
citation: "Luke 7:17–30"
bookCode: LUK
chapterIds: [LUK.7]
historicalArc:
  genre: "Gospel narrative: a report about Jesus reaches John, who sends a question; Jesus answers with works and a charge to report them, then speaks to crowds about John; hearers split over John's baptism."
  actors: "Jesus, John, John's disciples, two messengers of John, the multitudes, the people, tax collectors, Pharisees, lawyers, many cured of infirmities, afflictions, and evil spirits, many blind"
  sequence: "A report about Him goes throughout all Judea and the surrounding region; John's disciples report to him concerning all these things; John calls two of his disciples and sends them to Jesus asking whether He is the Coming One or they should look for another; the men come and repeat that question; that very hour Jesus cures many of infirmities, afflictions, and evil spirits and gives sight to many blind; He tells them to go tell John the things they have seen and heard—the blind see, the lame walk, the lepers are cleansed, the deaf hear, the dead are raised, the poor have the gospel preached to them; He adds that blessed is he who is not offended because of Him; after John's messengers depart, He asks the crowds what they went out into the wilderness to see, a reed shaken by the wind, or a man clothed in soft garments, noting that the gorgeously appareled who live in luxury are in kings' courts; He says they went to see a prophet, yes and more than a prophet; He cites the written sending of a messenger before Your face who will prepare Your way before You; He says among those born of women there is not a greater prophet than John the Baptist, but he who is least in the kingdom of God is greater than he; when all the people heard Him, even the tax collectors justified God, having been baptized with the baptism of John; the Pharisees and lawyers rejected the will of God for themselves, not having been baptized by him"
  norms: "The question whether Jesus is the Coming One or they look for another; the charge to go tell John the things seen and heard; blessing on the one not offended because of Jesus; the written sending of a messenger before Your face to prepare Your way; John's baptism accompanying those who justify God; not being baptized by John accompanying those who reject the will of God for themselves"
  ending: "People and tax collectors justify God, having been baptized with John's baptism; Pharisees and lawyers reject the will of God for themselves, not having been baptized by him. The span does not show John receiving the messengers' report."
moves:
  - id: M1
    description: "John's disciples report these things to John, and John sends two disciples to ask Jesus whether He is the Coming One or they should look for another"
    operator: test
    roles:
      formBearer: "Jesus, whose identity as the Coming One is under question"
      formServer: "the two disciples John sends"
      formDissolver: "none named"
      law: "the Coming One versus looking for another"
    discriminators:
      telos: "to learn whether Jesus is the Coming One or they must look for another"
      boundedness: "two disciples sent with John's spoken question"
      trajectory: "undecided"
      reference: "participation: the sent men speak John's question, remaining distinct from John and from Jesus"
    witness: "LUK.7:17-LUK.7:20"
  - id: M2
    description: "Jesus that hour cures many of infirmities, afflictions, and evil spirits, gives sight to many blind, and tells the messengers to report to John what they have seen and heard, adding that blessed is he who is not offended because of Him"
    operator: test
    roles:
      formBearer: "Jesus as the Coming One still under John's question"
      formServer: "Jesus curing and sending the report"
      formDissolver: "none named"
      law: "tell John the things seen and heard; blessed is he who is not offended because of Me"
    discriminators:
      telos: "supply John with seen and heard restorations and mark blessing for the one not offended because of Jesus"
      boundedness: "that very hour; the messengers as carriers; the listed things seen and heard"
      trajectory: "undecided"
      reference: "participation: they are to tell what they have seen and heard, not to name another Coming One"
    witness: "LUK.7:21-LUK.7:23"
  - id: M3
    description: "After John's messengers depart, Jesus asks the crowds what they went into the wilderness to see, ruling out a reed shaken by the wind and a man in soft garments in luxury, and names John a prophet and more than a prophet, the written messenger who prepares the way"
    operator: test
    roles:
      formBearer: "John, whose identity the crowds went out to see"
      formServer: "Jesus speaking to the multitudes"
      formDissolver: "none named"
      law: "the written sending: Behold, I send My messenger before Your face, who will prepare Your way before You"
    discriminators:
      telos: "identify what the crowds went to see and identify John as more than a prophet who prepares the way"
      boundedness: "the wilderness they went out into; speech after the messengers have departed; the written citation"
      trajectory: "undecided"
      reference: "participation: John is the messenger before Your face, distinct from the You whose way is prepared"
    witness: "LUK.7:24-LUK.7:27"
  - id: M4
    description: "Jesus ranks John the Baptist as not less than any prophet born of women, yet ranks the least in the kingdom of God as greater than John"
    operator: bound-contain
    roles:
      formBearer: "John the Baptist as ranked among those born of women"
      formServer: "Jesus stating the two rankings"
      formDissolver: "none named"
      law: "ranking among those born of women versus ranking in the kingdom of God"
    discriminators:
      telos: "keep John's greatness among those born of women without making that the top of the kingdom ranking"
      boundedness: "among those born of women; in the kingdom of God"
      trajectory: "undecided"
      reference: "participation: the least in the kingdom is greater than John without being identified as John"
    witness: "LUK.7:28"
  - id: M5
    description: "All the people, even the tax collectors, justify God, having been baptized with John's baptism, while the Pharisees and lawyers reject the will of God for themselves, not having been baptized by him"
    operator: transgress
    roles:
      formBearer: "the will of God"
      formServer: "the people and tax collectors who justify God"
      formDissolver: "the Pharisees and lawyers"
      law: "the will of God, named with the baptism of John"
    discriminators:
      telos: "the people justify God; the Pharisees and lawyers reject the will of God for themselves"
      boundedness: "John's baptism as the named accompanying condition; rejection bounded for themselves"
      trajectory: "ray"
      reference: "participation: the baptized justify God without being named as God; the unbaptized refuse that relation"
    witness: "LUK.7:29-LUK.7:30"
philology:
  - term: "Are You the Coming One, or do we look for another?"
    rootFamily: "repeated formula in stored English"
    grammaticalWork: "the sent men in LUK.7:20 repeat John's LUK.7:19 question without adding a different criterion"
    translationGap: "none claimed from stored English"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows John receiving the messengers' report, and 7:17 names only this report about Him without listing which deeds John first heard."
  counterevidence: "Jesus both names John more than a prophet and not less than any prophet born of women, and also says the least in the kingdom of God is greater than he, so one ladder of greatness cannot cover 7:26-28."
  failedScalePort: "The wilderness-versus-kings'-courts contrast stays a question about what the crowds went out to see and does not show that same relation at a bodily or cosmic scale."
  falsify: "A reading that treats John as already confessing Jesus as the Coming One would fall if 7:19-20 remain; a reading that makes Jesus deny John's prophetic office would fall against 7:26-28; a reading that makes all hearers respond alike would fall against 7:29-30."
confidenceLedger:
  - id: c1
    claim: "This report about Him went throughout all Judea and all the surrounding region."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:17'}]
    inference: null
  - id: c2
    claim: "John called two of his disciples and sent them to Jesus asking, Are You the Coming One, or do we look for another?"
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:19'}, {grade: OSB, ref: 'LUK.7:20'}]
    inference: null
  - id: c3
    claim: "That very hour He cured many of infirmities, afflictions, and evil spirits, and to many blind He gave sight."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:21'}]
    inference: null
  - id: c4
    claim: "Jesus told them to go and tell John the things they have seen and heard: the blind see, the lame walk, the lepers are cleansed, the deaf hear, the dead are raised, the poor have the gospel preached to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:22'}]
    inference: null
  - id: c5
    claim: "Jesus said, blessed is he who is not offended because of Me."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:23'}]
    inference: null
  - id: c6
    claim: "Jesus said John is more than a prophet, and that this is he of whom it is written: Behold, I send My messenger before Your face, who will prepare Your way before You."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:26'}, {grade: OSB, ref: 'LUK.7:27'}]
    inference: null
  - id: c7
    claim: "Jesus said among those born of women there is not a greater prophet than John the Baptist, but he who is least in the kingdom of God is greater than he."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:28'}]
    inference: null
  - id: c8
    claim: "When all the people heard Him, even the tax collectors justified God, having been baptized with the baptism of John."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:29'}]
    inference: null
  - id: c9
    claim: "The Pharisees and lawyers rejected the will of God for themselves, not having been baptized by him."
    rating: attested
    evidence: [{grade: OSB, ref: 'LUK.7:30'}]
    inference: null
  - id: c11
    claim: "Calling John a reed shaken by the wind overreads this span, because Jesus puts that image to the crowds as something they did not go out to see, after John's messengers had already departed."
    rating: speculative
    evidence: [{grade: OSB, ref: 'LUK.7:24'}]
    inference: "The reed question addresses the multitudes' wilderness errand once the messengers of John have gone, and never names John as that reed."
textDefects:
  []
projection:
  status: approved
  note: "John sent two disciples to ask, Are You the Coming One, or do we look for another (Luke 7:19). That hour He cured many, and told them to tell John what they had seen and heard: the blind see, the lame walk, the dead are raised, the poor have the gospel (Luke 7:21–22). Among those born of women there is not a greater prophet than John, but he who is least in the kingdom of God is greater than he (Luke 7:28). Tax collectors justified God, having been baptized by John; the Pharisees and lawyers rejected the will of God, not having been baptized by him (Luke 7:29–30)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  threadIds: [invert]
  threadClaims:
    invert: [c7]
---

# Luke 7:17–30 — Symbolic Lens

**Span:** LUK.7:17–LUK.7:30  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative: a report about Jesus reaches John, who sends a question; Jesus answers with works and a charge to report them, then speaks to crowds about John; hearers split over John's baptism.

**Actors and stated stakes:** Jesus, John, John's disciples, two messengers of John, the multitudes, the people, tax collectors, Pharisees, lawyers, many cured of infirmities, afflictions, and evil spirits, many blind

**Narrative or argumentative sequence:**

1. A report about Him goes throughout all Judea and the surrounding region.
2. John's disciples report to him concerning all these things.
3. John calls two of his disciples and sends them to Jesus asking whether He is the Coming One or they should look for another.
4. the men come and repeat that question.
5. that very hour Jesus cures many of infirmities, afflictions, and evil spirits and gives sight to many blind.
6. He tells them to go tell John the things they have seen and heard—the blind see, the lame walk, the lepers are cleansed, the deaf hear, the dead are raised, the poor have the gospel preached to them.
7. He adds that blessed is he who is not offended because of Him.
8. after John's messengers depart, He asks the crowds what they went out into the wilderness to see, a reed shaken by the wind, or a man clothed in soft garments, noting that the gorgeously appareled who live in luxury are in kings' courts.
9. He says they went to see a prophet, yes and more than a prophet.
10. He cites the written sending of a messenger before Your face who will prepare Your way before You.
11. He says among those born of women there is not a greater prophet than John the Baptist, but he who is least in the kingdom of God is greater than he.
12. when all the people heard Him, even the tax collectors justified God, having been baptized with the baptism of John.
13. the Pharisees and lawyers rejected the will of God for themselves, not having been baptized by him.

**Explicit norms and causes:** The question whether Jesus is the Coming One or they look for another; the charge to go tell John the things seen and heard; blessing on the one not offended because of Jesus; the written sending of a messenger before Your face to prepare Your way; John's baptism accompanying those who justify God; not being baptized by John accompanying those who reject the will of God for themselves

**Ending or unresolved state:** People and tax collectors justify God, having been baptized with John's baptism; Pharisees and lawyers reject the will of God for themselves, not having been baptized by him. The span does not show John receiving the messengers' report.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| John's disciples report these things to John, and John sends two disciples to ask Jesus whether He is the Coming One or they should look for another | test; law = the Coming One versus looking for another | telos: to learn whether Jesus is the Coming One or they must look for another; boundedness: two disciples sent with John's spoken question; trajectory: undecided; reference: participation: the sent men speak John's question, remaining distinct from John and from Jesus | LUK.7:17-LUK.7:20 |
| Jesus that hour cures many of infirmities, afflictions, and evil spirits, gives sight to many blind, and tells the messengers to report to John what they have seen and heard, adding that blessed is he who is not offended because of Him | test; law = tell John the things seen and heard; blessed is he who is not offended because of Me | telos: supply John with seen and heard restorations and mark blessing for the one not offended because of Jesus; boundedness: that very hour; the messengers as carriers; the listed things seen and heard; trajectory: undecided; reference: participation: they are to tell what they have seen and heard, not to name another Coming One | LUK.7:21-LUK.7:23 |
| After John's messengers depart, Jesus asks the crowds what they went into the wilderness to see, ruling out a reed shaken by the wind and a man in soft garments in luxury, and names John a prophet and more than a prophet, the written messenger who prepares the way | test; law = the written sending: Behold, I send My messenger before Your face, who will prepare Your way before You | telos: identify what the crowds went to see and identify John as more than a prophet who prepares the way; boundedness: the wilderness they went out into; speech after the messengers have departed; the written citation; trajectory: undecided; reference: participation: John is the messenger before Your face, distinct from the You whose way is prepared | LUK.7:24-LUK.7:27 |
| Jesus ranks John the Baptist as not less than any prophet born of women, yet ranks the least in the kingdom of God as greater than John | bound / contain; law = ranking among those born of women versus ranking in the kingdom of God | telos: keep John's greatness among those born of women without making that the top of the kingdom ranking; boundedness: among those born of women; in the kingdom of God; trajectory: undecided; reference: participation: the least in the kingdom is greater than John without being identified as John | LUK.7:28 |
| All the people, even the tax collectors, justify God, having been baptized with John's baptism, while the Pharisees and lawyers reject the will of God for themselves, not having been baptized by him | transgress; law = the will of God, named with the baptism of John | telos: the people justify God; the Pharisees and lawyers reject the will of God for themselves; boundedness: John's baptism as the named accompanying condition; rejection bounded for themselves; trajectory: ray; reference: participation: the baptized justify God without being named as God; the unbaptized refuse that relation | LUK.7:29-LUK.7:30 |

## Philology notes

- **Term or formula:** Are You the Coming One, or do we look for another?.
- **Root-family or textual relation:** repeated formula in stored English.
- **Grammatical work performed:** the sent men in LUK.7:20 repeat John's LUK.7:19 question without adding a different criterion.
- **Translation gap and verification status:** none claimed from stored English; attested.


## Resistance log

- **Unexpressed detail or register:** The span never shows John receiving the messengers' report, and 7:17 names only this report about Him without listing which deeds John first heard.
- **Counterevidence or residue:** Jesus both names John more than a prophet and not less than any prophet born of women, and also says the least in the kingdom of God is greater than he, so one ladder of greatness cannot cover 7:26-28.
- **Failed scale port:** The wilderness-versus-kings'-courts contrast stays a question about what the crowds went out to see and does not show that same relation at a bodily or cosmic scale.
- **What would falsify or revise the reading:** A reading that treats John as already confessing Jesus as the Coming One would fall if 7:19-20 remain; a reading that makes Jesus deny John's prophetic office would fall against 7:26-28; a reading that makes all hearers respond alike would fall against 7:29-30.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| This report about Him went throughout all Judea and all the surrounding region. | attested | LUK.7:17 | Direct |
| John called two of his disciples and sent them to Jesus asking, Are You the Coming One, or do we look for another? | attested | LUK.7:19, LUK.7:20 | Direct |
| That very hour He cured many of infirmities, afflictions, and evil spirits, and to many blind He gave sight. | attested | LUK.7:21 | Direct |
| Jesus told them to go and tell John the things they have seen and heard: the blind see, the lame walk, the lepers are cleansed, the deaf hear, the dead are raised, the poor have the gospel preached to them. | attested | LUK.7:22 | Direct |
| Jesus said, blessed is he who is not offended because of Me. | attested | LUK.7:23 | Direct |
| Jesus said John is more than a prophet, and that this is he of whom it is written: Behold, I send My messenger before Your face, who will prepare Your way before You. | attested | LUK.7:26, LUK.7:27 | Direct |
| Jesus said among those born of women there is not a greater prophet than John the Baptist, but he who is least in the kingdom of God is greater than he. | attested | LUK.7:28 | Direct |
| When all the people heard Him, even the tax collectors justified God, having been baptized with the baptism of John. | attested | LUK.7:29 | Direct |
| The Pharisees and lawyers rejected the will of God for themselves, not having been baptized by him. | attested | LUK.7:30 | Direct |
| Calling John a reed shaken by the wind overreads this span, because Jesus puts that image to the crowds as something they did not go out to see, after John's messengers had already departed. | speculative | LUK.7:24 | The reed question addresses the multitudes' wilderness errand once the messengers of John have gone, and never names John as that reed. |
