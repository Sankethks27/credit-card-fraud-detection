# Day 2 — Cleaning and chronological partitions

Day 1 source fingerprint: 76274b691b16a6c49d3f159c883398e03ccd6d1ee12d9d8ee38f4b4b98551a89.

- Raw rows: 284,807; retained: 275,663; excluded repeated serving predictors: 9,144.
- Exact duplicate extra rows: 1,081; already included in repeated-vector removals, not an additional removal count.
- Earliest row by elapsed Time, then original row ID, retained per identical V1–V28 and Amount.
- Raw-time-only boundaries: 120396 and 145248 seconds; all ties go to later partitions.
- No learned preprocessing, resampling, tuning or evaluation.

| Partition | Raw rows | Retained rows | Excluded rows |
|---|---:|---:|---:|
| Train | 170,882 | 165,619 | 5,263 |
| Validation | 56,963 | 55,583 | 1,380 |
| Test | 56,962 | 54,461 | 2,501 |


Global class counts were audited to disclose cleaning effects. The original CSV contains all labels, but no separate test class statistics were generated and no test values reopened after saving. Repeated feature vectors may represent genuine repeated transactions; document this benchmark limitation. The original PCA fit provenance is unavailable.

Day 3: load only data/processed/train.parquet. See frozen_split_plan.json for file fingerprints, cutoffs and schema. Time, source_row_id and partition are metadata; Class is target; V1–V28 and Amount are proposed inputs.
