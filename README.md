

<!-- project7-day1 -->
# Credit Card Fraud Detection

## Project overview
Educational imbalanced binary classification using anonymized historical transaction features; aim to rank rare fraud events without treating high accuracy as sufficient. The app is not intended for operational payment or financial decisions.

## Dataset
Worldline and the Machine Learning Group of Université Libre de Bruxelles (ULB), Credit Card Fraud Detection, Kaggle: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud. Documented CSV mirror: https://www.tensorflow.org/tutorials/structured_data/imbalanced_data. Review original dataset terms before redistribution; this repository keeps source records local.

## Day 1 — Setup and Data Understanding
- 284,807 source transactions; 492 fraud labels (0.1727%).
- 30 source predictors; Time used for planned chronology and 29 candidate serving predictors.
- Source fingerprint and quality recorded; no data cleaned, splits created or models fitted.
- Proposed 60/20/20 chronological split, average precision primary metric, training-only imbalance handling.
- [Source audit](docs/day1_data_understanding.md) · [Data dictionary](docs/data_dictionary.md) · [Project plan](docs/project_plan.md) · [Day 1 notebook](notebooks/01_data_understanding.ipynb).

![Class imbalance](images/01_class_distribution.png)

Raw dataset and future learned model artifacts remain local pending review.
<!-- /project7-day1 -->

<!-- project7-day2 -->
## Day 2 — Data Cleaning and Chronological Splitting
- Reconciled 284,807 source transactions; retained 275,663; removed 9,144 extra repeated serving vectors using the agreed label-independent earliest-row policy.
- Frozen time cutoffs: 120396 and 145248 seconds, derived from raw Time only.

| Partition | Raw rows | Retained rows | Excluded rows |
|---|---:|---:|---:|
| Train | 170,882 | 165,619 | 5,263 |
| Validation | 56,963 | 55,583 | 1,380 |
| Test | 56,962 | 54,461 | 2,501 |


- No fitted feature transformations, class balancing or holdout evaluation.
- [Cleaning documentation](docs/day2_data_cleaning.md) · [Frozen split plan](docs/frozen_split_plan.json) · [Day 2 notebook](notebooks/02_data_cleaning_preprocessing.ipynb).
- Private Parquet outputs excluded from Git.
<!-- /project7-day2 -->

<!-- project7-day3 -->
## Day 3 — Training-only Exploratory Data Analysis
- Analyzed 165,619 training transactions (342 fraud; 0.2065%); validation and test not loaded.
- Always-non-fraud accuracy reference: 99.7935%, zero fraud recall; constant-score AP: 0.002065.
- Analyzed amount, time, correlations, rank-based separation and descriptive IQR flags. All 29 predictors retained; no model fitting or resampling.
- [Day 3 notebook](notebooks/03_exploratory_data_analysis.ipynb) · [EDA findings](docs/day3_eda_findings.md).

![Training imbalance](images/12_training_class_distribution.png)

![Training target associations](images/19_training_target_associations.png)
<!-- /project7-day3 -->

<!-- project7-day4 -->
## Day 4 — Feature Preprocessing and Baseline Classification
- Fitted three fixed pipelines using 165,619 training records; compared on 55,583 development validation records.
- All 29 frozen predictors retained; train-only preprocessing verified. No balancing or tuning.
- Constant-score validation AP 0.001025; highest validation AP 0.644126 (logistic_raw_amount), a provisional reference.
- All classifications use a fixed illustrative 0.50 threshold; test remains reserved until Day 8.

| Model | AP | ROC-AUC | Precision | Recall | F1 | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|
| logistic_raw_amount | 0.644126 | 0.967975 | 0.642857 | 0.473684 | 0.545455 | 15 | 30 |
| logistic_log_amount | 0.621655 | 0.967625 | 0.642857 | 0.473684 | 0.545455 | 15 | 30 |
| dummy_prior | 0.001025 | 0.500000 | 0.000000 | 0.000000 | 0.000000 | 0 | 57 |

[Day 4 notebook](notebooks/04_feature_engineering_baseline_models.ipynb) · [Baseline findings](docs/day4_baseline_modeling.md).

![Validation precision recall curves](images/26_validation_precision_recall_curve.png)

![Validation average precision](images/28_validation_average_precision.png)
<!-- /project7-day4 -->
