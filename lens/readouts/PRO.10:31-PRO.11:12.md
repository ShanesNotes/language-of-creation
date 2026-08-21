---
schemaId: loc.lens-readout.v1
pericopeId: PRO.10:31-PRO.11:12
citation: Proverbs 10:31–11:12
bookCode: PRO
chapterIds: [PRO.10, PRO.11]
historicalArc:
  genre: Wisdom couplets; righteous and ungodly contrasted, then city, counsel, leadership
  actors: righteous men; the ungodly; the Lord; a city; those without leadership
  sequence: "the appointed span begins at 10:31, which is missing from the stored Proverbs 10 (that chapter ends at v.28); stored text resumes at 11:1 with deceitful scales versus a righteous weight; arrogance and dishonor versus the humble; a righteous man's death leaves regret, the ungodly's destruction brings joy; righteousness cuts straight paths; upright men are delivered, lawless taken to destruction; a righteous man's hope does not perish; a righteous man escapes a snare, the ungodly is handed over; a snare in the ungodly's mouth; a city stays upright by the righteous and is razed by the ungodly's mouths; a man lacking discernment treats citizens with contempt, a discerning man keeps quiet; a double-tongued man reveals council, a faithful man conceals; those with no leadership fall like leaves, salvation in much counsel"
  norms: righteous weight is acceptable; the humble mouth meditates on wisdom; there is salvation in much counsel
  ending: "salvation in much counsel; 10:31 itself is not in the app text"
moves:
  - id: M1
    description: deceitful scales are an abomination; a righteous weight is acceptable; arrogance enters with dishonor; the humble mouth meditates on wisdom
    operator: invert
    roles:
      formBearer: the humble / the righteous weight
      formServer: none named
      formDissolver: none named
      law: a righteous weight is acceptable to Him
    discriminators:
      telos: rank true weight and humility against deceit and arrogance
      boundedness: "scales; the Lord's acceptance"
      trajectory: undecided
      reference: weight and deceit remain distinct measures
    witness: PRO.11:1-2
  - id: M2
    description: "a righteous man's death leaves regret and his hope does not perish; the ungodly are destroyed, handed over, their boast perishes"
    operator: invert
    roles:
      formBearer: the righteous man who dies
      formServer: none named
      formDissolver: none named
      law: When a righteous man dies, his hope does not perish
    discriminators:
      telos: "rank the righteous death as regret and unperished hope against the ungodly's destruction"
      boundedness: death; snare; hope
      trajectory: undecided
      reference: two deaths are compared, not fused
    witness: PRO.11:3-7
  - id: M3
    description: a city stays upright in the good things of the righteous and is razed by ungodly mouths; no leadership, they fall like leaves; salvation in much counsel
    operator: test
    roles:
      formBearer: the city / those for whom there is no leadership
      formServer: none named
      formDissolver: the mouths of the ungodly
      law: there is salvation in much counsel
    discriminators:
      telos: "disclose the city's standing by righteous goods versus ungodly mouths"
      boundedness: the city; counsel
      trajectory: undecided
      reference: the city is not fused with either mouth
    witness: PRO.11:9-12
philology:
  - term: "missing PRO.10:31"
    rootFamily: "calendar span PRO.10:31–11:12"
    grammaticalWork: "the stored chapter 10 ends at v.28; no 10:31 exists to witness"
    translationGap: LXX/MT numbering mismatch in the app text
    status: "logged as missing; claims use 11:1–12 only"
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: "10:31–32 are not in the stored English. Couplets do not become a narrative of one city."
  counterevidence: Righteous death is twice treated (regret; hope does not perish). Both stand.
  failedScalePort: Scales are not a cosmic judgment-machine. Leaves are not a tree-of-life port.
  falsify: "A stored 10:31 that reversed these couplets, or a close that made deceitful scales acceptable, would revise the reading."
confidenceLedger:
  - id: c1
    claim: Deceitful scales are an abomination before the Lord, but a righteous weight is acceptable to Him.
    rating: attested
    evidence: [{grade: OSB, ref: PRO.11:1}]
    inference: null
  - id: c2
    claim: Wherever arrogance enters, there also is dishonor, but the mouth of the humble meditates on wisdom.
    rating: attested
    evidence: [{grade: OSB, ref: PRO.11:2}]
    inference: null
  - id: c3
    claim: When a righteous man dies, he leaves regret, and his hope does not perish; the destruction of the ungodly is immediate and their boast perishes.
    rating: attested
    evidence: [{grade: OSB, ref: PRO.11:3}, {grade: OSB, ref: PRO.11:6}]
    inference: null
  - id: c4
    claim: A city stays upright in the good things of the righteous, but it is razed to the ground by the mouths of the ungodly.
    rating: attested
    evidence: [{grade: OSB, ref: PRO.11:9}]
    inference: null
  - id: c5
    claim: Those for whom there is no leadership fall like leaves, but there is salvation in much counsel.
    rating: attested
    evidence: [{grade: OSB, ref: PRO.11:12}]
    inference: null
  - id: c6
    claim: "Expected honor of intact scales, long boast, and standing city is turned: deceit is abomination, the ungodly's boast perishes, and ungodly mouths raze the city."
    rating: derived
    evidence: [{grade: OSB, ref: PRO.11:1}, {grade: OSB, ref: PRO.11:6}, {grade: OSB, ref: PRO.11:9}]
    inference: Each couplet names the ungodly side as loss against the righteous side as standing.
  - id: c7
    claim: "The missing 10:31 can be supplied from another Bible as a shipping witness."
    rating: speculative
    evidence: [{grade: OSB, ref: PRO.11:1}]
    inference: "The app text does not hold 10:31; no witness may be invented."
textDefects:
  - ref: PRO.10:31
    kind: missing
    note: "app scripture.db has no PRO.10:29–31; chapter 10 max verse is 28"
projection:
  status: approved
  note: "The appointed opening verse is missing from the stored English, which ends Proverbs 10 at verse 28. Deceitful scales are an abomination; a righteous weight is acceptable (Proverbs 11:1). When a righteous man dies, his hope does not perish; the ungodly's boast perishes (Proverbs 11:6). A city stays upright in the righteous' good things and is razed by ungodly mouths (Proverbs 11:9). Those with no leadership fall like leaves; there is salvation in much counsel (Proverbs 11:12)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [invert]
---

# Proverbs 10:31–11:12 — Symbolic Lens

**Span:** PRO.10:31–PRO.11:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Wisdom couplets; righteous and ungodly contrasted, then city, counsel, leadership

**Actors and stated stakes:** righteous men; the ungodly; the Lord; a city; those without leadership

**Narrative or argumentative sequence:**

1. the appointed span begins at 10:31, which is missing from the stored Proverbs 10 (that chapter ends at v.28).
2. stored text resumes at 11:1 with deceitful scales versus a righteous weight.
3. arrogance and dishonor versus the humble.
4. a righteous man's death leaves regret, the ungodly's destruction brings joy.
5. righteousness cuts straight paths.
6. upright men are delivered, lawless taken to destruction.
7. a righteous man's hope does not perish.
8. a righteous man escapes a snare, the ungodly is handed over.
9. a snare in the ungodly's mouth.
10. a city stays upright by the righteous and is razed by the ungodly's mouths.
11. a man lacking discernment treats citizens with contempt, a discerning man keeps quiet.
12. a double-tongued man reveals council, a faithful man conceals.
13. those with no leadership fall like leaves, salvation in much counsel.

**Explicit norms and causes:** righteous weight is acceptable; the humble mouth meditates on wisdom; there is salvation in much counsel

**Ending or unresolved state:** salvation in much counsel; 10:31 itself is not in the app text

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| deceitful scales are an abomination; a righteous weight is acceptable; arrogance enters with dishonor; the humble mouth meditates on wisdom | invert; law = a righteous weight is acceptable to Him | telos: rank true weight and humility against deceit and arrogance; boundedness: scales; the Lord's acceptance; trajectory: undecided; reference: weight and deceit remain distinct measures | PRO.11:1-2 |
| a righteous man's death leaves regret and his hope does not perish; the ungodly are destroyed, handed over, their boast perishes | invert; law = When a righteous man dies, his hope does not perish | telos: rank the righteous death as regret and unperished hope against the ungodly's destruction; boundedness: death; snare; hope; trajectory: undecided; reference: two deaths are compared, not fused | PRO.11:3-7 |
| a city stays upright in the good things of the righteous and is razed by ungodly mouths; no leadership, they fall like leaves; salvation in much counsel | test; law = there is salvation in much counsel | telos: disclose the city's standing by righteous goods versus ungodly mouths; boundedness: the city; counsel; trajectory: undecided; reference: the city is not fused with either mouth | PRO.11:9-12 |

## Philology notes

- **Term or formula:** missing PRO.10:31.
- **Root-family or textual relation:** calendar span PRO.10:31–11:12.
- **Grammatical work performed:** the stored chapter 10 ends at v.28; no 10:31 exists to witness.
- **Translation gap and verification status:** LXX/MT numbering mismatch in the app text; logged as missing; claims use 11:1–12 only.

## Resistance log

- **Unexpressed detail or register:** 10:31–32 are not in the stored English. Couplets do not become a narrative of one city.
- **Counterevidence or residue:** Righteous death is twice treated (regret; hope does not perish). Both stand.
- **Failed scale port:** Scales are not a cosmic judgment-machine. Leaves are not a tree-of-life port.
- **What would falsify or revise the reading:** A stored 10:31 that reversed these couplets, or a close that made deceitful scales acceptable, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Deceitful scales are an abomination before the Lord, but a righteous weight is acceptable to Him. | attested | PRO.11:1 | Direct |
| Wherever arrogance enters, there also is dishonor, but the mouth of the humble meditates on wisdom. | attested | PRO.11:2 | Direct |
| When a righteous man dies, he leaves regret, and his hope does not perish; the destruction of the ungodly is immediate and their boast perishes. | attested | PRO.11:3, PRO.11:6 | Direct |
| A city stays upright in the good things of the righteous, but it is razed to the ground by the mouths of the ungodly. | attested | PRO.11:9 | Direct |
| Those for whom there is no leadership fall like leaves, but there is salvation in much counsel. | attested | PRO.11:12 | Direct |
| Expected honor of intact scales, long boast, and standing city is turned: deceit is abomination, the ungodly's boast perishes, and ungodly mouths raze the city. | derived | PRO.11:1, PRO.11:6, PRO.11:9 | Each couplet names the ungodly side as loss against the righteous side as standing. |
| The missing 10:31 can be supplied from another Bible as a shipping witness. | speculative | PRO.11:1 | The app text does not hold 10:31; no witness may be invented. |
