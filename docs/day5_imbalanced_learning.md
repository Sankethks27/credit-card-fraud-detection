# Day 5 — Imbalanced Learning and Training-only Resampling

## Scope
Historical anonymized Worldline/ULB [dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud). Original train: 165,619 rows (342 fraud); natural validation: 55,583 rows. All 29 locked features remain. Day 4 baselines were checksum-verified and reproduced. Preprocessing fitted only on original train; class weighting and random sampling affected only classifier fit. No validation or test resampling.

## Fixed comparisons
Class weighting balances aggregate loss weight without modifying row counts. Random oversampling duplicates minority training positions (16,528 minority vs 165,277 majority fit rows); random undersampling retains 342 minority rows and selects 3,420 majority rows. Both target 1:10 minority:majority ratio, seed 42, fixed unweighted logistic classifier. No SMOTE, tuning, threshold selection, calibration, or test access.

## Development validation results
Primary metric AP; threshold-dependent metrics at the predeclared illustrative 0.50 cutoff. Constant-score AP reference = validation prevalence (0.001025). These are validation results, not independent test estimates.

| Model | AP | ROC-AUC | Precision | Recall | F1 | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|
| logistic_balanced_weight | 0.773218 | 0.970619 | 0.026221 | 0.894737 | 0.050949 | 1894 | 6 |
| logistic_random_oversampling | 0.725011 | 0.970174 | 0.237113 | 0.807018 | 0.366534 | 148 | 11 |
| logistic_raw_amount | 0.644126 | 0.967975 | 0.642857 | 0.473684 | 0.545455 | 15 | 30 |
| logistic_log_amount | 0.621655 | 0.967625 | 0.642857 | 0.473684 | 0.545455 | 15 | 30 |
| logistic_random_undersampling | 0.257178 | 0.977711 | 0.134454 | 0.842105 | 0.231884 | 309 | 9 |
| dummy_prior | 0.001025 | 0.500000 | 0.000000 | 0.000000 | 0.000000 | 0 | 57 |

The highest validation AP among all six models is **logistic_balanced_weight (0.773218)**. Best new candidate: **logistic_balanced_weight (0.773218)**. This ranking is provisional. Score interpretation can shift with class weights and resampling; these scores are not calibrated fraud probabilities.

## Limitations and next steps
Oversampling duplicates observations; undersampling discards potentially informative observations. Results depend on this historical split and may not generalize. No operational payment decisions or realized-loss claims. Preserve private learned artifacts and original transactions locally. Day 6 compares fixed tree ensembles; Day 7 develops tuning/calibration/threshold protocol; Day 8 reserves independent test evaluation.
