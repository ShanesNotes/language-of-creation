---
schemaId: loc.lens-readout.v1
pericopeId: WIS.5:15-WIS.6:3
citation: Wisdom of Solomon 5:15–6:3
bookCode: WIS
chapterIds: [WIS.5, WIS.6]
historicalArc:
  genre: Wisdom argument; the righteous rewarded, creation as weapon, kings examined
  actors: the righteous; the Lord; His enemies / the senseless; kings and judges who rule
  sequence: "the righteous live forever under the Most High's care; they shall receive a kingly dwelling and crown from His hand; He arms Himself with zeal, righteousness, judgment, holiness, and wrath; creation fights with Him; lawlessness lays waste the earth and overturns thrones; kings are told their power is from the Lord, who will search their works"
  norms: power is given from the Lord; lordship from the Most High; He will search works and plans
  ending: kings are addressed and not yet judged; the search of their works is future
moves:
  - id: M1
    description: "state that the righteous live forever under the Most High; they shall receive a kingly dwelling and crown from the Lord's hand, who will shelter them"
    operator: bound-contain
    roles:
      formBearer: the righteous
      formServer: the Most High who cares and shelters
      formDissolver: none named
      law: their reward is with the Lord
    discriminators:
      telos: shelter and reward them
      boundedness: "the Lord's hand, right hand, and arm; a kingly dwelling"
      trajectory: ray toward a future dwelling
      reference: from the hand of the Lord, not as the Lord
    witness: WIS.5:15-16
  - id: M2
    description: the Lord takes zeal as armor, turns creation into weapons, and creation fights with Him against the senseless
    operator: invert
    roles:
      formBearer: "the Lord's enemies / the senseless"
      formServer: creation fighting with Him
      formDissolver: none named
      law: His zeal, righteousness, judgment, holiness, wrath
    discriminators:
      telos: fight against the senseless
      boundedness: armor, breastplate, helmet, shield, sword as named gear
      trajectory: ray of assault; thrones overturned
      reference: righteousness as a breastplate is likeness of clothing, not identity
    witness: WIS.5:17-23
  - id: M3
    description: address kings and judges; power was given from the Lord, who will search their works and plans
    operator: test
    roles:
      formBearer: kings and judges
      formServer: none named
      formDissolver: none named
      law: power given from the Lord; He will search works
    discriminators:
      telos: examine the rulers
      boundedness: power from the Lord
      trajectory: ray toward a search not yet done
      reference: their lordship is from the Most High, not self-grounded
    witness: WIS.6:1-3
philology:
  - term: kingly dwelling / crown from the hand
    rootFamily: "WIS.5:16"
    grammaticalWork: names future housing and honor as given from the hand
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed
    otherScale: none
    status: armor-gear is not ported as cosmic inventory
resistanceLog:
  unexpressed: No named king is judged in this span. Armor pieces stay argumentative clothing, not a ritual kit.
  counterevidence: The kingly dwelling is future (shall receive). Lawlessness overturns thrones while the righteous are promised shelter; both stand in the same argument.
  failedScalePort: Breastplate and helmet are not a soldier-essence. Sea and hail are not formlessness by image. Hand-shelter is promised, not shown as already containing them through a present close.
  falsify: "A close that made the kings' power self-given, or that housed the righteous already without a future verb, would revise the reading."
confidenceLedger:
  - id: c1
    claim: The righteous live forever; their reward is with the Lord, and their care is by the Most High.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.5:15}]
    inference: null
  - id: c2
    claim: They shall receive a kingly dwelling of dignity and a crown of beauty from the hand of the Lord, because He will shelter them with His right hand and protect them with His arm.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.5:16}]
    inference: null
  - id: c3
    claim: He will take His zeal as full armor, wear righteousness as a breastplate, put on impartial judgment as a helmet, take holiness as a shield, and sharpen wrath for a sword; creation will fight with Him against the senseless.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.5:17}, {grade: OSB, ref: WIS.5:18}, {grade: OSB, ref: WIS.5:19}, {grade: OSB, ref: WIS.5:20}]
    inference: null
  - id: c4
    claim: Lawlessness will lay waste all the earth, and wrongdoing will overturn the thrones of rulers.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.5:23}]
    inference: null
  - id: c5
    claim: Kings and judges are told that power was given them from the Lord and their lordship from the Most High, who will search their works and examine their plans.
    rating: attested
    evidence: [{grade: OSB, ref: WIS.6:1}, {grade: OSB, ref: WIS.6:2}, {grade: OSB, ref: WIS.6:3}]
    inference: null
  - id: c6
    claim: "The rulers' power is not self-grounded; the same argument that overturns thrones by lawlessness also places the search of works in the Most High."
    rating: derived
    evidence: [{grade: OSB, ref: WIS.5:23}, {grade: OSB, ref: WIS.6:3}]
    inference: "5:23 names thrones overturned; 6:3 locates remaining lordship as given and about to be searched."
  - id: c7
    claim: The armor of God is a cosmic body, and hail is formlessness judging earth.
    rating: speculative
    evidence: [{grade: OSB, ref: WIS.5:18}, {grade: OSB, ref: WIS.5:22}]
    inference: Clothing-likeness and weather without a second relation; capped out.
textDefects:
  []
projection:
  status: approved
  note: "The rulers' power is not self-grounded; the same argument that overturns thrones by lawlessness also places the search of works in the Most High. The righteous live forever; their care is by the Most High (Wisdom of Solomon 5:15). They shall receive a kingly dwelling and a crown from the Lord's hand, who will shelter them (Wisdom of Solomon 5:16). He takes zeal as armor and turns creation into weapons against the senseless; lawlessness overturns the thrones of rulers (Wisdom of Solomon 5:17, 5:23). The dwelling is promised, not shown as already occupied."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Wisdom of Solomon 5:15–6:3 — Symbolic Lens

**Span:** WIS.5:15–WIS.6:3  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Wisdom argument. The righteous are promised care and a dwelling; the Lord arms Himself; creation fights; kings are told their power is given and will be searched.

**Actors and stated stakes:**
- **The righteous** — live forever; to receive dwelling and crown; to be sheltered.
- **The Lord / Most High** — cares, shelters, arms Himself, fights with creation, gave power, will search works.
- **Enemies / the senseless** — opposed by creation.
- **Kings and judges** — addressed; power from the Lord.

**Explicit norms and causes:**
- Shelter is the named reason for dwelling and crown (5:16).
- Power was given from the Lord (6:3).
- He will search works and plans (6:3).

**Ending or unresolved state:** Kings are warned. The search is future. The dwelling is future.

**Narrative or argumentative sequence:**

1. The righteous live forever; their reward is with the Lord; their care is by the Most High (5:15).
2. They shall receive a kingly dwelling and a crown from His hand, because He will shelter them (5:16).
3. He takes zeal as armor, turns creation into weapons, wears righteousness, judgment, holiness, and wrath (5:17–20).
4. Lightning, hail, sea, rivers, and wind oppose them; lawlessness lays waste the earth and overturns thrones (5:21–23).
5. Listen, kings and judges; you that rule over multitudes (6:1–2).
6. Power was given from the Lord, lordship from the Most High, who will search works and plans (6:3).

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| righteous live forever; future dwelling and crown from the Lord's hand | bound / contain; dwelling is future | telos: shelter; boundedness: hand and arm; trajectory: ray toward dwelling; reference: from the hand | WIS.5:15-16 |
| Lord arms Himself; creation fights; lawlessness overturns thrones | invert of expected royal security | telos: fight the senseless; boundedness: named gear; trajectory: assault, thrones down; reference: clothing-likeness | WIS.5:17-23 |
| kings told their power is given; He will search works | test; law = given power | telos: examine rulers; boundedness: from the Lord; trajectory: future search; reference: lordship not self-grounded | WIS.6:1-3 |

## Philology notes

- **Term or formula:** kingly dwelling and crown from the hand (WIS.5:16).
- **Root-family or textual relation:** future housing given from a named hand.
- **Grammatical work performed:** locates honor as given, not seized.
- **Translation gap and verification status:** attested.

## Resistance log

- **Unexpressed detail or register:** No named king is tried. Armor remains argumentative clothing.
- **Counterevidence or residue:** Dwelling is future. Thrones fall by lawlessness while shelter is promised — both remain.
- **Failed scale port:** Armor is not a cosmic body. Weather is not formlessness by image. The hand does not yet contain them as a present vessel through the close.
- **What would falsify or revise the reading:** Self-given royal power; a present housing without a future verb.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Righteous live forever; care by the Most High | attested | WIS.5:15 | Direct |
| Future dwelling and crown from the Lord's hand | attested | WIS.5:16 | Direct; future |
| Zeal as armor; creation fights the senseless | attested | WIS.5:17-20 | Direct |
| Lawlessness overturns thrones | attested | WIS.5:23 | Direct |
| Power given from the Lord; He will search works | attested | WIS.6:1-3 | Direct |
| Rulers' power is not self-grounded | derived | WIS.5:23; 6:3 | Overturn plus given-and-searched |
| Armor as cosmic body; hail as formlessness | speculative | WIS.5:18, 22 | Capped out |
