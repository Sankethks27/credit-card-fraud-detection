# Day 7 — Temporal Tuning, Calibration and Threshold Lock

## Protocol
Historical anonymized Worldline/ULB [dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud). Original training: 165,619 records. Reserve last time-ranked calibration segment (33,124 rows); base development uses 132,495 prior records. Eight compact configurations, three expanding forward folds; fit preprocessing and weights only within earlier folds. Model selected by mean fold AP, lower fold AP SD then candidate ID. No manual resampling in this tuning grid. No test records opened.

## Locked model
- Candidate: **hist_leaves_15**, mean temporal fold AP 0.734602.
- Scoring method: **sigmoid_logit**. Raw validation Brier 0.014768; sigmoid validation Brier 0.000466. The sigmoid is fitted only on the reserved later training segment, not validation.
- Illustrative threshold: **0.1695767562513482**, selected on natural development validation by maximum precision subject to recall >= 0.80; ties favor higher recall then higher threshold.
- Independent test remains reserved until Day 8. No refit after locking.

| Development validation metric | Default 0.50 | Locked threshold |
|---|---:|---:|
| AP | 0.748623 | 0.748623 |
| Precision | 0.872340 | 0.429907 |
| Recall | 0.719298 | 0.807018 |
| F1 | 0.788462 | 0.560976 |
| False positives | 6 | 61 |
| False negatives | 16 | 11 |

These are development estimates after selection, not independent test estimates. The base fit uses fewer rows than prior Day 6 full-train models. Small fraud counts, historical anonymous features, calibration drift, duplicate policy and limited time coverage constrain generalization. Scores are not guaranteed to be calibrated probabilities. No real payment decisions or financial-loss claims.

## Reproduce on Day 8
Verify [locked manifest](../reports/152_day7_locked_configuration.json), local bundle checksum and [scoring module](../src/fraud_inference.py); score independent test once with the frozen feature order and threshold. Never tune or refit using test results. Keep learned artifacts and row-level data local.
