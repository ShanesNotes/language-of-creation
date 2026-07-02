# G008 Local Priority Raw Inventory Audit

Generated: 2026-05-26T04:40:45Z

Archive-prep only: no downloads, full-text promotion, embeddings, graph integration, DuckDB import, R1 extraction, retrieval wiring, semantic/retrieval chunking, canon promotion, split-repo creation, or downstream ingestion.

## Summary

- Priority groups audited: 6
- Candidate row memberships: 20
- Manifested work memberships: 87
- Unique local/raw files mapped: 787 (787 existing; 0 missing)
- Manifest checksum/byte mismatches: 0

Full checksum/work-map JSON: `.omx/ultragoal/g008-local-priority-raw-inventory.json`.

## Group readiness

| Group | Classification | Candidates | Manifested works | Local files | Missing | Unmapped | Next action |
|---|---|---:|---:|---:|---:|---:|---|
| Philokalia | `ready_for_local_first_source_specs_or_source_depth_review` | 2 | 58 | 7 | 0 | 0 | G009: declare local-first source maps for volume-level/segment spotproofing; never collapse the anthology into one promoted text. |
| Desert Fathers | `ready_for_local_first_source_specs_or_source_depth_review` | 2 | 1 | 12 | 0 | 6 | G011: normalize collection structure, saying headings, and source roles before any deeper cleanup. |
| John Climacus | `ready_for_local_first_source_specs_or_source_depth_review` | 2 | 1 | 2 | 0 | 0 | G012: review Ladder step boundaries, translator/editor notes, and source-depth proof points. |
| Isaac the Syrian | `ready_for_local_first_source_specs_or_source_depth_review` | 3 | 1 | 3 | 0 | 0 | G012: review Mystic Treatises source quality, Syriac attribution caveats, and OCR/text-layer risk. |
| Maximus the Confessor | `ready_for_local_first_source_specs_or_source_depth_review` | 6 | 12 | 738 | 0 | 700 | G013: convert high-value local PG91/source-depth sidecars into explicit anchor/spec work without ingesting apparatus. |
| Evagrius Ponticus | `ready_for_local_first_source_specs_or_source_depth_review` | 5 | 14 | 39 | 0 | 3 | G013: align DCO original-language files with existing cleaned works and record Orthodox reception/attribution caveats. |

## Philokalia

- Classification: `ready_for_local_first_source_specs_or_source_depth_review`
- Recommended next action: G009: declare local-first source maps for volume-level/segment spotproofing; never collapse the anthology into one promoted text.
- Counts: 2 candidate rows; 58 manifested work mappings; 0 source-depth anchors; 7 existing local files.

### Candidate rows

| Candidate | Status | Work | Local raw path | Next action |
|---|---|---|---|---|
| `CAND-0033` | `accepted_manifested` | Philokalia authors — Philokalia anthology | `.local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout-deduped.txt` | spotproof_high_value_philokalia_segments_against_pdf_before_any_ingestion |
| `CAND-0139` | `queued_source_depth_anchor` | Philokalia authors — Philokalia anthology volume-level source map | `.local/patristics_raw/g010/philokalia/philokalia-complete-text.pdf` | add_or_verify_source_depth_anchor_without_ingesting_source_body |

### Manifested work mappings

| Manifest | Work | Raw refs | Cleaned files |
|---|---|---:|---:|
| `patristics/abba-philimon/philokalia-discourse/manifest.yaml` | Abba Philimon — Discourse | 7 | 2 |
| `patristics/antony-the-great/philokalia-on-the-character-of-men-and-on-the-virtuous-life-170-texts/manifest.yaml` | Antony the Great — On the Character of Men and on the Virtuous Life: 170 Texts | 7 | 2 |
| `patristics/diadochos-of-photiki/philokalia-definitions/manifest.yaml` | Diadochos of Photiki — Definitions | 7 | 2 |
| `patristics/diadochos-of-photiki/philokalia-on-spiritual-knowledge-and-discrimination-100-texts/manifest.yaml` | Diadochos of Photiki — On Spiritual Knowledge and Discrimination: 100 Texts | 7 | 2 |
| `patristics/evagrius-ponticus/philokalia-extracts-from-the-texts-on-watchfulness/manifest.yaml` | Evagrios the Solitary — Extracts from the Texts on Watchfulness | 7 | 2 |
| `patristics/evagrius-ponticus/philokalia-on-prayer-153-texts/manifest.yaml` | Evagrios the Solitary — On Prayer: 153 Texts | 7 | 2 |
| `patristics/evagrius-ponticus/philokalia-outline-teaching-on-asceticism-and-stillness/manifest.yaml` | Evagrios the Solitary — Outline Teaching on Asceticism and Stillness in the Solitary Life | 7 | 2 |
| `patristics/evagrius-ponticus/philokalia-texts-on-discrimination-in-respect-of-passions-and-thoughts/manifest.yaml` | Evagrios the Solitary — Texts on Discrimination in respect of Passions and Thoughts | 7 | 2 |
| `patristics/gregory-of-sinai/philokalia-further-texts/manifest.yaml` | Gregory of Sinai — Further Texts | 7 | 2 |
| `patristics/gregory-of-sinai/philokalia-on-commandments-doctrines-warnings-promises-thoughts-passions-virtues-stillness-prayer-137-texts/manifest.yaml` | Gregory of Sinai — On Commandments and Doctrines, Warnings and Promises; on Thoughts, Passions and Virtues, and also on Stillness and Prayer: 137 Texts | 7 | 2 |
| `patristics/gregory-of-sinai/philokalia-on-prayer-7-texts/manifest.yaml` | Gregory of Sinai — On Prayer: Seven Texts | 7 | 2 |
| `patristics/gregory-of-sinai/philokalia-on-signs-of-grace-and-delusion-for-longinos-10-texts/manifest.yaml` | Gregory of Sinai — On the Signs of Grace and Delusion, Written for the Confessor Longinos: Ten Texts | 7 | 2 |
| `patristics/gregory-of-sinai/philokalia-on-stillness-15-texts/manifest.yaml` | Gregory of Sinai — On Stillness: Fifteen Texts | 7 | 2 |
| `patristics/gregory-palamas/philokalia-a-new-testament-decalogue/manifest.yaml` | Gregory Palamas — A New Testament Decalogue | 7 | 2 |
| `patristics/gregory-palamas/philokalia-declaration-of-the-holy-mountain-in-defense-of-stillness/manifest.yaml` | Gregory Palamas — The Declaration of the Holy Mountain in Defense of Those Who Devoutly Practice a Life of Stillness | 7 | 2 |
| `patristics/gregory-palamas/philokalia-in-defense-of-those-who-devoutly-practice-a-life-of-stillness/manifest.yaml` | Gregory Palamas — In Defense of Those Who Devoutly Practice a Life of Stillness | 7 | 2 |
| `patristics/gregory-palamas/philokalia-three-texts-on-prayer-and-purity-of-heart/manifest.yaml` | Gregory Palamas — Three Texts on Prayer and Purity of Heart | 7 | 2 |
| `patristics/gregory-palamas/philokalia-to-the-most-reverend-nun-xenia/manifest.yaml` | Gregory Palamas — To the Most Reverend Nun Xenia | 7 | 2 |
| `patristics/gregory-palamas/philokalia-topics-of-natural-and-theological-science-and-moral-ascetic-life-150-texts/manifest.yaml` | Gregory Palamas — Topics of Natural and Theological Science and on the Moral and Ascetic Life: 150 Texts | 7 | 2 |
| `patristics/hesychios-the-priest/philokalia-on-watchfulness-and-holiness/manifest.yaml` | Hesychios the Priest — On Watchfulness and Holiness | 7 | 2 |
| `patristics/ilias-the-presbyter/philokalia-a-gnomic-anthology/manifest.yaml` | Ilias the Presbyter — A Gnomic Anthology | 7 | 2 |
| `patristics/isaiah-the-solitary/philokalia-on-guarding-the-intellect-27-texts/manifest.yaml` | Isaiah the Solitary — On Guarding the Intellect: 27 Texts | 7 | 2 |
| `patristics/john-cassian/philokalia-on-the-eight-vices/manifest.yaml` | John Cassian — On the Eight Vices | 7 | 2 |
| `patristics/john-cassian/philokalia-on-the-holy-fathers-of-sketis-and-on-discrimination/manifest.yaml` | John Cassian — On the Holy Fathers of Sketis and on Discrimination | 7 | 2 |
| `patristics/john-of-damascus/philokalia-on-the-virtues-and-the-vices/manifest.yaml` | John of Damaskos — On the Virtues and the Vices | 7 | 2 |
| `patristics/john-of-karpathos/philokalia-ascetic-discourse-sent-at-the-request-of-the-same-monks-in-india/manifest.yaml` | John of Karpathos — Ascetic Discourse Sent at the Request of the Same Monks in India | 7 | 2 |
| `patristics/john-of-karpathos/philokalia-for-the-encouragement-of-the-monks-in-india-100-texts/manifest.yaml` | John of Karpathos — For the Encouragement of the Monks in India Who Had Written to Him: 100 Texts | 7 | 2 |
| `patristics/mark-the-ascetic/philokalia-letter-to-nicolas-the-solitary/manifest.yaml` | Mark the Ascetic — Letter to Nicolas the Solitary | 7 | 2 |
| `patristics/mark-the-ascetic/philokalia-on-the-spiritual-law-200-texts/manifest.yaml` | Mark the Ascetic — On the Spiritual Law: 200 Texts | 7 | 2 |
| `patristics/mark-the-ascetic/philokalia-on-those-who-think-they-are-made-righteous-by-works-226-texts/manifest.yaml` | Mark the Ascetic — On Those Who Think That They Are Made Righteous by Works: 226 Texts | 7 | 2 |
| `patristics/maximus-the-confessor/philokalia-four-hundred-texts-on-love/manifest.yaml` | Maximos the Confessor — Four Hundred Texts on Love | 7 | 2 |
| `patristics/maximus-the-confessor/philokalia-on-the-lords-prayer/manifest.yaml` | Maximos the Confessor — On the Lord's Prayer | 7 | 2 |
| `patristics/maximus-the-confessor/philokalia-two-hundred-texts-on-theology-and-the-incarnate-dispensation/manifest.yaml` | Maximos the Confessor — Two Hundred Texts on Theology and the Incarnate Dispensation of the Son of God | 7 | 2 |
| `patristics/maximus-the-confessor/philokalia-various-texts-on-theology-divine-economy-and-virtue-and-vice/manifest.yaml` | Maximos the Confessor — Various Texts on Theology, the Divine Economy, and Virtue and Vice | 7 | 65 |
| `patristics/neilos-the-ascetic/philokalia-ascetic-discourse/manifest.yaml` | Neilos the Ascetic — Ascetic Discourse | 7 | 2 |
| `patristics/nikiphoros-the-monk/philokalia-on-watchfulness-and-the-guarding-of-the-heart/manifest.yaml` | Nikiphoros the Monk — On Watchfulness and the Guarding of the Heart | 7 | 2 |
| `patristics/nikitas-stithatos/philokalia-on-spiritual-knowledge-love-and-the-perfection-of-living-100-texts/manifest.yaml` | Nikitas Stithatos — On Spiritual Knowledge, Love and the Perfection of Living: One Hundred Texts | 7 | 2 |
| `patristics/nikitas-stithatos/philokalia-on-the-inner-nature-of-things-and-purification-of-the-intellect-100-texts/manifest.yaml` | Nikitas Stithatos — On the Inner Nature of Things and on the Purification of the Intellect: One Hundred Texts | 7 | 2 |
| `patristics/nikitas-stithatos/philokalia-on-the-practice-of-the-virtues-100-texts/manifest.yaml` | Nikitas Stithatos — On the Practice of the Virtues: One Hundred Texts | 7 | 2 |
| `patristics/peter-of-damaskos/philokalia-book-i-a-treasury-of-divine-knowledge/manifest.yaml` | Peter of Damaskos — Book I: A Treasury of Divine Knowledge | 7 | 35 |
| `patristics/peter-of-damaskos/philokalia-book-ii-twenty-four-discourses/manifest.yaml` | Peter of Damaskos — Book II: Twenty-Four Discourses | 7 | 2 |
| `patristics/philotheos-of-sinai/philokalia-forty-texts-on-watchfulness/manifest.yaml` | Philotheos of Sinai — Forty Texts on Watchfulness | 7 | 2 |
| `patristics/symeon-metaphrastis/philokalia-paraphrase-of-st-makarios-i-spiritual-perfection/manifest.yaml` | Symeon Metaphrastis — Paraphrase of the Homilies of St Makarios: I. Spiritual Perfection | 7 | 2 |
| `patristics/symeon-metaphrastis/philokalia-paraphrase-of-st-makarios-ii-prayer/manifest.yaml` | Symeon Metaphrastis — Paraphrase of the Homilies of St Makarios: II. Prayer | 7 | 2 |
| `patristics/symeon-metaphrastis/philokalia-paraphrase-of-st-makarios-iii-patient-endurance-and-discrimination/manifest.yaml` | Symeon Metaphrastis — Paraphrase of the Homilies of St Makarios: III. Patient Endurance and Discrimination | 7 | 2 |
| `patristics/symeon-metaphrastis/philokalia-paraphrase-of-st-makarios-iv-the-raising-of-the-intellect/manifest.yaml` | Symeon Metaphrastis — Paraphrase of the Homilies of St Makarios: IV. The Raising of the Intellect | 7 | 2 |
| `patristics/symeon-metaphrastis/philokalia-paraphrase-of-st-makarios-v-love/manifest.yaml` | Symeon Metaphrastis — Paraphrase of the Homilies of St Makarios: V. Love | 7 | 2 |
| `patristics/symeon-metaphrastis/philokalia-paraphrase-of-st-makarios-vi-the-freedom-of-the-intellect/manifest.yaml` | Symeon Metaphrastis — Paraphrase of the Homilies of St Makarios: VI. The Freedom of the Intellect | 7 | 2 |
| `patristics/symeon-the-new-theologian/philokalia-153-practical-and-theological-texts/manifest.yaml` | Symeon the New Theologian — One Hundred and Fifty-Three Practical and Theological Texts | 7 | 2 |
| `patristics/symeon-the-new-theologian/philokalia-on-faith/manifest.yaml` | Symeon the New Theologian — On Faith | 7 | 2 |
| `patristics/symeon-the-new-theologian/philokalia-the-three-methods-of-prayer-attributed/manifest.yaml` | Symeon the New Theologian — The Three Methods of Prayer | 7 | 2 |
| `patristics/thalassios-the-libyan/philokalia-on-love-self-control-and-life-in-accordance-with-the-intellect/manifest.yaml` | Thalassios the Libyan — On Love, Self-Control, and Life in Accordance with the Intellect | 7 | 2 |
| `patristics/theodoros-the-great-ascetic/philokalia-a-century-of-spiritual-texts/manifest.yaml` | Theodoros the Great Ascetic — A Century of Spiritual Texts | 7 | 2 |
| `patristics/theodoros-the-great-ascetic/philokalia-theoretikon/manifest.yaml` | Theodoros the Great Ascetic — Theoretikon | 7 | 2 |
| `patristics/theognostos/philokalia-on-the-practice-of-the-virtues-contemplation-and-the-priesthood/manifest.yaml` | Theognostos — On the Practice of the Virtues, Contemplation and the Priesthood | 7 | 2 |
| `patristics/theoliptos-of-philadelphia/philokalia-on-inner-work-in-christ-and-the-monastic-profession/manifest.yaml` | Theoliptos, Metropolitan of Philadelphia — On Inner Work in Christ and the Monastic Profession | 7 | 2 |
| `patristics/theoliptos-of-philadelphia/philokalia-texts/manifest.yaml` | Theoliptos, Metropolitan of Philadelphia — Texts | 7 | 2 |
| `patristics/theophanis-the-monk/philokalia-the-ladder-of-divine-graces/manifest.yaml` | Theophanis the Monk — The Ladder of Divine Graces | 7 | 2 |

### Local raw/downloaded files

| Path | Bytes | SHA256 | Classification | Manifest refs |
|---|---:|---|---|---:|
| `.local/patristics_raw/g010/archive-metadata/philokalia-metadata.json` | 11830 | `5b39ee19295c774b` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g010/philokalia/philokalia-complete-text-djvu.txt` | 3816178 | `14c2d68f33279916` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g010/philokalia/philokalia-complete-text.pdf` | 5723522 | `05474282931ba7ad` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g010/philokalia/source-page.html` | 6523 | `faebece94e40818f` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g012/philokalia/Philokalia-Complete-Text.epub` | 2286788 | `832a68c04e196aa6` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout-deduped.txt` | 3836722 | `5af22926980bae0e` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout.txt` | 4033236 | `25562fbd26265e3b` | `manifested_local_source` | 58 |

## Desert Fathers

- Classification: `ready_for_local_first_source_specs_or_source_depth_review`
- Recommended next action: G011: normalize collection structure, saying headings, and source roles before any deeper cleanup.
- Counts: 2 candidate rows; 1 manifested work mappings; 0 source-depth anchors; 12 existing local files.

### Candidate rows

| Candidate | Status | Work | Local raw path | Next action |
|---|---|---|---|---|
| `CAND-0034` | `accepted_manifested` | Desert Fathers — Sayings of the Desert Fathers, Alphabetical Collection | `.local/patristics_raw/g014/desert-fathers/stmichaeltravis-sayings-alphabetical.pdf` | spotproof_desert_fathers_pdf_against_cleaned_markdown_before_any_ingestion |
| `CAND-0138` | `queued_source_depth_anchor` | Desert Fathers — Alphabetical Sayings Ldysinger source alignment | `.local/patristics_raw/g014/desert-fathers/ldysinger-00a_start.htm` | add_or_verify_source_depth_anchor_without_ingesting_source_body |

### Manifested work mappings

| Manifest | Work | Raw refs | Cleaned files |
|---|---|---:|---:|
| `patristics/desert-fathers/sayings-alphabetical-collection/manifest.yaml` | Desert Fathers — Sayings of the Desert Fathers, Alphabetical Collection | 4 | 27 |

### Local raw/downloaded files

| Path | Bytes | SHA256 | Classification | Manifest refs |
|---|---:|---|---|---:|
| `.local/patristics_raw/g010/archive-metadata/desert-fathers-metadata.json` | 16467 | `b54f4d507af0603c` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g014/desert-fathers/archive-normal-access-probe.json` | 2694 | `38fd4c7f10958832` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g014/desert-fathers/desert-fathers-alphabetical-cleaning-manifest.jsonl` | 3700 | `3e8b1d886d513de5` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g014/desert-fathers/ldysinger-00a_start.htm` | 1152 | `480d0a670ad9c870` | `candidate_local_source_depth_sidecar` | 0 |
| `.local/patristics_raw/g014/desert-fathers/ldysinger-00b_nav.htm` | 22548 | `89f712fb0fe02881` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g014/desert-fathers/ldysinger-01_Introd_alpha-gamma.htm` | 943375 | `c196ff9dc79b174b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g014/desert-fathers/ldysinger-02_delta-iota.htm` | 1281168 | `953945d8f9bdb489` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g014/desert-fathers/ldysinger-03_kappa-nu.htm` | 690352 | `198995ee866c43f8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g014/desert-fathers/ldysinger-04_xi-pi.htm` | 806992 | `d091643a26433d8e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g014/desert-fathers/ldysinger-05_rho-omegai.htm` | 811167 | `9b97e9e88525df88` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g014/desert-fathers/stmichaeltravis-sayings-alphabetical.pdf` | 1644346 | `7a71de630bec64d0` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g014/desert-fathers/stmichaeltravis-sayings-alphabetical.txt` | 603903 | `60bd688306dbb9be` | `manifested_local_source` | 1 |

## John Climacus

- Classification: `ready_for_local_first_source_specs_or_source_depth_review`
- Recommended next action: G012: review Ladder step boundaries, translator/editor notes, and source-depth proof points.
- Counts: 2 candidate rows; 1 manifested work mappings; 0 source-depth anchors; 2 existing local files.

### Candidate rows

| Candidate | Status | Work | Local raw path | Next action |
|---|---|---|---|---|
| `CAND-0046` | `accepted_manifested` | John Climacus — The Ladder of Divine Ascent | `` | later_quality_review |
| `CAND-0137` | `queued_source_depth_anchor` | John Climacus — Ladder of Divine Ascent source-depth and step-boundary review | `.local/patristics_raw/g010/john-climacus/ladder-of-divine-ascent-english.pdf` | add_or_verify_source_depth_anchor_without_ingesting_source_body |

### Manifested work mappings

| Manifest | Work | Raw refs | Cleaned files |
|---|---|---:|---:|
| `patristics/john-climacus/ladder-of-divine-ascent/manifest.yaml` | John Climacus — The Ladder of Divine Ascent | 2 | 31 |

### Local raw/downloaded files

| Path | Bytes | SHA256 | Classification | Manifest refs |
|---|---:|---|---|---:|
| `.local/patristics_raw/g010/john-climacus/ladder-of-divine-ascent-english.pdf` | 1055628 | `d9640e77050ac612` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/john-climacus/ladder-of-divine-ascent-english.txt` | 485179 | `db8c62948d32745e` | `manifested_local_source` | 1 |

## Isaac the Syrian

- Classification: `ready_for_local_first_source_specs_or_source_depth_review`
- Recommended next action: G012: review Mystic Treatises source quality, Syriac attribution caveats, and OCR/text-layer risk.
- Counts: 3 candidate rows; 1 manifested work mappings; 0 source-depth anchors; 3 existing local files.

### Candidate rows

| Candidate | Status | Work | Local raw path | Next action |
|---|---|---|---|---|
| `CAND-0031` | `accepted_manifested` | Isaac the Syrian — Mystic Treatises | `` | later_ocr_proofread |
| `CAND-0040` | `failed_source_resolution` | Isaac the Syrian — Mystic Treatises mirror page | `` | retry_or_ignore_mirror |
| `CAND-0136` | `queued_source_depth_anchor` | Isaac the Syrian — Mystic Treatises source-depth and caveat review | `.local/patristics_raw/g010/isaac-the-syrian/isaac-of-nineveh-mystic-treatises.pdf` | add_or_verify_source_depth_anchor_without_ingesting_source_body |

### Manifested work mappings

| Manifest | Work | Raw refs | Cleaned files |
|---|---|---:|---:|
| `patristics/isaac-the-syrian/mystic-treatises/manifest.yaml` | Isaac the Syrian — Mystic Treatises | 3 | 80 |

### Local raw/downloaded files

| Path | Bytes | SHA256 | Classification | Manifest refs |
|---|---:|---|---|---:|
| `.local/patristics_raw/g010/archive-metadata/isaac-metadata.json` | 6689 | `53eedf7f65c372f7` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/isaac-the-syrian/isaac-of-nineveh-mystic-treatises-djvu.txt` | 957191 | `4469c40e118d25dd` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/isaac-the-syrian/isaac-of-nineveh-mystic-treatises.pdf` | 16554875 | `f44b21638b4cef90` | `manifested_local_source` | 1 |

## Maximus the Confessor

- Classification: `ready_for_local_first_source_specs_or_source_depth_review`
- Recommended next action: G013: convert high-value local PG91/source-depth sidecars into explicit anchor/spec work without ingesting apparatus.
- Counts: 6 candidate rows; 12 manifested work mappings; 0 source-depth anchors; 738 existing local files.

### Candidate rows

| Candidate | Status | Work | Local raw path | Next action |
|---|---|---|---|---|
| `CAND-0032` | `accepted_manifested` | Maximus the Confessor — Recovered Maximus PG91 Greek works | `.local/patristics_raw/g010/maximus-the-confessor/; .local/patristics_raw/g011/maximus-the-confessor/` | later_scholarly_segmentation_or_spotproofing |
| `CAND-0033` | `accepted_manifested` | Philokalia authors — Philokalia anthology | `.local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout-deduped.txt` | spotproof_high_value_philokalia_segments_against_pdf_before_any_ingestion |
| `CAND-0129` | `queued_source_depth_anchor` | Maximus the Confessor — Ambigua / Difficult Passages source-depth alignment | `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_De_Variis_Difficilibus_Locis_(MPG_091_1031_1418),_GM.pdf` | add_or_verify_source_depth_anchor_without_ingesting_source_body |
| `CAND-0130` | `queued_source_depth_anchor` | Maximus the Confessor — Mystagogia source-depth alignment | `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Mystagogia_(MPG_091_0657_0718),_GM.pdf` | add_or_verify_source_depth_anchor_without_ingesting_source_body |
| `CAND-0131` | `queued_source_depth_anchor` | Maximus the Confessor — Disputation with Pyrrhus source-depth alignment | `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Disputatio_cum_Pyrrho_(PGM_091_0287_0362),_GM.pdf` | add_or_verify_source_depth_anchor_without_ingesting_source_body |
| `CAND-0132` | `queued_source_depth_anchor` | Maximus the Confessor — Epistles source-depth alignment | `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Epistolae_(MPG_091_0361_0650),_GM.pdf` | add_or_verify_source_depth_anchor_without_ingesting_source_body |

### Manifested work mappings

| Manifest | Work | Raw refs | Cleaned files |
|---|---|---:|---:|
| `patristics/maximus-the-confessor/ambiguorum-liber-de-variis-difficilibus-locis/manifest.yaml` | Maximus the Confessor — Ambiguorum Liber (De variis difficilibus locis) | 3 | 69 |
| `patristics/maximus-the-confessor/disputatio-cum-pyrrho/manifest.yaml` | Maximus the Confessor — Disputatio cum Pyrrho | 3 | 2 |
| `patristics/maximus-the-confessor/epistolae/manifest.yaml` | Maximus the Confessor — Epistolae | 3 | 48 |
| `patristics/maximus-the-confessor/hymni-varii/manifest.yaml` | Maximus the Confessor — Hymni Varii | 3 | 2 |
| `patristics/maximus-the-confessor/loci-communes-seu-sermones-perelecta/manifest.yaml` | Maximus the Confessor — Loci Communes, seu Sermones Perelecta | 3 | 223 |
| `patristics/maximus-the-confessor/mystagogia/manifest.yaml` | Maximus the Confessor — Mystagogia | 3 | 2 |
| `patristics/maximus-the-confessor/opuscula-theologica-et-polemica/manifest.yaml` | Maximus the Confessor — Opuscula Theologica et Polemica | 3 | 2 |
| `patristics/maximus-the-confessor/philokalia-four-hundred-texts-on-love/manifest.yaml` | Maximos the Confessor — Four Hundred Texts on Love | 7 | 2 |
| `patristics/maximus-the-confessor/philokalia-on-the-lords-prayer/manifest.yaml` | Maximos the Confessor — On the Lord's Prayer | 7 | 2 |
| `patristics/maximus-the-confessor/philokalia-two-hundred-texts-on-theology-and-the-incarnate-dispensation/manifest.yaml` | Maximos the Confessor — Two Hundred Texts on Theology and the Incarnate Dispensation of the Son of God | 7 | 2 |
| `patristics/maximus-the-confessor/philokalia-various-texts-on-theology-divine-economy-and-virtue-and-vice/manifest.yaml` | Maximos the Confessor — Various Texts on Theology, the Divine Economy, and Virtue and Vice | 7 | 65 |
| `patristics/maximus-the-confessor/quaestiones-theodori-byzantini-monothelitae/manifest.yaml` | Maximus the Confessor — Quaestiones et Solutiones Theodori Byzantini Monothelitae | 3 | 2 |

### Local raw/downloaded files

| Path | Bytes | SHA256 | Classification | Manifest refs |
|---|---:|---|---|---:|
| `.local/patristics_raw/g010/archive-metadata/philokalia-metadata.json` | 11830 | `5b39ee19295c774b` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Ad_Presbyterum_Marinum_(MPG_091_0009_0286),_GM.pdf` | 41231590 | `18f275b364e43139` | `manifested_local_source` | 2 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Ad_Presbyterum_Marinum_(MPG_091_0009_0286),_GM.txt` | 142 | `cfb88cff69c6ee34` | `manifested_local_source` | 2 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Capita_Theologica_seu_Loci_Communes_(MPG_091_0721-1018),_GM.pdf` | 37364836 | `e9840b68c09424b3` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Capita_Theologica_seu_Loci_Communes_(MPG_091_0721-1018),_GM.txt` | 149 | `ab8b411cfda98634` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_De_Variis_Difficilibus_Locis_(MPG_091_1031_1418),_GM.pdf` | 56476039 | `283de7e592f05d16` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_De_Variis_Difficilibus_Locis_(MPG_091_1031_1418),_GM.txt` | 194 | `fe9b050eb8133f4a` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Disputatio_cum_Pyrrho_(PGM_091_0287_0362),_GM.pdf` | 10424284 | `2d27f11f810aae0e` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Disputatio_cum_Pyrrho_(PGM_091_0287_0362),_GM.txt` | 38 | `9e8959581c88b37e` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Epistolae_(MPG_091_0361_0650),_GM.pdf` | 43501251 | `6fd4eaa3e66c503e` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Epistolae_(MPG_091_0361_0650),_GM.txt` | 145 | `fbce32b83e15121f` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Hymni_(MPG_091_1417_1424),_GM.pdf` | 1034768 | `40da72ec4a90c115` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Hymni_(MPG_091_1417_1424),_GM.txt` | 4 | `009391559b2777d7` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Mystagogia_(MPG_091_0657_0718),_GM.pdf` | 8481696 | `ad8208763e110e55` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/0580-0662,_Maximus_Confessor,_Mystagogia_(MPG_091_0657_0718),_GM.txt` | 31 | `66a9d886f49cc731` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/maximus-the-confessor/ad-presbyterum-marinum-mpg-091-0009-0286.pdf-page.html` | 7376 | `6c75e2b1a79de379` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/maximus-the-confessor/capita-theologica-seu-loci-communes-mpg-091-0721-1018.pdf-page.html` | 6989 | `98fa00f3ba704cbf` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/maximus-the-confessor/dco-index.html` | 10181 | `dc0b8b2dcb7a8174` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/maximus-the-confessor/de-variis-difficilibus-locis-mpg-091-1031-1418.pdf-page.html` | 6965 | `0f5e3ebde8f2c443` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/maximus-the-confessor/disputatio-cum-pyrrho-pgm-091-0287-0362.pdf-page.html` | 7153 | `72ac604ad453faf5` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/maximus-the-confessor/epistolae-mpg-091-0361-0650.pdf-page.html` | 6544 | `2a8c303b23da1b11` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/maximus-the-confessor/hymni-mpg-091-1417-1424.pdf-page.html` | 7091 | `1474df0d99d9f941` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/maximus-the-confessor/mystagogia-mpg-091-0657-0718.pdf-page.html` | 6883 | `b69c26382c395f40` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/philokalia/philokalia-complete-text-djvu.txt` | 3816178 | `14c2d68f33279916` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g010/philokalia/philokalia-complete-text.pdf` | 5723522 | `05474282931ba7ad` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g010/philokalia/source-page.html` | 6523 | `faebece94e40818f` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g011/maximus-the-confessor/ambiguorum-liber-de-variis-difficilibus-locis-catholiclibrary-pg91-fragments.jsonl` | 1940019 | `9e5770cdb8041794` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000005.html` | 184689 | `41bf909710e9fce4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000006.html` | 187958 | `3d8dd13568329503` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000007.html` | 188619 | `19f9826a3b801e8d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000008.html` | 188329 | `c1e3680d2005b8ce` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000009.html` | 188700 | `4cc688cfd2a586ce` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000010.html` | 188455 | `66e0f3df132ce474` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000011.html` | 188246 | `33cbd21a821b4821` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000012.html` | 188725 | `6e8da47b370d00c6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000013.html` | 188679 | `8a964c8f5ba489d3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000014.html` | 188356 | `8a599b943e3b9abf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000015.html` | 188270 | `46c59e526b1058b9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000016.html` | 188375 | `fc718088fe12d6a6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000017.html` | 188441 | `701284fc191ab4a0` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000018.html` | 188154 | `d23eddc0d2b2d5fe` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000019.html` | 187551 | `8df5002c798d04cd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000020.html` | 187633 | `de8021aef58bb007` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000021.html` | 188811 | `185265fc26063c3b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000022.html` | 188397 | `a7a3e0d337f4b438` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000023.html` | 188063 | `046b7a88a2078de6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000024.html` | 188488 | `421d29cd74e6ab25` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000025.html` | 188668 | `5367335b398f3312` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000026.html` | 188091 | `b7c7f2b0e722cea5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000027.html` | 187750 | `844bc0ad2a667066` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000028.html` | 188130 | `86e0089c3c6ec723` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000029.html` | 188779 | `4a6e1b62eec7a71a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000030.html` | 188377 | `27e36f7837d4640e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000031.html` | 187581 | `94c338754eeaf581` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000032.html` | 187789 | `a0f7a0475461a4d0` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000033.html` | 188579 | `c73573bea5cfebce` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000034.html` | 188237 | `1adc6c687099a872` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000035.html` | 188525 | `8dbf89c91e3e7ce7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000036.html` | 188627 | `bd5bc2ad7c9fb16f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000037.html` | 188221 | `5ad7fc7183b2cac9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000038.html` | 188198 | `e0d81ad1603a1f96` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000039.html` | 188207 | `0f6fc192c0e42d3f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000040.html` | 188374 | `f0e86fdaa7062a20` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000041.html` | 189119 | `bf90ebd886563020` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000042.html` | 188483 | `d5f939248830e7cf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000043.html` | 188679 | `034dfff013b6f542` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000044.html` | 188136 | `fdeb71ddf39e55ca` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000045.html` | 188710 | `f07d8dba506b6086` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000046.html` | 188869 | `1c72b7af1b07ad0b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000047.html` | 188670 | `d92c978528732870` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000048.html` | 188881 | `b1539e07d9a3ef5f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000049.html` | 188241 | `0f2b4f93ee534b0d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000050.html` | 188449 | `be0b99a7290c4df3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000051.html` | 188521 | `4e924363ec7fb695` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000052.html` | 188796 | `a7cc9661a7647d62` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000053.html` | 189535 | `0facce254af7a88a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000054.html` | 188570 | `f455faa141305aaf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000055.html` | 188027 | `ef26f39ab0b20188` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000056.html` | 188156 | `f208b647a1acd188` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000057.html` | 188868 | `7f5e07ca1ddb4eff` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000058.html` | 188546 | `c952f9437d394998` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000059.html` | 187984 | `8c66d90be99ebc4f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000060.html` | 188980 | `3a15299ff9e24bc2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000061.html` | 188902 | `c0637159072050ab` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000062.html` | 189436 | `105dcd82672952bd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000063.html` | 188620 | `1bfe4d8569e1d200` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000064.html` | 188625 | `94fa497fb1143508` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000065.html` | 189040 | `4d5d631623e2ad51` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000066.html` | 188648 | `13035ce29ee8e0ca` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000067.html` | 189699 | `766c203449e2ee72` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000068.html` | 189647 | `0a6e66cf2a539f96` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000069.html` | 190265 | `96f4219c3fb5ea22` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000070.html` | 188415 | `f0fdcf6c3a74b6c6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000071.html` | 186001 | `c6d286558db39f77` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000072.html` | 186091 | `bd438f3b3dfcff2e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000073.html` | 188750 | `f99f5d81faece24f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000074.html` | 188132 | `37a36597e92d5359` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000075.html` | 188299 | `2937146fe5a8882a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000076.html` | 188191 | `1de8e8b796f921a2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000077.html` | 187673 | `7d832d9b95bc3210` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000078.html` | 188612 | `de9a144f260a39b2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000079.html` | 188859 | `0f0920a52821e9a2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000080.html` | 189299 | `38acd692bda223a1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000081.html` | 189641 | `759a559055e52d92` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000082.html` | 189152 | `aef333ed6f5475ec` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000083.html` | 189546 | `1289ba69c344bb39` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000084.html` | 189361 | `c232040bcafd5af1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000085.html` | 188834 | `1d7eb1ff5f02b87e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000086.html` | 188779 | `bf75e75c224b60e0` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000087.html` | 188872 | `5d4f07ef6058bee4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000088.html` | 188245 | `897f52678ac06c0b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000089.html` | 188594 | `ca1995c1fb1753e2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000090.html` | 188338 | `62046fc5813c2090` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000091.html` | 188803 | `30cc05bcdaafdd1d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000092.html` | 188909 | `f27547439e139b10` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000093.html` | 189278 | `b010ebb2b16be3fa` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000094.html` | 188334 | `d2784f372bc07e4b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000095.html` | 188702 | `a0acb5528e542762` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000096.html` | 188453 | `ee15b0ef21926d29` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000097.html` | 188631 | `c56392899bf63a8f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000098.html` | 188216 | `6682b2a5f887cf09` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000099.html` | 188434 | `578f6557099a5cf9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000100.html` | 188476 | `9bc60502a026ce99` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000101.html` | 188289 | `446d81c26f7a1138` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000102.html` | 188538 | `ece24f22053243b9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000103.html` | 188241 | `35daacef91f8fa28` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000104.html` | 188304 | `9d2dbdf4a3b0fe94` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000105.html` | 188352 | `9d22e0180531b660` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000106.html` | 188206 | `f529fb07fd104970` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000107.html` | 188383 | `b0be467f5a2e1b7f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000108_0.html` | 182414 | `7cf34a324225cddc` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000108_1.html` | 186987 | `4a696c9314d8fca0` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000109.html` | 188596 | `7661fb3c29a09b6a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000110.html` | 188313 | `d043893952e5ee0b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000111.html` | 188506 | `6b24fcb1c35ec391` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000112.html` | 188933 | `ef0d8a4e89764b56` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000113.html` | 188364 | `b0f7e462639b95bb` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000114.html` | 186497 | `1b23787ee434e6ea` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000115.html` | 189171 | `cd96003d33e2fda6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000116.html` | 188380 | `8fd58bbbcb455207` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000117.html` | 189212 | `cdc8b3d759721a4a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000118.html` | 188543 | `3a749f9a595ffe3a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000119.html` | 189400 | `ff8c387cb7fd3c9d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000120.html` | 188361 | `061695dc47aa500d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000121.html` | 189160 | `216287035c59b581` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000122.html` | 188681 | `554c2f289a1192ab` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000123.html` | 188268 | `78676c79ee77a569` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000124.html` | 188308 | `2858453ad16fdfa6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000125.html` | 188463 | `f22d5dca3f097895` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000126.html` | 188255 | `b11913237280d237` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000127.html` | 188689 | `6bbbabc4f9d395af` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000128.html` | 188276 | `70e2b07eff832b43` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000129.html` | 188368 | `3ecfebb650e51057` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000130.html` | 187985 | `7942ad447aa50963` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000131.html` | 188488 | `15fe0953cad43581` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000132.html` | 187439 | `39484a1a2a631fb9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000133.html` | 187868 | `a03f238ff486146d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000134.html` | 188315 | `8866958b37dc4a45` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000135.html` | 188539 | `6adb5a0fac26cf46` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000136.html` | 188259 | `136a8724774d9856` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000137.html` | 188119 | `3adffff5d0a222d3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000138.html` | 187941 | `a59a32e356d9e577` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000139.html` | 188010 | `ed2797fa64c5f1b1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000140.html` | 187711 | `873919ebdabcdf06` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000141.html` | 188095 | `4e2409bfd5ce1d9f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000142.html` | 188299 | `d1527ce978da4095` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000143.html` | 185748 | `a3a8e05896b900a3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000144.html` | 187842 | `f14d2af033fe7362` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000145.html` | 188319 | `62e79830bc9cb4b2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000146.html` | 188546 | `5663998deaee85b7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000147.html` | 188918 | `036f97e8b744e5cf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000148.html` | 188654 | `80073ba418d8f0c2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000149.html` | 188973 | `067ea23182971f8b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000150.html` | 188226 | `6727fb669693fec7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000151.html` | 188789 | `8d06adaa0985d902` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000152.html` | 188084 | `9155b44564cb1013` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000153.html` | 188505 | `b7ab8da6bcd7a6ec` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000154.html` | 187941 | `82016471cc46d184` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000155.html` | 188361 | `2b7f5fb37037eedd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000156.html` | 189169 | `54a4a93342cf3e1c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000157.html` | 188174 | `d1375416e7cc637c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000158.html` | 188644 | `9e3f3cf1edf5b494` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000159.html` | 188790 | `5ba0f3bcc7c0fc5d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000160.html` | 188490 | `9353a4af2acb2386` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000161.html` | 189507 | `2cfa5e94160e70cd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000162.html` | 188908 | `df7f7ab093906b5a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000163.html` | 189027 | `2680230ae7561a62` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000164.html` | 189032 | `bca4e79919aab1ef` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000165.html` | 188831 | `13ef348f542460e9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000166.html` | 188384 | `da0eae34033c7ef5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000167.html` | 188603 | `251287a55e27b588` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000168.html` | 188545 | `df466d4edc6b24a1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000169.html` | 188544 | `dd21a0c8e7197df8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000170.html` | 187955 | `0fff6f249ee832a1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000171.html` | 188108 | `6fbfc19d62456783` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000172.html` | 189113 | `c54a28b91b838a5c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000173.html` | 188211 | `fda6939ebb4113fb` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000174.html` | 188909 | `6e3bbe8da27c7e75` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000175.html` | 188316 | `2b831dc303d9ff49` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000176.html` | 188658 | `6020704832009bd6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000177.html` | 187812 | `8491811f1635122e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000178.html` | 187928 | `a0126d4896601df1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000179.html` | 187987 | `3d5135ca5bd3f592` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000180.html` | 188760 | `1670f4c86cff5d63` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000181_0.html` | 183703 | `d1ac3a93fc405972` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000182_1.html` | 186524 | `075ca0b175d12df9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000183.html` | 188580 | `d094001e214f0dbe` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000184.html` | 188326 | `b3bc01993c945ec1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000185.html` | 188115 | `25c095b8fb1bbbad` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000186.html` | 188771 | `3a688c912a40d74a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000187.html` | 189217 | `0e5d06e4672646fe` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000188.html` | 188425 | `c9600ed8845e3590` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000189.html` | 188982 | `7bba0ab0520d172f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000190.html` | 189350 | `6ed423b70b0e4b4a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000191.html` | 188389 | `ecae61ac8b41c66e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000192.html` | 189040 | `635db43ed26d07ac` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000193.html` | 188486 | `fc04c80bb4944c79` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000194.html` | 188462 | `2d4e9037102c7887` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000195.html` | 188574 | `7d9ae8518616b1a3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000196.html` | 188320 | `75047f04a4c4ba87` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000197.html` | 189279 | `93e7482f58da55ed` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000198.html` | 188104 | `2d3cdc5399cf61a2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000199.html` | 188835 | `0710cb4f45bd7ca5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000200.html` | 188534 | `3f0c11ca47833c98` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000201.html` | 188504 | `de2129c23847e9a8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000202.html` | 189219 | `99bc7f56834294f8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000203.html` | 189180 | `92368a1e0c0e2ee6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000204.html` | 188586 | `a49396bfe00bfc9e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000205.html` | 189287 | `ffec0bfd108958f3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000206.html` | 188440 | `0fbc26d69895ca1f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000207.html` | 188163 | `e746752de65e2823` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000208.html` | 188549 | `7d42c1479d171fe5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000209.html` | 188165 | `bd930e1b135cbe09` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000210.html` | 189243 | `bfafce5019820c22` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000211.html` | 188446 | `bcece29023557184` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000212.html` | 188423 | `6e2a8e32d45a8cf7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000213.html` | 188572 | `a8152528f27d5ca5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000214.html` | 188439 | `840c6f876e0ea134` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000215.html` | 188266 | `a622d03d33fa7ed9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000216.html` | 188627 | `cfe65f35fa6485ca` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000217.html` | 188340 | `4425b48e20ca0167` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000218.html` | 188323 | `0429381e6babcddf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000219.html` | 188312 | `fbc7ce0b75dda921` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000220.html` | 188123 | `10a592660768060d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000221.html` | 188746 | `370ebc8396e2f83f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000222.html` | 189867 | `7cafdebf7ed18ecd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000223.html` | 188705 | `0d30ffefe8f0e597` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000224.html` | 188712 | `f1d156228961af2d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000225.html` | 188088 | `b92f065f058e879e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000226.html` | 188224 | `27494a3d5abb8202` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000227.html` | 189234 | `78b3a1e84c1f379b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000228.html` | 190424 | `2128ad8a7c252edc` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000229.html` | 188768 | `4a0be8e147950693` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000230.html` | 188455 | `8b07cea988f9aeca` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000231.html` | 188436 | `abdfeba49fa50065` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000232.html` | 188826 | `7f14edb917199aa2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000233.html` | 188652 | `e373ff64d587e449` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000234.html` | 188982 | `7d09f8e671c351dc` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000235.html` | 188092 | `7c6a72907c4d33c6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000236.html` | 188529 | `c158dc1efba8e66c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000237.html` | 188534 | `7d3798e9185beee5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000238.html` | 187966 | `da4dadc2811b7ec2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000239.html` | 188582 | `0e30a4959e4fbfb9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000240.html` | 188735 | `344ea1e7f171e137` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000241.html` | 188623 | `db9fd500515908fa` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000242.html` | 188368 | `009144d420124233` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000243.html` | 188486 | `e5c572962a28ea39` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000244.html` | 188560 | `e0a145b2b9198f56` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000245.html` | 188611 | `533916b309f6ded8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000246.html` | 188332 | `9ef72e54f4e5d231` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000247.html` | 188173 | `2f0c33541514af17` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000248.html` | 188474 | `24f8f37c3f4d7170` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000249.html` | 188849 | `3d423a5517b1c611` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000250.html` | 188163 | `809de2ba93b45e7d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000251.html` | 188230 | `7019d60b2146f931` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000252.html` | 188679 | `6319f5d7a989397e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000253.html` | 189660 | `e70fecb3e9ad616a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000254.html` | 188742 | `d74ecc543cf7c3ff` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000255.html` | 189490 | `ece675e4f766aacf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000256.html` | 189072 | `cf04a1b2e1b8f785` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000257.html` | 188319 | `f75a67c5067a1321` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000258.html` | 189380 | `bc02152f68cc056f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000259.html` | 188395 | `24b2e97ef57620d7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000260.html` | 188503 | `ca5be46ff618a123` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000261.html` | 188307 | `7daee7007a7e732f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000262.html` | 188395 | `873f33e4d75322ce` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000263.html` | 188342 | `8c477dd98cfb1078` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000264.html` | 188444 | `4d6347e2ad89bb5f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000265.html` | 188083 | `89e934ad5af6c2f2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000266.html` | 188183 | `9900b5f89571c3e9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000267.html` | 188471 | `cca586c676bb7577` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000268.html` | 188459 | `3d92d4cdfde00bd7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000269.html` | 188409 | `b69210c506806253` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000270.html` | 188717 | `045032974d85836b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000271.html` | 189628 | `3a6c745f04462227` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000272.html` | 188940 | `f8265a28e19bc2d1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000273.html` | 189572 | `3912259867db7481` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000274.html` | 189371 | `38f108beee0ad9f4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000275.html` | 188642 | `dee766faf8883bb8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000276.html` | 188330 | `7637218d528e7153` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000277.html` | 188139 | `1c7475a12f522bdd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000278.html` | 188221 | `2e62e5dcde1c4755` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000279.html` | 188336 | `2c40c49faf91fa81` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000280.html` | 188515 | `44faac09003cb225` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000281.html` | 188337 | `9d1e035222cd80ed` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000282.html` | 188284 | `2e6706f3d130ad86` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000283.html` | 188355 | `6bc20b140e046abd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000284.html` | 188219 | `c714b3d20fb9e52f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000285.html` | 188781 | `74756b6bdf8ee011` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000286.html` | 188561 | `f6fb4d8f632ed349` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000287.html` | 188361 | `e9577092cca960a8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000288.html` | 187571 | `7c46ceb744d3a879` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000289.html` | 188599 | `7966705215c316e9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000290.html` | 189221 | `8d88697248fbb5e8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000291.html` | 188493 | `e0f9d1bf0a2bf665` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000292.html` | 189176 | `fea4e4d48ca33c31` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000293.html` | 188671 | `902cf1d9b9ba8183` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000294.html` | 188510 | `bc6f87ac3d0952cf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000295.html` | 188477 | `0325ed27821d109c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000296.html` | 188465 | `225dc0e632bd26e0` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000297.html` | 188314 | `cf00ab037a659b9e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000298.html` | 188711 | `1de47a7e48bdc7d7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000299.html` | 188157 | `1a296a67820ba864` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000300.html` | 188371 | `c7c4ef7397feac7f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000301.html` | 188347 | `6640ee2c00e8a751` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000302.html` | 188584 | `d5e29f131866f5a3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000303.html` | 188528 | `2c52ded12f18d529` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000304.html` | 188321 | `7189a9ddc3f78486` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000305.html` | 189182 | `b38c95b960fc42b0` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000306.html` | 188408 | `74420282cbe09486` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000307.html` | 189302 | `80ed2cd4f63114a7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000308.html` | 188248 | `bcd447fef2827b8b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000309.html` | 188464 | `575ddcf4cb515c60` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000310.html` | 188890 | `b56070cc24955f64` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000311.html` | 189236 | `0cb175d24e5d4073` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000312.html` | 188932 | `39ba2d2d0c87d4e0` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000313.html` | 188337 | `a00b5d2edc67e6c1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000314.html` | 189057 | `7276dcd33c7f3061` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000315.html` | 189046 | `30a941af060bea1c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000316.html` | 188410 | `3530234acd1b3e2d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000317.html` | 187486 | `97238088318c8835` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000318.html` | 188101 | `8e2ff6b5f09984cd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000319.html` | 188895 | `9e69a2b9d899adf3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000320.html` | 189049 | `62875384f7ac3ce6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000321.html` | 189765 | `365205e173d3e170` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000322.html` | 189008 | `0767451137a6e0ee` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000323.html` | 188967 | `21f480b3aa298491` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000324.html` | 188370 | `b559bfa465b48f0a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000325_0.html` | 186956 | `d17366cf4ef24050` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000329_1.html` | 183261 | `09295b2daddb7b53` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000330.html` | 188819 | `fc3078c03b684a79` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000331.html` | 189059 | `7c47fcb285dd24d5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000332.html` | 188487 | `cc748777be2f3b6e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000333.html` | 189019 | `cd20c9fe79f93241` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000334.html` | 188799 | `4c9a70dcd506cde2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000335.html` | 187387 | `d93deca7dd5a1c43` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000336.html` | 188084 | `71f3ef89ef1c893f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000337.html` | 189113 | `16db4701f8874c5e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000338.html` | 188873 | `af9fc8241156188b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000339.html` | 188720 | `335ab3523170a0d4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000340.html` | 188534 | `7fd83beb40869aac` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000341.html` | 188615 | `3bc9128ce950ab94` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000342.html` | 187567 | `52a517381776d74a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000343.html` | 188977 | `fa518160b1df09cf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000344.html` | 189415 | `25388d1db4e75173` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000345.html` | 188281 | `14deb0dc76f5d045` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000346.html` | 188475 | `af7bc60b3bb9789c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000347.html` | 188378 | `8d71f5e79967ddd4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000348.html` | 187436 | `c7d1d5a7334d4a03` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000349.html` | 188698 | `88bca84b339e6826` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000350.html` | 188886 | `6cad649b0d302c21` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000351.html` | 188517 | `7f99a92e94214df9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000352.html` | 188769 | `8df29fedea789be8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000353.html` | 187893 | `9f52e80b567868dc` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000354.html` | 188455 | `fa55402b2cfbb27a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000355.html` | 188255 | `e1c37128a84ae394` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000356.html` | 189905 | `9479216d7139096a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000357.html` | 189022 | `0f452f996a1abd8c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000358.html` | 188263 | `ed91c29f7116207b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000359.html` | 187249 | `93ad0e803629a200` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000361.html` | 184201 | `c6e6327ede0689e3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000362.html` | 188299 | `228ee1b89870226d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000363.html` | 188162 | `043a0b99e27bf9f3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000364.html` | 187670 | `bcdc2130971a4874` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000365.html` | 188246 | `a12da58bc028a345` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000366.html` | 188333 | `189a9e8c693e7ef2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000367.html` | 188457 | `01aef7f172959c81` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000368.html` | 188061 | `e751df6ff530e859` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000369.html` | 187896 | `049f10b90f482afb` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000370.html` | 188118 | `511a41425c79210f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000371.html` | 188022 | `ef2cbd1b2af8df9a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000372.html` | 187863 | `4bcc37ff66f84e7f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000373.html` | 188049 | `c9c534aac904e64b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000374.html` | 188197 | `45e9441bf883c6f5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000375.html` | 188595 | `3a78bf0ea7b28433` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000376.html` | 188214 | `a7413602599a12a8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000377.html` | 188496 | `b6ccd9c7b2d7c695` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000378.html` | 187724 | `bf9ba76ab08202a4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000379.html` | 188332 | `42d81e2258123b20` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000380.html` | 188041 | `32b12fc9cb002000` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000381.html` | 188162 | `e825ba3e231587b3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000382.html` | 188990 | `975631308d823f2b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000383.html` | 187886 | `c10133e4cbff8c0b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000384.html` | 188435 | `f49839a9ee420c49` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000385.html` | 188404 | `65d68b224574fb82` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000386.html` | 188394 | `7ac54c101e1d7538` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000387.html` | 188281 | `cf1daee8841f7033` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000388.html` | 188016 | `92ea9fb39bde4bce` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000389.html` | 188560 | `2fc3b206a4075d62` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000390.html` | 187856 | `e359cdcdd2164648` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000391.html` | 188084 | `06e9b10d4627e238` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000392.html` | 188289 | `778be395737d90a1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000393.html` | 188378 | `07c114a719db222e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000394.html` | 188084 | `0f836a6b3225ccfb` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000395.html` | 188018 | `bf6286a80498a843` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000396.html` | 187901 | `1f57c39500588629` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000397.html` | 188174 | `94da9373b36b6dc9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000398.html` | 188306 | `8632f0ce8a3f31dc` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000399.html` | 187947 | `4337798915df2e13` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000400.html` | 188290 | `99546c5034e319f6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000401.html` | 188398 | `569af35434189559` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000402.html` | 188074 | `ff740a4adc9ec62d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000403.html` | 187898 | `fe821ed3dee33732` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000404.html` | 188146 | `56a149d3a6c3e832` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000405.html` | 188725 | `cac75a41028089d9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000406.html` | 187675 | `fa2f241075a70d9e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000407.html` | 188251 | `bf964dc91323663e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000408.html` | 188284 | `a26c6b0303fd5b37` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000409.html` | 187966 | `02d5f496dda29539` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000410.html` | 187704 | `bc8597ead5a78e20` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000411.html` | 187837 | `41980cc752f83cae` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000412.html` | 188134 | `6c8112d390571b5a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000413.html` | 188114 | `d36993174cfa8f71` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000414.html` | 188336 | `1fbe72df1496f17c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000415.html` | 188843 | `da95b11fd904f0d6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000416.html` | 187493 | `578d690c6746d826` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000417.html` | 188219 | `c9f591ed0266e9b7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000418.html` | 188153 | `4e01205a4659307e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000419.html` | 188633 | `281cb407e5275b08` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000420.html` | 187961 | `521139b152b06d6f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000421.html` | 188428 | `750f3697f8347c86` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000422.html` | 188790 | `b6635e61929756c4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000423.html` | 187960 | `55891efe4a06547d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000424.html` | 188515 | `a24b52c096225ffa` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000425.html` | 187662 | `ae7097cd047d2770` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000426.html` | 187829 | `be2e39a3bca1dfb9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000427.html` | 188816 | `b073b8c56aa66a0b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000428.html` | 187850 | `5534f2541d97c367` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000429.html` | 188613 | `a5bcbc10fd5fbe68` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000430.html` | 188419 | `b61762aa9f28c456` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000431.html` | 188492 | `3d78f55b0da18d68` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000432.html` | 188397 | `a81a08f6b19ea765` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000433.html` | 188164 | `8588725e378824f1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000434.html` | 188585 | `4e11e3aee053b92e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000435.html` | 188857 | `75f364698a0188ca` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000436.html` | 188218 | `53f7b7e45b1eaf50` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000437.html` | 188273 | `d80cd9f5ec9cf27a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000438.html` | 188099 | `551ade0166528811` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000439.html` | 188114 | `a1490af4c281a795` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000440.html` | 187556 | `f556e6c3cbc39493` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000441.html` | 187920 | `e5e0866e48b9841a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000442.html` | 188625 | `c4a7cbb6ef9404a3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000443.html` | 188369 | `f55985f37d623687` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000444.html` | 188988 | `55a88e241827b3d1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000445.html` | 188573 | `5992a347a71ef45e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000446.html` | 188489 | `254d241d7374d566` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000447.html` | 188010 | `69ae1bb530da174d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000448.html` | 188296 | `efa34618756ce3b4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000449.html` | 188118 | `755be7281950dd9e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000450.html` | 188485 | `8b46b462881eb694` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000451.html` | 188665 | `3ad91c1c68f6433a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000452.html` | 187901 | `10b9e40fb02e374a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000453.html` | 188203 | `8603622233525183` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000454.html` | 188535 | `a997ee4c03d450aa` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000455.html` | 189169 | `ee64d60662060151` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000456.html` | 187765 | `b51f49bbad37e30d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000457.html` | 188699 | `84dc6fd82db5a52e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000458.html` | 188288 | `7b8540aa7d259114` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000459.html` | 188703 | `b8a560c6dff7dfeb` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000460.html` | 189306 | `64a24d75f0937b5e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000461.html` | 188150 | `e7019f6282cfa909` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000462.html` | 188801 | `4e2312b58efe5de4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000463.html` | 188061 | `b6de077a2a1399fc` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000464.html` | 188620 | `22bb11a6be07eee2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000465.html` | 188250 | `d6d8abde3482498c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000466.html` | 188006 | `571e634f77493e49` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000467.html` | 188876 | `97042e543b0c0f21` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000468.html` | 188697 | `60310029bcf2e2a4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000469.html` | 188138 | `432ad5e342fb4853` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000470.html` | 188732 | `c50ce0a0fde5efbb` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000471.html` | 188875 | `61146f01f583ac98` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000472.html` | 188440 | `d9ce16368885e8c7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000473.html` | 188200 | `1db32444e34baa50` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000474.html` | 188295 | `55443b9aa118e038` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000475.html` | 188061 | `a6a21ce883759012` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000476.html` | 187727 | `881ee8cbf6e51174` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000477.html` | 188570 | `3aae599f459c2875` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000478.html` | 188062 | `6e641fe1f4d34e8f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000479.html` | 188353 | `d6acf9595cc377f8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000480.html` | 188467 | `3215eeabcf5fe833` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000481.html` | 188283 | `1429483061dcd3be` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000482.html` | 188289 | `54609bd1b28957e6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000483.html` | 188038 | `a7d9dae50b21db68` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000484.html` | 188000 | `d474938ddb9284dd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000485.html` | 188212 | `835a52151bf7e8c4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000486.html` | 188149 | `dbc93bedf3a84bf4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000487.html` | 188164 | `b41f7bdaf4431036` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000488.html` | 188208 | `ce04330d08debfc5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000489.html` | 188065 | `9a770e902d3c0edf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000490.html` | 188085 | `1f9ac988635a9607` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000491.html` | 188678 | `bd50cf4b537fd32e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000492.html` | 188599 | `77f582b3ba79b66b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000493.html` | 188334 | `cf5c81c58cacf941` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000494.html` | 188424 | `67927e98055dac5b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000495.html` | 188451 | `73de1b4e608157e5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000496.html` | 188162 | `cbb35bb6e1a0524a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000497.html` | 188032 | `3a66e38301f77abe` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000498.html` | 188237 | `39e76c241d9d05d6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000499.html` | 188143 | `5033a2ad2db76875` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000500.html` | 188260 | `519c94dd66eda61a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000501.html` | 187818 | `3fe7f5cd47983842` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000502.html` | 188135 | `fbd7eab655a7f9c5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000503.html` | 188939 | `6e64292a8e6233f6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000504.html` | 187444 | `753836f6a988c0da` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000505.html` | 187842 | `a202b9ecaa837ffd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000506.html` | 188084 | `d0370e65edf3b1ec` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000507.html` | 188329 | `688860f88be6f255` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000508.html` | 188504 | `9503e32aac3d0bd2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000509_0.html` | 186524 | `99553d5a0a0c7605` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000516_1.html` | 184462 | `0b0d7a11e45a5e4d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000517.html` | 189930 | `84ce95d4256c9b8e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000518.html` | 190174 | `9fcbcd0c7b6174b2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000519.html` | 189078 | `b3136ce081f0f7f1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000520.html` | 189034 | `dba1c7b12f9c134f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000521.html` | 188952 | `610dfeacb7079833` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000522.html` | 189793 | `8ee4acbd112e3ad0` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000523.html` | 189515 | `bd779574534778d2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000524.html` | 189827 | `4976daf523c6e454` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000525.html` | 190696 | `fba4928e51df5a1f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000526.html` | 190415 | `836a180cecb8cbf5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000527.html` | 188918 | `00c36e699ee429bf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000528.html` | 189584 | `b2ce2ab934bd43d3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000529.html` | 189502 | `7f2ebcfec186c214` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000530.html` | 190164 | `0b9bdfd6df498213` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000531.html` | 186729 | `54433b7299922157` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000532.html` | 190092 | `5073ae6ebf711d49` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000533.html` | 189156 | `2810d0eb9eb12789` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000534.html` | 188493 | `2df6d04aa4c2fa97` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000535.html` | 189005 | `0a111fb314b78f69` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000536.html` | 189205 | `ff90459299436277` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000537.html` | 189751 | `6bd49b9c1721c234` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000538.html` | 189642 | `c9c19b7b240ca85f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000539.html` | 189521 | `6575b08ae5c28fb4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000540.html` | 188562 | `3a407e5dbc0b7a53` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000541.html` | 189519 | `0e68b67a1b3a146b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000542.html` | 189255 | `7d0be2569614467e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000543.html` | 188673 | `626158c82502d70e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000544.html` | 188687 | `8ac22ecc8176e1e2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000545.html` | 189772 | `76c378c00821f055` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000546.html` | 189355 | `8e4ac9c4426e94b5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000547.html` | 188842 | `858359d14406be74` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000548.html` | 188733 | `9f24ab7adb2fd37c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000549.html` | 189493 | `9f658c4182e62ebc` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000550.html` | 188730 | `68566c223cb10458` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000551.html` | 188767 | `a3583a88fc1cc9e3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000552.html` | 188744 | `519a96ff8d2883a8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000553.html` | 188834 | `0911d15a93d189e9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000554.html` | 189326 | `33b93c7035c60b2e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000555.html` | 188578 | `3d944ca194351b97` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000556.html` | 188521 | `56bf3a1d1d75393d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000557.html` | 188737 | `e11343eb858b34d1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000558.html` | 188854 | `d035259e38029f5d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000559.html` | 188303 | `e4258fa69f3d908d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000560.html` | 188454 | `587fb38e70916c30` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000561.html` | 188223 | `95bf31c294b760d6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000562.html` | 188597 | `4af371b313003d5f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000563.html` | 188550 | `5da82c8037793e83` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000564.html` | 189068 | `54933b5e064018f5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000565.html` | 188781 | `60b0cafd9f6afeac` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000566.html` | 189183 | `2e825863b0c79f68` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000567.html` | 188257 | `5ab28dbf53404c12` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000568.html` | 188610 | `4a9e99a29d2f3c20` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000569.html` | 189297 | `b7cfb45e28507e56` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000570.html` | 188710 | `e0248d3cf69e9be4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000571.html` | 188749 | `6ebbc9a01bfb6368` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000572.html` | 188657 | `e0287eb19471a419` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000573.html` | 188612 | `60019d0566897864` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000574.html` | 188694 | `930f54ea74e79c90` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000575.html` | 188435 | `3563e07c1b55ac9e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000576.html` | 188245 | `51323e6d5cb6ddec` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000577.html` | 188662 | `ed7d5dfe4aae2963` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000578.html` | 188401 | `922d7c2af4dc9ddf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000579.html` | 188135 | `61e38d6bf2d18e6d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000580.html` | 187907 | `95e64222901f7382` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000581.html` | 188659 | `5376ba2eb0d251fe` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000582.html` | 188394 | `156dbcd810162a9d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000583.html` | 188452 | `82ca956df8bdcb1b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000584.html` | 187693 | `646a8557dea692de` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000585.html` | 187897 | `eeb6110b9098986d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000586.html` | 188471 | `d3b5f88741419053` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000587.html` | 188499 | `3d5ecce9155ce248` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000588.html` | 187766 | `f443a330ece5aa7c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000589.html` | 188446 | `a1713a0ac78ed036` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000590.html` | 188268 | `e3317cb97c9a34ee` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000591.html` | 188248 | `ce612bc84246d0b9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000592.html` | 188237 | `81abf62f9dc7da34` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000593.html` | 189180 | `97cb0936e4d9e7b7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000594.html` | 188862 | `5692522d9985968a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000595.html` | 188761 | `36c3ea1a255e20c8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000596.html` | 188669 | `dc4be6cdf4cac97c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000597.html` | 189225 | `a7f1c9cd4672f772` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000598.html` | 188610 | `487d0da4e3203b4d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000599.html` | 188214 | `92ac75f315f6d6fb` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000600.html` | 188387 | `8e318746abb330ba` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000601.html` | 188607 | `9b90b23e9cf111e3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000602.html` | 188144 | `d248119e24e7738e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000603.html` | 188353 | `42131e4c4e8f0194` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000604.html` | 188677 | `47369df5230e7110` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000605.html` | 188811 | `98e8b41178098b86` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000606.html` | 188648 | `3aafd567f9e8e258` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000607.html` | 187981 | `bc2347165382e55f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000608.html` | 188444 | `464e3ffec71d4bdf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000609.html` | 189626 | `54ce7bfcf06fc8fc` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000610.html` | 188352 | `8b57b3bb92f3988e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000611.html` | 188299 | `63ed3417b662af38` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000612.html` | 188337 | `8305813f6fb2aa68` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000613.html` | 188553 | `016eec4dc016672b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000614.html` | 188508 | `8399bf03426d5c1c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000615.html` | 188391 | `5972bed9f95c9337` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000616.html` | 188681 | `942260f233bd78c3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000617.html` | 188539 | `eb7c7fba0cf18a0a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000618.html` | 188444 | `006eaa940e375aba` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000619.html` | 188530 | `9155619c5e43dad8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000620.html` | 188488 | `dfc306d1298a4cbc` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000621.html` | 188338 | `e62c2dffed76e55e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000622.html` | 188510 | `9d551510c9202816` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000623.html` | 188481 | `35605c8df9c12360` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000624.html` | 188442 | `1ff549596cb0f796` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000625.html` | 188622 | `9b664faf0ae5d922` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000626.html` | 188741 | `2de13cb11806d40a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000627.html` | 188793 | `afb82508bc1db313` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000628.html` | 188691 | `42e686e3164cac1a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000629.html` | 188352 | `14220f548662fdd4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000630.html` | 188531 | `45862a71ec36b277` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000631.html` | 188764 | `6c0033990bff895b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000632.html` | 188326 | `faba9803585fa6b8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000633.html` | 188234 | `6cce72b7374420ca` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000634.html` | 188405 | `eb6f3f5194d204ee` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000635.html` | 188406 | `c03a809959a05867` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000636.html` | 188213 | `43a7b6c28fe27f2a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000637.html` | 188026 | `a8c872eaaff33b15` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000638.html` | 188901 | `b2872c323a07f53c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000639.html` | 188763 | `586c0f7f938b6c35` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000640.html` | 188210 | `8cf801f5f25b9f89` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000641.html` | 188350 | `bc77e5e51f9e5a13` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000642.html` | 188713 | `54566ce9c57acfdd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000643.html` | 188306 | `6ff7c928de0546c1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000644.html` | 188966 | `b6dab49029d486ca` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000645.html` | 188235 | `f2a32a3269cd9049` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000646.html` | 188530 | `78066758ed21e0d1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000647.html` | 188379 | `f21a8760f22e715a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000648.html` | 188517 | `43e98e06068437e8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000649.html` | 188530 | `7d3efffe21632176` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000650.html` | 188426 | `3ace7d0f10ad8c41` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000651.html` | 187941 | `03abe0e93a5a5fae` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000652.html` | 188660 | `361496ace1d80506` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000653.html` | 188285 | `c3f9e27521120b62` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000654.html` | 188635 | `adb459b50fd545b9` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000655.html` | 189327 | `81b47966985391c4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000656.html` | 188619 | `f2dc52608fbeb6ae` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000657.html` | 188304 | `a986598f5eada18c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000658.html` | 188063 | `aa138f5e594e2aa5` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000659.html` | 188322 | `eea1e323618f5ebb` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000660.html` | 188296 | `9d7b0cf205363db8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000661.html` | 188621 | `03a0dd2f106919cf` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000662.html` | 190124 | `5fe29f4fb79c713f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000663.html` | 189356 | `45621c696b426d9f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000664.html` | 190514 | `791c428f7a5ba4b0` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000665.html` | 189857 | `ec22d7efdb897592` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000666.html` | 189912 | `f1d82a0cce048a23` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000667.html` | 188902 | `833d02521dd97eb2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000668.html` | 189138 | `8cd51284075bfbea` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000669.html` | 188617 | `34553e808f086490` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000670.html` | 188542 | `883dbdba09d48ea2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000671.html` | 188522 | `51a0b529251457d1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000672.html` | 189334 | `8a457976551d261d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000673.html` | 188084 | `e66b8f260a1d17b2` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000674.html` | 188359 | `ec36a8160e31b112` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000675.html` | 188781 | `8885887957e7b2a3` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000676.html` | 188957 | `b893c7229e71beb8` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000677.html` | 188303 | `80b90dabca897132` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000678.html` | 188408 | `de4d7091dcc27497` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000679.html` | 188577 | `4d55d98dad6ab430` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000680.html` | 188601 | `5b648e450098128b` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000681.html` | 188634 | `39616f8eab56954d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000682.html` | 188522 | `cea66e7d2377490f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000683.html` | 187870 | `032907e653c12e6d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000684.html` | 188904 | `b87b97da71557f02` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000685.html` | 188402 | `19893c672f464f9a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000686.html` | 188393 | `cce01fa726003fc7` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000687.html` | 187907 | `bda1ba304fc0efa4` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000688.html` | 188561 | `9ffe4de600461389` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000689.html` | 187909 | `a5b0763ba55f76bc` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000690.html` | 187673 | `2617fa24b1065103` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000691.html` | 187683 | `1b1a9a290d359e94` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000692.html` | 188430 | `d71cd6cb479c7a89` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000693.html` | 187688 | `faf32fa6c0063b61` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000694.html` | 187604 | `0dcd85dc83d34cdd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000695.html` | 187367 | `1fb6a30e92ca0bb1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000696.html` | 188643 | `65d53aa9db9ed2ed` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000697.html` | 187808 | `8f45222cfc921991` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000698.html` | 187733 | `128ea7e374b16f8f` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000699.html` | 188131 | `7cdba83e6bf50519` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000700.html` | 188541 | `8fbb26eaff27d848` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000701.html` | 188345 | `2c59567d79df319e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000702.html` | 188688 | `ea7ce8725f3e7a94` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000703.html` | 188987 | `bcf193af3e0d786e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000704.html` | 188635 | `de474d2c9a01ea15` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000705.html` | 189044 | `df2e297a4c549b2a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000706.html` | 188209 | `af53caad1c2951e1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000707.html` | 188800 | `47a59d410b78c9c6` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000708.html` | 188843 | `13e7ba922651ffdd` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000709_0.html` | 187362 | `df63210ac1fc4d94` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000709_1.html` | 182853 | `30f7631e8318f319` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000710.html` | 189410 | `5601a85d3d06fd0e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000711.html` | 188954 | `515663a76742ca3d` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pages/00000712.html` | 187560 | `fc986ae2b5a414d1` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/catholiclibrary-pg91-toc.html` | 184328 | `9cd96c35e9d7ed27` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g011/maximus-the-confessor/disputatio-cum-pyrrho-catholiclibrary-pg91-fragments.jsonl` | 371303 | `aadaf1cb3fc42fdc` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g011/maximus-the-confessor/epistolae-catholiclibrary-pg91-fragments.jsonl` | 1431622 | `0d80a3b0fa492526` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g011/maximus-the-confessor/hymni-varii-catholiclibrary-pg91-fragments.jsonl` | 34285 | `d70f33d39be9c8f9` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g011/maximus-the-confessor/loci-communes-seu-sermones-perelecta-catholiclibrary-pg91-fragments.jsonl` | 1434350 | `fc85ca6703a472ca` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g011/maximus-the-confessor/mystagogia-catholiclibrary-pg91-fragments.jsonl` | 301233 | `3b1def234114172e` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g011/maximus-the-confessor/opuscula-theologica-et-polemica-catholiclibrary-pg91-fragments.jsonl` | 1014892 | `ab5609d8652c4d6e` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g011/maximus-the-confessor/quaestiones-theodori-byzantini-monothelitae-catholiclibrary-pg91-fragments.jsonl` | 344832 | `21457a0d4eeebccc` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g012/philokalia/Philokalia-Complete-Text.epub` | 2286788 | `832a68c04e196aa6` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout-deduped.txt` | 3836722 | `5af22926980bae0e` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout.txt` | 4033236 | `25562fbd26265e3b` | `manifested_local_source` | 58 |

## Evagrius Ponticus

- Classification: `ready_for_local_first_source_specs_or_source_depth_review`
- Recommended next action: G013: align DCO original-language files with existing cleaned works and record Orthodox reception/attribution caveats.
- Counts: 5 candidate rows; 14 manifested work mappings; 0 source-depth anchors; 39 existing local files.

### Candidate rows

| Candidate | Status | Work | Local raw path | Next action |
|---|---|---|---|---|
| `CAND-0033` | `accepted_manifested` | Philokalia authors — Philokalia anthology | `.local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout-deduped.txt` | spotproof_high_value_philokalia_segments_against_pdf_before_any_ingestion |
| `CAND-0035` | `accepted_manifested` | Evagrius Ponticus — Praktikos / Ascetical corpus in original-language sources | `` | later_orthodox_reception_review_and_original_language_proofread |
| `CAND-0133` | `queued_source_depth_anchor` | Evagrius Ponticus — De oratione original-language alignment | `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_oratione,_MGR.pdf` | add_or_verify_source_depth_anchor_without_ingesting_source_body |
| `CAND-0134` | `queued_source_depth_anchor` | Evagrius Ponticus — De octo spiritibus malitiae source-depth alignment | `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_octo_spiritibus_malitiae,_MGR.pdf` | add_or_verify_source_depth_anchor_without_ingesting_source_body |
| `CAND-0135` | `queued_source_depth_anchor` | Evagrius Ponticus — Rerum monachalium rationes source-depth alignment | `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_Rerum_monachalium_rationes,_MGR.pdf` | add_or_verify_source_depth_anchor_without_ingesting_source_body |

### Manifested work mappings

| Manifest | Work | Raw refs | Cleaned files |
|---|---|---:|---:|
| `patristics/basil-the-great/letters-supplement/manifest.yaml` | Basil the Great — Letters Supplement | 2 | 295 |
| `patristics/evagrius-ponticus/capitula-xxxiii/manifest.yaml` | Evagrius Ponticus — Capitula xxxiii | 2 | 2 |
| `patristics/evagrius-ponticus/de-malignis-cogitationibus/manifest.yaml` | Evagrius Ponticus — De malignis cogitationibus | 2 | 2 |
| `patristics/evagrius-ponticus/de-octo-spiritibus-malitiae/manifest.yaml` | Evagrius Ponticus — De octo spiritibus malitiae | 2 | 2 |
| `patristics/evagrius-ponticus/de-oratione/manifest.yaml` | Evagrius Ponticus — De oratione | 2 | 2 |
| `patristics/evagrius-ponticus/de-vitiis-quae-opposita-sunt-virtutibus/manifest.yaml` | Evagrius Ponticus — De vitiis quae opposita sunt virtutibus | 2 | 2 |
| `patristics/evagrius-ponticus/institutio-sive-paraenesis-ad-monachos/manifest.yaml` | Evagrius Ponticus — Institutio sive Paraenesis ad monachos | 2 | 2 |
| `patristics/evagrius-ponticus/philokalia-extracts-from-the-texts-on-watchfulness/manifest.yaml` | Evagrios the Solitary — Extracts from the Texts on Watchfulness | 7 | 2 |
| `patristics/evagrius-ponticus/philokalia-on-prayer-153-texts/manifest.yaml` | Evagrios the Solitary — On Prayer: 153 Texts | 7 | 2 |
| `patristics/evagrius-ponticus/philokalia-outline-teaching-on-asceticism-and-stillness/manifest.yaml` | Evagrios the Solitary — Outline Teaching on Asceticism and Stillness in the Solitary Life | 7 | 2 |
| `patristics/evagrius-ponticus/philokalia-texts-on-discrimination-in-respect-of-passions-and-thoughts/manifest.yaml` | Evagrios the Solitary — Texts on Discrimination in respect of Passions and Thoughts | 7 | 2 |
| `patristics/evagrius-ponticus/rerum-monachalium-rationes/manifest.yaml` | Evagrius Ponticus — Rerum monachalium rationes | 2 | 2 |
| `patristics/evagrius-ponticus/tractatus-ad-eulogium/manifest.yaml` | Evagrius Ponticus — Tractatus ad Eulogium | 2 | 2 |
| `received_texts/councils/canons-seven-ecumenical-councils/manifest.yaml` | Received Church text — Canons of the Seven Ecumenical Councils | 2 | 215 |

### Local raw/downloaded files

| Path | Bytes | SHA256 | Classification | Manifest refs |
|---|---:|---|---|---:|
| `.local/patristics_raw/ccel/npnf208.pdf` | 7323935 | `c32f5805ef90e451` | `manifested_local_source` | 1 |
| `.local/patristics_raw/ccel/npnf214.pdf` | 7025055 | `ca9ae14a887441c7` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/archive-metadata/philokalia-metadata.json` | 11830 | `5b39ee19295c774b` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_Capitula_xxxiii,_MGR.pdf` | 1038574 | `7580232cbf92e7dd` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_Capitula_xxxiii,_MGR.txt` | 25655 | `61464095223cb767` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_malignis_cogitationibus,_MGR.pdf` | 1730480 | `1e2c39d8b6168afc` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_malignis_cogitationibus,_MGR.txt` | 211031 | `fc3f2a8fd26c8d1c` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_octo_spiritibus_malitiae,_MGR.pdf` | 1409205 | `f74aa3293374341a` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_octo_spiritibus_malitiae,_MGR.txt` | 117851 | `0b55d6c62714444c` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_oratione,_MGR.pdf` | 1617407 | `9d56ff65b536919c` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_oratione,_MGR.txt` | 161692 | `490f79022102bffb` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_vitiis_quae_opposita_sunt_virtutibus,_MGR.pdf` | 1038278 | `208a63bfc458a6b9` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_De_vitiis_quae_opposita_sunt_virtutibus,_MGR.txt` | 38559 | `74c83dbecda3d8a0` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_Institutio_sive_Paraenesis_ad_monachos,_MGR.pdf` | 1012662 | `7686979ebc77d93b` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_Institutio_sive_Paraenesis_ad_monachos,_MGR.txt` | 33159 | `db9a037ca6c89331` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_Rerum_monachalium_rationes,_MGR.pdf` | 1241540 | `efd08ceb0120b8dc` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_Rerum_monachalium_rationes,_MGR.txt` | 83043 | `581229be7ee89763` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_Tractatus_ad_Eulogium,_MGR.pdf` | 1927497 | `1b5fb4fd71416922` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399,_Evagrius_Ponticus,_Tractatus_ad_Eulogium,_MGR.txt` | 261690 | `a7421ce21d5b4c1c` | `manifested_local_source` | 1 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399-Evagrius_Ponticus-De_octo_spiritibus_malitiae-MGR.pdf` | 1409205 | `f74aa3293374341a` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g010/evagrius-ponticus/0345-0399-Evagrius_Ponticus-De_oratione-MGR.pdf` | 1617407 | `9d56ff65b536919c` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g010/evagrius-ponticus/capitula-xxxiii.pdf-page.html` | 7409 | `15019c4dda7288ff` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/evagrius-ponticus/dco-index.html` | 13703 | `2b305f98d1f1343b` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/evagrius-ponticus/de-malignis-cogitationibus.pdf-page.html` | 7692 | `af55415d6552a461` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/evagrius-ponticus/de-octo-spiritibus-malitiae.pdf-page.html` | 7149 | `3b20ac5945950248` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/evagrius-ponticus/de-oratione.pdf-page.html` | 7287 | `9b59b72016e46ef7` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/evagrius-ponticus/de-vitiis-quae-opposita-sunt-virtutibus.pdf-page.html` | 6734 | `0f3030fae3c27f74` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/evagrius-ponticus/institutio-sive-paraenesis-ad-monachos.pdf-page.html` | 6569 | `3657e6875be63332` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/evagrius-ponticus/rerum-monachalium-rationes.pdf-page.html` | 7673 | `cac417a9c9c5ae9c` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/evagrius-ponticus/tractatus-ad-eulogium.pdf-page.html` | 7210 | `e5ccb5eee765c037` | `source_metadata_or_landing_page` | 0 |
| `.local/patristics_raw/g010/philokalia/philokalia-complete-text-djvu.txt` | 3816178 | `14c2d68f33279916` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g010/philokalia/philokalia-complete-text.pdf` | 5723522 | `05474282931ba7ad` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g010/philokalia/source-page.html` | 6523 | `faebece94e40818f` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g012/philokalia/Philokalia-Complete-Text.epub` | 2286788 | `832a68c04e196aa6` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout-deduped.txt` | 3836722 | `5af22926980bae0e` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g012/philokalia/philokalia-pdftotext-layout.txt` | 4033236 | `25562fbd26265e3b` | `manifested_local_source` | 58 |
| `.local/patristics_raw/g017/basil-the-great/letters-supplement/141-to-the-presbyter-evagrius.html` | 26517 | `927fe5119afb126e` | `unmapped_local_raw_needs_work_mapping` | 0 |
| `.local/patristics_raw/g017/basil-the-great/letters-supplement/raw_manifest.json` | 52490 | `d6e1385f11c929f7` | `manifested_local_source` | 1 |
| `.local/patristics_raw/html_g009/received-church-text/canons-seven-ecumenical-councils/raw_manifest.json` | 33326 | `43ada7198052f536` | `manifested_local_source` | 1 |
