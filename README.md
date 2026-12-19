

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

<!-- project7-day5 -->
## Day 5 — Imbalanced Learning and Training-only Resampling
- Reproduced three Day 4 baselines; fitted three logistic candidates with balanced class weights, random minority oversampling or random majority undersampling.
- All learned preprocessing on original train; sampling restricted to training only. Fixed ratio 1:10; validation natural and test unopened.
- Best all-candidate validation AP: 0.773218 (logistic_balanced_weight); best new validation AP: 0.773218 (logistic_balanced_weight). Development results only.

| Model | AP | ROC-AUC | Precision | Recall | F1 | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|
| logistic_balanced_weight | 0.773218 | 0.970619 | 0.026221 | 0.894737 | 0.050949 | 1894 | 6 |
| logistic_random_oversampling | 0.725011 | 0.970174 | 0.237113 | 0.807018 | 0.366534 | 148 | 11 |
| logistic_raw_amount | 0.644126 | 0.967975 | 0.642857 | 0.473684 | 0.545455 | 15 | 30 |
| logistic_log_amount | 0.621655 | 0.967625 | 0.642857 | 0.473684 | 0.545455 | 15 | 30 |
| logistic_random_undersampling | 0.257178 | 0.977711 | 0.134454 | 0.842105 | 0.231884 | 309 | 9 |
| dummy_prior | 0.001025 | 0.500000 | 0.000000 | 0.000000 | 0.000000 | 0 | 57 |

[Day 5 notebook](notebooks/05_imbalanced_learning_resampling.ipynb) · [Imbalance findings](docs/day5_imbalanced_learning.md).

![Training sampling prevalence](images/35_day5_sampling_prevalence.png)

![Validation average precision](images/39_day5_validation_average_precision.png)
<!-- /project7-day5 -->

<!-- project7-day6 -->
## Day 6 — Tree Ensembles and Machine Learning Model Comparison
- Reproduced six verified Day 4/5 pipelines and fitted three additional class-aware tree ensembles using 165,619 original training rows.
- Fixed Random Forest, Extra Trees and histogram gradient boosting; no scaling, manual resampling or tuning for new trees. Natural validation; independent test unopened.
- Highest validation AP 0.773218 (logistic_balanced_weight); highest new tree validation AP 0.769624 (random_forest_balanced). Provisional development comparisons only.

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

[Day 6 notebook](notebooks/06_machine_learning_models.ipynb) · [Model comparison findings](docs/day6_machine_learning_models.md).

![Validation precision recall comparison](images/46_day6_validation_precision_recall.png)

![Validation AP ranking](images/48_day6_validation_average_precision.png)
<!-- /project7-day6 -->

<!-- project7-day7 -->
## Day 7 — Temporal Tuning, Calibration and Threshold Lock
- Compared eight configurations over three expanding chronological folds; dedicated later train calibration holdback.
- Locked **hist_leaves_15** (sigmoid_logit), mean temporal fold AP 0.734602, full precision threshold 0.1695767562513482.
- Development validation AP 0.748623, precision 0.429907, recall 0.807018, F1 0.560976. Validation was used for score-method and threshold decisions; test is unopened.
- [Day 7 notebook](notebooks/07_hyperparameter_tuning.ipynb) · [Tuning findings](docs/day7_hyperparameter_tuning.md) · [Locked configuration](reports/152_day7_locked_configuration.json).

![Temporal grid AP](images/56_day7_tuning_mean_ap.png)

![Locked development precision recall](images/60_day7_locked_precision_recall.png)
<!-- /project7-day7 -->

<!-- project7-day8 -->
## Day 8 — Independent Final Test Evaluation
- Verified and evaluated the immutable Day 7 locked model **hist_leaves_15**, scoring method sigmoid_logit, threshold 0.1695767562513482; no refit or threshold change.
- Chronological independent test: 54,461 retained transactions (74 fraud). AP 0.725848, ROC-AUC 0.978935, precision 0.495575, recall 0.756757, F1 0.598930.
- Original model remains local. Historical educational benchmark only; no external deployment authorization or real-world payment decisions.

| Metric | Development validation | Independent test |
|---|---:|---:|
| Average Precision | 0.748623 | 0.725848 |
| Roc Auc | 0.971849 | 0.978935 |
| Precision | 0.429907 | 0.495575 |
| Recall | 0.807018 | 0.756757 |
| F1 | 0.560976 | 0.598930 |
| Accuracy | 0.998705 | 0.998623 |
| Balanced Accuracy | 0.902959 | 0.877854 |
| Brier Score | 0.000466 | 0.000614 |
| False Positive | 61 | 57 |
| False Negative | 11 | 18 |
| True Positive | 46 | 56 |
| True Negative | 55,465 | 54,330 |

[Day 8 notebook](notebooks/08_final_model_evaluation.ipynb) · [Independent evaluation](docs/day8_final_evaluation.md) · [Model card](docs/model_card.md).

![Independent test confusion matrix](images/65_day8_test_confusion_matrix.png)

![Independent test precision recall](images/66_day8_test_precision_recall.png)
<!-- /project7-day8 -->

<!-- DAY9:START -->
## Day 9 — Local Streamlit application

Five-page educational demo: Overview, Single Prediction, Batch Prediction, Model Performance and Model Card.

- Model: hist_leaves_15 (sigmoid_logit), locked threshold 0.169576756.
- Independent test AP: 0.725848; recall: 75.68%; precision: 49.56%.
- No post-test training, threshold changes or re-evaluation.
- Run locally: python -m streamlit run app/app.py --server.address 127.0.0.1 --server.port 8501
- Local model is intentionally ignored by Git. Cloud deployment and redistribution are not authorized.
- See [Day 9 application guide](docs/day9_application_guide.md), [model card](docs/model_card.md) and [deployment status](reports/200_day9_deployment_status.json).
<!-- DAY9:END -->
