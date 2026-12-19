# Executive Summary — Credit Card Fraud Detection

## Objective
Explore imbalanced classification and the tradeoff between fraud detection and false alerts using a historical anonymized benchmark. Educational, not operational payment decisions.

## Data and methodology
The historical benchmark contains 284,807 source records, including 492 fraud labels (0.1727%). Removing 9,144 additional identical serving vectors under the documented label-independent earliest-record rule retained 275,663 observations. Chronological partitions contain 165,619 training, 55,583 validation and 54,461 independent test records. Time supported chronology but was excluded from the serving feature vector (V1–V28, Amount).

Compared logistic baselines, class weights, train-only random resampling, tree ensembles and chronologically tuned histogram gradient boosting. The final configuration was locked before independent evaluation; sigmoid calibration used a holdback inside training. The original development reference with AP 0.773218 remains documented; the selected tuned model is not claimed to outperform every earlier model.

## Final evaluation
The frozen hist_leaves_15 classifier used sigmoid_logit scores and a locked threshold of 0.1695767562513482. On 54,461 independent historical observations, average precision was 0.725848, ROC AUC 0.978935, precision 49.56% and recall 75.68%. It detected 56 of 74 fraud labels, missed 18, and generated 57 false alerts. The illustrative validation recall target of 80% was not met on the independent test. No test-driven changes were made.

| Actual / predicted | Non-fraud | Fraud |
|---|---:|---:|
| Non-fraud | 54,330 | 57 |
| Fraud | 18 | 56 |

The test generated 113 alerts (0.2075% of rows). These are historical classification outcomes, not cost savings or potential real-time financial benefits. The dataset distribution and label availability are not representative guarantees.

## Demonstration
Five Streamlit pages and seven automated UI scenarios passed on Day 9. The author attested to local manual verification. Local URL: http://127.0.0.1:8501/ (requires original model and environment; not a public website).

## Limitations
- **Historical anonymized benchmark:** No prospective or external-market validation
- **Class imbalance:** Accuracy alone obscures fraud misses; use AP, precision and recall
- **Recall target:** Independent recall 75.68%; illustrative validation target 80%; met: False
- **Duplicate-vector exclusion:** Can exclude genuine repeated transactions; original policy and class impact documented
- **PCA predictors:** Opaque transformations limit interpretability; real serving feature availability not established
- **Alert burden:** 57 false alerts and 18 missed fraud cases on the historical test
- **Operational readiness:** No regulatory, fairness, latency or live monitoring validation
- **Release authorization:** Local-only; no public model redistribution or external hosting permission established

Source: [dataset attribution](dataset_attribution.md), [model card](model_card.md), [Day 8 evaluation](../reports/178_day8_summary.json), [Day 9 deployment](../reports/200_day9_deployment_status.json).
