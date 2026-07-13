# Orthodox Witness Corpus Backlog

Purpose: keep the source-prep loop aimed at a deep Eastern Orthodox archive
without turning this repo into a graph, embedding, or interpretation project.

## Ground Rules

- Eastern Orthodox scope only. Include saints, Fathers, hymnographers, councils,
  liturgical books, prayers, and received texts recognized in Orthodox usage.
- Pre-schism Western saints may be included when recognized by the Orthodox
  Church; do not include Roman Catholic-only post-schism saints as Orthodox
  saints.
- Every prepared work needs a manifest, source URLs or local-source attestation,
  rights/access status, authorship tier, recognition evidence, cleaned files,
  and notes/apparatus separation.
- Raw downloads stay externalized or source-private. Do not add graph,
  embeddings, R1 extraction, production retrieval registration, or semantic
  chunks during source prep.

## Next Mechanical Passes

- Re-run the OPA validator and LOC indexer after any import:
  `validate_patristics.py`, `summarize_archive.py`, and
  `tools/build_orthodox_source_index.py`.
- Compare this import against the latest OPA G022/G023 archive export if OPA has
  moved past `e64fe2b666ab3c7572abcaf7b6703d111d1c69b9`.
- ~~Add provenance manifests for `iconography/` or quarantine those images into an
  explicit unmanifested lane.~~ Done 2026-07-12: nine per-image
  `*.manifest.yaml` files under `iconography/` (local OPA import attestation +
  subject/tradition/checksum/rights); no quarantines required.
- Maintain lane-level READMEs when new lanes are added; current source lanes all
  have entry READMEs.
- Review `corpus/orthodox/classics_crosswalk.md` and classify remaining records
  as duplicate, better witness, missing-from-LOC, or out-of-scope
  modern/commentary. This pass already copied 16 public same-author
  missing/parallel Classics records into `sources/orthodox/classics_witnesses/`.

## Patristics Expansion

Priority candidates and gap families:

- St. John Chrysostom: homily collections, liturgy witness, priesthood,
  Matthew, John, Acts, Romans/Corinthians, Hebrews.
- St. Basil the Great: Hexaemeron, On the Holy Spirit, letters, liturgy.
- St. Gregory the Theologian: theological orations, festal orations, letters,
  poetry where rights/source status permits.
- St. Gregory of Nyssa: Life of Moses, On the Soul and Resurrection, Great
  Catechism, On the Making of Man, Against Eunomius.
- St. Ephrem the Syrian: Nisibene hymns, Hymns on Paradise, faith/nativity
  hymns where public-domain witnesses are available.
- St. Isaac the Syrian / Isaac of Nineveh: public-domain ascetical homilies and
  Syriac source-depth anchors.
- St. Maximus the Confessor: Ambigua, Questions to Thalassius, Mystagogia,
  Opuscula, liturgical-theology witnesses.
- St. John of Damascus: Exact Exposition, On Holy Images, canons/hymnography,
  Octoechos attribution witnesses.
- St. Sophronius of Jerusalem: *Life of St. Mary of Egypt* rights hunt completed
  in L24. Ingested the qualifying 1890 EETS *Ælfric's Lives of Saints* witness:
  series modern English almost entirely by Miss Gunning and Miss Wilkinson,
  revised and edited by Walter W. Skeat (this chapter is not individually
  assigned); explicit lineage is
  Sophronian Greek tradition → Paul the Deacon's Latin → anonymous Old English
  → 1890 modern English. Internet Archive records `NOT_IN_COPYRIGHT` (US).
  Rejected the translator-unknown parish web family, modern copyrighted Kouli /
  Thekla-Katherine / Ward / Magennis / Pepin-Feiss / Curtin translations, modern
  HTM and Chrysostom Press witnesses, and the public-domain Caxton, Baring-Gould,
  and Butler texts because those are abbreviated derivatives or notices rather
  than this Vita. Exact URLs and failure reasons are retained in the work's
  `notes.md`.
- St. Symeon the New Theologian, St. Gregory Palamas, St. Mark of Ephesus,
  St. Photios the Great, St. Nicholas Cabasilas, St. Nicodemus of the Holy
  Mountain, St. Theophan the Recluse, St. Ignatius Brianchaninov: include only
  texts with usable rights or explicit local-use approval.

## Liturgical And Hymnographic Corpus

Build this as received Orthodox text, not as individual proof-text extracts:

- Octoechos.
- Menaion, including fixed feast hymns and saint services.
- Lenten Triodion.
- Pentecostarion.
- Horologion / Book of Hours.
- Euchologion / Book of Needs.
- Typikon.
- Great Euchologion prayers where rights permit.
- Divine Liturgies: St. John Chrysostom, St. Basil, St. James, St. Mark,
  Presanctified Liturgy.
- Vespers, Matins, Hours, Compline, Midnight Office.
- Holy Week services and hymns.
- Paschal Canon and Paschal Stichera.
- Great Canon of St. Andrew of Crete.
- Akathist Hymn and approved Orthodox akathists.
- Paraklesis services and canons to the Theotokos.
- Funeral, baptism, chrismation, marriage, ordination, blessing, and monastic
  services.

Likely source families to review: OCA service texts, Antiochian service texts,
ROCOR/ROEA public PDFs, GOARCH publications where rights permit, public-domain
Hapgood/Nassar witnesses, Internet Archive scans, and monastery-published
texts only when rights are explicit.

## Saints And Recognition Evidence

For every saint/person lane, record recognition evidence from Orthodox sources:

- Orthodox Church in America Lives of the Saints.
- Ecumenical Patriarchate / GOARCH official material.
- Antiochian Orthodox Christian Archdiocese official material.
- ROCOR, Serbian, Romanian, Bulgarian, Georgian, and other canonical Orthodox
  Church official materials where relevant.
- Synaxarion or Menaion witness, when the source status is clear.

Recognition evidence is not a substitute for text rights. Keep the two fields
separate in manifests.

## Original-Language And Source-Depth Work

- Add Greek source witnesses for core Fathers where stable public editions
  exist.
- Add Syriac source-depth anchors for Ephrem and Isaac where feasible.
- Add Slavonic/Russian witnesses only when the text is needed and rights are
  clear.
- Preserve page-set/source-depth anchors without ingesting raw scans into
  public or generated surfaces.

## Agent Navigation Improvements

- Per-saint `README.md` files only when a saint has enough works to justify the
  extra surface.
- Per-liturgy and per-liturgical-book indexes once hymnographic material grows.
- A source-candidate ledger for hymns and liturgical books separate from
  patristic author candidates.
- A duplicate/witness relation file to connect OPA and Classics versions of the
  same work without deleting either witness.
