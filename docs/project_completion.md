# Project completion — Credit Card Fraud Detection

Project version 1.0.0; educational project release. Prior stages:

| Day | Stage | Validation |
|---:|---|---|
| 1 | Project Setup and Data Understanding | 60/60 passed |
| 2 | Data Cleaning and Chronological Splitting | 143/143 passed |
| 3 | Training-only Exploratory Data Analysis | 251/251 passed |
| 4 | Feature Preprocessing and Baseline Classification | 408/408 passed |
| 5 | Imbalanced Learning and Training-only Resampling | 644/644 passed |
| 6 | Tree Ensembles and Machine Learning Model Comparison | 824/824 passed |
| 7 | Temporal Hyperparameter Tuning, Calibration Assessment and Threshold Locking | 854/854 passed |
| 8 | Independent Final Test Evaluation and Model Card | 337/337 passed |
| 9 | Local Streamlit application and deployment readiness | 172/172 passed |

Total prior validation checks: 3,693. Day 10 performs final aggregate integrity and documentation audits, not a new model evaluation. The result of today's checks is in reports/222_day10_summary.json.

## Model
Candidate hist_leaves_15; score method sigmoid_logit; threshold 0.1695767562513482; 29 input predictors.

## Results
The frozen hist_leaves_15 classifier used sigmoid_logit scores and a locked threshold of 0.1695767562513482. On 54,461 independent historical observations, average precision was 0.725848, ROC AUC 0.978935, precision 49.56% and recall 75.68%. It detected 56 of 74 fraud labels, missed 18, and generated 57 false alerts. The illustrative validation recall target of 80% was not met on the independent test. No test-driven changes were made.

## Release status
Local deployment verified by the author on Day 9; no cloud approval, deployment or model redistribution. Git publication and optional source-only tag are final manual steps after the notebook executes.
