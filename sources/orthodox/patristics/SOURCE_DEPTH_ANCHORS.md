# Source-depth Anchors

Updated: 2026-05-26T06:14:32Z

Purpose: record original-language, source-edition, or source-page-set provenance anchors for already-cleaned works without ingesting, chunking, embedding, graphing, or wiring those sources into downstream systems.

Hard prohibitions preserved: no source-body ingestion, embeddings, graph integration, DuckDB import, R1 extraction, production retrieval registration, semantic/retrieval chunking, downstream consumption, canon promotion, split-repo creation, or access-control bypass.

## Current source-depth surfaces

- Anchor ledger: `patristics/source_depth_anchors.jsonl` (27 rows).
- G010 compact anchors cache small public DCO landing/metadata HTML under `.local/patristics_raw/g010/source-depth/` and reference those files by checksum only.
- G013 Maximus/Evagrius anchors reference already-local PG91/DCO PDF/TXT/fragment sidecars under `.local/`; no source body was ingested or rewritten.
- G015 page-set anchors verify existing local `raw_manifest.json` sidecars for patristic and received-text works; no source body was downloaded or promoted.
- Existing cleaned bodies were not modified by source-depth anchor recording; manifests gained `source_depth.source_edition_anchors` metadata.

The G010 local-first source-depth attestation surface remains distinct from the compact anchor ledger: `source_depth.g010_local_first_cleanup_wave` records broader local raw sidecar/source-depth mappings in existing manifests, while this ledger records stable anchors that can be audited independently.

## Campaign counts

| Campaign/source | Anchors |
|---|---:|
| `G010` | 6 |
| `G013-MAXIMUS-EVAGRIUS-DEEPENING` | 7 |
| `G015-SOURCE-DEPTH-ANCHORS-WAVE-II` | 14 |

## G015 page-set source-depth evidence

G015 added fourteen source-page-set anchors across Apostolic Fathers, received conciliar/liturgical texts, Gregory Thaumaturgus, Irenaeus, Leo the Great, and Gregory Dialogus by verifying already-local raw manifest sidecars and source-page checksums.

`CAND-0139` Philokalia anthology volume-level source map remains deferred until a later collection policy story because no existing source-map manifest exists.

## Anchors

| Anchor | Work | Manifest | Type | Language | Pages | Bytes | SHA-256 | Source URL |
|---|---|---|---|---:|---:|---:|---|---|
| `G010-SD-ATHANASIUS-INCARNATION-DCO-MGR` | On the Incarnation | `patristics/athanasius-of-alexandria/on-the-incarnation/manifest.yaml` | original_language_source_edition_anchor | grc |  | 7429 | `f3f0df3f69cc94ec082d28b2b57f67dd6fd79d1ed00f3ce9ed016974d29579c8` | https://www.documentacatholicaomnia.eu/04z/z_0295-0373__Athanasius__De_incarnatione_verbi__MGR.pdf.html |
| `G010-SD-BASIL-SPIRITU-DCO-MGR` | De Spiritu Sancto | `patristics/basil-the-great/de-spiritu-sancto/manifest.yaml` | original_language_source_edition_anchor | grc |  | 6764 | `7e81e52eca32f25ea3dd88f4820ffdb535ee989bd0b5354368b050bbde0683c9` | https://www.documentacatholicaomnia.eu/04z/z_0330-0379__Basilius_Magnus__Liber_de_Spiritu_Sancto__MGR.pdf.html |
| `G010-SD-CLEMENT-CORINTHIANS-DCO-GR` | First Epistle to the Corinthians | `patristics/clement-of-rome/first-epistle-to-the-corinthians/manifest.yaml` | original_language_source_edition_anchor | grc |  | 6611 | `8f6fd084cb5641512802fa2b1bcf20c349989cc2f3be8846a10e0ce75a6267fe` | https://www.documentacatholicaomnia.eu/04z/z_0088-0097__SS_Clemens_I__Epistola_ad_Corinthios_I__GR.pdf.html |
| `G010-SD-DAMASCENE-ORTHODOX-FAITH-DCO-GM` | An Exact Exposition of the Orthodox Faith | `patristics/john-of-damascus/exposition-of-the-orthodox-faith/manifest.yaml` | source_edition_anchor | grc/lat |  | 6723 | `b6c7dabef3b2e7185970bd3560713e7b44b0830423d84bd9d1335a96cb8f09a1` | https://www.documentacatholicaomnia.eu/04z/z_0675-0749__Iohannes_Damascenus__Expositio_Accurata_Fidei_Orthodoxae_%28MPG_94_0789_1227%29__GM.pdf.html |
| `G010-SD-IGNATIUS-EPISTLES-DCO-GM` | Epistles of Ignatius | `patristics/ignatius-of-antioch/epistles/manifest.yaml` | source_edition_anchor | grc/lat |  | 7678 | `bcc16e352b5193d9dcd266f2a442b7143c64e488e728b558ead1e7e18ad2cd25` | https://www.documentacatholicaomnia.eu/04z/z_0030-0100__Ignatius_Antiochensis__Epistolae_Genuinae_%28MPG_005_0625_0728%29__GM.pdf.html |
| `G010-SD-POLYCARP-PHILIPPIANS-DCO-GM` | Epistle to the Philippians | `patristics/polycarp-of-smyrna/epistle-to-the-philippians/manifest.yaml` | source_edition_anchor | grc/lat |  | 6840 | `f1d3346934941ed10b413eefbbfa7cf73c558818be06904efd460a7c6238c1ec` | https://www.documentacatholicaomnia.eu/04z/z_0069-0155__Policarpus_Smyrnaeus__Epistola_ad_Philippenses_%28MPG_005_0995_1016%29__GM.pdf.html |
| `G013-SD-EVAGRIUS-DE-ORATIONE-DCO-MGR` | De oratione original-language alignment | `patristics/evagrius-ponticus/de-oratione/manifest.yaml` | original_language_source_edition_anchor | grc |  | 1617407 | `9d56ff65b536919cb5c1382143c89464804c268b060383911af0f633920ef6a0` | https://www.documentacatholicaomnia.eu/04z/z_0345-0399__Evagrius_Ponticus__De_oratione__MGR.pdf.html |
| `G013-SD-EVAGRIUS-OCTO-SPIRITIBUS-DCO-MGR` | De octo spiritibus malitiae source-depth alignment | `patristics/evagrius-ponticus/de-octo-spiritibus-malitiae/manifest.yaml` | original_language_source_edition_anchor | grc |  | 1409205 | `f74aa3293374341ae60f8599ba88f140208808c2cd418b6c4a3b32f3864b34db` | https://www.documentacatholicaomnia.eu/04z/z_0345-0399__Evagrius_Ponticus__De_octo_spiritibus_malitiae__MGR.pdf.html |
| `G013-SD-EVAGRIUS-RERUM-MONACHALIUM-DCO-MGR` | Rerum monachalium rationes source-depth alignment | `patristics/evagrius-ponticus/rerum-monachalium-rationes/manifest.yaml` | original_language_source_edition_anchor | grc |  | 1241540 | `efd08ceb0120b8dcef85379f3230614e2ff8342b393eaed085a1ab04e3a660f3` | https://www.documentacatholicaomnia.eu/04z/z_0345-0399__Evagrius_Ponticus__Rerum_monachalium_rationes__MGR.pdf.html |
| `G013-SD-MAXIMUS-AMBIGUA-PG91-GM` | Ambigua / Difficult Passages source-depth alignment | `patristics/maximus-the-confessor/ambiguorum-liber-de-variis-difficilibus-locis/manifest.yaml` | original_language_source_edition_anchor | grc/lat |  | 56476039 | `283de7e592f05d16e438a23b9c67a1dbe914027410586249316ae1256152c662` | https://catholiclibrary.org/library/view?docId=/Fathers-OR/PG091.html |
| `G013-SD-MAXIMUS-EPISTOLAE-PG91-GM` | Epistles source-depth alignment | `patristics/maximus-the-confessor/epistolae/manifest.yaml` | original_language_source_edition_anchor | grc/lat |  | 43501251 | `6fd4eaa3e66c503e118f7257059d9442d797712666bf7e0cf6a246065924c092` | https://catholiclibrary.org/library/view?docId=/Fathers-OR/PG091.html |
| `G013-SD-MAXIMUS-MYSTAGOGIA-PG91-GM` | Mystagogia source-depth alignment | `patristics/maximus-the-confessor/mystagogia/manifest.yaml` | original_language_source_edition_anchor | grc/lat |  | 8481696 | `ad8208763e110e55938b88b043e8e77fc43dec9e1aa7b900385d1718f05c1fec` | https://catholiclibrary.org/library/view?docId=/Fathers-OR/PG091.html |
| `G013-SD-MAXIMUS-PYRRHO-PG91-GM` | Disputation with Pyrrhus source-depth alignment | `patristics/maximus-the-confessor/disputatio-cum-pyrrho/manifest.yaml` | original_language_source_edition_anchor | grc/lat |  | 10424284 | `2d27f11f810aae0e83f29811e4f3e6d19dd1a3783402cfe82f9692d3413baf20` | https://catholiclibrary.org/library/view?docId=/Fathers-OR/PG091.html |
| `G015-SD-APOSTOLIC-CONSTITUTIONS-ANF07-PAGESET` | Apostolic Constitutions | `received_texts/canons/apostolic-constitutions/manifest.yaml` | source_page_set_anchor | en | 44 | 9392 | `6fa9c991c1d1c3d43a29c6ee5943afc54b4e562bfe21249d563fd13b06aae72b` | https://ccel.org/ccel/schaff/anf07.ix.html |
| `G015-SD-CREEDS-DEFINITIONS-NPNF214-PAGESET` | Ecumenical Creeds and Dogmatic Definitions | `received_texts/councils/ecumenical-creeds-and-definitions/manifest.yaml` | source_page_set_anchor | en | 5 | 1402 | `f863ea47ab4cf1557f407b9601fe8c87a0320e8c4f8d29ab351dac777a2e4824` | https://ccel.org/ccel/schaff/npnf214/npnf214.vii.iii.html |
| `G015-SD-DIOGNETUS-ANF01-PAGESET` | Epistle to Diognetus | `received_texts/apostolic-fathers/epistle-to-diognetus/manifest.yaml` | source_page_set_anchor | en | 13 | 3002 | `5ebaaa9d4050a0089b6fed5d9c7ba2c00b9b7bfdecf3c5c4ebc42a1401ddbb13` | https://ccel.org/ccel/schaff/anf01.iii.ii.html |
| `G015-SD-GREGORY-DIALOGUS-PASTORAL-RULE-NPNF212-PAGESET` | Book of Pastoral Rule | `patristics/gregory-dialogus/book-of-pastoral-rule/manifest.yaml` | source_page_set_anchor | en | 64 | 17657 | `ea531850a899049fd2f772879d0f9d7343b9e512a1f6790c6f941083513a5035` | https://ccel.org/ccel/schaff/npnf212.iii.iv.ii.i.html |
| `G015-SD-GREGORY-THAUMATURGUS-ANF06-TERTULLIAN-PAGESET` | Acknowledged Writings of Gregory Thaumaturgus | `patristics/gregory-thaumaturgus/acknowledged-writings/manifest.yaml` | source_page_set_anchor | en | 4 | 1086 | `a21c39519720f789450e1c7452ae413aaefff19bfeef486a82d3ab357f837ad8` | https://www.tertullian.org/fathers2/ANF-06/anf06-06.htm |
| `G015-SD-IRENAEUS-FRAGMENTS-ANF01-WIKISOURCE-PAGESET` | Fragments from the Lost Writings of Irenaeus | `patristics/irenaeus-of-lyons/fragments-from-lost-writings/manifest.yaml` | source_page_set_anchor | en | 1 | 623 | `fedbecb6b10d834992a998e1b3ff3cc46da126976115517e67ca7e5aee863d28` | https://en.wikisource.org/wiki/Ante-Nicene_Fathers/Volume_I/IRENAEUS/Fragments_from_the_Lost_Writings_of_Irenaeus |
| `G015-SD-LEO-SERMONS-NPNF212-PAGESET` | Selected Sermons | `patristics/leo-the-great/selected-sermons/manifest.yaml` | source_page_set_anchor | en | 48 | 9355 | `f5cd79dc096eb6d76b1f1e7e995fbb989857ac6dff6be16b3cd705b90fc3e4b1` | https://ccel.org/ccel/schaff/npnf212.ii.v.i.html |
| `G015-SD-LEO-TOME-NPNF212-PAGESET` | Tome to Flavian | `patristics/leo-the-great/tome-to-flavian/manifest.yaml` | source_page_set_anchor | en | 1 | 531 | `6ad675200d8ddeaf7fc244abc8aa5a45d8492a99bebd593eef498ef740c059ae` | https://ccel.org/ccel/schaff/npnf212/npnf212.ii.iv.xxviii.html |
| `G015-SD-LITURGY-BLESSED-APOSTLES-ANF07-PAGESET` | The Liturgy of the Blessed Apostles | `received_texts/liturgical/liturgy-of-the-blessed-apostles/manifest.yaml` | source_page_set_anchor | en | 1 | 535 | `5691970e25b184c8e3e9a8c859906bc85c99081b79e1c27a4d8ea444996a1b41` | https://ccel.org/ccel/schaff/anf07/anf07.xii.iv.html |
| `G015-SD-LITURGY-ST-JAMES-ANF07-PAGESET` | The Divine Liturgy of James the Holy Apostle and Brother of the Lord | `received_texts/liturgical/divine-liturgy-of-st-james/manifest.yaml` | source_page_set_anchor | en | 1 | 634 | `0ac4d704a2dcc05a1d39e3ea2ccde74aa7c65a4e6e291eb151f3b17852901f61` | https://ccel.org/ccel/schaff/anf07/anf07.xii.ii.html |
| `G015-SD-LITURGY-ST-MARK-ANF07-PAGESET` | The Divine Liturgy of the Holy Apostle and Evangelist Mark | `received_texts/liturgical/divine-liturgy-of-st-mark/manifest.yaml` | source_page_set_anchor | en | 1 | 605 | `ec33ef653562c23d9b462c8d2b0505dc146d5892479d2d767fa21f2b3298f06e` | https://ccel.org/ccel/schaff/anf07/anf07.xii.iii.html |
| `G015-SD-MARTYRDOM-POLYCARP-ANF01-PAGESET` | Martyrdom of Polycarp | `received_texts/apostolic-fathers/martyrdom-of-polycarp/manifest.yaml` | source_page_set_anchor | en | 23 | 5044 | `38dcdebf7343273cd0c2e317b431b53578b80ecb393c3f78422a500179d56121` | https://ccel.org/ccel/schaff/anf01.iv.iv.html |
| `G015-SD-PAPIAS-FRAGMENTS-ANF01-PAGESET` | Fragments of Papias | `received_texts/apostolic-fathers/fragments-of-papias/manifest.yaml` | source_page_set_anchor | en | 11 | 1749 | `922d3626a2ee982e00f0d3d343739f280490a53461d38241bcc60c4f55847d60` | https://ccel.org/ccel/schaff/anf01.vii.ii.html |
| `G015-SD-SHEPHERD-HERMAS-ANF02-PAGESET` | Shepherd of Hermas | `received_texts/apostolic-fathers/shepherd-of-hermas/manifest.yaml` | source_page_set_anchor | en | 31 | 8535 | `ade00ec7207d9652b097a7efb5024168604764eaba3955ed5d2f93183bf251f7` | https://ccel.org/ccel/schaff/anf02.ii.html |

## G013 Maximus/Evagrius evidence

- Script: `patristics/scripts/audit_maximus_evagrius_g013.py`.
- Report: `patristics/MAXIMUS_EVAGRIUS_DEEPENING_G013.md`.
- Dry-run evidence: `.omx/ultragoal/g013-maximus-evagrius-dry-run.json`.
- Applied evidence: `.omx/ultragoal/g013-maximus-evagrius-deepening.json`.
- Source-spec list proof: `.omx/ultragoal/g013-source-spec-list.json`.

## G015 evidence

- Script: `patristics/scripts/backfill_source_depth_anchors_g015.py`.
- Dry-run evidence: `.omx/ultragoal/g015-source-depth-dry-run.json`.
- Applied evidence: `.omx/ultragoal/g015-source-depth-anchors.json`.

## Rebuild/verification commands

```sh
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/backfill_source_depth_anchors.py . --dry-run
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/audit_maximus_evagrius_g013.py . --dry-run
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/backfill_source_depth_anchors_g015.py . --dry-run
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/rebuild_ledgers.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/validate_patristics.py .
PYTHONDONTWRITEBYTECODE=1 python3 patristics/scripts/run_archive_qa_gate.py . --gate-id G015-SOURCE-DEPTH-ANCHORS-WAVE-II
```
