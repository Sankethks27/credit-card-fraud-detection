# Day 8 — Independent Final Test Evaluation

## Frozen evaluation protocol
Committed Day 7 model **hist_leaves_15**, score method **sigmoid_logit**, exact threshold **0.1695767562513482**. Verified the model, inference source, lock and independent test source fingerprint. Evaluated the untouched chronological retained test partition once on 2026-12-19T07:33:35.421950+00:00. No model fitting, new calibration, resampling, alternative thresholds or post-test change. Train and external validation records were not opened today. Dataset: historical Worldline/ULB [Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud).

## Independent results
54,461 test transactions, 74 fraud labels (0.1359%). Constant-score AP reference: 0.001359 (arithmetic, no model fitted).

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

The model detected 56 labeled fraud transactions and missed 18; it flagged 57 non-fraud transactions. Test recall 75.6757% did not meet the illustrative 80% validation-design target. This is reported unchanged, not used to tune the model.

## Interpretation
AP and ROC-AUC use continuous locked scores; classification counts use the single locked threshold. Brier score and coarse calibration bins diagnose scoring behavior but do not certify calibrated future probabilities. Wilson intervals are illustrative under independence, not temporally adjusted. Validation was used for score-method and threshold selection; test results describe only this retained historical later period. Anonymized feature semantics, duplicate-vector removal, unknown PCA provenance, rare positives and temporal drift limit inference. No prospective validation, causal attribution, demographic fairness assessment or operational-loss validation.

## Day 9
Use the verified original private model and inference source for a local educational Streamlit demonstration. Do not rescore test or refit. External deployment, redistribution, licensing and privacy review remain unresolved.
