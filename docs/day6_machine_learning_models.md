# Day 6 — Tree Ensembles and Machine Learning Model Comparison

## Scope
Historical anonymized Worldline/ULB [dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud). Original training: 165,619 rows; natural development validation: 55,583. Exact 29 original predictor features, metadata excluded. Six Day 4/5 pipelines verified and reproduced. Three new class-aware tree models trained on original training only.

## Fixed experiments
Random Forest (64 trees, depth 10, leaf minimum 4, balanced_subsample, bootstrap); Extra Trees (96 trees, depth 12, leaf minimum 4, balanced, no bootstrap); Histogram Gradient Boosting (80 iterations, 15 maximum leaves, 30 minimum leaf observations, learning rate 0.08, L2 1.0, balanced, early stopping disabled). Seed 42 for all; raw features, no manual resampling or tuning. The ensemble internally learns training-based tree structures/bins; validation never fit.

## Validation performance
Primary metric AP; precision, recall, F1 and confusion counts at fixed illustrative 0.50 threshold. Constant-score AP reference: 0.001025. Values describe the development validation period, not independent test performance or calibrated fraud probabilities.

| Model | AP | ROC-AUC | Precision | Recall | F1 | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|
| logistic_balanced_weight | 0.773218 | 0.970619 | 0.026221 | 0.894737 | 0.050949 | 1894 | 6 |
| random_forest_balanced | 0.769624 | 0.955565 | 0.933333 | 0.736842 | 0.823529 | 3 | 15 |
| hist_gradient_boosting_balanced | 0.762251 | 0.978269 | 0.225490 | 0.807018 | 0.352490 | 158 | 11 |
| extra_trees_balanced | 0.749868 | 0.965265 | 0.594595 | 0.771930 | 0.671756 | 30 | 13 |
| logistic_random_oversampling | 0.725011 | 0.970174 | 0.237113 | 0.807018 | 0.366534 | 148 | 11 |
| logistic_raw_amount | 0.644126 | 0.967975 | 0.642857 | 0.473684 | 0.545455 | 15 | 30 |
| logistic_log_amount | 0.621655 | 0.967625 | 0.642857 | 0.473684 | 0.545455 | 15 | 30 |
| logistic_random_undersampling | 0.257178 | 0.977711 | 0.134454 | 0.842105 | 0.231884 | 309 | 9 |
| dummy_prior | 0.001025 | 0.500000 | 0.000000 | 0.000000 | 0.000000 | 0 | 57 |

Best overall provisional reference: **logistic_balanced_weight (0.773218)**. Best new tree candidate: **random_forest_balanced (0.769624)**. Compare with Day 5 AP 0.773218. No final model selected.

## Limitations and handoff
Historical and anonymous observations, severe imbalance, unknown PCA provenance, duplicate policy, distribution shift and score calibration limit interpretation. No operational decisions, realized losses prevented, or guarantees. Keep row-level data and learned models local. Day 7: temporal fold tuning and calibration/threshold development; lock the complete configuration before Day 8 independent evaluation.
