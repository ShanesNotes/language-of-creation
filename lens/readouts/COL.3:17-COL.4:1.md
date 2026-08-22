---
schemaId: loc.lens-readout.v1
pericopeId: COL.3:17-COL.4:1
citation: "Colossians 3:17–4:1"
bookCode: COL
chapterIds: [COL.3, COL.4]
historicalArc:
  genre: "Epistle instruction: a general rule for word and deed, then household duties for wives and husbands, children and fathers, and bondservants and masters"
  actors: "the addressees; wives; husbands; children; parents; fathers; bondservants; masters according to the flesh; the Lord Jesus; God the Father; the Lord Christ; a Master in heaven"
  sequence: "the addressees are told to do all word or deed in the name of the Lord Jesus, giving thanks to God the Father through Him; wives are told to submit to their own husbands as is fitting in the Lord; husbands are told to love their wives and not be bitter toward them; children are told to obey their parents in all things, for this is well pleasing to the Lord; fathers are told not to provoke their children, lest they become discouraged; bondservants are told to obey in all things their masters according to the flesh, not with eyeservice as men-pleasers, but in sincerity of heart, fearing God; they are told to do whatever they do heartily as to the Lord and not to men; they are told that from the Lord they will receive the reward of the inheritance, for they serve the Lord Christ; he who does wrong will be repaid for what he has done, and there is no partiality; masters are told to give their bondservants what is just and fair, knowing that they also have a Master in heaven"
  norms: "do all in the name of the Lord Jesus; give thanks to God the Father through Him; wives submit as fitting in the Lord; husbands love wives and do not be bitter; children obey parents in all things as well pleasing to the Lord; fathers do not provoke children; bondservants obey flesh-masters in all things without eyeservice, in sincerity of heart, fearing God; do whatever you do heartily as to the Lord and not to men; serve the Lord Christ; wrong is repaid and there is no partiality; masters give what is just and fair; masters also have a Master in heaven"
  ending: "The span closes with masters charged to give what is just and fair because they also have a Master in heaven; it does not show anyone obeying, failing, or receiving the inheritance."
moves:
  - id: M1
    description: "Command all word and deed into the name of the Lord Jesus, with thanks to the Father through Him"
    operator: bound-contain
    roles:
      formBearer: "the addressees' word and deed"
      formServer: "the addressees giving thanks through Him"
      formDissolver: "none named"
      law: "do all in the name of the Lord Jesus"
    discriminators:
      telos: "all word and deed done in the name of the Lord Jesus, giving thanks to God the Father through Him"
      boundedness: "the name of the Lord Jesus; thanks through Him"
      trajectory: "undecided"
      reference: "participation: thanks goes to the Father through Him, keeping the addressees, the Lord Jesus, and the Father distinct"
    witness: "COL.3:17"
  - id: M2
    description: "Instruct wives, husbands, children, and fathers in paired household duties under the Lord"
    operator: bound-contain
    roles:
      formBearer: "the wife-husband and child-father households"
      formServer: "wives, husbands, children, and fathers in the offices addressed"
      formDissolver: "none named"
      law: "fitting in the Lord; well pleasing to the Lord; do not be bitter; do not provoke"
    discriminators:
      telos: "conduct fitting in the Lord and well pleasing to the Lord; children not discouraged"
      boundedness: "own husbands; in the Lord; parents; the father's restraint against provocation"
      trajectory: "undecided"
      reference: "participation: each office remains distinct while measured as fitting in the Lord"
    witness: "COL.3:18-COL.3:21"
  - id: M3
    description: "Command bondservants to obey flesh-masters in sincerity as service to the Lord Christ, with inheritance and impartial repayment"
    operator: bound-contain
    roles:
      formBearer: "bondservants' work"
      formServer: "bondservants fearing God in sincerity of heart"
      formDissolver: "none named"
      law: "obey masters according to the flesh; not eyeservice; as to the Lord and not to men; serve the Lord Christ; no partiality"
    discriminators:
      telos: "the reward of the inheritance from the Lord; service of the Lord Christ; repayment without partiality"
      boundedness: "masters according to the flesh; sincerity of heart; fearing God; as to the Lord and not to men"
      trajectory: "undecided"
      reference: "participation: flesh-masters stay distinct from the Lord Christ; work is done as to the Lord without treating men as the Lord"
    witness: "COL.3:22-COL.3:25"
  - id: M4
    description: "Charge masters to give what is just and fair, knowing they have a Master in heaven"
    operator: bound-contain
    roles:
      formBearer: "masters' authority over bondservants"
      formServer: "masters giving what is just and fair"
      formDissolver: "none named"
      law: "give what is just and fair; you also have a Master in heaven"
    discriminators:
      telos: "give bondservants what is just and fair"
      boundedness: "just and fair; a Master in heaven"
      trajectory: "undecided"
      reference: "participation: masters remain masters while also having a Master in heaven"
    witness: "COL.4:1"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not name its letter-writer and does not show anyone obeying, failing, or receiving the promised inheritance."
  counterevidence: "Children and bondservants are told to obey in all things, which leaves the limit of those offices unnamed inside the span."
  failedScalePort: "Wife-husband and child-father duties are not restated at a heavenly-Master scale in this span."
  falsify: "If the text identified flesh-masters with the Lord, or licensed bitterness, provocation, eyeservice, or partiality, the nested-containment reading would have to be revised."
confidenceLedger:
  - id: c1
    claim: "Whatever the addressees do in word or deed, they are to do all in the name of the Lord Jesus, giving thanks to God the Father through Him."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:17'}]
    inference: null
  - id: c2
    claim: "Wives are to submit to their own husbands as is fitting in the Lord, and husbands are to love their wives and not be bitter toward them."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:18'}, {grade: OSB, ref: 'COL.3:19'}]
    inference: null
  - id: c3
    claim: "Children are to obey their parents in all things, for this is well pleasing to the Lord, and fathers are not to provoke their children lest they become discouraged."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:20'}, {grade: OSB, ref: 'COL.3:21'}]
    inference: null
  - id: c4
    claim: "Bondservants are to obey in all things their masters according to the flesh, not with eyeservice as men-pleasers, but in sincerity of heart, fearing God."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:22'}]
    inference: null
  - id: c5
    claim: "Whatever they do, they are to do it heartily as to the Lord and not to men, knowing that from the Lord they will receive the reward of the inheritance, for they serve the Lord Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:23'}, {grade: OSB, ref: 'COL.3:24'}]
    inference: null
  - id: c6
    claim: "He who does wrong will be repaid for what he has done, and there is no partiality."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.3:25'}]
    inference: null
  - id: c7
    claim: "Masters are to give their bondservants what is just and fair, knowing that they also have a Master in heaven."
    rating: attested
    evidence: [{grade: OSB, ref: 'COL.4:1'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Whatever the addressees do in word or deed, they are to do all in the name of the Lord Jesus, giving thanks to God the Father through Him (Colossians 3:17). Wives are to submit to their own husbands as is fitting in the Lord, and husbands are to love their wives and not be bitter toward them (Colossians 3:18–19). Children are to obey their parents in all things, for this is well pleasing to the Lord, and fathers are not to provoke their children lest they become discouraged (Colossians 3:20–21)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Colossians 3:17–4:1 — Symbolic Lens

**Span:** COL.3:17–COL.4:1  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Epistle instruction: a general rule for word and deed, then household duties for wives and husbands, children and fathers, and bondservants and masters

**Actors and stated stakes:** the addressees; wives; husbands; children; parents; fathers; bondservants; masters according to the flesh; the Lord Jesus; God the Father; the Lord Christ; a Master in heaven

**Narrative or argumentative sequence:**

1. the addressees are told to do all word or deed in the name of the Lord Jesus, giving thanks to God the Father through Him.
2. wives are told to submit to their own husbands as is fitting in the Lord.
3. husbands are told to love their wives and not be bitter toward them.
4. children are told to obey their parents in all things, for this is well pleasing to the Lord.
5. fathers are told not to provoke their children, lest they become discouraged.
6. bondservants are told to obey in all things their masters according to the flesh, not with eyeservice as men-pleasers, but in sincerity of heart, fearing God.
7. they are told to do whatever they do heartily as to the Lord and not to men.
8. they are told that from the Lord they will receive the reward of the inheritance, for they serve the Lord Christ.
9. he who does wrong will be repaid for what he has done, and there is no partiality.
10. masters are told to give their bondservants what is just and fair, knowing that they also have a Master in heaven.

**Explicit norms and causes:** do all in the name of the Lord Jesus; give thanks to God the Father through Him; wives submit as fitting in the Lord; husbands love wives and do not be bitter; children obey parents in all things as well pleasing to the Lord; fathers do not provoke children; bondservants obey flesh-masters in all things without eyeservice, in sincerity of heart, fearing God; do whatever you do heartily as to the Lord and not to men; serve the Lord Christ; wrong is repaid and there is no partiality; masters give what is just and fair; masters also have a Master in heaven

**Ending or unresolved state:** The span closes with masters charged to give what is just and fair because they also have a Master in heaven; it does not show anyone obeying, failing, or receiving the inheritance.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Command all word and deed into the name of the Lord Jesus, with thanks to the Father through Him | bound / contain; law = do all in the name of the Lord Jesus | telos: all word and deed done in the name of the Lord Jesus, giving thanks to God the Father through Him; boundedness: the name of the Lord Jesus; thanks through Him; trajectory: undecided; reference: participation: thanks goes to the Father through Him, keeping the addressees, the Lord Jesus, and the Father distinct | COL.3:17 |
| Instruct wives, husbands, children, and fathers in paired household duties under the Lord | bound / contain; law = fitting in the Lord; well pleasing to the Lord; do not be bitter; do not provoke | telos: conduct fitting in the Lord and well pleasing to the Lord; children not discouraged; boundedness: own husbands; in the Lord; parents; the father's restraint against provocation; trajectory: undecided; reference: participation: each office remains distinct while measured as fitting in the Lord | COL.3:18-COL.3:21 |
| Command bondservants to obey flesh-masters in sincerity as service to the Lord Christ, with inheritance and impartial repayment | bound / contain; law = obey masters according to the flesh; not eyeservice; as to the Lord and not to men; serve the Lord Christ; no partiality | telos: the reward of the inheritance from the Lord; service of the Lord Christ; repayment without partiality; boundedness: masters according to the flesh; sincerity of heart; fearing God; as to the Lord and not to men; trajectory: undecided; reference: participation: flesh-masters stay distinct from the Lord Christ; work is done as to the Lord without treating men as the Lord | COL.3:22-COL.3:25 |
| Charge masters to give what is just and fair, knowing they have a Master in heaven | bound / contain; law = give what is just and fair; you also have a Master in heaven | telos: give bondservants what is just and fair; boundedness: just and fair; a Master in heaven; trajectory: undecided; reference: participation: masters remain masters while also having a Master in heaven | COL.4:1 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not name its letter-writer and does not show anyone obeying, failing, or receiving the promised inheritance.
- **Counterevidence or residue:** Children and bondservants are told to obey in all things, which leaves the limit of those offices unnamed inside the span.
- **Failed scale port:** Wife-husband and child-father duties are not restated at a heavenly-Master scale in this span.
- **What would falsify or revise the reading:** If the text identified flesh-masters with the Lord, or licensed bitterness, provocation, eyeservice, or partiality, the nested-containment reading would have to be revised.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Whatever the addressees do in word or deed, they are to do all in the name of the Lord Jesus, giving thanks to God the Father through Him. | attested | COL.3:17 | Direct |
| Wives are to submit to their own husbands as is fitting in the Lord, and husbands are to love their wives and not be bitter toward them. | attested | COL.3:18, COL.3:19 | Direct |
| Children are to obey their parents in all things, for this is well pleasing to the Lord, and fathers are not to provoke their children lest they become discouraged. | attested | COL.3:20, COL.3:21 | Direct |
| Bondservants are to obey in all things their masters according to the flesh, not with eyeservice as men-pleasers, but in sincerity of heart, fearing God. | attested | COL.3:22 | Direct |
| Whatever they do, they are to do it heartily as to the Lord and not to men, knowing that from the Lord they will receive the reward of the inheritance, for they serve the Lord Christ. | attested | COL.3:23, COL.3:24 | Direct |
| He who does wrong will be repaid for what he has done, and there is no partiality. | attested | COL.3:25 | Direct |
| Masters are to give their bondservants what is just and fair, knowing that they also have a Master in heaven. | attested | COL.4:1 | Direct |
