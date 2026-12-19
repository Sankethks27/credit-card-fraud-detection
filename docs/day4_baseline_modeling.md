# Day 4 — Feature Preprocessing and Baseline Classifiers

## Scope
Historical anonymized Worldline/ULB [dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud). Training: 165,619 records; development validation: 55,583. All 29 frozen predictors retained; metadata (Time, source_row_id, partition) and Class excluded from X. The test set remains reserved until Day 8.

## Fixed experiments
Dummy prior; unweighted logistic regression with standardized V1–V28 and raw Amount; unweighted logistic regression with standardized V1–V28 and log1p Amount followed by standardization. All fit operations used training only. No resampling, feature selection, hyperparameter search, calibration or threshold optimization.

## Validation results
Primary metric AP; precision, recall, F1 and confusion counts at fixed illustrative threshold 0.50. Constant-score validation AP equals validation prevalence (0.001025). Validation scores are development estimates, not independent test results.

| Model | AP | ROC-AUC | Precision | Recall | F1 | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|
| logistic_raw_amount | 0.644126 | 0.967975 | 0.642857 | 0.473684 | 0.545455 | 15 | 30 |
| logistic_log_amount | 0.621655 | 0.967625 | 0.642857 | 0.473684 | 0.545455 | 15 | 30 |
| dummy_prior | 0.001025 | 0.500000 | 0.000000 | 0.000000 | 0.000000 | 0 | 57 |

Highest validation AP: **logistic_raw_amount (0.644126)**. Provisional baseline only; future days may compare other models/settings. Raw transactions, row-level predictions and learned pipeline artifacts are not distributed here. No real payment-blocking or fraud-prevention guarantees.

## Next stage
Day 5 — Imbalanced Learning: compare class weighting and training-fold-only resampling. Keep the original validation and test distribution. No test access until Day 8.
