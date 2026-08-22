---
schemaId: loc.lens-readout.v1
pericopeId: EPH.5:1-EPH.5:8
citation: "Ephesians 5:1–8"
bookCode: EPH
chapterIds: [EPH.5]
historicalArc:
  genre: "hortatory epistle unit: commands on imitation, speech, association, and walking"
  actors: "the addressees (dear children, saints), God, Christ, fornicator and unclean person and covetous man, sons of disobedience, anyone who would deceive with empty words"
  sequence: "the addressees are told to be imitators of God as dear children; they are told to walk in love as Christ loved them and gave Himself as an offering and a sacrifice to God for a sweet-smelling aroma; fornication and all uncleanness or covetousness are not even to be named among them, as is fitting for saints; filthiness, foolish talking, and coarse jesting are not fitting, and giving of thanks is to replace them; they know that no fornicator, unclean person, nor covetous man who is an idolater has any inheritance in the kingdom of Christ and God; they are told to let no one deceive them with empty words, because of these things the wrath of God comes upon the sons of disobedience; they are told not to be partakers with them; they were once darkness but now are light in the Lord and are told to walk as children of light"
  norms: "imitate God as dear children; walk in love as Christ loved and gave Himself as offering and sacrifice; do not even name fornication, uncleanness, or covetousness among you, as is fitting for saints; filthiness, foolish talking, and coarse jesting are not fitting; give thanks instead; no inheritance in the kingdom of Christ and God for the named persons; do not be deceived with empty words; do not be partakers with the sons of disobedience; walk as children of light"
  ending: "the span closes on the command to walk as children of light after stating they were once darkness and now are light in the Lord; it does not show what that walk produces, nor any scene of wrath falling or of inheritance received"
moves:
  - id: M1
    description: "command the addressees to imitate God as dear children and to walk in love as Christ loved them and gave Himself as an offering and a sacrifice to God"
    operator: bound-contain
    roles:
      formBearer: "the addressees as dear children"
      formServer: "Christ, who loved them and gave Himself as an offering and a sacrifice to God"
      formDissolver: "none named"
      law: "imitate God as dear children; walk in love as Christ loved and gave Himself"
    discriminators:
      telos: "walk in love, as Christ also has loved us and given Himself for us, an offering and a sacrifice to God"
      boundedness: "command: as dear children; the offering to God as the measure of the walk"
      trajectory: "ray"
      reference: "participation"
    witness: "EPH.5:1-EPH.5:2"
  - id: M2
    description: "forbid naming fornication, uncleanness, or covetousness among them, and replace unfitting speech with thanksgiving"
    operator: bound-contain
    roles:
      formBearer: "the addressees as saints"
      formServer: "none named"
      formDissolver: "none named"
      law: "let it not even be named among you, as is fitting for saints; rather giving of thanks"
    discriminators:
      telos: "as is fitting for saints; rather giving of thanks"
      boundedness: "command: not even named among you"
      trajectory: "undecided"
      reference: "undecided"
    witness: "EPH.5:3-EPH.5:4"
  - id: M3
    description: "deny inheritance in the kingdom of Christ and God to the named persons, and warn that empty words must not hide the wrath coming on the sons of disobedience"
    operator: bound-contain
    roles:
      formBearer: "the addressees, whose inheritance in the kingdom of Christ and God is at issue"
      formServer: "none named"
      formDissolver: "none named"
      law: "no fornicator, unclean person, nor covetous man who is an idolater has any inheritance in the kingdom of Christ and God; because of these things the wrath of God comes upon the sons of disobedience"
    discriminators:
      telos: "no inheritance in the kingdom of Christ and God; the wrath of God comes upon the sons of disobedience"
      boundedness: "place: the kingdom of Christ and God"
      trajectory: "ray"
      reference: "undecided"
    witness: "EPH.5:5-EPH.5:6"
  - id: M4
    description: "forbid partaking with the disobedient, declare the addressees were once darkness and now are light in the Lord, and command them to walk as children of light"
    operator: bound-contain
    roles:
      formBearer: "the addressees, now light in the Lord"
      formServer: "none named"
      formDissolver: "none named"
      law: "do not be partakers with them; walk as children of light"
    discriminators:
      telos: "do not be partakers with them; walk as children of light"
      boundedness: "command: do not be partakers with them; in the Lord"
      trajectory: "ray"
      reference: "participation"
    witness: "EPH.5:7-EPH.5:8"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span leaves the fruit of walking as children of light unstated and leaves the sweet-smelling aroma as sacrificial wording without a temple procedure."
  counterevidence: "The former-darkness and now-light declaration states a completed change of identity rather than a limit being drawn, which strains treating M4 as only bound-contain."
  failedScalePort: "The span never restates Christ's offering-to-God as the same relation at the scale of the addressees' thanksgiving or association, so no scale port is claimed."
  falsify: "An in-span return of Christ from the sacrifice, or a quoted empty word that copies a command in order to displace it, would require moving M1 or M3 off bound-contain."
confidenceLedger:
  - id: c1
    claim: "The addressees are told to be imitators of God as dear children."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.5:1'}]
    inference: null
  - id: c2
    claim: "They are told to walk in love, as Christ also has loved us and given Himself for us, an offering and a sacrifice to God for a sweet-smelling aroma."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.5:2'}]
    inference: null
  - id: c3
    claim: "Fornication and all uncleanness or covetousness are not even to be named among them, as is fitting for saints, and filthiness, foolish talking, and coarse jesting are not fitting, but rather giving of thanks."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.5:3'}, {grade: OSB, ref: 'EPH.5:4'}]
    inference: null
  - id: c4
    claim: "No fornicator, unclean person, nor covetous man, who is an idolater, has any inheritance in the kingdom of Christ and God."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.5:5'}]
    inference: null
  - id: c5
    claim: "No one is to deceive them with empty words, for because of these things the wrath of God comes upon the sons of disobedience."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.5:6'}]
    inference: null
  - id: c6
    claim: "They are told not to be partakers with them."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.5:7'}]
    inference: null
  - id: c7
    claim: "They were once darkness, but now they are light in the Lord, and they are told to walk as children of light."
    rating: attested
    evidence: [{grade: OSB, ref: 'EPH.5:8'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "They are told to walk in love, as Christ also has loved us and given Himself for us, an offering and a sacrifice to God for a sweet-smelling aroma (Ephesians 5:2). Fornication and all uncleanness or covetousness are not even to be named among them, as is fitting for saints, and filthiness, foolish talking, and coarse jesting are not fitting, but rather giving of thanks (Ephesians 5:3–4). They are told not to be partakers with them (Ephesians 5:7). They were once darkness, but now they are light in the Lord, and they are told to walk as children of light (Ephesians 5:8)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Ephesians 5:1–8 — Symbolic Lens

**Span:** EPH.5:1–EPH.5:8  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** hortatory epistle unit: commands on imitation, speech, association, and walking

**Actors and stated stakes:** the addressees (dear children, saints), God, Christ, fornicator and unclean person and covetous man, sons of disobedience, anyone who would deceive with empty words

**Narrative or argumentative sequence:**

1. the addressees are told to be imitators of God as dear children.
2. they are told to walk in love as Christ loved them and gave Himself as an offering and a sacrifice to God for a sweet-smelling aroma.
3. fornication and all uncleanness or covetousness are not even to be named among them, as is fitting for saints.
4. filthiness, foolish talking, and coarse jesting are not fitting, and giving of thanks is to replace them.
5. they know that no fornicator, unclean person, nor covetous man who is an idolater has any inheritance in the kingdom of Christ and God.
6. they are told to let no one deceive them with empty words, because of these things the wrath of God comes upon the sons of disobedience.
7. they are told not to be partakers with them.
8. they were once darkness but now are light in the Lord and are told to walk as children of light.

**Explicit norms and causes:** imitate God as dear children; walk in love as Christ loved and gave Himself as offering and sacrifice; do not even name fornication, uncleanness, or covetousness among you, as is fitting for saints; filthiness, foolish talking, and coarse jesting are not fitting; give thanks instead; no inheritance in the kingdom of Christ and God for the named persons; do not be deceived with empty words; do not be partakers with the sons of disobedience; walk as children of light

**Ending or unresolved state:** the span closes on the command to walk as children of light after stating they were once darkness and now are light in the Lord; it does not show what that walk produces, nor any scene of wrath falling or of inheritance received

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| command the addressees to imitate God as dear children and to walk in love as Christ loved them and gave Himself as an offering and a sacrifice to God | bound / contain; law = imitate God as dear children; walk in love as Christ loved and gave Himself | telos: walk in love, as Christ also has loved us and given Himself for us, an offering and a sacrifice to God; boundedness: command: as dear children; the offering to God as the measure of the walk; trajectory: ray; reference: participation | EPH.5:1-EPH.5:2 |
| forbid naming fornication, uncleanness, or covetousness among them, and replace unfitting speech with thanksgiving | bound / contain; law = let it not even be named among you, as is fitting for saints; rather giving of thanks | telos: as is fitting for saints; rather giving of thanks; boundedness: command: not even named among you; trajectory: undecided; reference: undecided | EPH.5:3-EPH.5:4 |
| deny inheritance in the kingdom of Christ and God to the named persons, and warn that empty words must not hide the wrath coming on the sons of disobedience | bound / contain; law = no fornicator, unclean person, nor covetous man who is an idolater has any inheritance in the kingdom of Christ and God; because of these things the wrath of God comes upon the sons of disobedience | telos: no inheritance in the kingdom of Christ and God; the wrath of God comes upon the sons of disobedience; boundedness: place: the kingdom of Christ and God; trajectory: ray; reference: undecided | EPH.5:5-EPH.5:6 |
| forbid partaking with the disobedient, declare the addressees were once darkness and now are light in the Lord, and command them to walk as children of light | bound / contain; law = do not be partakers with them; walk as children of light | telos: do not be partakers with them; walk as children of light; boundedness: command: do not be partakers with them; in the Lord; trajectory: ray; reference: participation | EPH.5:7-EPH.5:8 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span leaves the fruit of walking as children of light unstated and leaves the sweet-smelling aroma as sacrificial wording without a temple procedure.
- **Counterevidence or residue:** The former-darkness and now-light declaration states a completed change of identity rather than a limit being drawn, which strains treating M4 as only bound-contain.
- **Failed scale port:** The span never restates Christ's offering-to-God as the same relation at the scale of the addressees' thanksgiving or association, so no scale port is claimed.
- **What would falsify or revise the reading:** An in-span return of Christ from the sacrifice, or a quoted empty word that copies a command in order to displace it, would require moving M1 or M3 off bound-contain.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| The addressees are told to be imitators of God as dear children. | attested | EPH.5:1 | Direct |
| They are told to walk in love, as Christ also has loved us and given Himself for us, an offering and a sacrifice to God for a sweet-smelling aroma. | attested | EPH.5:2 | Direct |
| Fornication and all uncleanness or covetousness are not even to be named among them, as is fitting for saints, and filthiness, foolish talking, and coarse jesting are not fitting, but rather giving of thanks. | attested | EPH.5:3, EPH.5:4 | Direct |
| No fornicator, unclean person, nor covetous man, who is an idolater, has any inheritance in the kingdom of Christ and God. | attested | EPH.5:5 | Direct |
| No one is to deceive them with empty words, for because of these things the wrath of God comes upon the sons of disobedience. | attested | EPH.5:6 | Direct |
| They are told not to be partakers with them. | attested | EPH.5:7 | Direct |
| They were once darkness, but now they are light in the Lord, and they are told to walk as children of light. | attested | EPH.5:8 | Direct |
