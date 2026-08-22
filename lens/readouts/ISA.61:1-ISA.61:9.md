---
schemaId: loc.lens-readout.v1
pericopeId: ISA.61:1-ISA.61:9
citation: "Isaiah 61:1–9"
bookCode: ISA
chapterIds: [ISA.61]
historicalArc:
  genre: "first-person prophetic commission speech followed by restoration promises to Zion"
  actors: "the anointed speaker, the Lord who anoints and sends, the poor, the brokenhearted, captives, the blind, those who mourn in Zion, foreigners and aliens, the addressees named priests, the righteous, the seed and offspring, Gentiles who see them"
  sequence: "the speaker says the Spirit of the Lord is upon him because the Lord anointed him and sent him to proclaim good news to the poor, heal the brokenhearted, preach liberty to captives, and recovery of sight to the blind; he is to declare the acceptable year of the Lord and the day of recompense, and to comfort all who mourn; mourners in Zion are to receive glory instead of ashes, the oil of gladness, and the garment of glory instead of a spirit of indifference, and they shall be called generations of righteousness, the planting of the Lord for glory; they shall build the ancient deserts, raise up those formerly abandoned, and renew desert cities that laid waste for generations; foreigners shall shepherd their sheep and aliens shall be plowmen and vinedressers, but they shall be called priests of the Lord and ministers of God, eat the strength of nations, and be admired because of their wealth; they shall inherit the land a second time, and eternal gladness shall be upon their head; the Lord, who loves righteousness and hates robberies of wrongdoing, will give their labor to the righteous and make an everlasting covenant; their seed and offspring shall be known among the Gentiles, and all who see them shall know these are the seed blessed by God"
  norms: "the Lord anoints and sends the speaker to proclaim, heal, liberate, restore sight, declare the Lord's year and day of recompense, and comfort mourners; the addressees shall be called priests of the Lord and ministers of God; the Lord loves righteousness and hates robberies of wrongdoing; he will make an everlasting covenant"
  ending: "the span closes with public knowledge among the Gentiles that this seed is blessed by God; it does not name the speaker, and it does not show the healings, the rebuilt cities, or the covenant as already completed"
moves:
  - id: M1
    description: "anoint and send the speaker to proclaim good news, heal, liberate, restore sight, declare the Lord's year and day of recompense, and comfort mourners"
    operator: bound-contain
    roles:
      formBearer: "the speaker whose anointed sending is conferred"
      formServer: "the Lord who anoints and sends"
      formDissolver: "none named"
      law: "the Spirit of the Lord is upon Me, because of which He anointed Me; the acceptable year of the Lord, the day of recompense"
    discriminators:
      telos: "proclaim good news to the poor, heal the brokenhearted, preach liberty to the captives and recovery of sight to the blind, and comfort all who mourn"
      boundedness: "anointed and sent; the acceptable year of the Lord; the day of recompense"
      trajectory: "undecided"
      reference: "participation"
    witness: "ISA.61:1-ISA.61:2"
  - id: M2
    description: "give Zion's mourners glory, oil of gladness, and a garment of glory in place of ashes and indifference, and name them generations of righteousness, the Lord's planting"
    operator: invert
    roles:
      formBearer: "those who mourn in Zion"
      formServer: "the speaker sent to give the exchange"
      formDissolver: "none named"
      law: "they shall be called generations of righteousness, the planting of the Lord for glory"
    discriminators:
      telos: "glory instead of ashes, oil of gladness, garment of glory; the planting of the Lord for glory"
      boundedness: "those who mourn in Zion"
      trajectory: "ray"
      reference: "participation"
    witness: "ISA.61:3"
  - id: M3
    description: "build the ancient deserts, raise the formerly abandoned, and renew desert cities that laid waste for generations"
    operator: bound-contain
    roles:
      formBearer: "the desert cities and those formerly abandoned"
      formServer: "they who build, raise up, and renew"
      formDissolver: "none named"
      law: "none named"
    discriminators:
      telos: "build the ancient deserts, raise up those formerly abandoned, and renew the desert cities"
      boundedness: "desert cities; waste for generations"
      trajectory: "loop"
      reference: "undecided"
    witness: "ISA.61:4"
  - id: M4
    description: "assign foreigners to shepherd and plow, name the addressees priests of the Lord and ministers of God, and grant the land a second time with eternal gladness"
    operator: bound-contain
    roles:
      formBearer: "the addressees named priests"
      formServer: "foreigners and aliens who shepherd, plow, and dress vines"
      formDissolver: "none named"
      law: "you shall be called priests of the Lord and the ministers of God"
    discriminators:
      telos: "priests of the Lord and ministers of God; inherit the land a second time; eternal gladness upon their head"
      boundedness: "priestly naming; the land; eternal gladness"
      trajectory: "undecided"
      reference: "participation"
    witness: "ISA.61:5-ISA.61:7"
  - id: M5
    description: "name the Lord's love of righteousness and hatred of robberies, give labor to the righteous, make an everlasting covenant, and make the seed known among the Gentiles as blessed by God"
    operator: bound-contain
    roles:
      formBearer: "the righteous and their seed"
      formServer: "the Lord who gives labor and makes the covenant"
      formDissolver: "none named"
      law: "I am the Lord, who loves righteousness and hates robberies of wrongdoing; an everlasting covenant"
    discriminators:
      telos: "give their labor to the righteous; make with them an everlasting covenant; seed blessed by God"
      boundedness: "an everlasting covenant"
      trajectory: "undecided"
      reference: "participation"
    witness: "ISA.61:8-ISA.61:9"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the speaker and never shows the healings, the rebuilt cities, or the covenant taking effect as completed events."
  counterevidence: "Foreigners remain shepherds, plowmen, and vinedressers rather than vanishing, which resists treating the nations only as spoil or as a dissolved body."
  failedScalePort: "The opening commission to the poor, captives, and blind does not reappear as the same relation when the ending turns to land, labor, priesthood, and seed among the Gentiles."
  falsify: "A following line that left Zion in ashes, denied the second inheritance, or identified the addressees as the Lord rather than ministers of God would revise this office-and-restoration reading."
confidenceLedger:
  - id: c1
    claim: "The Spirit of the Lord is upon the speaker because the Lord anointed him and sent him to proclaim good news to the poor, to heal the brokenhearted, to preach liberty to the captives and recovery of sight to the blind."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:1'}]
    inference: null
  - id: c2
    claim: "The speaker is sent to declare the acceptable year of the Lord, the day of recompense, and to comfort all who mourn."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:2'}]
    inference: null
  - id: c3
    claim: "Those who mourn in Zion are to be given glory instead of ashes, the oil of gladness, and the garment of glory instead of a spirit of indifference."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:3'}]
    inference: null
  - id: c4
    claim: "They shall be called generations of righteousness, the planting of the Lord for glory."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:3'}]
    inference: null
  - id: c5
    claim: "They shall build the ancient deserts, raise up those formerly abandoned, and renew the desert cities that laid waste for generations."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:4'}]
    inference: null
  - id: c6
    claim: "Foreigners shall come and shepherd their sheep, and aliens shall be their plowmen and vinedressers."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:5'}]
    inference: null
  - id: c7
    claim: "The addressees shall be called priests of the Lord and the ministers of God, eat the strength of nations, and be admired because of their wealth."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:6'}]
    inference: null
  - id: c8
    claim: "They shall inherit the land a second time, and eternal gladness shall be upon their head."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:7'}]
    inference: null
  - id: c9
    claim: "The Lord loves righteousness and hates robberies of wrongdoing, will give their labor to the righteous, and will make with them an everlasting covenant."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:8'}]
    inference: null
  - id: c10
    claim: "Their seed and their offspring shall be known among the Gentiles; all who see them shall know these are the seed blessed by God."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.61:9'}]
    inference: null
  - id: c12
    claim: "Naming the unnamed speaker from outside this span, or taking recovery of sight as a stand-in for hidden knowledge, adds identifications the stored English does not give."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ISA.61:1'}]
    inference: "The speaker remains an anointed Me, and recovery of sight stands in the same list as liberty to captives without a gloss that recodes it."
textDefects:
  []
projection:
  status: approved
  note: "The Spirit of the Lord is upon the speaker because the Lord anointed him and sent him to proclaim good news to the poor, to heal the brokenhearted, to preach liberty to the captives and recovery of sight to the blind (Isaiah 61:1). He is sent to declare the acceptable year of the Lord, the day of recompense, and to comfort all who mourn (Isaiah 61:2). Those who mourn in Zion are to be given glory instead of ashes, the oil of gladness, and the garment of glory instead of a spirit of indifference (Isaiah 61:3)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]
  threadIds: []
  threadClaims: {}
---

# Isaiah 61:1–9 — Symbolic Lens

**Span:** ISA.61:1–ISA.61:9  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** first-person prophetic commission speech followed by restoration promises to Zion

**Actors and stated stakes:** the anointed speaker, the Lord who anoints and sends, the poor, the brokenhearted, captives, the blind, those who mourn in Zion, foreigners and aliens, the addressees named priests, the righteous, the seed and offspring, Gentiles who see them

**Narrative or argumentative sequence:**

1. the speaker says the Spirit of the Lord is upon him because the Lord anointed him and sent him to proclaim good news to the poor, heal the brokenhearted, preach liberty to captives, and recovery of sight to the blind.
2. he is to declare the acceptable year of the Lord and the day of recompense, and to comfort all who mourn.
3. mourners in Zion are to receive glory instead of ashes, the oil of gladness, and the garment of glory instead of a spirit of indifference, and they shall be called generations of righteousness, the planting of the Lord for glory.
4. they shall build the ancient deserts, raise up those formerly abandoned, and renew desert cities that laid waste for generations.
5. foreigners shall shepherd their sheep and aliens shall be plowmen and vinedressers, but they shall be called priests of the Lord and ministers of God, eat the strength of nations, and be admired because of their wealth.
6. they shall inherit the land a second time, and eternal gladness shall be upon their head.
7. the Lord, who loves righteousness and hates robberies of wrongdoing, will give their labor to the righteous and make an everlasting covenant.
8. their seed and offspring shall be known among the Gentiles, and all who see them shall know these are the seed blessed by God.

**Explicit norms and causes:** the Lord anoints and sends the speaker to proclaim, heal, liberate, restore sight, declare the Lord's year and day of recompense, and comfort mourners; the addressees shall be called priests of the Lord and ministers of God; the Lord loves righteousness and hates robberies of wrongdoing; he will make an everlasting covenant

**Ending or unresolved state:** the span closes with public knowledge among the Gentiles that this seed is blessed by God; it does not name the speaker, and it does not show the healings, the rebuilt cities, or the covenant as already completed

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| anoint and send the speaker to proclaim good news, heal, liberate, restore sight, declare the Lord's year and day of recompense, and comfort mourners | bound / contain; law = the Spirit of the Lord is upon Me, because of which He anointed Me; the acceptable year of the Lord, the day of recompense | telos: proclaim good news to the poor, heal the brokenhearted, preach liberty to the captives and recovery of sight to the blind, and comfort all who mourn; boundedness: anointed and sent; the acceptable year of the Lord; the day of recompense; trajectory: undecided; reference: participation | ISA.61:1-ISA.61:2 |
| give Zion's mourners glory, oil of gladness, and a garment of glory in place of ashes and indifference, and name them generations of righteousness, the Lord's planting | invert; law = they shall be called generations of righteousness, the planting of the Lord for glory | telos: glory instead of ashes, oil of gladness, garment of glory; the planting of the Lord for glory; boundedness: those who mourn in Zion; trajectory: ray; reference: participation | ISA.61:3 |
| build the ancient deserts, raise the formerly abandoned, and renew desert cities that laid waste for generations | bound / contain; law = none named | telos: build the ancient deserts, raise up those formerly abandoned, and renew the desert cities; boundedness: desert cities; waste for generations; trajectory: loop; reference: undecided | ISA.61:4 |
| assign foreigners to shepherd and plow, name the addressees priests of the Lord and ministers of God, and grant the land a second time with eternal gladness | bound / contain; law = you shall be called priests of the Lord and the ministers of God | telos: priests of the Lord and ministers of God; inherit the land a second time; eternal gladness upon their head; boundedness: priestly naming; the land; eternal gladness; trajectory: undecided; reference: participation | ISA.61:5-ISA.61:7 |
| name the Lord's love of righteousness and hatred of robberies, give labor to the righteous, make an everlasting covenant, and make the seed known among the Gentiles as blessed by God | bound / contain; law = I am the Lord, who loves righteousness and hates robberies of wrongdoing; an everlasting covenant | telos: give their labor to the righteous; make with them an everlasting covenant; seed blessed by God; boundedness: an everlasting covenant; trajectory: undecided; reference: participation | ISA.61:8-ISA.61:9 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names the speaker and never shows the healings, the rebuilt cities, or the covenant taking effect as completed events.
- **Counterevidence or residue:** Foreigners remain shepherds, plowmen, and vinedressers rather than vanishing, which resists treating the nations only as spoil or as a dissolved body.
- **Failed scale port:** The opening commission to the poor, captives, and blind does not reappear as the same relation when the ending turns to land, labor, priesthood, and seed among the Gentiles.
- **What would falsify or revise the reading:** A following line that left Zion in ashes, denied the second inheritance, or identified the addressees as the Lord rather than ministers of God would revise this office-and-restoration reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Spirit of the Lord is upon the speaker because the Lord anointed him and sent him to proclaim good news to the poor, to heal the brokenhearted, to preach liberty to the captives and recovery of sight to the blind. | attested | ISA.61:1 | Direct |
| The speaker is sent to declare the acceptable year of the Lord, the day of recompense, and to comfort all who mourn. | attested | ISA.61:2 | Direct |
| Those who mourn in Zion are to be given glory instead of ashes, the oil of gladness, and the garment of glory instead of a spirit of indifference. | attested | ISA.61:3 | Direct |
| They shall be called generations of righteousness, the planting of the Lord for glory. | attested | ISA.61:3 | Direct |
| They shall build the ancient deserts, raise up those formerly abandoned, and renew the desert cities that laid waste for generations. | attested | ISA.61:4 | Direct |
| Foreigners shall come and shepherd their sheep, and aliens shall be their plowmen and vinedressers. | attested | ISA.61:5 | Direct |
| The addressees shall be called priests of the Lord and the ministers of God, eat the strength of nations, and be admired because of their wealth. | attested | ISA.61:6 | Direct |
| They shall inherit the land a second time, and eternal gladness shall be upon their head. | attested | ISA.61:7 | Direct |
| The Lord loves righteousness and hates robberies of wrongdoing, will give their labor to the righteous, and will make with them an everlasting covenant. | attested | ISA.61:8 | Direct |
| Their seed and their offspring shall be known among the Gentiles; all who see them shall know these are the seed blessed by God. | attested | ISA.61:9 | Direct |
| Naming the unnamed speaker from outside this span, or taking recovery of sight as a stand-in for hidden knowledge, adds identifications the stored English does not give. | speculative | ISA.61:1 | The speaker remains an anointed Me, and recovery of sight stands in the same list as liberty to captives without a gloss that recodes it. |
