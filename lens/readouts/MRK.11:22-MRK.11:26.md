---
schemaId: loc.lens-readout.v1
pericopeId: MRK.11:22-MRK.11:26
citation: "Mark 11:22–26"
bookCode: MRK
chapterIds: [MRK.11]
historicalArc:
  genre: "spoken teaching in reply — Jesus answers them with linked commands and promises about faith, speech, prayer, and forgiveness"
  actors: "Jesus, the addressees (them), whoever speaks to this mountain, those who pray, anyone against whom the one praying has something, the Father in heaven"
  sequence: "Jesus answers them and tells them to have faith in God; he says that whoever tells this mountain to be removed and be cast into the sea, does not doubt in his heart, but believes those things he says will be done, will have whatever he says; therefore he tells them that whatever things they ask when they pray, they are to believe they receive them, and they will have them; whenever they stand praying, if they have anything against anyone they are to forgive him, so that their Father in heaven may also forgive their trespasses; if they do not forgive, neither will their Father in heaven forgive their trespasses"
  norms: "Have faith in God; do not doubt in the heart, but believe that the spoken things will be done; when praying, believe you receive what you ask; whenever you stand praying, forgive anyone you have something against; the Father in heaven forgives trespasses if they forgive, and does not if they do not"
  ending: "The span closes on the negative condition: if they do not forgive, their Father in heaven will not forgive their trespasses. No one in the span speaks to the mountain, prays, or forgives; the addressees and the occasion of the answer remain unnamed."
moves:
  - id: M1
    description: "Jesus commands faith in God and pledges that whoever tells this mountain to be removed and cast into the sea, without doubting in his heart but believing the spoken things will be done, will have whatever he says"
    operator: bound-contain
    roles:
      formBearer: "whoever says to this mountain, whose heart-belief is at issue"
      formServer: "none named"
      formDissolver: "none named"
      law: "Have faith in God; does not doubt in his heart, but believes that those things he says will be done"
    discriminators:
      telos: "he will have whatever he says"
      boundedness: "command (Have faith in God; does not doubt in his heart) and place (this mountain)"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.11:22-MRK.11:23"
  - id: M2
    description: "Jesus tells them that whatever things they ask when they pray, they are to believe they receive them, and they will have them"
    operator: bound-contain
    roles:
      formBearer: "those who ask when they pray"
      formServer: "none named"
      formDissolver: "none named"
      law: "whatever things you ask when you pray, believe that you receive them, and you will have them"
    discriminators:
      telos: "you will have them"
      boundedness: "command (believe that you receive them) and time (when you pray)"
      trajectory: "undecided"
      reference: "undecided"
    witness: "MRK.11:24"
  - id: M3
    description: "Jesus requires that whenever they stand praying they forgive anyone they have something against, so the Father in heaven may also forgive their trespasses; if they do not forgive, the Father will not"
    operator: bound-contain
    roles:
      formBearer: "the one standing praying, whose trespasses the Father may or may not forgive"
      formServer: "the one who, standing praying, forgives anyone he has something against"
      formDissolver: "none named"
      law: "if you have anything against anyone, forgive him, that your Father in heaven may also forgive you your trespasses; if you do not forgive, neither will your Father in heaven forgive your trespasses"
    discriminators:
      telos: "that your Father in heaven may also forgive you your trespasses"
      boundedness: "time (whenever you stand praying) and command (forgive him)"
      trajectory: "undecided"
      reference: "participation"
    witness: "MRK.11:25-MRK.11:26"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The span does not identify who them are or what Jesus is answering, and it never shows anyone speaking to the mountain, praying, or forgiving."
  counterevidence: "The mountain remains unmoved in the narrative because the command stays hypothetical, and the span closes on withheld forgiveness rather than a granted prayer."
  failedScalePort: "Mountain-speech and prayer-asking share obtain-by-believing, but the span generalizes with therefore rather than showing the same relation enacted at two distinct scales."
  falsify: "A containing-law reading of the mountain-speech would fail if Jesus had not commanded faith in God and named heart-doubt as the blocking condition, and a reading of unbounded prayer would fail if standing-to-pray were not tied to forgiveness."
confidenceLedger:
  - id: c1
    claim: "Jesus answered them and said, 'Have faith in God.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:22'}]
    inference: null
  - id: c2
    claim: "Jesus says that whoever tells this mountain to be removed and be cast into the sea, does not doubt in his heart, and believes those things he says will be done, will have whatever he says."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:23'}]
    inference: null
  - id: c3
    claim: "Jesus says that whatever things they ask when they pray, if they believe they receive them, they will have them."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:24'}]
    inference: null
  - id: c4
    claim: "Jesus says that whenever they stand praying, if they have anything against anyone they are to forgive him, that their Father in heaven may also forgive their trespasses, and that if they do not forgive, neither will their Father in heaven forgive their trespasses."
    rating: attested
    evidence: [{grade: OSB, ref: 'MRK.11:25'}, {grade: OSB, ref: 'MRK.11:26'}]
    inference: null
  - id: c6
    claim: "Treating 'Be removed and be cast into the sea' as an inversion or descent-return of cosmic form fails: the span only hypothesizes what whoever says, and it never shows the mountain displaced or returned."
    rating: speculative
    evidence: [{grade: OSB, ref: 'MRK.11:23'}]
    inference: "The mountain-cast is a speech-example under 'whoever says,' and the span closes on the forgiveness condition without enacting the displacement."
textDefects:
  []
projection:
  status: approved
  note: "Jesus answered them and said, 'Have faith in God.' (Mark 11:22). Jesus says that whoever tells this mountain to be removed and be cast into the sea, does not doubt in his heart, and believes those things he says will be done, will have whatever he says (Mark 11:23). Jesus says that whatever things they ask when they pray, if they believe they receive them, they will have them (Mark 11:24)."
  claimIds: [c1, c2, c3, c4]
  threadIds: []
  threadClaims: {}
---

# Mark 11:22–26 — Symbolic Lens

**Span:** MRK.11:22–MRK.11:26  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** spoken teaching in reply — Jesus answers them with linked commands and promises about faith, speech, prayer, and forgiveness

**Actors and stated stakes:** Jesus, the addressees (them), whoever speaks to this mountain, those who pray, anyone against whom the one praying has something, the Father in heaven

**Narrative or argumentative sequence:**

1. Jesus answers them and tells them to have faith in God.
2. he says that whoever tells this mountain to be removed and be cast into the sea, does not doubt in his heart, but believes those things he says will be done, will have whatever he says.
3. therefore he tells them that whatever things they ask when they pray, they are to believe they receive them, and they will have them.
4. whenever they stand praying, if they have anything against anyone they are to forgive him, so that their Father in heaven may also forgive their trespasses.
5. if they do not forgive, neither will their Father in heaven forgive their trespasses.

**Explicit norms and causes:** Have faith in God; do not doubt in the heart, but believe that the spoken things will be done; when praying, believe you receive what you ask; whenever you stand praying, forgive anyone you have something against; the Father in heaven forgives trespasses if they forgive, and does not if they do not

**Ending or unresolved state:** The span closes on the negative condition: if they do not forgive, their Father in heaven will not forgive their trespasses. No one in the span speaks to the mountain, prays, or forgives; the addressees and the occasion of the answer remain unnamed.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Jesus commands faith in God and pledges that whoever tells this mountain to be removed and cast into the sea, without doubting in his heart but believing the spoken things will be done, will have whatever he says | bound / contain; law = Have faith in God; does not doubt in his heart, but believes that those things he says will be done | telos: he will have whatever he says; boundedness: command (Have faith in God; does not doubt in his heart) and place (this mountain); trajectory: undecided; reference: undecided | MRK.11:22-MRK.11:23 |
| Jesus tells them that whatever things they ask when they pray, they are to believe they receive them, and they will have them | bound / contain; law = whatever things you ask when you pray, believe that you receive them, and you will have them | telos: you will have them; boundedness: command (believe that you receive them) and time (when you pray); trajectory: undecided; reference: undecided | MRK.11:24 |
| Jesus requires that whenever they stand praying they forgive anyone they have something against, so the Father in heaven may also forgive their trespasses; if they do not forgive, the Father will not | bound / contain; law = if you have anything against anyone, forgive him, that your Father in heaven may also forgive you your trespasses; if you do not forgive, neither will your Father in heaven forgive your trespasses | telos: that your Father in heaven may also forgive you your trespasses; boundedness: time (whenever you stand praying) and command (forgive him); trajectory: undecided; reference: participation | MRK.11:25-MRK.11:26 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The span does not identify who them are or what Jesus is answering, and it never shows anyone speaking to the mountain, praying, or forgiving.
- **Counterevidence or residue:** The mountain remains unmoved in the narrative because the command stays hypothetical, and the span closes on withheld forgiveness rather than a granted prayer.
- **Failed scale port:** Mountain-speech and prayer-asking share obtain-by-believing, but the span generalizes with therefore rather than showing the same relation enacted at two distinct scales.
- **What would falsify or revise the reading:** A containing-law reading of the mountain-speech would fail if Jesus had not commanded faith in God and named heart-doubt as the blocking condition, and a reading of unbounded prayer would fail if standing-to-pray were not tied to forgiveness.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Jesus answered them and said, 'Have faith in God.' | attested | MRK.11:22 | Direct |
| Jesus says that whoever tells this mountain to be removed and be cast into the sea, does not doubt in his heart, and believes those things he says will be done, will have whatever he says. | attested | MRK.11:23 | Direct |
| Jesus says that whatever things they ask when they pray, if they believe they receive them, they will have them. | attested | MRK.11:24 | Direct |
| Jesus says that whenever they stand praying, if they have anything against anyone they are to forgive him, that their Father in heaven may also forgive their trespasses, and that if they do not forgive, neither will their Father in heaven forgive their trespasses. | attested | MRK.11:25, MRK.11:26 | Direct |
| Treating 'Be removed and be cast into the sea' as an inversion or descent-return of cosmic form fails: the span only hypothesizes what whoever says, and it never shows the mountain displaced or returned. | speculative | MRK.11:23 | The mountain-cast is a speech-example under 'whoever says,' and the span closes on the forgiveness condition without enacting the displacement. |
