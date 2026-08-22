---
schemaId: loc.lens-readout.v1
pericopeId: DEU.1:8-DEU.1:17
citation: Deuteronomy 1:8–17
bookCode: DEU
chapterIds: [DEU.1]
historicalArc:
  genre: "Moses' retrospective speech; inherit the land, appoint judges, no partiality"
  actors: Moses; you (Israel); the Lord; Abraham, Isaac, Jacob; judges; the resident alien
  sequence: "the land is being delivered; go in and inherit what was sworn to the fathers; Moses could not bear them alone; the Lord multiplied them as stars; choose wise men, I will make them leaders; they said the thing is good; he appointed leaders of thousands, hundreds, fifties, tens, and judges; hear cases, judge righteously between a man and his brother or the resident alien; no partiality; judge small and great; do not shrink before any man's presence, for the judgment is God's; the too-hard case bring to me"
  norms: "judge righteously; no partiality; judgment is God's; hard cases come to Moses"
  ending: the hearing of hard cases is promised; no case is tried in this span
moves:
  - id: M1
    description: go in and inherit the land sworn to Abraham, Isaac, and Jacob
    operator: test
    roles:
      formBearer: Israel told to inherit
      formServer: none named
      formDissolver: none named
      law: go in and inherit the land I swore to your fathers
    discriminators:
      telos: take the sworn land
      boundedness: the land in your presence
      trajectory: ray of going in, not shown completed
      reference: "the oath to the fathers is not fused with this generation's going"
    witness: DEU.1:8
  - id: M2
    description: Moses cannot bear them alone; they choose wise men; he makes leaders of thousands down to tens, and judges
    operator: invert
    roles:
      formBearer: Moses who cannot bear them alone
      formServer: the chosen wise, understanding, and knowledgeable men
      formDissolver: none named
      law: I alone am not able to bear you
    discriminators:
      telos: spread the bearing across appointed leaders
      boundedness: thousands, hundreds, fifties, tens
      trajectory: undecided
      reference: leaders interpret the law; they are not Moses
    witness: DEU.1:9-15
  - id: M3
    description: "judge righteously including the resident alien; no partiality; small and great; do not shrink, for the judgment is God's; too-hard cases come to me"
    operator: test
    roles:
      formBearer: the judges
      formServer: none named
      formDissolver: none named
      law: "you shall not show partiality in judgment; the judgment is God's"
    discriminators:
      telos: "disclose whether judgment answers to God rather than to a man's presence"
      boundedness: small and great; the resident alien; cases too hard
      trajectory: undecided — cases are commanded, not tried
      reference: "judgment is God's, not the judge's possession"
    witness: DEU.1:16-17
philology:
  - term: leaders of thousands, of hundreds, of fifties, and of tens
    rootFamily: "DEU.1:15"
    grammaticalWork: administrative count of offices
    translationGap: technical-legal / census register; not converted into a symbolic count
    status: attested as office-count only
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: Star-multitude stays a comparison. No named lawsuit is heard. Technical-legal register is a known lens gap; operators are only on named moves.
  counterevidence: Moses still hears the too-hard case. The land-inheritance is commanded, not completed here.
  failedScalePort: Thousands-to-tens is not a cosmic hierarchy. Stars are not a heaven-port.
  falsify: "A charge to show partiality, or that made judgment the judge's private possession, would revise the reading."
confidenceLedger:
  - id: c1
    claim: Go in and inherit the land sworn to Abraham, Isaac, and Jacob, to give it to them and their seed after them.
    rating: attested
    evidence: [{grade: OSB, ref: DEU.1:8}]
    inference: null
  - id: c2
    claim: Moses said he alone was not able to bear them; the Lord had multiplied them as the stars of heaven.
    rating: attested
    evidence: [{grade: OSB, ref: DEU.1:9}, {grade: OSB, ref: DEU.1:10}]
    inference: null
  - id: c3
    claim: They chose wise, understanding, and knowledgeable men; he made them leaders of thousands, hundreds, fifties, and tens, judges to interpret the law.
    rating: attested
    evidence: [{grade: OSB, ref: DEU.1:13}, {grade: OSB, ref: DEU.1:15}]
    inference: null
  - id: c4
    claim: "Hear the cases between your brethren, and judge righteously between a man and his brother or the resident alien with him. You shall not show partiality; you shall judge the small and the great; you shall not shrink before any man's presence, for the judgment is God's. The case too hard for you, bring to me."
    rating: attested
    evidence: [{grade: OSB, ref: DEU.1:16}, {grade: OSB, ref: DEU.1:17}]
    inference: null
  - id: c5
    claim: "Alone-bearing is refused; judgment is located as God's, with hard cases still coming to Moses."
    rating: derived
    evidence: [{grade: OSB, ref: DEU.1:9}, {grade: OSB, ref: DEU.1:17}]
    inference: "1:9 states inability to bear alone; 1:17 locates judgment as God's and keeps a remainder for Moses."
  - id: c6
    claim: The administrative numbers are a cosmic hierarchy.
    rating: speculative
    evidence: [{grade: OSB, ref: DEU.1:15}]
    inference: Office-count in a legal register; capped out.
textDefects:
  []
projection:
  status: approved
  note: "Alone-bearing is refused; judgment is located as God's, with hard cases still coming to Moses. Go in and inherit the land sworn to Abraham, Isaac, and Jacob (Deuteronomy 1:8). Moses was not able to bear them alone; they chose wise men, and he made leaders of thousands down to tens, and judges (Deuteronomy 1:9–15). Hear cases and judge righteously, including the resident alien; show no partiality; the judgment is God's; the too-hard case, bring to me (Deuteronomy 1:16–17)."
  claimIds: [c1, c2, c3, c4, c5]
  threadIds: []
  threadClaims: {}
---

# Deuteronomy 1:8–17 — Symbolic Lens

**Span:** DEU.1:8–DEU.1:17  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Moses' retrospective speech; inherit the land, appoint judges, no partiality

**Actors and stated stakes:** Moses; you (Israel); the Lord; Abraham, Isaac, Jacob; judges; the resident alien

**Narrative or argumentative sequence:**

1. the land is being delivered.
2. go in and inherit what was sworn to the fathers.
3. Moses could not bear them alone.
4. the Lord multiplied them as stars.
5. choose wise men, I will make them leaders.
6. they said the thing is good.
7. he appointed leaders of thousands, hundreds, fifties, tens, and judges.
8. hear cases, judge righteously between a man and his brother or the resident alien.
9. no partiality.
10. judge small and great.
11. do not shrink before any man's presence, for the judgment is God's.
12. the too-hard case bring to me.

**Explicit norms and causes:** judge righteously; no partiality; judgment is God's; hard cases come to Moses

**Ending or unresolved state:** the hearing of hard cases is promised; no case is tried in this span

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| go in and inherit the land sworn to Abraham, Isaac, and Jacob | test; law = go in and inherit the land I swore to your fathers | telos: take the sworn land; boundedness: the land in your presence; trajectory: ray of going in, not shown completed; reference: the oath to the fathers is not fused with this generation's going | DEU.1:8 |
| Moses cannot bear them alone; they choose wise men; he makes leaders of thousands down to tens, and judges | invert; law = I alone am not able to bear you | telos: spread the bearing across appointed leaders; boundedness: thousands, hundreds, fifties, tens; trajectory: undecided; reference: leaders interpret the law; they are not Moses | DEU.1:9-15 |
| judge righteously including the resident alien; no partiality; small and great; do not shrink, for the judgment is God's; too-hard cases come to me | test; law = you shall not show partiality in judgment; the judgment is God's | telos: disclose whether judgment answers to God rather than to a man's presence; boundedness: small and great; the resident alien; cases too hard; trajectory: undecided — cases are commanded, not tried; reference: judgment is God's, not the judge's possession | DEU.1:16-17 |

## Philology notes

- **Term or formula:** leaders of thousands, of hundreds, of fifties, and of tens.
- **Root-family or textual relation:** DEU.1:15.
- **Grammatical work performed:** administrative count of offices.
- **Translation gap and verification status:** technical-legal / census register; not converted into a symbolic count; attested as office-count only.

## Resistance log

- **Unexpressed detail or register:** Star-multitude stays a comparison. No named lawsuit is heard. Technical-legal register is a known lens gap; operators are only on named moves.
- **Counterevidence or residue:** Moses still hears the too-hard case. The land-inheritance is commanded, not completed here.
- **Failed scale port:** Thousands-to-tens is not a cosmic hierarchy. Stars are not a heaven-port.
- **What would falsify or revise the reading:** A charge to show partiality, or that made judgment the judge's private possession, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Go in and inherit the land sworn to Abraham, Isaac, and Jacob, to give it to them and their seed after them. | attested | DEU.1:8 | Direct |
| Moses said he alone was not able to bear them; the Lord had multiplied them as the stars of heaven. | attested | DEU.1:9, DEU.1:10 | Direct |
| They chose wise, understanding, and knowledgeable men; he made them leaders of thousands, hundreds, fifties, and tens, judges to interpret the law. | attested | DEU.1:13, DEU.1:15 | Direct |
| Hear the cases between your brethren, and judge righteously between a man and his brother or the resident alien with him. You shall not show partiality; you shall judge the small and the great; you shall not shrink before any man's presence, for the judgment is God's. The case too hard for you, bring to me. | attested | DEU.1:16, DEU.1:17 | Direct |
| Alone-bearing is refused; judgment is located as God's, with hard cases still coming to Moses. | derived | DEU.1:9, DEU.1:17 | 1:9 states inability to bear alone; 1:17 locates judgment as God's and keeps a remainder for Moses. |
| The administrative numbers are a cosmic hierarchy. | speculative | DEU.1:15 | Office-count in a legal register; capped out. |
