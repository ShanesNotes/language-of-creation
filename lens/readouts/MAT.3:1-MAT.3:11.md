---
schemaId: loc.lens-readout.v1
pericopeId: MAT.3:1-MAT.3:11
citation: "Matthew 3:1–11"
bookCode: MAT
chapterIds: [MAT.3]
historicalArc:
  genre: "Gospel narrative of John the Baptist’s wilderness preaching, Jordan baptism, rebuke of Pharisees and Sadducees, and announcement of a coming baptizer"
  actors: "John the Baptist, the prophet Isaiah (quoted), Jerusalem and all Judea and the region around the Jordan, Pharisees and Sadducees, God, Abraham, He who is coming after John, the Lord (in the Isaiah citation)"
  sequence: "In those days John the Baptist comes preaching in the wilderness of Judea; he says, Repent, for the kingdom of heaven is at hand; the narrator identifies him as the one spoken of by Isaiah, a voice crying in the wilderness to prepare the way of the Lord and make His paths straight; John is clothed in camel’s hair with a leather belt and eats locusts and wild honey; Jerusalem, all Judea, and all the region around the Jordan go out to him; they are baptized by him in the Jordan, confessing their sins; when he sees many Pharisees and Sadducees coming to his baptism, he calls them a brood of vipers and asks who warned them to flee from the wrath to come; he tells them to bear fruits worthy of repentance; he forbids them to think they have Abraham as father, because God is able to raise up children to Abraham from these stones; he says the ax is already laid to the root of the trees, so every tree that does not bear good fruit is cut down and thrown into the fire; he says he baptizes with water unto repentance, but He who is coming after him is mightier, whose sandals John is not worthy to carry, and that one will baptize with the Holy Spirit and fire"
  norms: "Repent, for the kingdom of heaven is at hand; prepare the way of the Lord; make His paths straight; confess sins while being baptized; bear fruits worthy of repentance; do not think to say, We have Abraham as our father; every tree which does not bear good fruit is cut down and thrown into the fire; John’s baptism is with water unto repentance"
  ending: "The span closes on John’s comparison of his water baptism unto repentance with the coming one’s baptism with the Holy Spirit and fire; the coming one does not appear; that baptism is not enacted; the Pharisees’ and Sadducees’ reply is not shown; the cutting of trees is announced as already prepared, not carried out"
moves:
  - id: M1
    description: "John preaches repentance in the wilderness of Judea and is identified as Isaiah’s voice that prepares the Lord’s way"
    operator: bound-contain
    roles:
      formBearer: "the way of the Lord / His paths"
      formServer: "John the Baptist"
      formDissolver: "none named"
      law: "Repent, for the kingdom of heaven is at hand; Prepare the way of the Lord; Make His paths straight"
    discriminators:
      telos: "Call hearers to repent because the kingdom of heaven is at hand, and prepare the way of the Lord"
      boundedness: "place: wilderness of Judea; command: repent, prepare the way, make His paths straight"
      trajectory: "ray"
      reference: "participation: John is the spoken-of wilderness voice, not the Lord whose way is prepared"
    witness: "MAT.3:1-MAT.3:3"
  - id: M2
    description: "Jerusalem, Judea, and the Jordan region go out to John and are baptized in the Jordan, confessing their sins"
    operator: bound-contain
    roles:
      formBearer: "Jerusalem, all Judea, and all the region around the Jordan"
      formServer: "John the Baptist"
      formDissolver: "none named"
      law: "they were baptized by him in the Jordan, confessing their sins"
    discriminators:
      telos: "Confession of sins under the baptism John administers in the Jordan"
      boundedness: "place: the Jordan; office: baptism by John"
      trajectory: "undecided"
      reference: "participation: the crowds receive John’s baptism while confessing"
    witness: "MAT.3:5-MAT.3:6"
  - id: M3
    description: "John questions Pharisees and Sadducees coming to his baptism, demands fruits of repentance, and warns that fruitless trees already stand under the ax"
    operator: test
    roles:
      formBearer: "the Pharisees and Sadducees coming to his baptism"
      formServer: "John the Baptist"
      formDissolver: "none named"
      law: "bear fruits worthy of repentance; do not think to say, We have Abraham as our father; every tree which does not bear good fruit is cut down and thrown into the fire"
    discriminators:
      telos: "Require fruits worthy of repentance and refuse a spoken Abrahamic exemption; fruitless trees are for cutting and fire"
      boundedness: "office/place: his baptism, to which they are coming; time: even now the ax is laid to the root; command: bear fruits worthy of repentance"
      trajectory: "ray"
      reference: "he blocks conflation of saying We have Abraham as our father with being Abraham’s children; God remains able to raise children from these stones"
    witness: "MAT.3:7-MAT.3:10"
  - id: M4
    description: "John limits his baptism to water unto repentance and ranks the coming one as the mightier baptizer with the Holy Spirit and fire"
    operator: bound-contain
    roles:
      formBearer: "John’s water baptism unto repentance"
      formServer: "He who is coming after John"
      formDissolver: "none named"
      law: "I indeed baptize you with water unto repentance; whose sandals I am not worthy to carry; He will baptize you with the Holy Spirit and fire"
    discriminators:
      telos: "Rank the coming one as mightier and name a baptism with the Holy Spirit and fire beyond John’s water baptism"
      boundedness: "office: John’s baptism limited to water unto repentance; unworthiness to carry sandals"
      trajectory: "ray"
      reference: "participation: John keeps his baptism distinct from the coming one’s and does not claim the mightier office"
    witness: "MAT.3:11"
  - id: M5
    description: "John turns the expected claim We have Abraham as our father by naming stones as the source from which God is able to raise up children to Abraham"
    operator: invert
    roles:
      formBearer: "the expected Abraham-father claim"
      formServer: "John the Baptist"
      formDissolver: "none named"
      law: "do not think to say, We have Abraham as our father; God is able to raise up children to Abraham from these stones"
    discriminators:
      telos: "turn the expected Abraham-father exemption so a ranking of children to Abraham reaches its hearers"
      boundedness: "these stones; the spoken claim they must not think"
      trajectory: "undecided"
      reference: "participation: stones remain stones, not identified as Abraham"
    witness: "MAT.3:9"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows the coming one arrive, the Spirit-and-fire baptism occur, or any reply from the Pharisees and Sadducees, while John’s camel-hair clothing and locust-and-honey diet remain unused by the moves."
  counterevidence: "Jerusalem, Judea, and the Jordan region actually go out, confess sins, and receive baptism, so the viper-and-ax address does not describe everyone who comes to John."
  failedScalePort: "Fire on fruitless trees and the coming baptism with fire share an image, but the span never restates the same relation at a second scale."
  falsify: "A close that enacted the coming baptism as the same as John’s water rite, or that accepted We have Abraham as our father as sufficient fruit, would revise the ranking and the test."
confidenceLedger:
  - id: c1
    claim: "John the Baptist came preaching in the wilderness of Judea and said, Repent, for the kingdom of heaven is at hand."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:1'}, {grade: OSB, ref: 'MAT.3:2'}]
    inference: null
  - id: c2
    claim: "The narrator identifies John as the one spoken of by the prophet Isaiah: the voice of one crying in the wilderness, Prepare the way of the Lord; Make His paths straight."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:3'}]
    inference: null
  - id: c3
    claim: "John was clothed in camel’s hair with a leather belt around his waist, and his food was locusts and wild honey."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:4'}]
    inference: null
  - id: c4
    claim: "Jerusalem, all Judea, and all the region around the Jordan went out to John and were baptized by him in the Jordan, confessing their sins."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:5'}, {grade: OSB, ref: 'MAT.3:6'}]
    inference: null
  - id: c5
    claim: "When John saw many of the Pharisees and Sadducees coming to his baptism, he called them Brood of vipers and asked who warned them to flee from the wrath to come."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:7'}]
    inference: null
  - id: c6
    claim: "John told them to bear fruits worthy of repentance and not to think to say, We have Abraham as our father, because God is able to raise up children to Abraham from these stones."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:8'}, {grade: OSB, ref: 'MAT.3:9'}]
    inference: null
  - id: c7
    claim: "John said even now the ax is laid to the root of the trees, and every tree which does not bear good fruit is cut down and thrown into the fire."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:10'}]
    inference: null
  - id: c8
    claim: "John said he baptizes with water unto repentance, but He who is coming after him is mightier, whose sandals John is not worthy to carry, and He will baptize with the Holy Spirit and fire."
    rating: attested
    evidence: [{grade: OSB, ref: 'MAT.3:11'}]
    inference: null
  - id: c10
    claim: "Reading brood of vipers as a form-dissolver verdict fails, because the insult names those coming to baptism and never shows them consuming a form or erasing its standard."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MAT.3:7'}]
    inference: "The tempting over-read takes the viper label as snake-mode; the span supplies only the address, not an enacted dissolving function."
  - id: c11
    claim: "The expected claim We have Abraham as our father is turned: God is able to raise up children to Abraham from these stones."
    rating: derived
    evidence: [{grade: OSB, ref: 'MAT.3:9'}]
    inference: "3:9 names the Abraham-father saying as what they must not think, then names stones as the alternative source of children to Abraham."
textDefects:
  []
projection:
  status: approved
  note: "The expected claim We have Abraham as our father is turned: God is able to raise up children to Abraham from these stones. John the Baptist came preaching in the wilderness of Judea and said, Repent, for the kingdom of heaven is at hand (Matthew 3:1–2). The narrator identifies John as the one spoken of by the prophet Isaiah: the voice of one crying in the wilderness, Prepare the way of the Lord; Make His paths straight (Matthew 3:3). John was clothed in camel’s hair with a leather belt around his waist, and his food was locusts and wild honey (Matthew 3:4)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c11]
  threadIds: [invert]
  threadClaims:
    invert: [c11]
---

# Matthew 3:1–11 — Symbolic Lens

**Span:** MAT.3:1–MAT.3:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Gospel narrative of John the Baptist’s wilderness preaching, Jordan baptism, rebuke of Pharisees and Sadducees, and announcement of a coming baptizer

**Actors and stated stakes:** John the Baptist, the prophet Isaiah (quoted), Jerusalem and all Judea and the region around the Jordan, Pharisees and Sadducees, God, Abraham, He who is coming after John, the Lord (in the Isaiah citation)

**Narrative or argumentative sequence:**

1. In those days John the Baptist comes preaching in the wilderness of Judea.
2. he says, Repent, for the kingdom of heaven is at hand.
3. the narrator identifies him as the one spoken of by Isaiah, a voice crying in the wilderness to prepare the way of the Lord and make His paths straight.
4. John is clothed in camel’s hair with a leather belt and eats locusts and wild honey.
5. Jerusalem, all Judea, and all the region around the Jordan go out to him.
6. they are baptized by him in the Jordan, confessing their sins.
7. when he sees many Pharisees and Sadducees coming to his baptism, he calls them a brood of vipers and asks who warned them to flee from the wrath to come.
8. he tells them to bear fruits worthy of repentance.
9. he forbids them to think they have Abraham as father, because God is able to raise up children to Abraham from these stones.
10. he says the ax is already laid to the root of the trees, so every tree that does not bear good fruit is cut down and thrown into the fire.
11. he says he baptizes with water unto repentance, but He who is coming after him is mightier, whose sandals John is not worthy to carry, and that one will baptize with the Holy Spirit and fire.

**Explicit norms and causes:** Repent, for the kingdom of heaven is at hand; prepare the way of the Lord; make His paths straight; confess sins while being baptized; bear fruits worthy of repentance; do not think to say, We have Abraham as our father; every tree which does not bear good fruit is cut down and thrown into the fire; John’s baptism is with water unto repentance

**Ending or unresolved state:** The span closes on John’s comparison of his water baptism unto repentance with the coming one’s baptism with the Holy Spirit and fire; the coming one does not appear; that baptism is not enacted; the Pharisees’ and Sadducees’ reply is not shown; the cutting of trees is announced as already prepared, not carried out

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| John preaches repentance in the wilderness of Judea and is identified as Isaiah’s voice that prepares the Lord’s way | bound / contain; law = Repent, for the kingdom of heaven is at hand; Prepare the way of the Lord; Make His paths straight | telos: Call hearers to repent because the kingdom of heaven is at hand, and prepare the way of the Lord; boundedness: place: wilderness of Judea; command: repent, prepare the way, make His paths straight; trajectory: ray; reference: participation: John is the spoken-of wilderness voice, not the Lord whose way is prepared | MAT.3:1-MAT.3:3 |
| Jerusalem, Judea, and the Jordan region go out to John and are baptized in the Jordan, confessing their sins | bound / contain; law = they were baptized by him in the Jordan, confessing their sins | telos: Confession of sins under the baptism John administers in the Jordan; boundedness: place: the Jordan; office: baptism by John; trajectory: undecided; reference: participation: the crowds receive John’s baptism while confessing | MAT.3:5-MAT.3:6 |
| John questions Pharisees and Sadducees coming to his baptism, demands fruits of repentance, and warns that fruitless trees already stand under the ax | test; law = bear fruits worthy of repentance; do not think to say, We have Abraham as our father; every tree which does not bear good fruit is cut down and thrown into the fire | telos: Require fruits worthy of repentance and refuse a spoken Abrahamic exemption; fruitless trees are for cutting and fire; boundedness: office/place: his baptism, to which they are coming; time: even now the ax is laid to the root; command: bear fruits worthy of repentance; trajectory: ray; reference: he blocks conflation of saying We have Abraham as our father with being Abraham’s children; God remains able to raise children from these stones | MAT.3:7-MAT.3:10 |
| John limits his baptism to water unto repentance and ranks the coming one as the mightier baptizer with the Holy Spirit and fire | bound / contain; law = I indeed baptize you with water unto repentance; whose sandals I am not worthy to carry; He will baptize you with the Holy Spirit and fire | telos: Rank the coming one as mightier and name a baptism with the Holy Spirit and fire beyond John’s water baptism; boundedness: office: John’s baptism limited to water unto repentance; unworthiness to carry sandals; trajectory: ray; reference: participation: John keeps his baptism distinct from the coming one’s and does not claim the mightier office | MAT.3:11 |
| John turns the expected claim We have Abraham as our father by naming stones as the source from which God is able to raise up children to Abraham | invert; law = do not think to say, We have Abraham as our father; God is able to raise up children to Abraham from these stones | telos: turn the expected Abraham-father exemption so a ranking of children to Abraham reaches its hearers; boundedness: these stones; the spoken claim they must not think; trajectory: undecided; reference: participation: stones remain stones, not identified as Abraham | MAT.3:9 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows the coming one arrive, the Spirit-and-fire baptism occur, or any reply from the Pharisees and Sadducees, while John’s camel-hair clothing and locust-and-honey diet remain unused by the moves.
- **Counterevidence or residue:** Jerusalem, Judea, and the Jordan region actually go out, confess sins, and receive baptism, so the viper-and-ax address does not describe everyone who comes to John.
- **Failed scale port:** Fire on fruitless trees and the coming baptism with fire share an image, but the span never restates the same relation at a second scale.
- **What would falsify or revise the reading:** A close that enacted the coming baptism as the same as John’s water rite, or that accepted We have Abraham as our father as sufficient fruit, would revise the ranking and the test.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| John the Baptist came preaching in the wilderness of Judea and said, Repent, for the kingdom of heaven is at hand. | attested | MAT.3:1, MAT.3:2 | Direct |
| The narrator identifies John as the one spoken of by the prophet Isaiah: the voice of one crying in the wilderness, Prepare the way of the Lord; Make His paths straight. | attested | MAT.3:3 | Direct |
| John was clothed in camel’s hair with a leather belt around his waist, and his food was locusts and wild honey. | attested | MAT.3:4 | Direct |
| Jerusalem, all Judea, and all the region around the Jordan went out to John and were baptized by him in the Jordan, confessing their sins. | attested | MAT.3:5, MAT.3:6 | Direct |
| When John saw many of the Pharisees and Sadducees coming to his baptism, he called them Brood of vipers and asked who warned them to flee from the wrath to come. | attested | MAT.3:7 | Direct |
| John told them to bear fruits worthy of repentance and not to think to say, We have Abraham as our father, because God is able to raise up children to Abraham from these stones. | attested | MAT.3:8, MAT.3:9 | Direct |
| John said even now the ax is laid to the root of the trees, and every tree which does not bear good fruit is cut down and thrown into the fire. | attested | MAT.3:10 | Direct |
| John said he baptizes with water unto repentance, but He who is coming after him is mightier, whose sandals John is not worthy to carry, and He will baptize with the Holy Spirit and fire. | attested | MAT.3:11 | Direct |
| Reading brood of vipers as a form-dissolver verdict fails, because the insult names those coming to baptism and never shows them consuming a form or erasing its standard. | speculative | MAT.3:7 | The tempting over-read takes the viper label as snake-mode; the span supplies only the address, not an enacted dissolving function. |
| The expected claim We have Abraham as our father is turned: God is able to raise up children to Abraham from these stones. | derived | MAT.3:9 | 3:9 names the Abraham-father saying as what they must not think, then names stones as the alternative source of children to Abraham. |
