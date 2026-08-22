---
schemaId: loc.lens-readout.v1
pericopeId: GAL.3:23-GAL.3:29
citation: "Galatians 3:23–29"
bookCode: GAL
chapterIds: [GAL.3]
historicalArc:
  genre: "Pauline epistolary argument on the law, faith, baptism, sonship, and heirship"
  actors: "we (those once under the law), you (the addressees), the law as guard and tutor, faith, Christ / Christ Jesus, God (as the one whose sons they are), those baptized, Jew and Greek, slave and free, male and female, Abraham's seed and heirs"
  sequence: "Before faith came, we were kept under guard by the law, kept for the faith later to be revealed; the law was our tutor to bring us to Christ so we might be justified by faith; after faith has come we are no longer under a tutor; you are all sons of God through faith in Christ Jesus; as many as were baptized into Christ have put on Christ; there is neither Jew nor Greek, neither slave nor free, neither male nor female, for you are all one in Christ Jesus; if you are Christ's, you are Abraham's seed and heirs according to the promise"
  norms: "justification by faith; the law as tutor to bring us to Christ; after faith, no longer under a tutor; sonship through faith in Christ Jesus; baptism into Christ and putting on Christ; oneness in Christ Jesus; heirship according to the promise for those who are Christ's"
  ending: "The span closes by saying that if you are Christ's, you are Abraham's seed and heirs according to the promise; it does not narrate faith's arrival as an event, show a baptism taking place, or quote the wording of the promise"
moves:
  - id: M1
    description: "keep us under guard by the law as tutor toward Christ until faith comes, then end the tutor-relation"
    operator: bound-contain
    roles:
      formBearer: "we who were kept under the law"
      formServer: "the law as guard and tutor toward Christ"
      formDissolver: "none named"
      law: "the law that guards until faith; justification by faith as the tutor's stated end"
    discriminators:
      telos: "kept for the faith afterward revealed; tutor to bring us to Christ that we might be justified by faith"
      boundedness: "before faith came / after faith has come; under the law as guard and tutor"
      trajectory: "ray"
      reference: "participation: the tutor is distinct from Christ and leads toward him rather than replacing him"
    witness: "GAL.3:23-GAL.3:25"
  - id: M2
    description: "name all as sons of God through faith in Christ Jesus and put Christ on those baptized into him"
    operator: bound-contain
    roles:
      formBearer: "you who are named sons and who put on Christ"
      formServer: "faith in Christ Jesus; baptism into Christ"
      formDissolver: "none named"
      law: "faith in Christ Jesus; baptism into Christ"
    discriminators:
      telos: "you are all sons of God through faith in Christ Jesus; the baptized have put on Christ"
      boundedness: "through faith in Christ Jesus; baptized into Christ"
      trajectory: "ray"
      reference: "participation: the addressees remain you who put on Christ rather than replacing him"
    witness: "GAL.3:26-GAL.3:27"
  - id: M3
    description: "deny Jew/Greek, slave/free, and male/female standing because all are one in Christ Jesus"
    operator: bound-contain
    roles:
      formBearer: "you who are all one in Christ Jesus"
      formServer: "none named"
      formDissolver: "none named"
      law: "oneness in Christ Jesus"
    discriminators:
      telos: "you are all one in Christ Jesus"
      boundedness: "in Christ Jesus"
      trajectory: "undecided"
      reference: "participation: the many remain you while one in Christ; the pairs are denied as governing, not used as a copy that displaces Christ"
    witness: "GAL.3:28"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "Heirship according to the promise and Abraham's seed remain a genealogical and technical-legal close that this span does not unpack, and the tutor-office is only partly captured by a bound-contain reading."
  counterevidence: "The address sons of God continues in the same breath as neither male nor female, so sexed sonship language remains residue against a total erasure of those identities."
  failedScalePort: "The guard-and-tutor relation does not recur at a household, civic, or cosmic scale inside this span."
  falsify: "Wording that kept the addressees under the tutor after faith, or that still let Jew/Greek, slave/free, or male/female govern those who are in Christ, would force this reading to be withdrawn."
confidenceLedger:
  - id: c1
    claim: "Before faith came, we were kept under guard by the law, kept for the faith which would afterward be revealed."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:23'}]
    inference: null
  - id: c2
    claim: "The law was our tutor to bring us to Christ, that we might be justified by faith."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:24'}]
    inference: null
  - id: c3
    claim: "After faith has come, we are no longer under a tutor."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:25'}]
    inference: null
  - id: c4
    claim: "You are all sons of God through faith in Christ Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:26'}]
    inference: null
  - id: c5
    claim: "As many as were baptized into Christ have put on Christ."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:27'}]
    inference: null
  - id: c6
    claim: "There is neither Jew nor Greek, neither slave nor free, neither male nor female; you are all one in Christ Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:28'}]
    inference: null
  - id: c7
    claim: "If you are Christ's, then you are Abraham's seed and heirs according to the promise."
    rating: attested
    evidence: [{grade: OSB, ref: 'GAL.3:29'}]
    inference: null
  - id: c9
    claim: "Reading the tutor's end as destruction of the law fails, because the span calls the law a tutor to bring us to Christ and only says we are no longer under a tutor after faith comes."
    rating: speculative
    evidence: [{grade: OSB, ref: 'GAL.3:24'}, {grade: OSB, ref: 'GAL.3:25'}]
    inference: "The verses discharge an office; they do not narrate the law being consumed or erased as a form."
textDefects:
  []
projection:
  status: approved
  note: "Before faith came, we were kept under guard by the law, kept for the faith which would afterward be revealed (Galatians 3:23). The law was our tutor to bring us to Christ, that we might be justified by faith (Galatians 3:24). After faith has come, we are no longer under a tutor (Galatians 3:25). You are all sons of God through faith in Christ Jesus (Galatians 3:26). As many as were baptized into Christ have put on Christ (Galatians 3:27). There is neither Jew nor Greek, neither slave nor free, neither male nor female; you are all one in Christ Jesus (Galatians 3:28)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7]
  threadIds: []
  threadClaims: {}
---

# Galatians 3:23–29 — Symbolic Lens

**Span:** GAL.3:23–GAL.3:29  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Pauline epistolary argument on the law, faith, baptism, sonship, and heirship

**Actors and stated stakes:** we (those once under the law), you (the addressees), the law as guard and tutor, faith, Christ / Christ Jesus, God (as the one whose sons they are), those baptized, Jew and Greek, slave and free, male and female, Abraham's seed and heirs

**Narrative or argumentative sequence:**

1. Before faith came, we were kept under guard by the law, kept for the faith later to be revealed.
2. the law was our tutor to bring us to Christ so we might be justified by faith.
3. after faith has come we are no longer under a tutor.
4. you are all sons of God through faith in Christ Jesus.
5. as many as were baptized into Christ have put on Christ.
6. there is neither Jew nor Greek, neither slave nor free, neither male nor female, for you are all one in Christ Jesus.
7. if you are Christ's, you are Abraham's seed and heirs according to the promise.

**Explicit norms and causes:** justification by faith; the law as tutor to bring us to Christ; after faith, no longer under a tutor; sonship through faith in Christ Jesus; baptism into Christ and putting on Christ; oneness in Christ Jesus; heirship according to the promise for those who are Christ's

**Ending or unresolved state:** The span closes by saying that if you are Christ's, you are Abraham's seed and heirs according to the promise; it does not narrate faith's arrival as an event, show a baptism taking place, or quote the wording of the promise

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| keep us under guard by the law as tutor toward Christ until faith comes, then end the tutor-relation | bound / contain; law = the law that guards until faith; justification by faith as the tutor's stated end | telos: kept for the faith afterward revealed; tutor to bring us to Christ that we might be justified by faith; boundedness: before faith came / after faith has come; under the law as guard and tutor; trajectory: ray; reference: participation: the tutor is distinct from Christ and leads toward him rather than replacing him | GAL.3:23-GAL.3:25 |
| name all as sons of God through faith in Christ Jesus and put Christ on those baptized into him | bound / contain; law = faith in Christ Jesus; baptism into Christ | telos: you are all sons of God through faith in Christ Jesus; the baptized have put on Christ; boundedness: through faith in Christ Jesus; baptized into Christ; trajectory: ray; reference: participation: the addressees remain you who put on Christ rather than replacing him | GAL.3:26-GAL.3:27 |
| deny Jew/Greek, slave/free, and male/female standing because all are one in Christ Jesus | bound / contain; law = oneness in Christ Jesus | telos: you are all one in Christ Jesus; boundedness: in Christ Jesus; trajectory: undecided; reference: participation: the many remain you while one in Christ; the pairs are denied as governing, not used as a copy that displaces Christ | GAL.3:28 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** Heirship according to the promise and Abraham's seed remain a genealogical and technical-legal close that this span does not unpack, and the tutor-office is only partly captured by a bound-contain reading.
- **Counterevidence or residue:** The address sons of God continues in the same breath as neither male nor female, so sexed sonship language remains residue against a total erasure of those identities.
- **Failed scale port:** The guard-and-tutor relation does not recur at a household, civic, or cosmic scale inside this span.
- **What would falsify or revise the reading:** Wording that kept the addressees under the tutor after faith, or that still let Jew/Greek, slave/free, or male/female govern those who are in Christ, would force this reading to be withdrawn.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Before faith came, we were kept under guard by the law, kept for the faith which would afterward be revealed. | attested | GAL.3:23 | Direct |
| The law was our tutor to bring us to Christ, that we might be justified by faith. | attested | GAL.3:24 | Direct |
| After faith has come, we are no longer under a tutor. | attested | GAL.3:25 | Direct |
| You are all sons of God through faith in Christ Jesus. | attested | GAL.3:26 | Direct |
| As many as were baptized into Christ have put on Christ. | attested | GAL.3:27 | Direct |
| There is neither Jew nor Greek, neither slave nor free, neither male nor female; you are all one in Christ Jesus. | attested | GAL.3:28 | Direct |
| If you are Christ's, then you are Abraham's seed and heirs according to the promise. | attested | GAL.3:29 | Direct |
| Reading the tutor's end as destruction of the law fails, because the span calls the law a tutor to bring us to Christ and only says we are no longer under a tutor after faith comes. | speculative | GAL.3:24, GAL.3:25 | The verses discharge an office; they do not narrate the law being consumed or erased as a form. |
