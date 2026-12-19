# Model Card — Credit Card Fraud Detection

## Model details
- Version: 1.0.0 (educational locked benchmark).
- Candidate: hist_leaves_15 (hist_gradient_boosting).
- Hyperparameters: {"class_weight": "balanced", "early_stopping": false, "l2_regularization": 1.0, "learning_rate": 0.08, "max_iter": 40, "max_leaf_nodes": 15, "min_samples_leaf": 30, "random_state": 42}.
- Positive class: 1; target Class. Exact threshold: 0.1695767562513482; rule score >= threshold.
- Scoring: sigmoid_logit. Base fitted on 132,495 early development records, calibration fitted on 33,124 later training records. Candidate selected using three expanding chronological folds. Scoring method and threshold chosen only on original external development validation. No post-test refitting.
- Provenance: [committed lock](../reports/152_day7_locked_configuration.json); [strict inference module](../src/fraud_inference.py). Local-only bundle: models/final/day7_locked_fraud_model.joblib. Evaluation time: 2026-12-19T07:33:35.421950+00:00.

## Intended use
Education, portfolio demonstration, historical anonymized fraud ranking and discussion of class imbalance. Output: positive-class score and illustrative binary prediction for model-ready numeric data with the exact 29 ordered predictors (V1–V28, Amount); Time, source_row_id, partition and Class are excluded from inputs.

## Out-of-scope use
Live payment approval/denial, blocking transactions, financial advice, underwriting, AML decisions, claims of actual fraud losses prevented, or decisions affecting individuals. Untransformed payment features cannot be mapped to unknown PCA inputs.

## Data and evaluation
Worldline/ULB historical [Credit Card Fraud Detection dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud). Two-day anonymized historical sample; chronological frozen split and predeclared repeated-vector exclusion. Development validation 55,583 rows; independent test 54,461 rows including 74 fraud. Test fingerprint verified before one scoring pass. No test-driven choices. The test evaluation concerns the retained benchmark only.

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

## Threshold and calibration
The full-precision threshold was selected in Day 7 on validation, maximizing precision subject to illustrative recall >= 80%. Test recall 75.6757% did not meet that illustrative target. No threshold adjustment was made. Calibration is a diagnostic on limited historical data; the score is not guaranteed to be a current fraud probability.

## Limitations and risk
- Severe class imbalance, rare labeled fraud and possible temporal dependence; the illustrative uncertainty intervals do not adjust for dependence or shift.
- Limited historical coverage, unknown transformation/PCA provenance, potential concept/prevalence shift, and duplicate-policy impact.
- No raw identities or semantic PCA explanations; feature associations from training EDA are descriptive, not causal. No individual feature attributions or fairness guarantees.
- No protected-attribute group validation, external-market or prospective evaluation, human workflow or operational cost verification. False positives and missed fraud both matter.
- Keep transaction data, row-level information and learned model local. Review original dataset terms, artifact privacy and external deployment permission before sharing.
- No post-test refit or retuning. Future research requires a new independent evaluation dataset and new version.

## Maintenance
For a local educational app, verify exact model/source checksums and reject out-of-contract inputs. Monitor drift only with appropriately authorized new data and independent validation. Current model is not production-ready. See [independent test report](day8_final_evaluation.md) and [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993).
