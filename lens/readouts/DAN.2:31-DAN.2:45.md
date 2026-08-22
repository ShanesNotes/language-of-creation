---
schemaId: loc.lens-readout.v1
pericopeId: DAN.2:31-DAN.2:45
citation: "Daniel 2:31–45"
bookCode: DAN
chapterIds: [DAN.2]
historicalArc:
  genre: "Dream retelling plus interpretation speech addressed to a king"
  actors: "unnamed speaker using we, the king, the God of heaven, the great image, a stone cut without hands, successive kingdoms, those kings, children of men, wild animals of the field, birds of heaven"
  sequence: "The king saw and beheld one great image, very large, excellent in appearance, standing before him, its vision fearful; its head was fine gold, its hands, chest, and arms silver, its stomach and thighs copper, its legs iron, its feet partly iron and partly clay; a stone cut out of a mountain without hands struck the image on its feet of iron and clay and ground them to powder; at once the clay, iron, copper, silver, and gold were like dust from the summer threshing floor, a great force of wind blew them away, and their place was not to be found; the stone that struck the image became a great mountain and filled all the earth; the speaker says this is the dream and we will tell its interpretation before the king; the king is a king of kings to whom the God of heaven has given a strong, mighty, and highly regarded kingdom; in every place the children of men live, with the wild animals of the field and the birds of heaven, He put them all in the king's hand and made him lord of them all; the king is the head made of gold; after him another kingdom shall arise, inferior to his, then a third kingdom of copper which shall rule over all the earth; a fourth kingdom as strong as iron shall arise, and as iron breaks in pieces and subdues everything, so it shall break in pieces and subdue all things; the feet and toes partly clay and partly iron mean the kingdom shall be divided, yet the strength of the iron shall be in it, mixed with clay; part of the kingdom shall be strong and part broken; they shall mingle with the seed of men but will not adhere to one another, just as iron does not mix with clay; in the times of those kings the God of heaven will raise up a kingdom that shall never be destroyed, shall not be left to another people, will break in pieces and crush all these kingdoms, and will stand forever; the stone cut out of the mountain without hands ground to powder the clay, iron, copper, silver, and gold; the great God has made known to the king what must come to pass after this; the dream is true and its interpretation is trustworthy"
  norms: "The God of heaven has given the king his kingdom; the speaker will tell the interpretation before the king; the raised kingdom shall never be destroyed and shall not be left to another people; these things must come to pass after this; the dream is true and its interpretation is trustworthy"
  ending: "The speaker closes by saying the great God has made known what must come to pass after this, and that the dream is true and its interpretation trustworthy; the span does not show the king's reply or any later fulfillment"
moves:
  - id: M1
    description: "A stone cut out of a mountain without hands strikes the great image on its feet of iron and clay, grinds the clay and metals to powder the wind blows away, and becomes a great mountain filling all the earth"
    operator: invert
    roles:
      formBearer: "the great image"
      formServer: "none named"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "the image's place is not to be found, and the stone fills all the earth"
      boundedness: "the king saw this; the stone is cut out of a mountain without hands and strikes the feet of iron and clay"
      trajectory: "undecided"
      reference: "undecided"
    witness: "DAN.2:31-DAN.2:35"
  - id: M2
    description: "The fourth kingdom, as strong as iron that breaks in pieces and subdues all things, is divided: feet and toes partly iron and partly clay, mingling with the seed of men but not adhering"
    operator: transgress
    roles:
      formBearer: "the divided fourth kingdom"
      formServer: "none named"
      formDissolver: "none named"
      law: "iron does not mix with clay"
    discriminators:
      telos: "undecided"
      boundedness: "the kingdom shall be divided; iron does not mix with clay"
      trajectory: "ray"
      reference: "attempted conflation fails; they will not adhere"
    witness: "DAN.2:40-DAN.2:43"
  - id: M3
    description: "The God of heaven raises a kingdom that shall never be destroyed, shall not be left to another people, crushes the other kingdoms, and will stand forever"
    operator: bound-contain
    roles:
      formBearer: "the kingdom the God of heaven will raise"
      formServer: "the God of heaven"
      formDissolver: "none named"
      law: "it shall never be destroyed, shall not be left to another people, and will stand forever"
    discriminators:
      telos: "a kingdom that shall never be destroyed and will stand forever, crushing all these kingdoms"
      boundedness: "in the times of those kings; never be destroyed; not left to another people; stands forever"
      trajectory: "undecided"
      reference: "participation"
    witness: "DAN.2:44-DAN.2:45"
philology:
  - term: "without hands"
    rootFamily: "repeated formula in the vision and the interpretation"
    grammaticalWork: "marks how the stone is cut and is restated as the hinge of the interpretation"
    translationGap: "the stored English does not gloss hands further"
    status: "attested"
  - term: "mingle / adhere / mix"
    rootFamily: "one sentence sets three English verbs plus a just-as clause"
    grammaticalWork: "maps mingling with the seed of men onto iron's failure to mix with clay"
    translationGap: "the file does not give source-language verbs"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The vision-event does not name who cuts the stone or who sends the wind, and the span does not name the speaker or show the king's reply."
  counterevidence: "The iron kingdom and the God-of-heaven kingdom both break in pieces, and both the copper kingdom and the stone are said to cover all the earth, so breaking and totality do not by themselves mark the last kingdom."
  failedScalePort: "The image-to-kingdom decoding stays inside one dream and its interpretation and does not enact the same strike-and-fill relation at a second bodily or household scale in this span."
  falsify: "If the mixed parts were said to adhere, or if the raised kingdom were left to another people, the failed-mixture and never-destroyed contrast would have to be revised."
confidenceLedger:
  - id: c1
    claim: "The king saw one great image, very large, excellent in appearance, standing before him, and its vision was fearful."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:31'}]
    inference: null
  - id: c2
    claim: "The image had a head of fine gold; hands, chest, and arms of silver; stomach and thighs of copper; legs of iron; and feet partly iron and partly clay."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:32'}, {grade: OSB, ref: 'DAN.2:33'}]
    inference: null
  - id: c3
    claim: "A stone cut out of a mountain without hands struck the image on its feet of iron and clay and ground them to powder."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:34'}]
    inference: null
  - id: c4
    claim: "The clay, iron, copper, silver, and gold became like dust from the summer threshing floor; a great force of wind blew them away, and their place was not to be found."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:35'}]
    inference: null
  - id: c5
    claim: "The stone that struck the image became a great mountain and filled all the earth."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:35'}]
    inference: null
  - id: c6
    claim: "The God of heaven has given the king a strong, mighty, and highly regarded kingdom, put the children of men, wild animals, and birds of heaven in his hand, and made him lord of them all; the king is the head made of gold."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:37'}, {grade: OSB, ref: 'DAN.2:38'}]
    inference: null
  - id: c7
    claim: "A fourth kingdom as strong as iron shall break in pieces and subdue all things."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:40'}]
    inference: null
  - id: c8
    claim: "The kingdom of the feet and toes shall be divided, with the strength of the iron in it mixed with clay, part strong and part broken."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:41'}, {grade: OSB, ref: 'DAN.2:42'}]
    inference: null
  - id: c9
    claim: "They shall mingle with the seed of men, but they will not adhere to one another, just as iron does not mix with clay."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:43'}]
    inference: null
  - id: c10
    claim: "In the times of those kings the God of heaven will raise up a kingdom that shall never be destroyed, shall not be left to another people, will break in pieces and crush all these kingdoms, and will stand forever."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:44'}]
    inference: null
  - id: c11
    claim: "The great God has made known to the king what must come to pass after this; the dream is true, and its interpretation is trustworthy."
    rating: attested
    evidence: [{grade: OSB, ref: 'DAN.2:45'}]
    inference: null
  - id: c14
    claim: "The expected ranking of the great standing image is reversed: a stone cut without hands grinds it to powder and becomes a mountain filling all the earth."
    rating: derived
    evidence: [{grade: OSB, ref: 'DAN.2:31'}, {grade: OSB, ref: 'DAN.2:34'}, {grade: OSB, ref: 'DAN.2:35'}]
    inference: "2:31 names the great standing image; 2:34–35 grind it to powder and turn the striking stone into a mountain that fills the earth."
textDefects:
  - ref: DAN.2:38
    kind: mash
    note: "hyphen glues a clause boundary"
projection:
  status: approved
  note: "The expected ranking of the great standing image is reversed: a stone cut without hands grinds it to powder and becomes a mountain filling all the earth. The king saw one great image, very large, excellent in appearance, standing before him, and its vision was fearful (Daniel 2:31). The image had a head of fine gold; hands, chest, and arms of silver; stomach and thighs of copper; legs of iron; and feet partly iron and partly clay (Daniel 2:32–33). A stone cut out of a mountain without hands struck the image on its feet of iron and clay and ground them to powder (Daniel 2:34)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c14]
  threadIds: [invert]
  threadClaims:
    invert: [c14]
---

# Daniel 2:31–45 — Symbolic Lens

**Span:** DAN.2:31–DAN.2:45  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Dream retelling plus interpretation speech addressed to a king

**Actors and stated stakes:** unnamed speaker using we, the king, the God of heaven, the great image, a stone cut without hands, successive kingdoms, those kings, children of men, wild animals of the field, birds of heaven

**Narrative or argumentative sequence:**

1. The king saw and beheld one great image, very large, excellent in appearance, standing before him, its vision fearful.
2. its head was fine gold, its hands, chest, and arms silver, its stomach and thighs copper, its legs iron, its feet partly iron and partly clay.
3. a stone cut out of a mountain without hands struck the image on its feet of iron and clay and ground them to powder.
4. at once the clay, iron, copper, silver, and gold were like dust from the summer threshing floor, a great force of wind blew them away, and their place was not to be found.
5. the stone that struck the image became a great mountain and filled all the earth.
6. the speaker says this is the dream and we will tell its interpretation before the king.
7. the king is a king of kings to whom the God of heaven has given a strong, mighty, and highly regarded kingdom.
8. in every place the children of men live, with the wild animals of the field and the birds of heaven, He put them all in the king's hand and made him lord of them all.
9. the king is the head made of gold.
10. after him another kingdom shall arise, inferior to his, then a third kingdom of copper which shall rule over all the earth.
11. a fourth kingdom as strong as iron shall arise, and as iron breaks in pieces and subdues everything, so it shall break in pieces and subdue all things.
12. the feet and toes partly clay and partly iron mean the kingdom shall be divided, yet the strength of the iron shall be in it, mixed with clay.
13. part of the kingdom shall be strong and part broken.
14. they shall mingle with the seed of men but will not adhere to one another, just as iron does not mix with clay.
15. in the times of those kings the God of heaven will raise up a kingdom that shall never be destroyed, shall not be left to another people, will break in pieces and crush all these kingdoms, and will stand forever.
16. the stone cut out of the mountain without hands ground to powder the clay, iron, copper, silver, and gold.
17. the great God has made known to the king what must come to pass after this.
18. the dream is true and its interpretation is trustworthy.

**Explicit norms and causes:** The God of heaven has given the king his kingdom; the speaker will tell the interpretation before the king; the raised kingdom shall never be destroyed and shall not be left to another people; these things must come to pass after this; the dream is true and its interpretation is trustworthy

**Ending or unresolved state:** The speaker closes by saying the great God has made known what must come to pass after this, and that the dream is true and its interpretation trustworthy; the span does not show the king's reply or any later fulfillment

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| A stone cut out of a mountain without hands strikes the great image on its feet of iron and clay, grinds the clay and metals to powder the wind blows away, and becomes a great mountain filling all the earth | invert; law = none named | telos: the image's place is not to be found, and the stone fills all the earth; boundedness: the king saw this; the stone is cut out of a mountain without hands and strikes the feet of iron and clay; trajectory: undecided; reference: undecided | DAN.2:31-DAN.2:35 |
| The fourth kingdom, as strong as iron that breaks in pieces and subdues all things, is divided: feet and toes partly iron and partly clay, mingling with the seed of men but not adhering | transgress; law = iron does not mix with clay | telos: undecided; boundedness: the kingdom shall be divided; iron does not mix with clay; trajectory: ray; reference: attempted conflation fails; they will not adhere | DAN.2:40-DAN.2:43 |
| The God of heaven raises a kingdom that shall never be destroyed, shall not be left to another people, crushes the other kingdoms, and will stand forever | bound / contain; law = it shall never be destroyed, shall not be left to another people, and will stand forever | telos: a kingdom that shall never be destroyed and will stand forever, crushing all these kingdoms; boundedness: in the times of those kings; never be destroyed; not left to another people; stands forever; trajectory: undecided; reference: participation | DAN.2:44-DAN.2:45 |

## Philology notes

- **Term or formula:** without hands.
- **Root-family or textual relation:** repeated formula in the vision and the interpretation.
- **Grammatical work performed:** marks how the stone is cut and is restated as the hinge of the interpretation.
- **Translation gap and verification status:** the stored English does not gloss hands further; attested.

- **Term or formula:** mingle / adhere / mix.
- **Root-family or textual relation:** one sentence sets three English verbs plus a just-as clause.
- **Grammatical work performed:** maps mingling with the seed of men onto iron's failure to mix with clay.
- **Translation gap and verification status:** the file does not give source-language verbs; attested.


## Resistance log

- **Unexpressed detail or register:** The vision-event does not name who cuts the stone or who sends the wind, and the span does not name the speaker or show the king's reply.
- **Counterevidence or residue:** The iron kingdom and the God-of-heaven kingdom both break in pieces, and both the copper kingdom and the stone are said to cover all the earth, so breaking and totality do not by themselves mark the last kingdom.
- **Failed scale port:** The image-to-kingdom decoding stays inside one dream and its interpretation and does not enact the same strike-and-fill relation at a second bodily or household scale in this span.
- **What would falsify or revise the reading:** If the mixed parts were said to adhere, or if the raised kingdom were left to another people, the failed-mixture and never-destroyed contrast would have to be revised.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The king saw one great image, very large, excellent in appearance, standing before him, and its vision was fearful. | attested | DAN.2:31 | Direct |
| The image had a head of fine gold; hands, chest, and arms of silver; stomach and thighs of copper; legs of iron; and feet partly iron and partly clay. | attested | DAN.2:32, DAN.2:33 | Direct |
| A stone cut out of a mountain without hands struck the image on its feet of iron and clay and ground them to powder. | attested | DAN.2:34 | Direct |
| The clay, iron, copper, silver, and gold became like dust from the summer threshing floor; a great force of wind blew them away, and their place was not to be found. | attested | DAN.2:35 | Direct |
| The stone that struck the image became a great mountain and filled all the earth. | attested | DAN.2:35 | Direct |
| The God of heaven has given the king a strong, mighty, and highly regarded kingdom, put the children of men, wild animals, and birds of heaven in his hand, and made him lord of them all; the king is the head made of gold. | attested | DAN.2:37, DAN.2:38 | Direct |
| A fourth kingdom as strong as iron shall break in pieces and subdue all things. | attested | DAN.2:40 | Direct |
| The kingdom of the feet and toes shall be divided, with the strength of the iron in it mixed with clay, part strong and part broken. | attested | DAN.2:41, DAN.2:42 | Direct |
| They shall mingle with the seed of men, but they will not adhere to one another, just as iron does not mix with clay. | attested | DAN.2:43 | Direct |
| In the times of those kings the God of heaven will raise up a kingdom that shall never be destroyed, shall not be left to another people, will break in pieces and crush all these kingdoms, and will stand forever. | attested | DAN.2:44 | Direct |
| The great God has made known to the king what must come to pass after this; the dream is true, and its interpretation is trustworthy. | attested | DAN.2:45 | Direct |
| The expected ranking of the great standing image is reversed: a stone cut without hands grinds it to powder and becomes a mountain filling all the earth. | derived | DAN.2:31, DAN.2:34, DAN.2:35 | 2:31 names the great standing image; 2:34–35 grind it to powder and turn the striking stone into a mountain that fills the earth. |
