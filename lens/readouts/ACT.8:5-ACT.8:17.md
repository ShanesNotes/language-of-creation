---
schemaId: loc.lens-readout.v1
pericopeId: ACT.8:5-ACT.8:17
citation: "Acts 8:5–17"
bookCode: ACT
chapterIds: [ACT.8]
historicalArc:
  genre: "Acts narrative of Philip preaching in Samaria, baptism of believers, and Peter and John coming from Jerusalem"
  actors: "Philip, the multitudes of Samaria, unclean spirits, the paralyzed and lame, Simon, the apostles at Jerusalem, Peter, John, the Holy Spirit"
  sequence: "Philip went down to the city of Samaria and preached Christ to them; the multitudes with one accord heeded the things spoken by Philip, hearing and seeing the miracles which he did; unclean spirits crying with a loud voice came out of many who were possessed, and many who were paralyzed and lame were healed; there was great joy in that city; a man named Simon had previously practiced sorcery in the city, astonished the people of Samaria, and claimed that he was someone great; they all gave heed to him, from the least to the greatest, saying this man is the great power of God, because he had astonished them with his sorceries for a long time; when they believed Philip as he preached the things concerning the kingdom of God and the name of Jesus Christ, both men and women were baptized; Simon himself also believed, was baptized, continued with Philip, and was amazed seeing the miracles and signs which were done; the apostles who were at Jerusalem heard that Samaria had received the word of God and sent Peter and John to them; when Peter and John had come down they prayed for them that they might receive the Holy Spirit; as yet He had fallen upon none of them, and they had only been baptized in the name of the Lord Jesus; they laid hands on them, and they received the Holy Spirit"
  norms: "Philip preached Christ, then the things concerning the kingdom of God and the name of Jesus Christ; the crowds heeded him by hearing and seeing his miracles; they had heeded Simon because he astonished them with sorceries for a long time; those who believed, men and women, were baptized; the apostles at Jerusalem sent Peter and John after hearing that Samaria had received the word of God; Peter and John prayed and laid hands so that people already baptized in the name of the Lord Jesus might receive the Holy Spirit, who had not yet fallen on them"
  ending: "Peter and John laid hands on them, and they received the Holy Spirit. The verses do not show what Simon does afterward, or any return of Philip, Peter, or John from Samaria."
moves:
  - id: M1
    description: "Philip goes down to Samaria and preaches Christ; the crowds heed his words and miracles; unclean spirits come out of many; the paralyzed and lame are healed; the city has great joy"
    operator: bound-contain
    roles:
      formBearer: "the city of Samaria, including those possessed, paralyzed, and lame"
      formServer: "Philip"
      formDissolver: "unclean spirits occupying many"
      law: "the preached Christ"
    discriminators:
      telos: "The crowds heed what Philip speaks; unclean spirits come out; the paralyzed and lame are healed; great joy is in that city."
      boundedness: "the city of Samaria; the bodies from which the unclean spirits come out"
      trajectory: "ray"
      reference: "participation: Philip preaches Christ and does miracles; the crowds heed the things spoken by him without calling Philip himself the Christ"
    witness: "ACT.8:5-ACT.8:8"
  - id: M2
    description: "The people who had heeded Simon as the great power of God believe Philip concerning the kingdom of God and the name of Jesus Christ and are baptized; Simon also believes, is baptized, and stays with Philip, amazed at the signs"
    operator: invert
    roles:
      formBearer: "the people of Samaria and Simon"
      formServer: "Philip"
      formDissolver: "none named"
      law: "the kingdom of God and the name of Jesus Christ"
    discriminators:
      telos: "They believe the preaching and are baptized; Simon also believes, is baptized, and continues with Philip."
      boundedness: "baptism; the name of Jesus Christ; the city of Samaria"
      trajectory: "ray"
      reference: "participation: they are baptized in relation to the name of Jesus Christ rather than identified as that name; Simon continues with Philip and watches signs done, instead of being named their source"
    witness: "ACT.8:9-ACT.8:13"
  - id: M3
    description: "The apostles at Jerusalem send Peter and John, who come down, pray, and lay hands on those baptized in the name of the Lord Jesus; those people receive the Holy Spirit, who had not yet fallen on them"
    operator: bound-contain
    roles:
      formBearer: "those in Samaria already baptized in the name of the Lord Jesus"
      formServer: "Peter and John, sent by the apostles at Jerusalem"
      formDissolver: "none named"
      law: "baptism in the name of the Lord Jesus had occurred; the Holy Spirit was still to be received"
    discriminators:
      telos: "They pray that the baptized might receive the Holy Spirit, and after hands are laid they receive the Holy Spirit."
      boundedness: "the sending from Jerusalem; prayer and laying on of hands; people already baptized in the name of the Lord Jesus"
      trajectory: "ray"
      reference: "participation: they receive the Holy Spirit; baptism in the name remains distinct from that falling, and Peter and John are not named as the Spirit"
    witness: "ACT.8:14-ACT.8:17"
philology:
  []
scalePorts:
  - relation: "none claimed"
    otherScale: "none"
    status: "none claimed beyond this span"
resistanceLog:
  unexpressed: "The narrative leaves unsaid why the Holy Spirit had not yet fallen on people already baptized in the name of the Lord Jesus, and it never shows Philip, Peter, or John leaving Samaria."
  counterevidence: "Simon believes, is baptized, and remains with Philip amazed at the signs, so the man once called the great power of God is not shown here attacking the preached name."
  failedScalePort: "The city's one-accord heed and the later laying of hands on the baptized do not repeat one relation at two scales; they are sequential stages rather than a demonstrated city-body invariant."
  falsify: "The invert from Simon's title to the name of Jesus Christ would need revision if the narrator, not the people, called Simon the great power of God, or if the Holy Spirit had already fallen at baptism."
confidenceLedger:
  - id: c1
    claim: "Philip went down to the city of Samaria and preached Christ to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:5'}]
    inference: null
  - id: c2
    claim: "Unclean spirits came out of many who were possessed, and many who were paralyzed and lame were healed."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:7'}]
    inference: null
  - id: c3
    claim: "The people of Samaria gave heed to Simon, from the least to the greatest, saying, 'This man is the great power of God.'"
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:10'}]
    inference: null
  - id: c4
    claim: "When they believed Philip as he preached the things concerning the kingdom of God and the name of Jesus Christ, both men and women were baptized."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:12'}]
    inference: null
  - id: c5
    claim: "Simon himself also believed; when he was baptized he continued with Philip and was amazed, seeing the miracles and signs which were done."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:13'}]
    inference: null
  - id: c6
    claim: "When the apostles at Jerusalem heard that Samaria had received the word of God, they sent Peter and John to them."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:14'}]
    inference: null
  - id: c7
    claim: "As yet the Holy Spirit had fallen upon none of them; they had only been baptized in the name of the Lord Jesus."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:16'}]
    inference: null
  - id: c8
    claim: "They laid hands on them, and they received the Holy Spirit."
    rating: attested
    evidence: [{grade: OSB, ref: 'ACT.8:17'}]
    inference: null
textDefects:
  []
projection:
  status: approved
  note: "Philip went down to the city of Samaria and preached Christ to them (Acts 8:5). Unclean spirits came out of many who were possessed, and many who were paralyzed and lame were healed (Acts 8:7). The people of Samaria gave heed to Simon, from the least to the greatest, saying, 'This man is the great power of God.' (Acts 8:10). When they believed Philip as he preached the things concerning the kingdom of God and the name of Jesus Christ, both men and women were baptized (Acts 8:12). They laid hands on them, and they received the Holy Spirit (Acts 8:17)."
  claimIds: [c1, c2, c3, c4, c5, c6, c7, c8]
  threadIds: []
  threadClaims: {}
---

# Acts 8:5–17 — Symbolic Lens

**Span:** ACT.8:5–ACT.8:17  
**Cold sources:** `lens/LENS.md` + app `scripture.db` verses only.

## Historical Arc

**Genre and scope:** Acts narrative of Philip preaching in Samaria, baptism of believers, and Peter and John coming from Jerusalem

**Actors and stated stakes:** Philip, the multitudes of Samaria, unclean spirits, the paralyzed and lame, Simon, the apostles at Jerusalem, Peter, John, the Holy Spirit

**Narrative or argumentative sequence:**

1. Philip went down to the city of Samaria and preached Christ to them.
2. the multitudes with one accord heeded the things spoken by Philip, hearing and seeing the miracles which he did.
3. unclean spirits crying with a loud voice came out of many who were possessed, and many who were paralyzed and lame were healed.
4. there was great joy in that city.
5. a man named Simon had previously practiced sorcery in the city, astonished the people of Samaria, and claimed that he was someone great.
6. they all gave heed to him, from the least to the greatest, saying this man is the great power of God, because he had astonished them with his sorceries for a long time.
7. when they believed Philip as he preached the things concerning the kingdom of God and the name of Jesus Christ, both men and women were baptized.
8. Simon himself also believed, was baptized, continued with Philip, and was amazed seeing the miracles and signs which were done.
9. the apostles who were at Jerusalem heard that Samaria had received the word of God and sent Peter and John to them.
10. when Peter and John had come down they prayed for them that they might receive the Holy Spirit.
11. as yet He had fallen upon none of them, and they had only been baptized in the name of the Lord Jesus.
12. they laid hands on them, and they received the Holy Spirit.

**Explicit norms and causes:** Philip preached Christ, then the things concerning the kingdom of God and the name of Jesus Christ; the crowds heeded him by hearing and seeing his miracles; they had heeded Simon because he astonished them with sorceries for a long time; those who believed, men and women, were baptized; the apostles at Jerusalem sent Peter and John after hearing that Samaria had received the word of God; Peter and John prayed and laid hands so that people already baptized in the name of the Lord Jesus might receive the Holy Spirit, who had not yet fallen on them

**Ending or unresolved state:** Peter and John laid hands on them, and they received the Holy Spirit. The verses do not show what Simon does afterward, or any return of Philip, Peter, or John from Samaria.

## Symbolic Readout

| move | operator | discriminator verdict | witness |
|---|---|---|---|
| Philip goes down to Samaria and preaches Christ; the crowds heed his words and miracles; unclean spirits come out of many; the paralyzed and lame are healed; the city has great joy | bound / contain; law = the preached Christ | telos: The crowds heed what Philip speaks; unclean spirits come out; the paralyzed and lame are healed; great joy is in that city.; boundedness: the city of Samaria; the bodies from which the unclean spirits come out; trajectory: ray; reference: participation: Philip preaches Christ and does miracles; the crowds heed the things spoken by him without calling Philip himself the Christ | ACT.8:5-ACT.8:8 |
| The people who had heeded Simon as the great power of God believe Philip concerning the kingdom of God and the name of Jesus Christ and are baptized; Simon also believes, is baptized, and stays with Philip, amazed at the signs | invert; law = the kingdom of God and the name of Jesus Christ | telos: They believe the preaching and are baptized; Simon also believes, is baptized, and continues with Philip.; boundedness: baptism; the name of Jesus Christ; the city of Samaria; trajectory: ray; reference: participation: they are baptized in relation to the name of Jesus Christ rather than identified as that name; Simon continues with Philip and watches signs done, instead of being named their source | ACT.8:9-ACT.8:13 |
| The apostles at Jerusalem send Peter and John, who come down, pray, and lay hands on those baptized in the name of the Lord Jesus; those people receive the Holy Spirit, who had not yet fallen on them | bound / contain; law = baptism in the name of the Lord Jesus had occurred; the Holy Spirit was still to be received | telos: They pray that the baptized might receive the Holy Spirit, and after hands are laid they receive the Holy Spirit.; boundedness: the sending from Jerusalem; prayer and laying on of hands; people already baptized in the name of the Lord Jesus; trajectory: ray; reference: participation: they receive the Holy Spirit; baptism in the name remains distinct from that falling, and Peter and John are not named as the Spirit | ACT.8:14-ACT.8:17 |

## Philology notes

- **Term or formula:** none claimed.
- **Root-family or textual relation:** none.
- **Grammatical work performed:** none claimed.
- **Translation gap and verification status:** none claimed.

## Resistance log

- **Unexpressed detail or register:** The narrative leaves unsaid why the Holy Spirit had not yet fallen on people already baptized in the name of the Lord Jesus, and it never shows Philip, Peter, or John leaving Samaria.
- **Counterevidence or residue:** Simon believes, is baptized, and remains with Philip amazed at the signs, so the man once called the great power of God is not shown here attacking the preached name.
- **Failed scale port:** The city's one-accord heed and the later laying of hands on the baptized do not repeat one relation at two scales; they are sequential stages rather than a demonstrated city-body invariant.
- **What would falsify or revise the reading:** The invert from Simon's title to the name of Jesus Christ would need revision if the narrator, not the people, called Simon the great power of God, or if the Holy Spirit had already fallen at baptism.

## Confidence ledger

| claim | rating | evidence | inference or limitation |
|---|---|---|---|
| Philip went down to the city of Samaria and preached Christ to them. | attested | ACT.8:5 | Direct |
| Unclean spirits came out of many who were possessed, and many who were paralyzed and lame were healed. | attested | ACT.8:7 | Direct |
| The people of Samaria gave heed to Simon, from the least to the greatest, saying, 'This man is the great power of God.' | attested | ACT.8:10 | Direct |
| When they believed Philip as he preached the things concerning the kingdom of God and the name of Jesus Christ, both men and women were baptized. | attested | ACT.8:12 | Direct |
| Simon himself also believed; when he was baptized he continued with Philip and was amazed, seeing the miracles and signs which were done. | attested | ACT.8:13 | Direct |
| When the apostles at Jerusalem heard that Samaria had received the word of God, they sent Peter and John to them. | attested | ACT.8:14 | Direct |
| As yet the Holy Spirit had fallen upon none of them; they had only been baptized in the name of the Lord Jesus. | attested | ACT.8:16 | Direct |
| They laid hands on them, and they received the Holy Spirit. | attested | ACT.8:17 | Direct |
