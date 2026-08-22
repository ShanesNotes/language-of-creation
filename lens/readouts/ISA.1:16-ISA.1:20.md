---
schemaId: loc.lens-readout.v1
pericopeId: ISA.1:16-ISA.1:20
citation: "Isaiah 1:16–20"
bookCode: ISA
chapterIds: [ISA.1]
historicalArc:
  genre: "prophetic command-oracle that closes on a two-way spoken condition"
  actors: "the Lord; the addressees (you, your souls, your sins); the wronged, the orphan, and the widow; the sword"
  sequence: "the Lord commands them to wash themselves and make themselves clean, to put away the evils from their souls before His eyes, and to cease from their evils; He commands them to learn to do good, seek judgment, redeem the wronged, defend the orphan, and justify the widow; He says come now and let us reason together, and that although their sins are like crimson He shall make them white like snow, and although they are as scarlet He shall make them white like wool; if they are willing and obedient they shall eat the good things of the land; if they are unwilling and disobedient they shall be devoured by the sword, for the mouth of the Lord has spoken"
  norms: "wash and make clean; put away evils from the souls before the Lord's eyes; cease from evils; learn to do good; seek judgment; redeem the wronged; defend the orphan; justify the widow; willing and obedient versus unwilling and disobedient; the mouth of the Lord has spoken"
  ending: "the span ends on an unenacted fork—eat the land's good things, or be devoured by the sword—sealed by the Lord's mouth; it does not show whether they wash, reason, obey, eat, or fall"
moves:
  - id: M1
    description: "command washing, self-cleansing, putting evils from the souls before the Lord's eyes, and ceasing from evils"
    operator: bound-contain
    roles:
      formBearer: "the addressees' souls"
      formServer: "the addressees commanded to wash and put evils away"
      formDissolver: "evils"
      law: "put away the evils from your souls before My eyes; cease from your evils"
    discriminators:
      telos: "make yourselves clean; put away and cease evils from your souls before My eyes"
      boundedness: "command; the souls; before My eyes"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ISA.1:16"
  - id: M2
    description: "command learning to do good, seeking judgment, redeeming the wronged, defending the orphan, and justifying the widow"
    operator: bound-contain
    roles:
      formBearer: "the wronged, the orphan, and the widow"
      formServer: "the addressees commanded to seek judgment and to redeem, defend, and justify"
      formDissolver: "none named"
      law: "learn to do good; seek judgment and redeem the wronged; defend the orphan and justify the widow"
    discriminators:
      telos: "redeem the wronged; defend the orphan and justify the widow"
      boundedness: "command; judgment"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ISA.1:17"
  - id: M3
    description: "invite reasoning together and promise to make crimson and scarlet sins white like snow and wool"
    operator: invert
    roles:
      formBearer: "the addressees' sins"
      formServer: "the Lord"
      formDissolver: "none named"
      law: "I shall make them white like snow; I shall make them white like wool"
    discriminators:
      telos: "make crimson and scarlet sins white like snow and white like wool"
      boundedness: "says the Lord; come now, and let us reason together"
      trajectory: "undecided"
      reference: "participation"
    witness: "ISA.1:18"
  - id: M4
    description: "condition eating the land's goods and being sword-devoured on willingness and obedience, and seal the saying by the Lord's mouth"
    operator: test
    roles:
      formBearer: "the addressees"
      formServer: "the Lord"
      formDissolver: "the sword"
      law: "if you are willing and obedient / if you are unwilling and disobedient; the mouth of the Lord has spoken"
    discriminators:
      telos: "eat the good things of the land, or be devoured by the sword"
      boundedness: "the spoken condition; the land; the mouth of the Lord has spoken"
      trajectory: "undecided"
      reference: "undecided"
    witness: "ISA.1:19-ISA.1:20"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never names the addressees as a people or city and never shows them washing, reasoning, eating, or falling by the sword."
  counterevidence: "Verse 18 states the making-white as the Lord's I shall make without tying it to the willingness of verse 19, so cleansing, whitening, and land-eating do not form one enacted loop."
  failedScalePort: "The soul-commands, the color of sins, and the land-or-sword outcomes stay inside one spoken address and do not repeat the same relation at a second scale."
  falsify: "A following word that left obedient hearers sword-devoured, or that left crimson sins standing after the Lord's I shall make them white, would revise the fork and the color-reversal reading."
confidenceLedger:
  - id: c1
    claim: "The Lord commands the addressees to wash themselves, make themselves clean, put away the evils from their souls before His eyes, and cease from their evils."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.1:16'}]
    inference: null
  - id: c2
    claim: "The Lord commands them to learn to do good, seek judgment, redeem the wronged, defend the orphan, and justify the widow."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.1:17'}]
    inference: null
  - id: c3
    claim: "The Lord says, Come now, and let us reason together, and that although their sins are like crimson He shall make them white like snow, and although they are as scarlet, white like wool."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.1:18'}]
    inference: null
  - id: c4
    claim: "If they are willing and obedient, they shall eat the good things of the land."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.1:19'}]
    inference: null
  - id: c5
    claim: "If they are unwilling and disobedient, they shall be devoured by the sword, for the mouth of the Lord has spoken."
    rating: attested
    evidence: [{grade: OSB, ref: 'ISA.1:20'}]
    inference: null
  - id: c8
    claim: "Reading wash and snow-white as a water descent and return overreads the span, which commands washing and uses like snow and like wool without showing an entered lower state or a returned form."
    rating: speculative
    evidence: [{grade: OSB, ref: 'ISA.1:16'}, {grade: OSB, ref: 'ISA.1:18'}]
    inference: "The tempting loop would join the wash command to the snow simile as one descent-return; the span never narrates that joining."
textDefects:
  []
projection:
  status: approved
  note: "The Lord commands the addressees to wash themselves, make themselves clean, put away the evils from their souls before His eyes, and cease from their evils (Isaiah 1:16). The Lord commands them to learn to do good, seek judgment, redeem the wronged, defend the orphan, and justify the widow (Isaiah 1:17). The Lord says, Come now, and let us reason together, and that although their sins are like crimson He shall make them white like snow, and although they are as scarlet, white like wool (Isaiah 1:18)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: []
  threadClaims: {}
---

# Isaiah 1:16–20 — Symbolic Lens

**Span:** ISA.1:16–ISA.1:20  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** prophetic command-oracle that closes on a two-way spoken condition

**Actors and stated stakes:** the Lord; the addressees (you, your souls, your sins); the wronged, the orphan, and the widow; the sword

**Narrative or argumentative sequence:**

1. the Lord commands them to wash themselves and make themselves clean, to put away the evils from their souls before His eyes, and to cease from their evils.
2. He commands them to learn to do good, seek judgment, redeem the wronged, defend the orphan, and justify the widow.
3. He says come now and let us reason together, and that although their sins are like crimson He shall make them white like snow, and although they are as scarlet He shall make them white like wool.
4. if they are willing and obedient they shall eat the good things of the land.
5. if they are unwilling and disobedient they shall be devoured by the sword, for the mouth of the Lord has spoken.

**Explicit norms and causes:** wash and make clean; put away evils from the souls before the Lord's eyes; cease from evils; learn to do good; seek judgment; redeem the wronged; defend the orphan; justify the widow; willing and obedient versus unwilling and disobedient; the mouth of the Lord has spoken

**Ending or unresolved state:** the span ends on an unenacted fork—eat the land's good things, or be devoured by the sword—sealed by the Lord's mouth; it does not show whether they wash, reason, obey, eat, or fall

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command washing, self-cleansing, putting evils from the souls before the Lord's eyes, and ceasing from evils | bound / contain; law = put away the evils from your souls before My eyes; cease from your evils | telos: make yourselves clean; put away and cease evils from your souls before My eyes; boundedness: command; the souls; before My eyes; trajectory: undecided; reference: undecided | ISA.1:16 |
| command learning to do good, seeking judgment, redeeming the wronged, defending the orphan, and justifying the widow | bound / contain; law = learn to do good; seek judgment and redeem the wronged; defend the orphan and justify the widow | telos: redeem the wronged; defend the orphan and justify the widow; boundedness: command; judgment; trajectory: undecided; reference: undecided | ISA.1:17 |
| invite reasoning together and promise to make crimson and scarlet sins white like snow and wool | invert; law = I shall make them white like snow; I shall make them white like wool | telos: make crimson and scarlet sins white like snow and white like wool; boundedness: says the Lord; come now, and let us reason together; trajectory: undecided; reference: participation | ISA.1:18 |
| condition eating the land's goods and being sword-devoured on willingness and obedience, and seal the saying by the Lord's mouth | test; law = if you are willing and obedient / if you are unwilling and disobedient; the mouth of the Lord has spoken | telos: eat the good things of the land, or be devoured by the sword; boundedness: the spoken condition; the land; the mouth of the Lord has spoken; trajectory: undecided; reference: undecided | ISA.1:19-ISA.1:20 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never names the addressees as a people or city and never shows them washing, reasoning, eating, or falling by the sword.
- **Counterevidence or residue:** Verse 18 states the making-white as the Lord's I shall make without tying it to the willingness of verse 19, so cleansing, whitening, and land-eating do not form one enacted loop.
- **Failed scale port:** The soul-commands, the color of sins, and the land-or-sword outcomes stay inside one spoken address and do not repeat the same relation at a second scale.
- **What would falsify or revise the reading:** A following word that left obedient hearers sword-devoured, or that left crimson sins standing after the Lord's I shall make them white, would revise the fork and the color-reversal reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The Lord commands the addressees to wash themselves, make themselves clean, put away the evils from their souls before His eyes, and cease from their evils. | attested | ISA.1:16 | Direct |
| The Lord commands them to learn to do good, seek judgment, redeem the wronged, defend the orphan, and justify the widow. | attested | ISA.1:17 | Direct |
| The Lord says, Come now, and let us reason together, and that although their sins are like crimson He shall make them white like snow, and although they are as scarlet, white like wool. | attested | ISA.1:18 | Direct |
| If they are willing and obedient, they shall eat the good things of the land. | attested | ISA.1:19 | Direct |
| If they are unwilling and disobedient, they shall be devoured by the sword, for the mouth of the Lord has spoken. | attested | ISA.1:20 | Direct |
| Reading wash and snow-white as a water descent and return overreads the span, which commands washing and uses like snow and like wool without showing an entered lower state or a returned form. | speculative | ISA.1:16, ISA.1:18 | The tempting loop would join the wash command to the snow simile as one descent-return; the span never narrates that joining. |
