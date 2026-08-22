---
schemaId: loc.lens-readout.v1
pericopeId: ISA.7:10-ISA.8:10
citation: "Isaiah 7:10–8:10"
bookCode: ISA
chapterIds: [ISA.7, ISA.8]
historicalArc:
  genre: "prophetic dialogue and oracles to Ahaz, the house of David, Isaiah, this people, and the Gentiles"
  actors: "the Lord, Ahaz, Isaiah, the house of David, the virgin, the Son named Immanuel, the Child, the two kings, the king of Assyria, the fly that rules over part of the river of Egypt, the bee in the land of Assyria, a man left in the land, the prophetess, the son named Quickly Despoil Swiftly Plunder, Uriah, Zechariah the son of Berechiah, this people, Rezin, Remaliah's son, every man in Judah able to raise his head, the Gentiles, God with us, the Lord God"
  sequence: "The Lord adds a word to Ahaz, telling him to ask a sign from the Lord his God, either in the depth or in the height above; Ahaz says he will not ask, nor will he tempt the Lord; Isaiah tells the house of David they weary men and asks whether they will weary the Lord also; therefore the Lord Himself will give a sign: the virgin shall conceive and bear a Son, and they shall call His name Immanuel; butter and honey He shall eat before He knows to prefer evil or choose the good; before the Child knows good or evil, He refuses the evil to choose the good, and the land feared because of the two kings will be abandoned; but God will bring the king of Assyria upon Ahaz, his people, and his father's house, days that have not yet come, from the days Ephraim took away from Judah the king of the Assyrians; in that day the Lord will whistle for the fly that rules over part of the river of Egypt and for the bee in the land of Assyria; they will come and rest in ravines, rock-clefts, caves, crevices, and every tree; the Lord will shave the head, the hair of the legs, and the beard with a large blood-drenched razor belonging to the king of Assyria beyond the river; a man will rear a heifer and two sheep, and everyone left in the land will eat butter and honey from the abundance of their milk; wherever there could be a thousand vines worth a thousand shekels of silver, it will be barren land with thorn-plants, and men will enter there with bows and arrows; every mountain shall be plowed, and there shall be no fear there from barren land and thorn-plants, for it will be pasture for sheep and a place for oxen to roam; the Lord tells Isaiah to take a large new book and write on it with a man's pen concerning making a swift plunder of spoils, for it is near at hand, and to make witnesses of faithful men, Uriah and Zechariah son of Berechiah; Isaiah went to the prophetess, and she conceived and bore a son named Quickly Despoil, Swiftly Plunder; before the child shall know how to call for his father and mother, one shall take the power of Damascus and the spoils of Samaria in the presence of the king of Assyria; because this people did not choose the water of Siloam that flows quietly, but chose Rezin and Remaliah's son to be king over them, the Lord brings the mighty and abundant water of the river, the king of the Assyrians and his glory, up over every ravine and over all their walls; he takes away from Judah every man able to raise his head or accomplish anything, and his encampment will fill the breadth of Your land, O God with us; the Gentiles, to the very ends of the earth, are told to know this and be defeated although strong, and to be defeated again if they should be strong again; whatever counsel they take, the Lord will scatter it abroad, and whatever word they speak will not continue among them, for the Lord God is with us."
  norms: "Ahaz is told to ask a sign for himself from the Lord his God, in the depth or in the height above; Ahaz states he will not tempt the Lord; the house of David is told to hear; the Lord Himself will give the sign and they shall call the Son Immanuel; Isaiah must take a large new book, write the near plunder with a man's pen, and make faithful witnesses; the child's name is to be Quickly Despoil, Swiftly Plunder; this people did not choose the water of Siloam that flows quietly; Gentiles are told to know this and be defeated."
  ending: "The span closes by telling the Gentiles they will be defeated and that their counsel and spoken word will not continue, because the Lord God is with us. The Child's growth in knowledge, the taking of Damascus and Samaria, the Assyrian coming, and the filling of the land are announced as coming or near, not shown as finished. Ahaz never asks the sign."
moves:
  - id: M1
    description: "offer Ahaz a sign from the Lord his God in the depth or in the height above; Ahaz refuses to ask"
    operator: test
    roles:
      formBearer: "Ahaz"
      formServer: "the Lord offering the sign"
      formDissolver: "none named"
      law: "ask a sign from the Lord your God; Ahaz states he will not tempt the Lord"
    discriminators:
      telos: "Ahaz is to ask a sign for himself from the Lord his God"
      boundedness: "the sign is from the Lord his God, either in the depth or in the height above"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.7:10-ISA.7:12"
  - id: M2
    description: "charge the house of David with wearying the Lord and give the Immanuel sign on the Child's knowing-horizon"
    operator: invert
    roles:
      formBearer: "the house of David"
      formServer: "the Lord giving the sign; the Child who refuses the evil to choose the good"
      formDissolver: "none named"
      law: "the Lord Himself will give the sign; they shall call His name Immanuel; the Child refuses the evil to choose the good"
    discriminators:
      telos: "the Lord Himself gives a sign, and before the Child knows good or evil the land feared because of the two kings will be abandoned"
      boundedness: "the Child's not-yet-knowing good or evil; the name Immanuel"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.7:13-ISA.7:16"
  - id: M3
    description: "bring the king of Assyria upon Ahaz's house, whistle for the fly and the bee, shave with Assyria's razor, and leave vine-land barren with thorns as pasture"
    operator: invert
    roles:
      formBearer: "Ahaz, his people, and his father's house"
      formServer: "the Lord who whistles and shaves"
      formDissolver: "the king of Assyria as fly, bee, and blood-drenched razor under the Lord's hand"
      law: "God will bring the king of Assyria upon Ahaz, his people, and his father's house"
    discriminators:
      telos: "after the feared land is to be abandoned, God brings the king of Assyria upon Ahaz's house and the Lord shaves with that king's razor"
      boundedness: "in that day; the razor belongs to the king of Assyria beyond the river; the Lord whistles for fly and bee"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.7:17-ISA.7:25"
  - id: M4
    description: "write the near plunder in a large new book with faithful witnesses and name the prophetess's son Quickly Despoil, Swiftly Plunder"
    operator: bound-contain
    roles:
      formBearer: "the written word of near plunder; the named child"
      formServer: "Isaiah, the prophetess, Uriah, and Zechariah son of Berechiah"
      formDissolver: "none named"
      law: "write with a man's pen concerning making a swift plunder of spoils, for it is near at hand; call his name Quickly Despoil, Swiftly Plunder"
    discriminators:
      telos: "record a near swift plunder so that before the child can call father and mother, Damascus's power and Samaria's spoils are taken in the presence of the king of Assyria"
      boundedness: "a large new book; a man's pen; faithful witnesses; before the child shall know how to call for his father and mother"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.8:1-ISA.8:4"
  - id: M5
    description: "this people refuse the quiet water of Siloam and choose Rezin and Remaliah's son; the Lord therefore brings the Assyrian river over ravines and walls"
    operator: transgress
    roles:
      formBearer: "this people / Judah"
      formServer: "none named"
      formDissolver: "this people choosing Rezin and Remaliah's son as king"
      law: "the water of Siloam that flows quietly, not Rezin and Remaliah's son as king"
    discriminators:
      telos: "because they did not choose Siloam, the Lord brings the mighty river, the king of the Assyrians, over ravines and walls and takes Judah's capable men"
      boundedness: "Siloam is the refused quiet water; the river comes up over every ravine and walks over all walls"
      trajectory: "ray"
      reference: "the river is named as the king of the Assyrians and his glory, not as a copy conflated with Siloam"
    witness: "ISA.8:5-ISA.8:8"
  - id: M6
    description: "tell the Gentiles they will be defeated although strong, and scatter their counsel because the Lord God is with us"
    operator: invert
    roles:
      formBearer: "the Gentiles and their counsel"
      formServer: "the Lord God who is with us"
      formDissolver: "none named"
      law: "the Lord God is with us; Gentile counsel and spoken word will not continue"
    discriminators:
      telos: "Gentiles are to be defeated, and their counsel is scattered, because the Lord God is with us"
      boundedness: "addressed to Gentiles to the very ends of the earth; the named ground is the Lord God is with us"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.8:9-ISA.8:10"
philology:
  - term: "tempt the Lord"
    rootFamily: "ISA.7:12 answers ISA.7:11's command to ask a sign"
    grammaticalWork: "Ahaz refuses the commanded sign-ask by naming it as tempting the Lord"
    translationGap: "stored English uses tempt, not test; no in-span gloss of the verb"
    status: "attested"
  - term: "butter and honey"
    rootFamily: "ISA.7:15 repeated at ISA.7:22"
    grammaticalWork: "the same food-pair feeds the Child before He knows good or evil and everyone left in the land from a heifer and two sheep"
    translationGap: "none claimed; stored English repeats the pair without glossing it"
    status: "attested"
  - term: "before the Child knows / before the child shall know"
    rootFamily: "ISA.7:16 and ISA.8:4"
    grammaticalWork: "each named child's not-yet-knowing times a near taking of land or spoils"
    translationGap: "none claimed"
    status: "attested"
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the two kings of the feared land, never shows either named child growing up, and leaves opaque the clause that Ephraim took away from Judah the king of the Assyrians."
  counterevidence: "Ahaz cites a rule against tempting the Lord, which resists treating his refusal as simple disobedience; butter and honey feed both the sign-child and the leftover people in a thorn-land; the Lord God is with us while the Assyrian encampment fills that same land."
  failedScalePort: "The child's not-yet-knowing deadline and the Siloam-versus-river contrast stay inside one political crisis and do not show the same relation at a second scale in this span."
  falsify: "The reading would be revised if Ahaz's refusal were accepted in-span as obedience, if the two named children were identified as one person, or if the Gentile-defeat close cancelled the Assyrian flood instead of addressing a different audience."
confidenceLedger:
  - id: c1
    claim: "The Lord tells Ahaz to ask a sign for himself from the Lord his God, either in the depth or in the height above."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:11'}]
    inference: null
  - id: c2
    claim: "Ahaz says he will not ask, nor will he tempt the Lord."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:12'}]
    inference: null
  - id: c3
    claim: "Isaiah tells the house of David they weary men and asks whether they will weary the Lord also."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:13'}]
    inference: null
  - id: c4
    claim: "The Lord Himself will give a sign: the virgin shall conceive and bear a Son, and they shall call His name Immanuel."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:14'}]
    inference: null
  - id: c5
    claim: "Butter and honey He shall eat before He knows to prefer evil or choose the good."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:15'}]
    inference: null
  - id: c6
    claim: "Before the Child knows good or evil, He refuses the evil to choose the good, and the land feared because of the two kings will be abandoned."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:16'}]
    inference: null
  - id: c7
    claim: "God will bring the king of Assyria upon Ahaz, his people, and his father's house."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:17'}]
    inference: null
  - id: c8
    claim: "In that day the Lord will whistle for the fly that rules over part of the river of Egypt and for the bee in the land of Assyria."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:18'}]
    inference: null
  - id: c9
    claim: "The Lord will shave the head, the hair of the legs, and the beard with a large and blood-drenched razor belonging to the king of Assyria beyond the river."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:20'}]
    inference: null
  - id: c10
    claim: "From the abundance of milk of a heifer and two sheep, everyone left in the land will eat butter and honey."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:22'}]
    inference: null
  - id: c11
    claim: "Wherever there could be a thousand vines worth a thousand shekels of silver, it will be a barren land with thorn-plants."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.7:23'}]
    inference: null
  - id: c12
    claim: "The Lord tells Isaiah to take a large new book and write on it with a man's pen concerning making a swift plunder of spoils, for it is near at hand."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.8:1'}]
    inference: null
  - id: c13
    claim: "Isaiah is to make witnesses for the Lord of faithful men: Uriah and Zechariah, the son of Berechiah."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.8:2'}]
    inference: null
  - id: c14
    claim: "Isaiah went to the prophetess, and she conceived and bore a son, and the Lord said to call his name Quickly Despoil, Swiftly Plunder."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.8:3'}]
    inference: null
  - id: c15
    claim: "Before the child shall know how to call for his father and mother, one shall take the power of Damascus and the spoils of Samaria in the presence of the king of Assyria."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.8:4'}]
    inference: null
  - id: c16
    claim: "This people did not choose the water of Siloam that flows quietly, but chose Rezin and Remaliah's son to be king over them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.8:6'}]
    inference: null
  - id: c17
    claim: "The Lord brings upon them the mighty and abundant water of the river, the king of the Assyrians and his glory, who shall come up over every ravine and walk over all their walls."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.8:7'}]
    inference: null
  - id: c18
    claim: "He shall take away from Judah every man able to raise his head or accomplish anything, and his encampment will fill the breadth of Your land, O God with us."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.8:8'}]
    inference: null
  - id: c19
    claim: "The Gentiles, to the very ends of the earth, are told to know this and be defeated although they are strong, and to be defeated again if they should be strong again."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.8:9'}]
    inference: null
  - id: c20
    claim: "Whatever counsel they take, the Lord will scatter it abroad, and whatever word they speak will not continue among them, for the Lord God is with us."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.8:10'}]
    inference: null
  - id: c23
    claim: "The untranslated name Immanuel is not in-span identified with the later vocative God with us or with the clause the Lord God is with us."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ISA.7:14'}, {grade: OSB, ref: 'ISA.8:8'}, {grade: OSB, ref: 'ISA.8:10'}]
    inference: "The tempting over-read equates the named Son with God present in the land, but the stored English never glosses Immanuel, and 8:8–10 use God with us while Assyria fills the land and as the reason Gentile counsel fails."
  - id: c30
    claim: "Ahaz is told to ask a sign from the Lord his God, and he says he will not ask, nor tempt the Lord."
    rating: derived
    evidence: [{grade: OSB, ref: 'ISA.7:11'}, {grade: OSB, ref: 'ISA.7:12'}]
    inference: "7:11 commands him to ask a sign; 7:12 records the refusal."
textDefects:
  - ref: ISA.7:17
    kind: mash
    note: "house-days glues father's house to days"
  - ref: ISA.7:20
    kind: mash
    note: "shave-with and river-the glue words across the razor clause"
projection:
  status: approved
  note: "Ahaz is told to ask a sign from the Lord his God, and he says he will not ask, nor tempt the Lord. The Lord tells Ahaz to ask a sign for himself from the Lord his God, either in the depth or in the height above (Isaiah 7:11). Isaiah tells the house of David they weary men and asks whether they will weary the Lord also (Isaiah 7:13). The Lord Himself will give a sign: the virgin shall conceive and bear a Son, and they shall call His name Immanuel (Isaiah 7:14). Butter and honey He shall eat before He knows to prefer evil or choose the good (Isaiah 7:15)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c30]
  threadIds: [test]
  threadClaims:
    test: [c30]
---

# Isaiah 7:10–8:10 — Symbolic Lens

**Span:** ISA.7:10–ISA.8:10  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** prophetic dialogue and oracles to Ahaz, the house of David, Isaiah, this people, and the Gentiles

**Actors and stated stakes:** the Lord, Ahaz, Isaiah, the house of David, the virgin, the Son named Immanuel, the Child, the two kings, the king of Assyria, the fly that rules over part of the river of Egypt, the bee in the land of Assyria, a man left in the land, the prophetess, the son named Quickly Despoil Swiftly Plunder, Uriah, Zechariah the son of Berechiah, this people, Rezin, Remaliah's son, every man in Judah able to raise his head, the Gentiles, God with us, the Lord God

**Narrative or argumentative sequence:**

1. The Lord adds a word to Ahaz, telling him to ask a sign from the Lord his God, either in the depth or in the height above.
2. Ahaz says he will not ask, nor will he tempt the Lord.
3. Isaiah tells the house of David they weary men and asks whether they will weary the Lord also.
4. therefore the Lord Himself will give a sign: the virgin shall conceive and bear a Son, and they shall call His name Immanuel.
5. butter and honey He shall eat before He knows to prefer evil or choose the good.
6. before the Child knows good or evil, He refuses the evil to choose the good, and the land feared because of the two kings will be abandoned.
7. but God will bring the king of Assyria upon Ahaz, his people, and his father's house, days that have not yet come, from the days Ephraim took away from Judah the king of the Assyrians.
8. in that day the Lord will whistle for the fly that rules over part of the river of Egypt and for the bee in the land of Assyria.
9. they will come and rest in ravines, rock-clefts, caves, crevices, and every tree.
10. the Lord will shave the head, the hair of the legs, and the beard with a large blood-drenched razor belonging to the king of Assyria beyond the river.
11. a man will rear a heifer and two sheep, and everyone left in the land will eat butter and honey from the abundance of their milk.
12. wherever there could be a thousand vines worth a thousand shekels of silver, it will be barren land with thorn-plants, and men will enter there with bows and arrows.
13. every mountain shall be plowed, and there shall be no fear there from barren land and thorn-plants, for it will be pasture for sheep and a place for oxen to roam.
14. the Lord tells Isaiah to take a large new book and write on it with a man's pen concerning making a swift plunder of spoils, for it is near at hand, and to make witnesses of faithful men, Uriah and Zechariah son of Berechiah.
15. Isaiah went to the prophetess, and she conceived and bore a son named Quickly Despoil, Swiftly Plunder.
16. before the child shall know how to call for his father and mother, one shall take the power of Damascus and the spoils of Samaria in the presence of the king of Assyria.
17. because this people did not choose the water of Siloam that flows quietly, but chose Rezin and Remaliah's son to be king over them, the Lord brings the mighty and abundant water of the river, the king of the Assyrians and his glory, up over every ravine and over all their walls.
18. he takes away from Judah every man able to raise his head or accomplish anything, and his encampment will fill the breadth of Your land, O God with us.
19. the Gentiles, to the very ends of the earth, are told to know this and be defeated although strong, and to be defeated again if they should be strong again.
20. whatever counsel they take, the Lord will scatter it abroad, and whatever word they speak will not continue among them, for the Lord God is with us.

**Explicit norms and causes:** Ahaz is told to ask a sign for himself from the Lord his God, in the depth or in the height above; Ahaz states he will not tempt the Lord; the house of David is told to hear; the Lord Himself will give the sign and they shall call the Son Immanuel; Isaiah must take a large new book, write the near plunder with a man's pen, and make faithful witnesses; the child's name is to be Quickly Despoil, Swiftly Plunder; this people did not choose the water of Siloam that flows quietly; Gentiles are told to know this and be defeated.

**Ending or unresolved state:** The span closes by telling the Gentiles they will be defeated and that their counsel and spoken word will not continue, because the Lord God is with us. The Child's growth in knowledge, the taking of Damascus and Samaria, the Assyrian coming, and the filling of the land are announced as coming or near, not shown as finished. Ahaz never asks the sign.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| offer Ahaz a sign from the Lord his God in the depth or in the height above; Ahaz refuses to ask | test; law = ask a sign from the Lord your God; Ahaz states he will not tempt the Lord | telos: Ahaz is to ask a sign for himself from the Lord his God; boundedness: the sign is from the Lord his God, either in the depth or in the height above; trajectory: ray; reference: undecided | ISA.7:10-ISA.7:12 |
| charge the house of David with wearying the Lord and give the Immanuel sign on the Child's knowing-horizon | invert; law = the Lord Himself will give the sign; they shall call His name Immanuel; the Child refuses the evil to choose the good | telos: the Lord Himself gives a sign, and before the Child knows good or evil the land feared because of the two kings will be abandoned; boundedness: the Child's not-yet-knowing good or evil; the name Immanuel; trajectory: ray; reference: undecided | ISA.7:13-ISA.7:16 |
| bring the king of Assyria upon Ahaz's house, whistle for the fly and the bee, shave with Assyria's razor, and leave vine-land barren with thorns as pasture | invert; law = God will bring the king of Assyria upon Ahaz, his people, and his father's house | telos: after the feared land is to be abandoned, God brings the king of Assyria upon Ahaz's house and the Lord shaves with that king's razor; boundedness: in that day; the razor belongs to the king of Assyria beyond the river; the Lord whistles for fly and bee; trajectory: ray; reference: undecided | ISA.7:17-ISA.7:25 |
| write the near plunder in a large new book with faithful witnesses and name the prophetess's son Quickly Despoil, Swiftly Plunder | bound / contain; law = write with a man's pen concerning making a swift plunder of spoils, for it is near at hand; call his name Quickly Despoil, Swiftly Plunder | telos: record a near swift plunder so that before the child can call father and mother, Damascus's power and Samaria's spoils are taken in the presence of the king of Assyria; boundedness: a large new book; a man's pen; faithful witnesses; before the child shall know how to call for his father and mother; trajectory: ray; reference: undecided | ISA.8:1-ISA.8:4 |
| this people refuse the quiet water of Siloam and choose Rezin and Remaliah's son; the Lord therefore brings the Assyrian river over ravines and walls | transgress; law = the water of Siloam that flows quietly, not Rezin and Remaliah's son as king | telos: because they did not choose Siloam, the Lord brings the mighty river, the king of the Assyrians, over ravines and walls and takes Judah's capable men; boundedness: Siloam is the refused quiet water; the river comes up over every ravine and walks over all walls; trajectory: ray; reference: the river is named as the king of the Assyrians and his glory, not as a copy conflated with Siloam | ISA.8:5-ISA.8:8 |
| tell the Gentiles they will be defeated although strong, and scatter their counsel because the Lord God is with us | invert; law = the Lord God is with us; Gentile counsel and spoken word will not continue | telos: Gentiles are to be defeated, and their counsel is scattered, because the Lord God is with us; boundedness: addressed to Gentiles to the very ends of the earth; the named ground is the Lord God is with us; trajectory: ray; reference: undecided | ISA.8:9-ISA.8:10 |

## Philology notes

- **Term or formula:** tempt the Lord.
- **Root-family or textual relation:** ISA.7:12 answers ISA.7:11's command to ask a sign.
- **Grammatical work performed:** Ahaz refuses the commanded sign-ask by naming it as tempting the Lord.
- **Translation gap and verification status:** stored English uses tempt, not test; no in-span gloss of the verb; attested.

- **Term or formula:** butter and honey.
- **Root-family or textual relation:** ISA.7:15 repeated at ISA.7:22.
- **Grammatical work performed:** the same food-pair feeds the Child before He knows good or evil and everyone left in the land from a heifer and two sheep.
- **Translation gap and verification status:** none claimed; stored English repeats the pair without glossing it; attested.

- **Term or formula:** before the Child knows / before the child shall know.
- **Root-family or textual relation:** ISA.7:16 and ISA.8:4.
- **Grammatical work performed:** each named child's not-yet-knowing times a near taking of land or spoils.
- **Translation gap and verification status:** none claimed; attested.


## Resistance log

- **Unexpressed detail or register:** The span never names the two kings of the feared land, never shows either named child growing up, and leaves opaque the clause that Ephraim took away from Judah the king of the Assyrians.
- **Counterevidence or residue:** Ahaz cites a rule against tempting the Lord, which resists treating his refusal as simple disobedience; butter and honey feed both the sign-child and the leftover people in a thorn-land; the Lord God is with us while the Assyrian encampment fills that same land.
- **Failed scale port:** The child's not-yet-knowing deadline and the Siloam-versus-river contrast stay inside one political crisis and do not show the same relation at a second scale in this span.
- **What would falsify or revise the reading:** The reading would be revised if Ahaz's refusal were accepted in-span as obedience, if the two named children were identified as one person, or if the Gentile-defeat close cancelled the Assyrian flood instead of addressing a different audience.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Lord tells Ahaz to ask a sign for himself from the Lord his God, either in the depth or in the height above. | attested | ISA.7:11 | Direct |
| Ahaz says he will not ask, nor will he tempt the Lord. | attested | ISA.7:12 | Direct |
| Isaiah tells the house of David they weary men and asks whether they will weary the Lord also. | attested | ISA.7:13 | Direct |
| The Lord Himself will give a sign: the virgin shall conceive and bear a Son, and they shall call His name Immanuel. | attested | ISA.7:14 | Direct |
| Butter and honey He shall eat before He knows to prefer evil or choose the good. | attested | ISA.7:15 | Direct |
| Before the Child knows good or evil, He refuses the evil to choose the good, and the land feared because of the two kings will be abandoned. | attested | ISA.7:16 | Direct |
| God will bring the king of Assyria upon Ahaz, his people, and his father's house. | attested | ISA.7:17 | Direct |
| In that day the Lord will whistle for the fly that rules over part of the river of Egypt and for the bee in the land of Assyria. | attested | ISA.7:18 | Direct |
| The Lord will shave the head, the hair of the legs, and the beard with a large and blood-drenched razor belonging to the king of Assyria beyond the river. | attested | ISA.7:20 | Direct |
| From the abundance of milk of a heifer and two sheep, everyone left in the land will eat butter and honey. | attested | ISA.7:22 | Direct |
| Wherever there could be a thousand vines worth a thousand shekels of silver, it will be a barren land with thorn-plants. | attested | ISA.7:23 | Direct |
| The Lord tells Isaiah to take a large new book and write on it with a man's pen concerning making a swift plunder of spoils, for it is near at hand. | attested | ISA.8:1 | Direct |
| Isaiah is to make witnesses for the Lord of faithful men: Uriah and Zechariah, the son of Berechiah. | attested | ISA.8:2 | Direct |
| Isaiah went to the prophetess, and she conceived and bore a son, and the Lord said to call his name Quickly Despoil, Swiftly Plunder. | attested | ISA.8:3 | Direct |
| Before the child shall know how to call for his father and mother, one shall take the power of Damascus and the spoils of Samaria in the presence of the king of Assyria. | attested | ISA.8:4 | Direct |
| This people did not choose the water of Siloam that flows quietly, but chose Rezin and Remaliah's son to be king over them. | attested | ISA.8:6 | Direct |
| The Lord brings upon them the mighty and abundant water of the river, the king of the Assyrians and his glory, who shall come up over every ravine and walk over all their walls. | attested | ISA.8:7 | Direct |
| He shall take away from Judah every man able to raise his head or accomplish anything, and his encampment will fill the breadth of Your land, O God with us. | attested | ISA.8:8 | Direct |
| The Gentiles, to the very ends of the earth, are told to know this and be defeated although they are strong, and to be defeated again if they should be strong again. | attested | ISA.8:9 | Direct |
| Whatever counsel they take, the Lord will scatter it abroad, and whatever word they speak will not continue among them, for the Lord God is with us. | attested | ISA.8:10 | Direct |
| The untranslated name Immanuel is not in-span identified with the later vocative God with us or with the clause the Lord God is with us. | speculative | ISA.7:14, ISA.8:8, ISA.8:10 | The tempting over-read equates the named Son with God present in the land, but the stored English never glosses Immanuel, and 8:8–10 use God with us while Assyria fills the land and as the reason Gentile counsel fails. |
| Ahaz is told to ask a sign from the Lord his God, and he says he will not ask, nor tempt the Lord. | derived | ISA.7:11, ISA.7:12 | 7:11 commands him to ask a sign; 7:12 records the refusal. |
