---
schemaId: loc.lens-readout.v1
pericopeId: JHN.5:24-JHN.5:30
citation: John 5:24–30
bookCode: JHN
chapterIds: [JHN.5]
historicalArc:
  genre: Johannine discourse; hearing, passing from death to life, coming hour of graves
  actors: Jesus as speaker; the Father who sent Him; the dead who will hear; those who have done good or evil
  sequence: he who hears My word and believes Him who sent Me has everlasting life, shall not come into judgment, has passed from death into life; the hour is coming and now is when the dead will hear the voice of the Son of God and live; the Father has life in Himself and has granted the Son to have life in Himself and authority to execute judgment because He is the Son of Man; the hour is coming when all in the graves will hear His voice and come forth, good to resurrection of life, evil to resurrection of condemnation; I can of Myself do nothing; as I hear I judge; My judgment is righteous because I do not seek My own will but the will of the Father who sent Me
  norms: "pass from death to life by hearing and believing; judgment is the Father's will, not self-sought"
  ending: righteous judgment is claimed; the graves-hour is future; the now-is hour is also named
moves:
  - id: M1
    description: hear My word, believe Him who sent Me, have everlasting life, not come into judgment, have passed from death into life
    operator: invert
    roles:
      formBearer: he who hears and believes
      formServer: none named
      formDissolver: none named
      law: has passed from death into life
    discriminators:
      telos: turn death into life already as a passed-from
      boundedness: My word; Him who sent Me
      trajectory: completed pass is claimed for the hearer; graves still future in the next move
      reference: life is from hearing the sent One, not self-originated
    witness: JHN.5:24-25
  - id: M2
    description: the Father has granted the Son life in Himself and authority to judge; all in the graves will hear and come forth to life or condemnation
    operator: test
    roles:
      formBearer: all who are in the graves
      formServer: the Son of Man who executes judgment
      formDissolver: none named
      law: those who have done good, to the resurrection of life, and those who have done evil, to the resurrection of condemnation
    discriminators:
      telos: disclose by coming-forth what was done
      boundedness: the graves; the hour that is coming
      trajectory: ray toward a future hour; another hour is also now
      reference: life in Himself is granted by the Father; the Son is not the Father
    witness: JHN.5:26-29
  - id: M3
    description: I can of Myself do nothing; as I hear I judge; I do not seek My own will but the will of the Father who sent Me
    operator: test
    roles:
      formBearer: the Son as judge
      formServer: none named
      formDissolver: none named
      law: I do not seek My own will but the will of the Father who sent Me
    discriminators:
      telos: keep judgment answerable to the sender
      boundedness: as I hear, I judge
      trajectory: undecided
      reference: the sent one remains sent
    witness: JHN.5:30
philology:
  []
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: No named dead person rises here. Good and evil are not listed as a code.
  counterevidence: Has passed from death to life (now) sits beside graves that will hear (coming). Both remain.
  failedScalePort: Graves are not a cosmic underworld-port. Voice is not a Sinai-port.
  falsify: A saying that the Son seeks His own will in judgment, or that denied a pass from death to life for the hearer, would revise the reading.
confidenceLedger:
  - id: c1
    claim: He who hears My word and believes in Him who sent Me has everlasting life, and shall not come into judgment, but has passed from death into life.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.5:24}]
    inference: null
  - id: c2
    claim: The hour is coming, and now is, when the dead will hear the voice of the Son of God; and those who hear will live.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.5:25}]
    inference: null
  - id: c3
    claim: As the Father has life in Himself, so He has granted the Son to have life in Himself, and has given Him authority to execute judgment, because He is the Son of Man.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.5:26}, {grade: OSB, ref: JHN.5:27}]
    inference: null
  - id: c4
    claim: The hour is coming in which all who are in the graves will hear His voice and come forth — those who have done good, to the resurrection of life, and those who have done evil, to the resurrection of condemnation.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.5:28}, {grade: OSB, ref: JHN.5:29}]
    inference: null
  - id: c5
    claim: I can of Myself do nothing. As I hear, I judge; and My judgment is righteous, because I do not seek My own will but the will of the Father who sent Me.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.5:30}]
    inference: null
  - id: c6
    claim: "A present pass from death to life for the hearer stands beside a coming hour when graves come forth to two resurrections; judgment stays the Father's will."
    rating: derived
    evidence: [{grade: OSB, ref: JHN.5:24}, {grade: OSB, ref: JHN.5:29}, {grade: OSB, ref: JHN.5:30}]
    inference: "24 states a completed pass; 29 a coming coming-forth; 30 binds judging to the sender's will."
  - id: c7
    claim: Passed from death to life is a completed descent-and-return narrative of a body in this span.
    rating: speculative
    evidence: [{grade: OSB, ref: JHN.5:24}]
    inference: A status-claim, not a narrated tomb-exit here; capped out.
textDefects:
  []
projection:
  status: approved
  note: "He who hears the Son's word and believes Him who sent Him has everlasting life, shall not come into judgment, and has passed from death into life (John 5:24). The hour is coming, and now is, when the dead will hear the Son of God and live (John 5:25). All in the graves will hear His voice and come forth, to resurrection of life or of condemnation (John 5:28–29). The Son does nothing of Himself; He judges as He hears, seeking the Father's will (John 5:30)."
  claimIds: [c1, c2, c3, c4, c5, c6]
  threadIds: []
  threadClaims: {}
---

# John 5:24–30 — Symbolic Lens

**Span:** JHN.5:24–JHN.5:30  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Johannine discourse; hearing, passing from death to life, coming hour of graves

**Actors and stated stakes:** Jesus as speaker; the Father who sent Him; the dead who will hear; those who have done good or evil

**Narrative or argumentative sequence:**

1. he who hears My word and believes Him who sent Me has everlasting life, shall not come into judgment, has passed from death into life.
2. the hour is coming and now is when the dead will hear the voice of the Son of God and live.
3. the Father has life in Himself and has granted the Son to have life in Himself and authority to execute judgment because He is the Son of Man.
4. the hour is coming when all in the graves will hear His voice and come forth, good to resurrection of life, evil to resurrection of condemnation.
5. I can of Myself do nothing.
6. as I hear I judge.
7. My judgment is righteous because I do not seek My own will but the will of the Father who sent Me.

**Explicit norms and causes:** pass from death to life by hearing and believing; judgment is the Father's will, not self-sought

**Ending or unresolved state:** righteous judgment is claimed; the graves-hour is future; the now-is hour is also named

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| hear My word, believe Him who sent Me, have everlasting life, not come into judgment, have passed from death into life | invert; law = has passed from death into life | telos: turn death into life already as a passed-from; boundedness: My word; Him who sent Me; trajectory: completed pass is claimed for the hearer; graves still future in the next move; reference: life is from hearing the sent One, not self-originated | JHN.5:24-25 |
| the Father has granted the Son life in Himself and authority to judge; all in the graves will hear and come forth to life or condemnation | test; law = those who have done good, to the resurrection of life, and those who have done evil, to the resurrection of condemnation | telos: disclose by coming-forth what was done; boundedness: the graves; the hour that is coming; trajectory: ray toward a future hour; another hour is also now; reference: life in Himself is granted by the Father; the Son is not the Father | JHN.5:26-29 |
| I can of Myself do nothing; as I hear I judge; I do not seek My own will but the will of the Father who sent Me | test; law = I do not seek My own will but the will of the Father who sent Me | telos: keep judgment answerable to the sender; boundedness: as I hear, I judge; trajectory: undecided; reference: the sent one remains sent | JHN.5:30 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** No named dead person rises here. Good and evil are not listed as a code.
- **Counterevidence or residue:** Has passed from death to life (now) sits beside graves that will hear (coming). Both remain.
- **Failed scale port:** Graves are not a cosmic underworld-port. Voice is not a Sinai-port.
- **What would falsify or revise the reading:** A saying that the Son seeks His own will in judgment, or that denied a pass from death to life for the hearer, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| He who hears My word and believes in Him who sent Me has everlasting life, and shall not come into judgment, but has passed from death into life. | attested | JHN.5:24 | Direct |
| The hour is coming, and now is, when the dead will hear the voice of the Son of God; and those who hear will live. | attested | JHN.5:25 | Direct |
| As the Father has life in Himself, so He has granted the Son to have life in Himself, and has given Him authority to execute judgment, because He is the Son of Man. | attested | JHN.5:26, JHN.5:27 | Direct |
| The hour is coming in which all who are in the graves will hear His voice and come forth — those who have done good, to the resurrection of life, and those who have done evil, to the resurrection of condemnation. | attested | JHN.5:28, JHN.5:29 | Direct |
| I can of Myself do nothing. As I hear, I judge; and My judgment is righteous, because I do not seek My own will but the will of the Father who sent Me. | attested | JHN.5:30 | Direct |
| A present pass from death to life for the hearer stands beside a coming hour when graves come forth to two resurrections; judgment stays the Father's will. | derived | JHN.5:24, JHN.5:29, JHN.5:30 | 24 states a completed pass; 29 a coming coming-forth; 30 binds judging to the sender's will. |
| Passed from death to life is a completed descent-and-return narrative of a body in this span. | speculative | JHN.5:24 | A status-claim, not a narrated tomb-exit here; capped out. |
