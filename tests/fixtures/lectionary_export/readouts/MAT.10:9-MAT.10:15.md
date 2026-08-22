---
schemaId: loc.lens-readout.v1
pericopeId: MAT.10:9-MAT.10:15
citation: Matthew 10:9–15
bookCode: MAT
chapterIds: [MAT.10]
historicalArc:
  genre: Gospel instruction
  ending: The charge ends with a future day of judgment.
moves:
  - id: M1
    description: The workers test whether a house is worthy and remain there until departure.
    operator: test
    discriminators:
      telos: find a worthy house
      boundedness: one house and one stay
      trajectory: departure remains ahead
      reference: the worker and house remain distinct
confidenceLedger:
  - id: c1
    claim: The workers must inquire who is worthy and stay there until they leave.
    rating: attested
    evidence: [{grade: OSB, ref: MAT.10:11}]
    inference: null
  - id: c2
    claim: The house's reception determines whether the workers' peace rests there or returns.
    rating: derived
    evidence: [{grade: OSB, ref: MAT.10:12}, {grade: OSB, ref: MAT.10:13}]
    inference: Matthew states two outcomes for the greeting according to the worthiness of the house.
resistanceLog:
  unexpressed: The fixture does not claim that every journey follows this instruction.
  counterevidence: The passage also warns that some towns will refuse the workers.
  failedScalePort: The returning peace is not identified with the dust that is shaken.
  falsify: A command to remain in every house would overturn the stated test.
projection:
  status: approved
  note: The house's reception determines whether the workers' peace rests there or returns. The workers inquire who is worthy, greet the house, and let peace rest or return.
  claimIds: [c2, c1]
  threadIds: [test]
  threadClaims:
    test: [c2, c1]
---

# Export fixture

This compact readout exercises the guarded export seam without depending on live Lens artifacts.
