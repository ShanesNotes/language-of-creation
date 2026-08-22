---
schemaId: loc.lens-readout.v1
pericopeId: ISA.49:8-ISA.49:15
citation: "Isaiah 49:8–15"
bookCode: ISA
chapterIds: [ISA.49]
historicalArc:
  genre: "Prophetic oracle: the Lord's speech to a You, a call for heavens and earth to be glad, Zion's complaint, and the Lord's answer."
  actors: "the Lord; the addressed You; the Gentiles; those in bonds; those in darkness; they who feed and who come from afar, the north, the sea, and the land of the Persians; heavens; earth; mountains; hills; His people; the humble of His people; Zion; a woman; her child, the offspring of her womb"
  sequence: "The Lord says He heard You in an acceptable time and helped You in the day of salvation; He gives You as a covenant to the Gentiles to establish the earth and to inherit the inheritance of the desert; He says to those in bonds, Go forth, and to those in darkness, Reveal yourselves; they shall feed along all their roads, and their pasture shall be along all the paths; they shall not hunger or thirst, nor shall the burning heat of the sun strike them; He who has mercy on them will comfort them and lead them by the fountains of waters; He will make every mountains as a road and every path as a pasture for them; these come from afar, from the north, from the sea, and from the land of the Persians; heavens and earth are told to be glad, and mountains and hills to break out in gladness and righteousness, because the Lord had mercy on His people and comforted the humble of His people; but Zion said the Lord forsook her and forgot her; the Lord asks whether a woman will forget her child so as not to have mercy on the offspring of her womb, and says that even if a woman should forget these things, He shall not forget you."
  norms: "The Lord heard and helped in an acceptable time and in the day of salvation; You is given as a covenant to the Gentiles to establish the earth; those in bonds are told to go forth and those in darkness to reveal themselves; they shall not hunger or thirst, and the sun's burning heat shall not strike them; heavens, earth, mountains, and hills are told to be glad because the Lord had mercy and comforted the humble; the Lord shall not forget Zion even if a woman forgets her child."
  ending: "The span closes with the Lord's 'I shall not forget you'; Zion's charge is answered in speech but not shown as taken back, and the coming from afar is announced rather than completed."
moves:
  - id: M1
    description: "give You as a covenant to the Gentiles to establish the earth and inherit the inheritance of the desert"
    operator: bound-contain
    roles:
      formBearer: "the earth to be established"
      formServer: "You, given as a covenant"
      formDissolver: "none named"
      law: "the covenant You is given as, in an acceptable time and the day of salvation"
    discriminators:
      telos: "to establish the earth and to inherit the inheritance of the desert"
      boundedness: "an acceptable time; the day of salvation; a covenant given to the Gentiles"
      trajectory: "ray"
      reference: "participation: You is given as a covenant to the Gentiles while You, the Gentiles, and the earth remain distinct"
    witness: "ISA.49:8"
  - id: M2
    description: "tell those in bonds to go forth and those in darkness to reveal themselves"
    operator: invert
    roles:
      formBearer: "those in bonds and those in darkness"
      formServer: "the speaker who says Go forth and Reveal yourselves"
      formDissolver: "none named"
      law: "the spoken commands Go forth and Reveal yourselves"
    discriminators:
      telos: "they shall feed along all their roads, and their pasture shall be along all the paths"
      boundedness: "the Lord's (or covenant-You's) spoken commands addressing those already in bonds and in darkness"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.49:9"
  - id: M3
    description: "withhold hunger, thirst, and the sun's strike, comfort them, and lead them by the fountains of waters"
    operator: bound-contain
    roles:
      formBearer: "those being led"
      formServer: "He who has mercy on them"
      formDissolver: "none named"
      law: "they shall not hunger, neither thirst, nor shall the burning heat of the sun strike them"
    discriminators:
      telos: "He who has mercy on them will comfort them"
      boundedness: "the sun shall not strike them; He shall lead them by the fountains of waters"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ISA.49:10"
  - id: M4
    description: "make every mountains as a road and every path as a pasture; those named come from afar"
    operator: invert
    roles:
      formBearer: "every mountains and every path"
      formServer: "the Lord who will make them so"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "a road and a pasture for them"
      boundedness: "the making is for them, those who come from afar"
      trajectory: "ray"
      reference: "undecided"
    witness: "ISA.49:11-ISA.49:12"
  - id: M5
    description: "answer Zion's charge of being forsaken by asking whether a woman forgets her child, then refuse to forget Zion"
    operator: test
    roles:
      formBearer: "Zion"
      formServer: "the Lord who shall not forget"
      formDissolver: "none named"
      law: "I shall not forget you"
    discriminators:
      telos: "nevertheless, I shall not forget you"
      boundedness: "the Lord's answering speech; the comparison of a woman and the offspring of her womb"
      trajectory: "undecided"
      reference: "participation: the woman-and-child comparison stays distinct from the Lord, who may remember even if she forgets"
    witness: "ISA.49:14-ISA.49:15"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span leaves the addressed You unnamed, does not date the acceptable time or day of salvation, does not show what the inheritance of the desert is, and does not show the far-comers arriving or Zion taking back her charge."
  counterevidence: "Zion says the Lord forsook and forgot her after heavens and earth are told to rejoice because the Lord had mercy on His people and comforted the humble of His people."
  failedScalePort: "The woman-and-child comparison does not establish the same not-forgetting relation at two scales, because the Lord allows that a woman might forget while He will not."
  falsify: "A sequel in which the Lord forgets Zion, or in which the given You ruins the earth instead of establishing it, would revise the non-forgetting and covenant-establishing claims."
confidenceLedger:
  - id: c1
    claim: "In an acceptable time the Lord heard You, and in the day of salvation He helped You."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.49:8'}]
    inference: null
  - id: c2
    claim: "The Lord gives You as a covenant to the Gentiles, to establish the earth and to inherit the inheritance of the desert."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.49:8'}]
    inference: null
  - id: c3
    claim: "The Lord says to those in bonds, 'Go forth,' and to those in darkness, 'Reveal yourselves.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.49:9'}]
    inference: null
  - id: c4
    claim: "They shall feed along all their roads, and their pasture shall be along all the paths."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.49:9'}]
    inference: null
  - id: c5
    claim: "They shall not hunger or thirst, nor shall the burning heat of the sun strike them; He who has mercy on them will comfort them and lead them by the fountains of waters."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.49:10'}]
    inference: null
  - id: c6
    claim: "The Lord will make every mountains as a road and every path as a pasture for them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.49:11'}]
    inference: null
  - id: c7
    claim: "These come from afar, from the north, from the sea, and from the land of the Persians."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.49:12'}]
    inference: null
  - id: c8
    claim: "Heavens and earth are told to be glad because the Lord had mercy on His people and comforted the humble of His people."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.49:13'}]
    inference: null
  - id: c9
    claim: "Zion said, 'The Lord forsook me, and the Lord forgot me.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.49:14'}]
    inference: null
  - id: c10
    claim: "The Lord asks whether a woman will forget her child so as not to have mercy on the offspring of her womb, and says that even if a woman should forget these things, He shall not forget you."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.49:15'}]
    inference: null
  - id: c12
    claim: "Those already in bonds and darkness descend through fountains of waters and return as the same named form."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ISA.49:9'}, {grade: OSB, ref: 'ISA.49:10'}]
    inference: "The span commands them to go forth and be led by fountains but never shows them enter a lower state or come back as a named form."
textDefects:
  []
projection:
  status: approved
  note: "In an acceptable time the Lord heard You, and in the day of salvation He helped You (Isaiah 49:8). The Lord gives You as a covenant to the Gentiles, to establish the earth and to inherit the inheritance of the desert (Isaiah 49:8). The Lord says to those in bonds, 'Go forth,' and to those in darkness, 'Reveal yourselves.' (Isaiah 49:9). They shall feed along all their roads, and their pasture shall be along all the paths (Isaiah 49:9). The Lord will make every mountains as a road and every path as a pasture for them (Isaiah 49:11)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# Isaiah 49:8–15 — Symbolic Lens

**Span:** ISA.49:8–ISA.49:15  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Prophetic oracle: the Lord's speech to a You, a call for heavens and earth to be glad, Zion's complaint, and the Lord's answer.

**Actors and stated stakes:** the Lord; the addressed You; the Gentiles; those in bonds; those in darkness; they who feed and who come from afar, the north, the sea, and the land of the Persians; heavens; earth; mountains; hills; His people; the humble of His people; Zion; a woman; her child, the offspring of her womb

**Narrative or argumentative sequence:**

1. The Lord says He heard You in an acceptable time and helped You in the day of salvation.
2. He gives You as a covenant to the Gentiles to establish the earth and to inherit the inheritance of the desert.
3. He says to those in bonds, Go forth, and to those in darkness, Reveal yourselves.
4. they shall feed along all their roads, and their pasture shall be along all the paths.
5. they shall not hunger or thirst, nor shall the burning heat of the sun strike them.
6. He who has mercy on them will comfort them and lead them by the fountains of waters.
7. He will make every mountains as a road and every path as a pasture for them.
8. these come from afar, from the north, from the sea, and from the land of the Persians.
9. heavens and earth are told to be glad, and mountains and hills to break out in gladness and righteousness, because the Lord had mercy on His people and comforted the humble of His people.
10. but Zion said the Lord forsook her and forgot her.
11. the Lord asks whether a woman will forget her child so as not to have mercy on the offspring of her womb, and says that even if a woman should forget these things, He shall not forget you.

**Explicit norms and causes:** The Lord heard and helped in an acceptable time and in the day of salvation; You is given as a covenant to the Gentiles to establish the earth; those in bonds are told to go forth and those in darkness to reveal themselves; they shall not hunger or thirst, and the sun's burning heat shall not strike them; heavens, earth, mountains, and hills are told to be glad because the Lord had mercy and comforted the humble; the Lord shall not forget Zion even if a woman forgets her child.

**Ending or unresolved state:** The span closes with the Lord's 'I shall not forget you'; Zion's charge is answered in speech but not shown as taken back, and the coming from afar is announced rather than completed.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| give You as a covenant to the Gentiles to establish the earth and inherit the inheritance of the desert | bound / contain; law = the covenant You is given as, in an acceptable time and the day of salvation | telos: to establish the earth and to inherit the inheritance of the desert; boundedness: an acceptable time; the day of salvation; a covenant given to the Gentiles; trajectory: ray; reference: participation: You is given as a covenant to the Gentiles while You, the Gentiles, and the earth remain distinct | ISA.49:8 |
| tell those in bonds to go forth and those in darkness to reveal themselves | invert; law = the spoken commands Go forth and Reveal yourselves | telos: they shall feed along all their roads, and their pasture shall be along all the paths; boundedness: the Lord's (or covenant-You's) spoken commands addressing those already in bonds and in darkness; trajectory: ray; reference: undecided | ISA.49:9 |
| withhold hunger, thirst, and the sun's strike, comfort them, and lead them by the fountains of waters | bound / contain; law = they shall not hunger, neither thirst, nor shall the burning heat of the sun strike them | telos: He who has mercy on them will comfort them; boundedness: the sun shall not strike them; He shall lead them by the fountains of waters; trajectory: undecided; reference: undecided | ISA.49:10 |
| make every mountains as a road and every path as a pasture; those named come from afar | invert; law = none named | telos: a road and a pasture for them; boundedness: the making is for them, those who come from afar; trajectory: ray; reference: undecided | ISA.49:11-ISA.49:12 |
| answer Zion's charge of being forsaken by asking whether a woman forgets her child, then refuse to forget Zion | test; law = I shall not forget you | telos: nevertheless, I shall not forget you; boundedness: the Lord's answering speech; the comparison of a woman and the offspring of her womb; trajectory: undecided; reference: participation: the woman-and-child comparison stays distinct from the Lord, who may remember even if she forgets | ISA.49:14-ISA.49:15 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span leaves the addressed You unnamed, does not date the acceptable time or day of salvation, does not show what the inheritance of the desert is, and does not show the far-comers arriving or Zion taking back her charge.
- **Counterevidence or residue:** Zion says the Lord forsook and forgot her after heavens and earth are told to rejoice because the Lord had mercy on His people and comforted the humble of His people.
- **Failed scale port:** The woman-and-child comparison does not establish the same not-forgetting relation at two scales, because the Lord allows that a woman might forget while He will not.
- **What would falsify or revise the reading:** A sequel in which the Lord forgets Zion, or in which the given You ruins the earth instead of establishing it, would revise the non-forgetting and covenant-establishing claims.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| In an acceptable time the Lord heard You, and in the day of salvation He helped You. | attested | ISA.49:8 | Direct |
| The Lord gives You as a covenant to the Gentiles, to establish the earth and to inherit the inheritance of the desert. | attested | ISA.49:8 | Direct |
| The Lord says to those in bonds, 'Go forth,' and to those in darkness, 'Reveal yourselves.' | attested | ISA.49:9 | Direct |
| They shall feed along all their roads, and their pasture shall be along all the paths. | attested | ISA.49:9 | Direct |
| They shall not hunger or thirst, nor shall the burning heat of the sun strike them; He who has mercy on them will comfort them and lead them by the fountains of waters. | attested | ISA.49:10 | Direct |
| The Lord will make every mountains as a road and every path as a pasture for them. | attested | ISA.49:11 | Direct |
| These come from afar, from the north, from the sea, and from the land of the Persians. | attested | ISA.49:12 | Direct |
| Heavens and earth are told to be glad because the Lord had mercy on His people and comforted the humble of His people. | attested | ISA.49:13 | Direct |
| Zion said, 'The Lord forsook me, and the Lord forgot me.' | attested | ISA.49:14 | Direct |
| The Lord asks whether a woman will forget her child so as not to have mercy on the offspring of her womb, and says that even if a woman should forget these things, He shall not forget you. | attested | ISA.49:15 | Direct |
| Those already in bonds and darkness descend through fountains of waters and return as the same named form. | speculative | ISA.49:9, ISA.49:10 | The span commands them to go forth and be led by fountains but never shows them enter a lower state or come back as a named form. |
