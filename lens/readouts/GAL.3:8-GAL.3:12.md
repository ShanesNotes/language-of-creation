---
schemaId: loc.lens-readout.v1
pericopeId: GAL.3:8-GAL.3:12
citation: "Galatians 3:8–12"
bookCode: GAL
chapterIds: [GAL.3]
historicalArc:
  genre: "epistolary argument citing written Scripture on blessing, curse, justification, law, and faith"
  actors: "Scripture, God, Abraham, the Gentiles and nations, those who are of faith, those of the works of the law, the just, the man who does them"
  sequence: "Scripture, foreseeing that God would justify the Gentiles by faith, preaches the gospel to Abraham beforehand, saying that in him all the nations shall be blessed; those who are of faith are blessed with believing Abraham; as many as are of the works of the law are under the curse, because it is written that everyone who does not continue in all things written in the book of the law, to do them, is cursed; that no one is justified by the law in the sight of God is evident, for the just shall live by faith; yet the law is not of faith, but the man who does them shall live by them"
  norms: "God would justify the Gentiles by faith; in Abraham all the nations shall be blessed; cursed is everyone who does not continue in all things written in the book of the law, to do them; no one is justified by the law in the sight of God; the just shall live by faith; the law is not of faith; the man who does them shall live by them"
  ending: "The span closes by stating that the law is not of faith and quoting that the man who does them shall live by them; it does not show Abraham hearing the original word, any Gentile actually justified, or anyone completing or breaking the law in narrative time"
moves:
  - id: M1
    description: "preaches the gospel beforehand to Abraham and blesses those of faith with him"
    operator: bound-contain
    roles:
      formBearer: "believing Abraham"
      formServer: "Scripture"
      formDissolver: "none named"
      law: "God would justify the Gentiles by faith; in Abraham all the nations shall be blessed"
    discriminators:
      telos: "justify the Gentiles by faith and bless all the nations in Abraham"
      boundedness: "the spoken promise placing blessing in Abraham; those who are of faith"
      trajectory: "undecided"
      reference: "participation"
    witness: "GAL.3:8-GAL.3:9"
  - id: M2
    description: "places those of the works of the law under the written curse"
    operator: bound-contain
    roles:
      formBearer: "those of the works of the law"
      formServer: "none named"
      formDissolver: "none named"
      law: "cursed is everyone who does not continue in all things written in the book of the law, to do them"
    discriminators:
      telos: "the written curse holds everyone who does not do all the law's things"
      boundedness: "the book of the law and the demand to continue in all things"
      trajectory: "undecided"
      reference: "undecided"
    witness: "GAL.3:10"
  - id: M3
    description: "denies justification by the law and assigns the just's life to faith"
    operator: bound-contain
    roles:
      formBearer: "the just"
      formServer: "none named"
      formDissolver: "none named"
      law: "no one is justified by the law in the sight of God; the just shall live by faith"
    discriminators:
      telos: "the just shall live by faith, not be justified by the law"
      boundedness: "in the sight of God; the law as a denied justifying ground"
      trajectory: "undecided"
      reference: "undecided"
    witness: "GAL.3:11"
  - id: M4
    description: "separates the law from faith and measures the doer's life by the deeds"
    operator: bound-contain
    roles:
      formBearer: "the man who does them"
      formServer: "none named"
      formDissolver: "none named"
      law: "the law is not of faith; the man who does them shall live by them"
    discriminators:
      telos: "the doer shall live by the law's deeds, as the law's own measure"
      boundedness: "the law as a domain not of faith"
      trajectory: "undecided"
      reference: "undecided"
    witness: "GAL.3:12"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span never shows Abraham hearing the promise, Gentiles being justified, or anyone actually doing or failing the law's all-things demand."
  counterevidence: "Verse 12 still quotes the law as a way to live by doing its deeds, which resists treating the law as already void of life."
  failedScalePort: "The nations-in-Abraham blessing and the just-shall-live-by-faith formula share faith language, but the span does not stage that relation independently at a second scale."
  falsify: "The reading would change if this span said the law is of faith, or showed someone justified by the law in God's sight, or treated the nations' blessing as land-inheritance only."
confidenceLedger:
  - id: c1
    claim: "Scripture, foreseeing that God would justify the Gentiles by faith, preached the gospel to Abraham beforehand that all the nations shall be blessed in him."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:8'}]
    inference: null
  - id: c2
    claim: "Those who are of faith are blessed with believing Abraham."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:9'}]
    inference: null
  - id: c3
    claim: "As many as are of the works of the law are under the curse."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:10'}]
    inference: null
  - id: c4
    claim: "It is written, cursed is everyone who does not continue in all things which are written in the book of the law, to do them."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:10'}]
    inference: null
  - id: c5
    claim: "No one is justified by the law in the sight of God; the just shall live by faith."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:11'}]
    inference: null
  - id: c6
    claim: "The law is not of faith, but the man who does them shall live by them."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:12'}]
    inference: null
  - id: c7
    claim: "Pairing 'the just shall live by faith' with 'the man who does them shall live by them' does not invert a hierarchy, because the span only sets two written life-formulae in contrast."
    rating: speculative
    evidence: [{grade: OSB, ref: 'GAL.3:11'}, {grade: OSB, ref: 'GAL.3:12'}]
    inference: "The two quotations stand side by side as distinct measures of life; the text does not reverse a named ranking or register."
textDefects:
  []
projection:
  status: approved
  note: "Scripture, foreseeing that God would justify the Gentiles by faith, preached the gospel to Abraham beforehand that all the nations shall be blessed in him (Galatians 3:8). Those who are of faith are blessed with believing Abraham (Galatians 3:9). As many as are of the works of the law are under the curse (Galatians 3:10). It is written, cursed is everyone who does not continue in all things which are written in the book of the law, to do them (Galatians 3:10). No one is justified by the law in the sight of God; the just shall live by faith (Galatians 3:11)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# Galatians 3:8–12 — Symbolic Lens

**Span:** GAL.3:8–GAL.3:12  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** epistolary argument citing written Scripture on blessing, curse, justification, law, and faith

**Actors and stated stakes:** Scripture, God, Abraham, the Gentiles and nations, those who are of faith, those of the works of the law, the just, the man who does them

**Narrative or argumentative sequence:**

1. Scripture, foreseeing that God would justify the Gentiles by faith, preaches the gospel to Abraham beforehand, saying that in him all the nations shall be blessed.
2. those who are of faith are blessed with believing Abraham.
3. as many as are of the works of the law are under the curse, because it is written that everyone who does not continue in all things written in the book of the law, to do them, is cursed.
4. that no one is justified by the law in the sight of God is evident, for the just shall live by faith.
5. yet the law is not of faith, but the man who does them shall live by them.

**Explicit norms and causes:** God would justify the Gentiles by faith; in Abraham all the nations shall be blessed; cursed is everyone who does not continue in all things written in the book of the law, to do them; no one is justified by the law in the sight of God; the just shall live by faith; the law is not of faith; the man who does them shall live by them

**Ending or unresolved state:** The span closes by stating that the law is not of faith and quoting that the man who does them shall live by them; it does not show Abraham hearing the original word, any Gentile actually justified, or anyone completing or breaking the law in narrative time

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| preaches the gospel beforehand to Abraham and blesses those of faith with him | bound / contain; law = God would justify the Gentiles by faith; in Abraham all the nations shall be blessed | telos: justify the Gentiles by faith and bless all the nations in Abraham; boundedness: the spoken promise placing blessing in Abraham; those who are of faith; trajectory: undecided; reference: participation | GAL.3:8-GAL.3:9 |
| places those of the works of the law under the written curse | bound / contain; law = cursed is everyone who does not continue in all things written in the book of the law, to do them | telos: the written curse holds everyone who does not do all the law's things; boundedness: the book of the law and the demand to continue in all things; trajectory: undecided; reference: undecided | GAL.3:10 |
| denies justification by the law and assigns the just's life to faith | bound / contain; law = no one is justified by the law in the sight of God; the just shall live by faith | telos: the just shall live by faith, not be justified by the law; boundedness: in the sight of God; the law as a denied justifying ground; trajectory: undecided; reference: undecided | GAL.3:11 |
| separates the law from faith and measures the doer's life by the deeds | bound / contain; law = the law is not of faith; the man who does them shall live by them | telos: the doer shall live by the law's deeds, as the law's own measure; boundedness: the law as a domain not of faith; trajectory: undecided; reference: undecided | GAL.3:12 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span never shows Abraham hearing the promise, Gentiles being justified, or anyone actually doing or failing the law's all-things demand.
- **Counterevidence or residue:** Verse 12 still quotes the law as a way to live by doing its deeds, which resists treating the law as already void of life.
- **Failed scale port:** The nations-in-Abraham blessing and the just-shall-live-by-faith formula share faith language, but the span does not stage that relation independently at a second scale.
- **What would falsify or revise the reading:** The reading would change if this span said the law is of faith, or showed someone justified by the law in God's sight, or treated the nations' blessing as land-inheritance only.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Scripture, foreseeing that God would justify the Gentiles by faith, preached the gospel to Abraham beforehand that all the nations shall be blessed in him. | attested | GAL.3:8 | Direct |
| Those who are of faith are blessed with believing Abraham. | attested | GAL.3:9 | Direct |
| As many as are of the works of the law are under the curse. | attested | GAL.3:10 | Direct |
| It is written, cursed is everyone who does not continue in all things which are written in the book of the law, to do them. | attested | GAL.3:10 | Direct |
| No one is justified by the law in the sight of God; the just shall live by faith. | attested | GAL.3:11 | Direct |
| The law is not of faith, but the man who does them shall live by them. | attested | GAL.3:12 | Direct |
| Pairing 'the just shall live by faith' with 'the man who does them shall live by them' does not invert a hierarchy, because the span only sets two written life-formulae in contrast. | speculative | GAL.3:11, GAL.3:12 | The two quotations stand side by side as distinct measures of life; the text does not reverse a named ranking or register. |
