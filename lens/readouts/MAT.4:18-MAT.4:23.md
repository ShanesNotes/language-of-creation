---
schemaId: loc.lens-readout.v1
pericopeId: MAT.4:18-MAT.4:23
citation: "Matthew 4:18–23"
bookCode: MAT
chapterIds: [MAT.4]
historicalArc:
  genre: "Gospel narrative: two paired callings of fishermen beside the Sea of Galilee, then a summary of Jesus going about Galilee teaching, preaching, and healing"
  actors: "Jesus, Simon called Peter, Andrew his brother, James the son of Zebedee, John his brother, Zebedee their father, the people"
  sequence: "Jesus walks by the Sea of Galilee and sees Simon called Peter and Andrew casting a net into the sea, for they were fishermen; he tells them, Follow Me, and I will make you fishers of men; they immediately leave their nets and follow him; going on from there, he sees James and John in the boat with Zebedee their father, mending their nets, and calls them; they immediately leave the boat and their father and follow him; Jesus goes about all Galilee teaching in their synagogues, preaching the gospel of the kingdom, and healing all kinds of sickness and all kinds of disease among the people"
  norms: "Follow Me is the spoken command; they were fishermen is the stated reason they were casting; I will make you fishers of men is the spoken remaking; the gospel of the kingdom is what is preached"
  ending: "The span closes with Jesus going about all Galilee teaching, preaching, and healing; it does not show the four working as fishers of men, Zebedee answering, or any named synagogue sermon or single healing"
moves:
  - id: M1
    description: "commands Simon and Andrew, who were casting a net, to follow him as fishers of men; they immediately leave their nets and follow"
    operator: invert
    roles:
      formBearer: "Simon called Peter and Andrew"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "Follow Me, and I will make you fishers of men"
    discriminators:
      telos: "he will make them fishers of men as they follow him"
      boundedness: "command: Follow Me; they leave the nets"
      trajectory: "ray"
      reference: "participation: the fisher-name is kept while the catch is distinguished as men"
    witness: "MAT.4:18-MAT.4:20"
  - id: M2
    description: "calls James and John from the boat with Zebedee; they immediately leave the boat and their father and follow him"
    operator: invert
    roles:
      formBearer: "James and John"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "He called them"
    discriminators:
      telos: "they follow him"
      boundedness: "the call; they leave the boat and their father"
      trajectory: "ray"
      reference: "undecided"
    witness: "MAT.4:21-MAT.4:22"
  - id: M3
    description: "goes about all Galilee teaching in their synagogues, preaching the gospel of the kingdom, and healing sickness and disease among the people"
    operator: bound-contain
    roles:
      formBearer: "the people"
      formServer: "Jesus"
      formDissolver: "none named"
      law: "the gospel of the kingdom"
    discriminators:
      telos: "preaching the gospel of the kingdom and healing all kinds of sickness and disease among the people"
      boundedness: "place: all Galilee; teaching in their synagogues; healing among the people"
      trajectory: "ray"
      reference: "undecided"
    witness: "MAT.4:23"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows the four men taking anyone as a catch, and it never records Zebedee's speech or the wording of any synagogue teaching."
  counterevidence: "James and John are called and leave their father without being named fishers of men, so the craft-recast does not govern the whole calling sequence."
  failedScalePort: "The fishing-to-men recast does not reappear in the synagogue teaching, the kingdom preaching, or the healings among the people."
  falsify: "Wording that kept the brothers mending or casting while they followed would undo the leave-and-follow invert; an in-span return to the nets would turn the ray into a loop."
confidenceLedger:
  - id: c1
    claim: "Jesus, walking by the Sea of Galilee, saw Simon called Peter and Andrew his brother casting a net into the sea, for they were fishermen."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.4:18'}]
    inference: null
  - id: c2
    claim: "Jesus said to them, Follow Me, and I will make you fishers of men."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.4:19'}]
    inference: null
  - id: c3
    claim: "They immediately left their nets and followed him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.4:20'}]
    inference: null
  - id: c4
    claim: "Going on from there, Jesus saw James the son of Zebedee and John his brother in the boat with Zebedee their father, mending their nets, and called them."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.4:21'}]
    inference: null
  - id: c5
    claim: "They immediately left the boat and their father and followed him."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.4:22'}]
    inference: null
  - id: c6
    claim: "Jesus went about all Galilee teaching in their synagogues, preaching the gospel of the kingdom, and healing all kinds of sickness and all kinds of disease among the people."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.4:23'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Jesus said to them, Follow Me, and I will make you fishers of men (Matthew 4:19). They immediately left their nets and followed him (Matthew 4:20). Going on from there, Jesus saw James the son of Zebedee and John his brother in the boat with Zebedee their father, mending their nets, and called them (Matthew 4:21). They immediately left the boat and their father and followed him (Matthew 4:22). Jesus went about all Galilee teaching in their synagogues, preaching the gospel of the kingdom, and healing all kinds of sickness and all kinds of disease among the people (Matthew 4:23)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Matthew 4:18–23 — Symbolic Lens

**Span:** MAT.4:18–MAT.4:23  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative: two paired callings of fishermen beside the Sea of Galilee, then a summary of Jesus going about Galilee teaching, preaching, and healing

**Actors and stated stakes:** Jesus, Simon called Peter, Andrew his brother, James the son of Zebedee, John his brother, Zebedee their father, the people

**Narrative or argumentative sequence:**

1. Jesus walks by the Sea of Galilee and sees Simon called Peter and Andrew casting a net into the sea, for they were fishermen.
2. he tells them, Follow Me, and I will make you fishers of men.
3. they immediately leave their nets and follow him.
4. going on from there, he sees James and John in the boat with Zebedee their father, mending their nets, and calls them.
5. they immediately leave the boat and their father and follow him.
6. Jesus goes about all Galilee teaching in their synagogues, preaching the gospel of the kingdom, and healing all kinds of sickness and all kinds of disease among the people.

**Explicit norms and causes:** Follow Me is the spoken command; they were fishermen is the stated reason they were casting; I will make you fishers of men is the spoken remaking; the gospel of the kingdom is what is preached

**Ending or unresolved state:** The span closes with Jesus going about all Galilee teaching, preaching, and healing; it does not show the four working as fishers of men, Zebedee answering, or any named synagogue sermon or single healing

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| commands Simon and Andrew, who were casting a net, to follow him as fishers of men; they immediately leave their nets and follow | invert; law = Follow Me, and I will make you fishers of men | telos: he will make them fishers of men as they follow him; boundedness: command: Follow Me; they leave the nets; trajectory: ray; reference: participation: the fisher-name is kept while the catch is distinguished as men | MAT.4:18-MAT.4:20 |
| calls James and John from the boat with Zebedee; they immediately leave the boat and their father and follow him | invert; law = He called them | telos: they follow him; boundedness: the call; they leave the boat and their father; trajectory: ray; reference: undecided | MAT.4:21-MAT.4:22 |
| goes about all Galilee teaching in their synagogues, preaching the gospel of the kingdom, and healing sickness and disease among the people | bound / contain; law = the gospel of the kingdom | telos: preaching the gospel of the kingdom and healing all kinds of sickness and disease among the people; boundedness: place: all Galilee; teaching in their synagogues; healing among the people; trajectory: ray; reference: undecided | MAT.4:23 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows the four men taking anyone as a catch, and it never records Zebedee's speech or the wording of any synagogue teaching.
- **Counterevidence or residue:** James and John are called and leave their father without being named fishers of men, so the craft-recast does not govern the whole calling sequence.
- **Failed scale port:** The fishing-to-men recast does not reappear in the synagogue teaching, the kingdom preaching, or the healings among the people.
- **What would falsify or revise the reading:** Wording that kept the brothers mending or casting while they followed would undo the leave-and-follow invert; an in-span return to the nets would turn the ray into a loop.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus, walking by the Sea of Galilee, saw Simon called Peter and Andrew his brother casting a net into the sea, for they were fishermen. | attested | MAT.4:18 | Direct |
| Jesus said to them, Follow Me, and I will make you fishers of men. | attested | MAT.4:19 | Direct |
| They immediately left their nets and followed him. | attested | MAT.4:20 | Direct |
| Going on from there, Jesus saw James the son of Zebedee and John his brother in the boat with Zebedee their father, mending their nets, and called them. | attested | MAT.4:21 | Direct |
| They immediately left the boat and their father and followed him. | attested | MAT.4:22 | Direct |
| Jesus went about all Galilee teaching in their synagogues, preaching the gospel of the kingdom, and healing all kinds of sickness and all kinds of disease among the people. | attested | MAT.4:23 | Direct |
