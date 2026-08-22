---
schemaId: loc.lens-readout.v1
pericopeId: MRK.12:1-MRK.12:12
citation: "Mark 12:1–12"
bookCode: MRK
chapterIds: [MRK.12]
historicalArc:
  genre: "spoken parable with a Scripture citation, then the hearers' attempt to seize the speaker"
  actors: "He, them, a man who plants a vineyard, vinedressers, servants, the man's beloved son and heir, the owner of the vineyard, builders, the Lord, the multitude"
  sequence: "He began to speak to them in parables; a man planted a vineyard, set a hedge around it, dug a place for the wine vat, built a tower, leased it to vinedressers, and went into a far country; at vintage-time he sent a servant to receive some of the fruit from the vinedressers; they took him, beat him, and sent him away empty-handed; he sent another, and they threw stones, wounded him in the head, and sent him away shamefully treated; he sent another and they killed him, and many others, beating some and killing some; still having one son, his beloved, he sent him last, saying they will respect my son; those vinedressers said among themselves, This is the heir, come let us kill him and the inheritance will be ours; they took him, killed him, and cast him out of the vineyard; he asked what the owner of the vineyard will do, and said he will come and destroy the vinedressers and give the vineyard to others; he asked whether they had even read this Scripture, The stone which the builders rejected has become the chief cornerstone, this was the Lord's doing and it is marvelous in our eyes; they sought to lay hands on Him but feared the multitude, for they knew He had spoken the parable against them; they left Him and went away"
  norms: "Vintage-time fruit is due to the owner from the leased vineyard; servants are sent to receive some of that fruit; the beloved son is sent last under the saying they will respect my son; the vinedressers name him the heir and claim the inheritance by killing him; the owner will destroy the vinedressers and give the vineyard to others; cited Scripture: the stone the builders rejected has become the chief cornerstone, the Lord's doing, marvelous in our eyes."
  ending: "They sought to lay hands on Him, feared the multitude, and left Him and went away. The owner's coming, the destruction of the vinedressers, and the giving of the vineyard to others remain spoken answers inside the parable, not events this span shows."
moves:
  - id: M1
    description: "plant a vineyard, set a hedge around it, dig a wine vat, build a tower, lease it to vinedressers, and go into a far country"
    operator: bound-contain
    roles:
      formBearer: "the planted vineyard"
      formServer: "the man who plants, hedges, builds, and leases it"
      formDissolver: "none named"
      law: "the vineyard is planted, hedged, equipped, and leased by the man who then goes into a far country"
    discriminators:
      telos: "plant and lease a vineyard from which fruit can be received"
      boundedness: "a hedge around it, a place for the wine vat, a tower, and a lease to vinedressers"
      trajectory: "undecided"
      reference: "participation — vinedressers hold the vineyard by lease from the man who planted it"
    witness: "MRK.12:1"
  - id: M2
    description: "send servants at vintage-time to receive some of the fruit, then send the beloved son last, saying they will respect my son"
    operator: test
    roles:
      formBearer: "the owner's claim on the fruit and on respect for his son"
      formServer: "the servants and the beloved son as sent"
      formDissolver: "none named"
      law: "some of the fruit of the vineyard is due at vintage-time; they will respect my son"
    discriminators:
      telos: "receive some of the fruit from the vinedressers; they will respect my son"
      boundedness: "vintage-time, the leased vineyard, and the son sent last"
      trajectory: "undecided"
      reference: "participation — servants and son are sent for the owner, not as self-grounding claimants"
    witness: "MRK.12:2-MRK.12:6"
  - id: M3
    description: "take, beat, stone, wound, and kill the sent servants and send them away empty-handed or shamefully treated"
    operator: transgress
    roles:
      formBearer: "the servants sent for fruit"
      formServer: "none named"
      formDissolver: "the vinedressers"
      law: "the servants were sent that the owner might receive some of the fruit"
    discriminators:
      telos: "empty the servants and refuse the fruit, beating some and killing some"
      boundedness: "they act from the leased vineyard against those sent into it"
      trajectory: "ray"
      reference: "conflation — they treat occupancy as a right to empty and destroy the owner's sent agents"
    witness: "MRK.12:3-MRK.12:5"
  - id: M4
    description: "name the beloved son the heir, kill him, and cast him out of the vineyard so the inheritance will be theirs"
    operator: transgress
    roles:
      formBearer: "the beloved son, the heir"
      formServer: "none named"
      formDissolver: "those vinedressers"
      law: "this is the heir; the inheritance is claimed by killing him"
    discriminators:
      telos: "kill him, and the inheritance will be ours"
      boundedness: "they kill him and cast him out of the vineyard"
      trajectory: "ray"
      reference: "conflation — they use recognition of the heir as the means to seize the inheritance by killing him"
    witness: "MRK.12:6-MRK.12:8"
  - id: M5
    description: "say the owner will come, destroy the vinedressers, and give the vineyard to others; the stone the builders rejected has become the chief cornerstone, the Lord's doing"
    operator: invert
    roles:
      formBearer: "the vineyard, and the stone which the builders rejected"
      formServer: "the owner who will come; the Lord"
      formDissolver: "none named"
      law: "the owner will destroy the vinedressers and give the vineyard to others; the rejected stone has become the chief cornerstone"
    discriminators:
      telos: "destroy the vinedressers and give the vineyard to others; the rejected stone becomes chief cornerstone"
      boundedness: "the vineyard is given, not abolished; the stone becomes the chief cornerstone"
      trajectory: "undecided"
      reference: "participation — others would receive the vineyard from the owner; the same rejected stone becomes cornerstone by the Lord's doing"
    witness: "MRK.12:9-MRK.12:11"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name the hearers or identify the vineyard with a land or people, and it does not show the owner arriving or the vineyard passing to others."
  counterevidence: "The owner is saying they will respect my son, which is keeping an expectation of honor that a merely prearranged destruction would not need."
  failedScalePort: "The hearers are seeking to lay hands on Him as the vinedressers took the son, but they feared the multitude and left Him and went away."
  falsify: "The invert reading would fail if the cornerstone citation were dropped, or if this span showed the owner coming rather than them leaving Him."
confidenceLedger:
  - id: c1
    claim: "A man planted a vineyard, set a hedge around it, dug a place for the wine vat, built a tower, leased it to vinedressers, and went into a far country."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:1'}]
    inference: null
  - id: c2
    claim: "At vintage-time he sent a servant to the vinedressers, that he might receive some of the fruit of the vineyard from the vinedressers."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:2'}]
    inference: null
  - id: c3
    claim: "They took the servant and beat him and sent him away empty-handed; they threw stones at another, wounded him in the head, and sent him away shamefully treated; they killed another, and many others, beating some and killing some."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:3'}, {grade: OSB, ref: 'MRK.12:4'}, {grade: OSB, ref: 'MRK.12:5'}]
    inference: null
  - id: c4
    claim: "Still having one son, his beloved, he also sent him to them last, saying, They will respect my son."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:6'}]
    inference: null
  - id: c5
    claim: "Those vinedressers said among themselves, This is the heir; come, let us kill him, and the inheritance will be ours; so they took him and killed him and cast him out of the vineyard."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:7'}, {grade: OSB, ref: 'MRK.12:8'}]
    inference: null
  - id: c6
    claim: "He said the owner of the vineyard will come and destroy the vinedressers, and give the vineyard to others."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:9'}]
    inference: null
  - id: c7
    claim: "He asked whether they had even read this Scripture: The stone which the builders rejected has become the chief cornerstone; this was the Lord's doing, and it is marvelous in our eyes."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:10'}, {grade: OSB, ref: 'MRK.12:11'}]
    inference: null
  - id: c8
    claim: "They sought to lay hands on Him, but feared the multitude, for they knew He had spoken the parable against them; so they left Him and went away."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.12:12'}]
    inference: null
textDefects:
  - ref: MRK.12:11
    kind: mash
    note: "Stored English ends with leftover nested quotes: our eyes'? '"
projection:
  status: approved
  note: "He asked whether they had even read this Scripture: The stone which the builders rejected has become the chief cornerstone; this was the Lord's doing, and it is marvelous in our eyes. At vintage-time he sent a servant to the vinedressers, that he might receive some of the fruit of the vineyard from the vinedressers (Mark 12:2). They took the servant and beat him and sent him away empty-handed; they threw stones at another, wounded him in the head, and sent him away shamefully treated; they killed another, and many others, beating some and killing some (Mark 12:3–5)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: [invert]
  threadClaims:
    invert: [c7]
---

# Mark 12:1–12 — Symbolic Lens

**Span:** MRK.12:1–MRK.12:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** spoken parable with a Scripture citation, then the hearers' attempt to seize the speaker

**Actors and stated stakes:** He, them, a man who plants a vineyard, vinedressers, servants, the man's beloved son and heir, the owner of the vineyard, builders, the Lord, the multitude

**Narrative or argumentative sequence:**

1. He began to speak to them in parables.
2. a man planted a vineyard, set a hedge around it, dug a place for the wine vat, built a tower, leased it to vinedressers, and went into a far country.
3. at vintage-time he sent a servant to receive some of the fruit from the vinedressers.
4. they took him, beat him, and sent him away empty-handed.
5. he sent another, and they threw stones, wounded him in the head, and sent him away shamefully treated.
6. he sent another and they killed him, and many others, beating some and killing some.
7. still having one son, his beloved, he sent him last, saying they will respect my son.
8. those vinedressers said among themselves, This is the heir, come let us kill him and the inheritance will be ours.
9. they took him, killed him, and cast him out of the vineyard.
10. he asked what the owner of the vineyard will do, and said he will come and destroy the vinedressers and give the vineyard to others.
11. he asked whether they had even read this Scripture, The stone which the builders rejected has become the chief cornerstone, this was the Lord's doing and it is marvelous in our eyes.
12. they sought to lay hands on Him but feared the multitude, for they knew He had spoken the parable against them.
13. they left Him and went away.

**Explicit norms and causes:** Vintage-time fruit is due to the owner from the leased vineyard; servants are sent to receive some of that fruit; the beloved son is sent last under the saying they will respect my son; the vinedressers name him the heir and claim the inheritance by killing him; the owner will destroy the vinedressers and give the vineyard to others; cited Scripture: the stone the builders rejected has become the chief cornerstone, the Lord's doing, marvelous in our eyes.

**Ending or unresolved state:** They sought to lay hands on Him, feared the multitude, and left Him and went away. The owner's coming, the destruction of the vinedressers, and the giving of the vineyard to others remain spoken answers inside the parable, not events this span shows.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| plant a vineyard, set a hedge around it, dig a wine vat, build a tower, lease it to vinedressers, and go into a far country | bound / contain; law = the vineyard is planted, hedged, equipped, and leased by the man who then goes into a far country | telos: plant and lease a vineyard from which fruit can be received; boundedness: a hedge around it, a place for the wine vat, a tower, and a lease to vinedressers; trajectory: undecided; reference: participation — vinedressers hold the vineyard by lease from the man who planted it | MRK.12:1 |
| send servants at vintage-time to receive some of the fruit, then send the beloved son last, saying they will respect my son | test; law = some of the fruit of the vineyard is due at vintage-time; they will respect my son | telos: receive some of the fruit from the vinedressers; they will respect my son; boundedness: vintage-time, the leased vineyard, and the son sent last; trajectory: undecided; reference: participation — servants and son are sent for the owner, not as self-grounding claimants | MRK.12:2-MRK.12:6 |
| take, beat, stone, wound, and kill the sent servants and send them away empty-handed or shamefully treated | transgress; law = the servants were sent that the owner might receive some of the fruit | telos: empty the servants and refuse the fruit, beating some and killing some; boundedness: they act from the leased vineyard against those sent into it; trajectory: ray; reference: conflation — they treat occupancy as a right to empty and destroy the owner's sent agents | MRK.12:3-MRK.12:5 |
| name the beloved son the heir, kill him, and cast him out of the vineyard so the inheritance will be theirs | transgress; law = this is the heir; the inheritance is claimed by killing him | telos: kill him, and the inheritance will be ours; boundedness: they kill him and cast him out of the vineyard; trajectory: ray; reference: conflation — they use recognition of the heir as the means to seize the inheritance by killing him | MRK.12:6-MRK.12:8 |
| say the owner will come, destroy the vinedressers, and give the vineyard to others; the stone the builders rejected has become the chief cornerstone, the Lord's doing | invert; law = the owner will destroy the vinedressers and give the vineyard to others; the rejected stone has become the chief cornerstone | telos: destroy the vinedressers and give the vineyard to others; the rejected stone becomes chief cornerstone; boundedness: the vineyard is given, not abolished; the stone becomes the chief cornerstone; trajectory: undecided; reference: participation — others would receive the vineyard from the owner; the same rejected stone becomes cornerstone by the Lord's doing | MRK.12:9-MRK.12:11 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name the hearers or identify the vineyard with a land or people, and it does not show the owner arriving or the vineyard passing to others.
- **Counterevidence or residue:** The owner is saying they will respect my son, which is keeping an expectation of honor that a merely prearranged destruction would not need.
- **Failed scale port:** The hearers are seeking to lay hands on Him as the vinedressers took the son, but they feared the multitude and left Him and went away.
- **What would falsify or revise the reading:** The invert reading would fail if the cornerstone citation were dropped, or if this span showed the owner coming rather than them leaving Him.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| A man planted a vineyard, set a hedge around it, dug a place for the wine vat, built a tower, leased it to vinedressers, and went into a far country. | attested | MRK.12:1 | Direct |
| At vintage-time he sent a servant to the vinedressers, that he might receive some of the fruit of the vineyard from the vinedressers. | attested | MRK.12:2 | Direct |
| They took the servant and beat him and sent him away empty-handed; they threw stones at another, wounded him in the head, and sent him away shamefully treated; they killed another, and many others, beating some and killing some. | attested | MRK.12:3, MRK.12:4, MRK.12:5 | Direct |
| Still having one son, his beloved, he also sent him to them last, saying, They will respect my son. | attested | MRK.12:6 | Direct |
| Those vinedressers said among themselves, This is the heir; come, let us kill him, and the inheritance will be ours; so they took him and killed him and cast him out of the vineyard. | attested | MRK.12:7, MRK.12:8 | Direct |
| He said the owner of the vineyard will come and destroy the vinedressers, and give the vineyard to others. | attested | MRK.12:9 | Direct |
| He asked whether they had even read this Scripture: The stone which the builders rejected has become the chief cornerstone; this was the Lord's doing, and it is marvelous in our eyes. | attested | MRK.12:10, MRK.12:11 | Direct |
| They sought to lay hands on Him, but feared the multitude, for they knew He had spoken the parable against them; so they left Him and went away. | attested | MRK.12:12 | Direct |
