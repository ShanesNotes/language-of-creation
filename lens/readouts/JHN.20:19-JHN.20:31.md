---
schemaId: loc.lens-readout.v1
pericopeId: JHN.20:19-JHN.20:31
citation: John 20:19–31
bookCode: JHN
chapterIds: [JHN.20]
historicalArc:
  genre: resurrection narrative; shut doors, breath, Thomas, signs written that you may believe
  actors: the disciples assembled; Jesus; Thomas called the Twin; readers of the book
  sequence: evening of the first day, doors shut for fear, Jesus stood in the midst, Peace; He showed hands and side; they were glad; Peace, as the Father sent Me I send you; He breathed, Receive the Holy Spirit; forgive or retain sins; Thomas was not with them, and would not believe without nail-prints; after eight days, doors shut, Jesus came, Peace; Thomas, reach here; My Lord and my God; blessed who have not seen and yet believed; many other signs not written; these are written that you may believe Jesus is the Christ the Son of God, and that believing you may have life in His name
  norms: "peace spoken; sending as the Father sent; sins forgiven or retained; do not be unbelieving; the writing's purpose is belief and life"
  ending: the book states its purpose; Thomas has believed by seeing; the blessed not-seeing is still open
moves:
  - id: M1
    description: doors shut for fear; Jesus stood in the midst, spoke peace, showed hands and side
    operator: bound-contain
    roles:
      formBearer: the disciples assembled
      formServer: Jesus who comes and stands in the midst
      formDissolver: none named
      law: doors were shut where the disciples were assembled
    discriminators:
      telos: He stands in the shut place and shows the same wounded body
      boundedness: the shut doors; the midst
      trajectory: He is present inside the shut assembly
      reference: hands and side identify the same one; they see the Lord, not a replacement
    witness: JHN.20:19-20
  - id: M2
    description: Peace again; as the Father sent Me I send you; He breathed, Receive the Holy Spirit; forgive or retain sins
    operator: test
    roles:
      formBearer: the disciples sent
      formServer: Jesus who breathes and sends
      formDissolver: none named
      law: As the Father has sent Me, I also send you
    discriminators:
      telos: send them as He was sent; locate forgive/retain in that sending
      boundedness: the breath; the sending
      trajectory: ray of sending; they are not shown going yet
      reference: the Spirit is received; they are not fused with the Father
    witness: JHN.20:21-23
  - id: M3
    description: Thomas will not believe without nail-prints; eight days later, doors shut, Jesus comes; Thomas confesses; blessed are those who have not seen and yet believed
    operator: test
    roles:
      formBearer: Thomas
      formServer: Jesus who offers the wounds
      formDissolver: none named
      law: Do not be unbelieving, but believing
    discriminators:
      telos: turn unbelief by the same wounds; bless those who believe without seeing
      boundedness: the print of the nails; eight days; shut doors again
      trajectory: loop of absence then presence for Thomas
      reference: My Lord and my God is confession of this one, not a replacement
    witness: JHN.20:24-29
philology:
  - term: the doors were shut / the doors being shut
    rootFamily: "JHN.20:19, 26"
    grammaticalWork: twice names the place as closed when He stands in the midst
    translationGap: none claimed
    status: attested
scalePorts:
  - relation: none claimed
    otherScale: none
    status: none claimed beyond this span
resistanceLog:
  unexpressed: How He entered is not told. The other signs are unlisted. Eight days stay chronological.
  counterevidence: "Thomas's condition is granted rather than refused. The writing's purpose is belief, not a closed seeing for every reader."
  failedScalePort: Breath is not a Genesis-dust port by image. Shut doors are a place, not a cosmic firmament.
  falsify: "A close that left the doors open as the condition of His coming, or that made Thomas's sight the only blessed path, would revise the reading."
confidenceLedger:
  - id: c1
    claim: On the evening of the first day, the doors being shut where the disciples were assembled for fear of the Jews, Jesus came and stood in the midst and said, Peace be with you.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:19}]
    inference: null
  - id: c2
    claim: He showed them His hands and His side; the disciples were glad when they saw the Lord.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:20}]
    inference: null
  - id: c3
    claim: He said, As the Father has sent Me, I also send you; He breathed on them and said, Receive the Holy Spirit; if you forgive the sins of any, they are forgiven, if you retain them, they are retained.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:21}, {grade: OSB, ref: JHN.20:22}, {grade: OSB, ref: JHN.20:23}]
    inference: null
  - id: c4
    claim: Thomas, not with them, said he would not believe unless he saw and touched the nail-prints and the side.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:24}, {grade: OSB, ref: JHN.20:25}]
    inference: null
  - id: c5
    claim: After eight days, the doors being shut, Jesus came, offered Thomas the wounds, and Thomas answered, My Lord and my God.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:26}, {grade: OSB, ref: JHN.20:27}, {grade: OSB, ref: JHN.20:28}]
    inference: null
  - id: c6
    claim: Jesus said, Thomas, because you have seen Me, you have believed. Blessed are those who have not seen and yet have believed.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:29}]
    inference: null
  - id: c7
    claim: These signs are written that you may believe that Jesus is the Christ, the Son of God, and that believing you may have life in His name.
    rating: attested
    evidence: [{grade: OSB, ref: JHN.20:31}]
    inference: null
  - id: c8
    claim: The shut place still holds the assembly when He stands in the midst, twice; the same wounded one is known inside that closure.
    rating: derived
    evidence: [{grade: OSB, ref: JHN.20:19}, {grade: OSB, ref: JHN.20:20}, {grade: OSB, ref: JHN.20:26}, {grade: OSB, ref: JHN.20:27}]
    inference: Both evenings name shut doors; both show Him standing in the midst with the wounds.
  - id: c9
    claim: The shut doors are a refused container because fear is negative.
    rating: speculative
    evidence: [{grade: OSB, ref: JHN.20:19}]
    inference: Fear is the motive for shutting; the place still contains them when He comes; valence from fear is refused.
textDefects:
  []
projection:
  status: approved
  note: "The shut place still holds the assembly when He stands in the midst, twice; the same wounded one is known inside that closure. Evening of the first day, doors shut for fear, Jesus stood in the midst, said Peace, and showed His hands and side (John 20:19–20). He sent them as the Father sent Him, breathed, and spoke of sins forgiven or retained (John 20:21–23). Thomas would not believe without the wounds; eight days later, doors shut, Jesus came, and Thomas said, My Lord and my God (John 20:24–28)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: [bound-contain, test]
  threadClaims:
    bound-contain: [c8]
    test: [c5]
---

# John 20:19–31 — Symbolic Lens

**Span:** JHN.20:19–JHN.20:31  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** resurrection narrative; shut doors, breath, Thomas, signs written that you may believe

**Actors and stated stakes:** the disciples assembled; Jesus; Thomas called the Twin; readers of the book

**Narrative or argumentative sequence:**

1. evening of the first day, doors shut for fear, Jesus stood in the midst, Peace.
2. He showed hands and side.
3. they were glad.
4. Peace, as the Father sent Me I send you.
5. He breathed, Receive the Holy Spirit.
6. forgive or retain sins.
7. Thomas was not with them, and would not believe without nail-prints.
8. after eight days, doors shut, Jesus came, Peace.
9. Thomas, reach here.
10. My Lord and my God.
11. blessed who have not seen and yet believed.
12. many other signs not written.
13. these are written that you may believe Jesus is the Christ the Son of God, and that believing you may have life in His name.

**Explicit norms and causes:** peace spoken; sending as the Father sent; sins forgiven or retained; do not be unbelieving; the writing's purpose is belief and life

**Ending or unresolved state:** the book states its purpose; Thomas has believed by seeing; the blessed not-seeing is still open

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| doors shut for fear; Jesus stood in the midst, spoke peace, showed hands and side | bound / contain; law = doors were shut where the disciples were assembled | telos: He stands in the shut place and shows the same wounded body; boundedness: the shut doors; the midst; trajectory: He is present inside the shut assembly; reference: hands and side identify the same one; they see the Lord, not a replacement | JHN.20:19-20 |
| Peace again; as the Father sent Me I send you; He breathed, Receive the Holy Spirit; forgive or retain sins | test; law = As the Father has sent Me, I also send you | telos: send them as He was sent; locate forgive/retain in that sending; boundedness: the breath; the sending; trajectory: ray of sending; they are not shown going yet; reference: the Spirit is received; they are not fused with the Father | JHN.20:21-23 |
| Thomas will not believe without nail-prints; eight days later, doors shut, Jesus comes; Thomas confesses; blessed are those who have not seen and yet believed | test; law = Do not be unbelieving, but believing | telos: turn unbelief by the same wounds; bless those who believe without seeing; boundedness: the print of the nails; eight days; shut doors again; trajectory: loop of absence then presence for Thomas; reference: My Lord and my God is confession of this one, not a replacement | JHN.20:24-29 |

## Philology notes

- **Term or formula:** the doors were shut / the doors being shut.
- **Root-family or textual relation:** JHN.20:19, 26.
- **Grammatical work performed:** twice names the place as closed when He stands in the midst.
- **Translation gap and verification status:** none claimed; attested.

## Resistance log

- **Unexpressed detail or register:** How He entered is not told. The other signs are unlisted. Eight days stay chronological.
- **Counterevidence or residue:** Thomas's condition is granted rather than refused. The writing's purpose is belief, not a closed seeing for every reader.
- **Failed scale port:** Breath is not a Genesis-dust port by image. Shut doors are a place, not a cosmic firmament.
- **What would falsify or revise the reading:** A close that left the doors open as the condition of His coming, or that made Thomas's sight the only blessed path, would revise the reading.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| On the evening of the first day, the doors being shut where the disciples were assembled for fear of the Jews, Jesus came and stood in the midst and said, Peace be with you. | attested | JHN.20:19 | Direct |
| He showed them His hands and His side; the disciples were glad when they saw the Lord. | attested | JHN.20:20 | Direct |
| He said, As the Father has sent Me, I also send you; He breathed on them and said, Receive the Holy Spirit; if you forgive the sins of any, they are forgiven, if you retain them, they are retained. | attested | JHN.20:21, JHN.20:22, JHN.20:23 | Direct |
| Thomas, not with them, said he would not believe unless he saw and touched the nail-prints and the side. | attested | JHN.20:24, JHN.20:25 | Direct |
| After eight days, the doors being shut, Jesus came, offered Thomas the wounds, and Thomas answered, My Lord and my God. | attested | JHN.20:26, JHN.20:27, JHN.20:28 | Direct |
| Jesus said, Thomas, because you have seen Me, you have believed. Blessed are those who have not seen and yet have believed. | attested | JHN.20:29 | Direct |
| These signs are written that you may believe that Jesus is the Christ, the Son of God, and that believing you may have life in His name. | attested | JHN.20:31 | Direct |
| The shut place still holds the assembly when He stands in the midst, twice; the same wounded one is known inside that closure. | derived | JHN.20:19, JHN.20:20, JHN.20:26 | Both evenings name shut doors; both show Him standing in the midst with the wounds. |
| The shut doors are a refused container because fear is negative. | speculative | JHN.20:19 | Fear is the motive for shutting; the place still contains them when He comes; valence from fear is refused. |
