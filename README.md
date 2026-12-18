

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
