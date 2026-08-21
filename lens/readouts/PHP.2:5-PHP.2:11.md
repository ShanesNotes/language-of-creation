---
schemaId: loc.lens-readout.v1
pericopeId: PHP.2:5-PHP.2:11
citation: Philippians 2:5–11
bookCode: PHP
chapterIds: [PHP.2]
historicalArc:
  genre: epistle paraenesis; the mind in Christ Jesus stated as descent and exaltation
  actors: the addressees; Christ Jesus; God who exalts; every knee and every tongue in heaven, earth, and under the earth
  sequence: "let this mind be in you which was also in Christ Jesus; being in the form of God He did not consider equality robbery; He made Himself of no reputation, took a bondservant's form, came in likeness of men; found as a man He humbled Himself to death, even the cross; therefore God highly exalted Him and gave the name above every name; every knee should bow and every tongue confess that Jesus Christ is Lord, to the Father's glory"
  norms: the mind to be in them is the one that was in Christ Jesus; the exaltation is therefore, after the death of the cross
  ending: "confession of Lordship to the Father's glory is the stated end; the bowing is not narrated as already complete in the addressees"
moves:
  - id: M1
    description: "set the addressees' mind to the mind that was in Christ Jesus, who, in the form of God, did not treat equality as robbery"
    operator: test
    roles:
      formBearer: the addressees
      formServer: none named
      formDissolver: none named
      law: let this mind be in you which was also in Christ Jesus
    discriminators:
      telos: have among them the mind that was in Him
      boundedness: the mind named as His
      trajectory: undecided
      reference: the mind is in them as it was in Him; they are not Him
    witness: PHP.2:5-6
  - id: M2
    description: "He made Himself of no reputation, took a bondservant's form, came in likeness of men, humbled Himself to death of the cross"
    operator: descend-return
    roles:
      formBearer: Christ Jesus
      formServer: none named
      formDissolver: none named
      law: obedient to the point of death, even the death of the cross
    discriminators:
      telos: humble the same one who was in the form of God
      boundedness: the cross as the low point named
      trajectory: loop begun — descent of the same form; return is the next sentence
      reference: likeness of men; He is not said to cease being the same one
    witness: PHP.2:7-8
  - id: M3
    description: "therefore God highly exalted Him and gave the name above every name; every knee should bow and every tongue confess Him Lord, to the Father's glory"
    operator: invert
    roles:
      formBearer: Christ Jesus, given the name above every name
      formServer: God who exalted Him
      formDissolver: none named
      law: the name above every name; Jesus Christ is Lord, to the glory of God the Father
    discriminators:
      telos: exalt the one who went to the cross
      boundedness: heaven, earth, and under the earth
      trajectory: the descent reversed in exaltation
      reference: "every tongue confesses Him Lord to the Father's glory; He is not the Father"
    witness: PHP.2:9-11
philology:
  - term: form of God / form of a bondservant
    rootFamily: "PHP.2:6-7"
    grammaticalWork: the same one takes a second form without a replacement of identity
    translationGap: Greek morphe not checked
    status: attested as English form; lexicon unverified
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: No narrative scene of the cross is told. The hymn-like sequence is argument for a mind, not a passion gospel.
  counterevidence: The return is exaltation by God, not a narrated walk back from a tomb in this span. Knees and tongues are future-should.
  failedScalePort: Form is not a Platonic essence here. Under the earth is not a second cosmology beyond the three-level bowing list.
  falsify: A close that left Him in the death of the cross without the therefore-exaltation, or that fused Him with the Father, would revise the reading.
confidenceLedger:
  - id: c1
    claim: Let this mind be in you which was also in Christ Jesus, who, being in the form of God, did not consider it robbery to be equal with God.
    rating: attested
    evidence: [{grade: OSB, ref: PHP.2:5}, {grade: OSB, ref: PHP.2:6}]
    inference: null
  - id: c2
    claim: He made Himself of no reputation, taking the form of a bondservant, and coming in the likeness of men.
    rating: attested
    evidence: [{grade: OSB, ref: PHP.2:7}]
    inference: null
  - id: c3
    claim: Being found in appearance as a man, He humbled Himself and became obedient to the point of death, even the death of the cross.
    rating: attested
    evidence: [{grade: OSB, ref: PHP.2:8}]
    inference: null
  - id: c4
    claim: Therefore God also has highly exalted Him and given Him the name which is above every name.
    rating: attested
    evidence: [{grade: OSB, ref: PHP.2:9}]
    inference: null
  - id: c5
    claim: At the name of Jesus every knee should bow, of those in heaven, and of those on earth, and of those under the earth, and every tongue confess that Jesus Christ is Lord, to the glory of God the Father.
    rating: attested
    evidence: [{grade: OSB, ref: PHP.2:10}, {grade: OSB, ref: PHP.2:11}]
    inference: null
  - id: c6
    claim: The same one who goes down to the death of the cross is the one God exalts; the therefore joins the low point to the name above every name.
    rating: derived
    evidence: [{grade: OSB, ref: PHP.2:8}, {grade: OSB, ref: PHP.2:9}]
    inference: "The therefore of 2:9 takes 2:8's cross as its ground."
  - id: c7
    claim: Bondservant-form is a parody of God-form.
    rating: speculative
    evidence: [{grade: OSB, ref: PHP.2:6}, {grade: OSB, ref: PHP.2:7}]
    inference: Two forms of the same one are named; a copy attacking a source is not; capped out.
textDefects:
  []
projection:
  status: approved
  note: "Let this mind be in you which was also in Christ Jesus, who, being in the form of God, did not consider equality with God robbery (Philippians 2:5–6). He made Himself of no reputation, taking a bondservant's form, and humbled Himself to death, even the death of the cross (Philippians 2:7–8). Therefore God highly exalted Him and gave Him the name above every name, that every knee should bow and every tongue confess that Jesus Christ is Lord, to the glory of God the Father (Philippians 2:9–11)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: [descend-return, invert]
  threadClaims:
    descend-return: [c6]
    invert: [c6]
---

# Philippians 2:5–11 — Symbolic Lens

**Span:** PHP.2:5–PHP.2:11  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistle paraenesis; the mind in Christ Jesus stated as descent and exaltation

**Actors and stated stakes:** the addressees; Christ Jesus; God who exalts; every knee and every tongue in heaven, earth, and under the earth

**Narrative or argumentative sequence:**

1. let this mind be in you which was also in Christ Jesus.
2. being in the form of God He did not consider equality robbery.
3. He made Himself of no reputation, took a bondservant's form, came in likeness of men.
4. found as a man He humbled Himself to death, even the cross.
5. therefore God highly exalted Him and gave the name above every name.
6. every knee should bow and every tongue confess that Jesus Christ is Lord, to the Father's glory.

**Explicit norms and causes:** the mind to be in them is the one that was in Christ Jesus; the exaltation is therefore, after the death of the cross

**Ending or unresolved state:** confession of Lordship to the Father's glory is the stated end; the bowing is not narrated as already complete in the addressees

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| set the addressees' mind to the mind that was in Christ Jesus, who, in the form of God, did not treat equality as robbery | test; law = let this mind be in you which was also in Christ Jesus | telos: have among them the mind that was in Him; boundedness: the mind named as His; trajectory: undecided; reference: the mind is in them as it was in Him; they are not Him | PHP.2:5-6 |
| He made Himself of no reputation, took a bondservant's form, came in likeness of men, humbled Himself to death of the cross | descend / return; law = obedient to the point of death, even the death of the cross | telos: humble the same one who was in the form of God; boundedness: the cross as the low point named; trajectory: loop begun — descent of the same form; return is the next sentence; reference: likeness of men; He is not said to cease being the same one | PHP.2:7-8 |
| therefore God highly exalted Him and gave the name above every name; every knee should bow and every tongue confess Him Lord, to the Father's glory | invert; law = the name above every name; Jesus Christ is Lord, to the glory of God the Father | telos: exalt the one who went to the cross; boundedness: heaven, earth, and under the earth; trajectory: the descent reversed in exaltation; reference: every tongue confesses Him Lord to the Father's glory; He is not the Father | PHP.2:9-11 |

## Philology notes

- **Term or formula:** form of God / form of a bondservant.
- **Root-family or textual relation:** PHP.2:6-7.
- **Grammatical work performed:** the same one takes a second form without a replacement of identity.
- **Translation gap and verification status:** Greek morphe not checked; attested as English form; lexicon unverified.

## Resistance log

- **Unexpressed detail or register:** No narrative scene of the cross is told. The hymn-like sequence is argument for a mind, not a passion gospel.
- **Counterevidence or residue:** The return is exaltation by God, not a narrated walk back from a tomb in this span. Knees and tongues are future-should.
- **Failed scale port:** Form is not a Platonic essence here. Under the earth is not a second cosmology beyond the three-level bowing list.
- **What would falsify or revise the reading:** A close that left Him in the death of the cross without the therefore-exaltation, or that fused Him with the Father, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Let this mind be in you which was also in Christ Jesus, who, being in the form of God, did not consider it robbery to be equal with God. | attested | PHP.2:5, PHP.2:6 | Direct |
| He made Himself of no reputation, taking the form of a bondservant, and coming in the likeness of men. | attested | PHP.2:7 | Direct |
| Being found in appearance as a man, He humbled Himself and became obedient to the point of death, even the death of the cross. | attested | PHP.2:8 | Direct |
| Therefore God also has highly exalted Him and given Him the name which is above every name. | attested | PHP.2:9 | Direct |
| At the name of Jesus every knee should bow, of those in heaven, and of those on earth, and of those under the earth, and every tongue confess that Jesus Christ is Lord, to the glory of God the Father. | attested | PHP.2:10, PHP.2:11 | Direct |
| The same one who goes down to the death of the cross is the one God exalts; the therefore joins the low point to the name above every name. | derived | PHP.2:8, PHP.2:9 | The therefore of 2:9 takes 2:8's cross as its ground. |
| Bondservant-form is a parody of God-form. | speculative | PHP.2:6, PHP.2:7 | Two forms of the same one are named; a copy attacking a source is not; capped out. |
