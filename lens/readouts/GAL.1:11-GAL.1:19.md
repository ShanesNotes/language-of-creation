---
schemaId: loc.lens-readout.v1
pericopeId: GAL.1:11-GAL.1:19
citation: Galatians 1:11–19
bookCode: GAL
chapterIds: [GAL.1]
historicalArc:
  genre: "epistle narrative; gospel not from man, then Paul's itinerary"
  actors: "Paul; the brethren; the church of God he persecuted; those who were apostles before him; Peter; James the Lord's brother"
  sequence: "the gospel preached by me is not according to man; I did not receive it from man nor was I taught it, but through revelation of Jesus Christ; you heard my former conduct in Judaism, persecuting the church; I advanced beyond contemporaries, zealous for ancestral traditions; when it pleased God, who separated me from my mother's womb and called me, to reveal His Son in me, I did not confer with flesh and blood; nor go up to Jerusalem to those apostles before me; I went to Arabia and returned to Damascus; after three years I went up to Jerusalem to see Peter, remained fifteen days; I saw none of the other apostles except James the Lord's brother"
  norms: the gospel is not according to man; he did not immediately confer with flesh and blood
  ending: "fifteen days with Peter; only James besides; the revelation's content is not spelled out"
moves:
  - id: M1
    description: the gospel preached by me is not according to man, nor received from man, but through revelation of Jesus Christ
    operator: invert
    roles:
      formBearer: the gospel Paul preached
      formServer: none named
      formDissolver: none named
      law: the gospel which was preached by me is not according to man
    discriminators:
      telos: "rank the gospel's source as revelation, not man"
      boundedness: not from man; through revelation of Jesus Christ
      trajectory: undecided
      reference: revelation of Jesus Christ, not identification as Christ
    witness: GAL.1:11-12
  - id: M2
    description: former persecution and zeal for traditions; God separated him from the womb, called him, revealed His Son in him; he did not confer with flesh and blood nor go up at once to Jerusalem; he went to Arabia and returned to Damascus
    operator: test
    roles:
      formBearer: Paul
      formServer: none named
      formDissolver: none named
      law: I did not immediately confer with flesh and blood
    discriminators:
      telos: keep the revealed gospel off an immediate Jerusalem conferral
      boundedness: Arabia then Damascus; three years later Jerusalem
      trajectory: loop of going to Arabia and returning to Damascus; Jerusalem is delayed
      reference: His Son revealed in me, not as me
    witness: GAL.1:13-17
  - id: M3
    description: "after three years go up to Jerusalem to see Peter fifteen days; see none of the other apostles except James the Lord's brother"
    operator: test
    roles:
      formBearer: Paul as visitor
      formServer: "Peter; James the Lord's brother"
      formDissolver: none named
      law: I went up to Jerusalem to see Peter, and remained with him fifteen days
    discriminators:
      telos: a bounded seeing after delay
      boundedness: fifteen days; none of the other apostles except James
      trajectory: undecided
      reference: "James is the Lord's brother, not the Lord"
    witness: GAL.1:18-19
philology:
  []
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: What was said in the fifteen days is not told. Arabia is a place-name, not a map.
  counterevidence: He does later go to Jerusalem. The not-from-man claim coexists with seeing Peter.
  failedScalePort: Womb-separation is not a cosmic birth-port. Arabia-return is not a Jonah-port.
  falsify: "A close that made the gospel received from the Jerusalem apostles as its source would revise 1:11–12."
confidenceLedger:
  - id: c1
    claim: The gospel which was preached by me is not according to man. I neither received it from man nor was I taught it, but it came through the revelation of Jesus Christ.
    rating: attested
    evidence: [{grade: OSB, ref: GAL.1:11}, {grade: OSB, ref: GAL.1:12}]
    inference: null
  - id: c2
    claim: He persecuted the church of God beyond measure and tried to destroy it, advancing in Judaism, zealous for the traditions of his fathers.
    rating: attested
    evidence: [{grade: OSB, ref: GAL.1:13}, {grade: OSB, ref: GAL.1:14}]
    inference: null
  - id: c3
    claim: "When it pleased God, who separated him from his mother's womb and called him through His grace, to reveal His Son in him, he did not immediately confer with flesh and blood, nor go up to Jerusalem to those who were apostles before him, but went to Arabia and returned again to Damascus."
    rating: attested
    evidence: [{grade: OSB, ref: GAL.1:15}, {grade: OSB, ref: GAL.1:16}, {grade: OSB, ref: GAL.1:17}]
    inference: null
  - id: c4
    claim: "After three years he went up to Jerusalem to see Peter and remained fifteen days; he saw none of the other apostles except James, the Lord's brother."
    rating: attested
    evidence: [{grade: OSB, ref: GAL.1:18}, {grade: OSB, ref: GAL.1:19}]
    inference: null
  - id: c5
    claim: "The gospel's source is ranked off man and off immediate conferral, even though a later bounded visit to Peter is told."
    rating: derived
    evidence: [{grade: OSB, ref: GAL.1:12}, {grade: OSB, ref: GAL.1:16}, {grade: OSB, ref: GAL.1:18}]
    inference: "1:12 names revelation not man; 1:16 refuses immediate conferral; 1:18 is a later, counted visit."
  - id: c6
    claim: Arabia-and-return is a completed descent-and-return through a lower world.
    rating: speculative
    evidence: [{grade: OSB, ref: GAL.1:17}]
    inference: Place-names without a stated lower/dissolving state; capped out.
textDefects:
  []
projection:
  status: approved
  note: "The gospel's source is ranked off man and off immediate conferral, even though a later bounded visit to Peter is told. The gospel Paul preached is not according to man, nor received from man, but through the revelation of Jesus Christ (Galatians 1:11–12). He had persecuted the church; when God revealed His Son in him, he did not confer with flesh and blood nor go up at once to Jerusalem, but went to Arabia and returned to Damascus (Galatians 1:13–17). After three years he saw Peter in Jerusalem fifteen days, and none of the other apostles except James, the Lord's brother (Galatians 1:18–19)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: []
  threadClaims: {}
---

# Galatians 1:11–19 — Symbolic Lens

**Span:** GAL.1:11–GAL.1:19  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle narrative; gospel not from man, then Paul's itinerary

**Actors and stated stakes:** Paul; the brethren; the church of God he persecuted; those who were apostles before him; Peter; James the Lord's brother

**Narrative or argumentative sequence:**

1. the gospel preached by me is not according to man.
2. I did not receive it from man nor was I taught it, but through revelation of Jesus Christ.
3. you heard my former conduct in Judaism, persecuting the church.
4. I advanced beyond contemporaries, zealous for ancestral traditions.
5. when it pleased God, who separated me from my mother's womb and called me, to reveal His Son in me, I did not confer with flesh and blood.
6. nor go up to Jerusalem to those apostles before me.
7. I went to Arabia and returned to Damascus.
8. after three years I went up to Jerusalem to see Peter, remained fifteen days.
9. I saw none of the other apostles except James the Lord's brother.

**Explicit norms and causes:** the gospel is not according to man; he did not immediately confer with flesh and blood

**Ending or unresolved state:** fifteen days with Peter; only James besides; the revelation's content is not spelled out

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| the gospel preached by me is not according to man, nor received from man, but through revelation of Jesus Christ | invert; law = the gospel which was preached by me is not according to man | telos: rank the gospel's source as revelation, not man; boundedness: not from man; through revelation of Jesus Christ; trajectory: undecided; reference: revelation of Jesus Christ, not identification as Christ | GAL.1:11-12 |
| former persecution and zeal for traditions; God separated him from the womb, called him, revealed His Son in him; he did not confer with flesh and blood nor go up at once to Jerusalem; he went to Arabia and returned to Damascus | test; law = I did not immediately confer with flesh and blood | telos: keep the revealed gospel off an immediate Jerusalem conferral; boundedness: Arabia then Damascus; three years later Jerusalem; trajectory: loop of going to Arabia and returning to Damascus; Jerusalem is delayed; reference: His Son revealed in me, not as me | GAL.1:13-17 |
| after three years go up to Jerusalem to see Peter fifteen days; see none of the other apostles except James the Lord's brother | test; law = I went up to Jerusalem to see Peter, and remained with him fifteen days | telos: a bounded seeing after delay; boundedness: fifteen days; none of the other apostles except James; trajectory: undecided; reference: James is the Lord's brother, not the Lord | GAL.1:18-19 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** What was said in the fifteen days is not told. Arabia is a place-name, not a map.
- **Counterevidence or residue:** He does later go to Jerusalem. The not-from-man claim coexists with seeing Peter.
- **Failed scale port:** Womb-separation is not a cosmic birth-port. Arabia-return is not a Jonah-port.
- **What would falsify or revise the reading:** A close that made the gospel received from the Jerusalem apostles as its source would revise 1:11–12.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The gospel which was preached by me is not according to man. I neither received it from man nor was I taught it, but it came through the revelation of Jesus Christ. | attested | GAL.1:11, GAL.1:12 | Direct |
| He persecuted the church of God beyond measure and tried to destroy it, advancing in Judaism, zealous for the traditions of his fathers. | attested | GAL.1:13, GAL.1:14 | Direct |
| When it pleased God, who separated him from his mother's womb and called him through His grace, to reveal His Son in him, he did not immediately confer with flesh and blood, nor go up to Jerusalem to those who were apostles before him, but went to Arabia and returned again to Damascus. | attested | GAL.1:15, GAL.1:16, GAL.1:17 | Direct |
| After three years he went up to Jerusalem to see Peter and remained fifteen days; he saw none of the other apostles except James, the Lord's brother. | attested | GAL.1:18, GAL.1:19 | Direct |
| The gospel's source is ranked off man and off immediate conferral, even though a later bounded visit to Peter is told. | derived | GAL.1:12, GAL.1:16, GAL.1:18 | 1:12 names revelation not man; 1:16 refuses immediate conferral; 1:18 is a later, counted visit. |
| Arabia-and-return is a completed descent-and-return through a lower world. | speculative | GAL.1:17 | Place-names without a stated lower/dissolving state; capped out. |
