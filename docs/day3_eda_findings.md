# Day 3 — Training-only EDA

## Data and scope
The historical anonymized dataset is attributed to Worldline and ULB ([source](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)). Training only: 165,619 records, 165,277 non-fraud and 342 fraud (0.2065%). The frozen cutoff is 120,396 elapsed seconds. All 29 predictors remain unchanged. Validation and independent test records were not loaded; the test remains reserved until Day 8.

## Findings
- Non-fraud-to-fraud ratio: 483.27:1. Always-non-fraud training accuracy is 99.7935%, but fraud recall is zero.
- Constant-score training AP reference: 0.002065. This is not a model evaluation.
- Amount distribution and time coverage were examined using aggregate summaries. Class-specific band cells require at least 10 records of each class; this is not formal privacy protection.
- Largest absolute rank-biserial association: V14. Correlation and rank statistics are descriptive; no predictors were removed. 0 predictor pairs met the absolute 0.8 correlation audit threshold.
- IQR flags were descriptive; no records removed, no transforms fit, no resampling, no thresholds tuned and no model trained.

## Limitations
The source is historical, class imbalance is severe, anonymized PCA provenance is not fully documented, repeated-vector removal may remove genuine observations, and distributions may shift. These statistics cannot establish causality or operational reliability. Before publishing artifacts, review the original terms and disclosure risk.

## Handoff
Day 4: train-only fitted preprocessing and arithmetic/ML baselines under the frozen feature and evaluation plan. Use average precision as primary; report precision, recall and other declared metrics. No test access until Day 8.
