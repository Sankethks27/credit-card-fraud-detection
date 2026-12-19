# Credit Card Fraud Detection

End-to-end educational machine learning project for highly imbalanced historical transactions. Uses a frozen chronological split, model comparison, calibration, a locked fraud-score threshold, independent evaluation and a local Streamlit demonstration.

**Version 1.0.0 | Local demo | Educational benchmark**

## Objective
Compare classifiers for ranking rare fraud labels and understand the tradeoff between precision, recall and false alerts. This is not a live financial decision, payment blocking or fraud prevention system.

## Dataset
Worldline and Machine Learning Group, Université Libre de Bruxelles (ULB): [Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud).

The historical benchmark contains 284,807 source records, including 492 fraud labels (0.1727%). Removing 9,144 additional identical serving vectors under the documented label-independent earliest-record rule retained 275,663 observations. Chronological partitions contain 165,619 training, 55,583 validation and 54,461 independent test records. Time supported chronology but was excluded from the serving feature vector (V1–V28, Amount).

See [data dictionary](docs/data_dictionary.md) and [dataset attribution](docs/dataset_attribution.md). Dataset and model artifact are kept local.

## Methodology
1. Data audit, label-independent repeated-serving-vector exclusion and frozen chronological partitions.
2. Training-only exploratory analysis and leakage-aware baseline models.
3. Class weights and train-only random resampling.
4. Logistic and tree-ensemble comparison.
5. Chronological hyperparameter selection, calibration holdback and locked threshold.
6. One independent test evaluation and model card.
7. Strict single/batch input validation and local Streamlit demonstration.
8. Final reproducibility and publication audit.

## Final model
- Candidate: **hist_leaves_15** (histogram gradient boosting)
- Score method: **sigmoid_logit**
- Exact locked threshold: **0.1695767562513482**
- Input: V1–V28 and Amount (29 features)
- Rule: score >= locked threshold; positive class = fraud label.

The original Day 6 reference is retained in the report genealogy. The tuned model was selected under the pre-test protocol, not by comparing independent test scores of candidate models.

## Recorded results
| Metric | Development validation | Independent test |
|---|---:|---:|
| Average Precision | 0.748623 | 0.725848 |
| Roc Auc | 0.971849 | 0.978935 |
| Brier Score | 0.000466 | 0.000614 |
| Accuracy | 0.998705 | 0.998623 |
| Balanced Accuracy | 0.902959 | 0.877854 |
| Precision | 0.429907 | 0.495575 |
| Recall | 0.807018 | 0.756757 |
| F1 | 0.560976 | 0.598930 |
| Specificity | 0.998901 | 0.998952 |
| Mcc | Not recorded | 0.611768 |

| Actual / predicted | Non-fraud | Fraud |
|---|---:|---:|
| Non-fraud | 54,330 | 57 |
| Fraud | 18 | 56 |

The frozen hist_leaves_15 classifier used sigmoid_logit scores and a locked threshold of 0.1695767562513482. On 54,461 independent historical observations, average precision was 0.725848, ROC AUC 0.978935, precision 49.56% and recall 75.68%. It detected 56 of 74 fraud labels, missed 18, and generated 57 false alerts. The illustrative validation recall target of 80% was not met on the independent test. No test-driven changes were made.

![Final model performance](images/75_day10_final_performance.png)

![Historical alert outcomes](images/76_day10_alert_outcomes.png)

## Streamlit application
Five pages: Overview, Single Prediction, Batch Prediction, Model Performance, Model Card.

Day 9 recorded seven automated UI scenarios and author-attested local browser verification. The original private artifact and exact compatible dependencies are required. Use fabricated examples only.

From the project virtual environment and repository root:

    python -m pip install -r app/requirements.txt
    python -m streamlit run app/app.py --server.address 127.0.0.1 --server.port 8501

Open http://127.0.0.1:8501/ on your computer. This is not a public website and will not work for a remote visitor; external hosting and model redistribution are not authorized.

## Repository contents
- notebooks/ — ten sequential learning notebooks
- src/ — preprocessing and frozen inference utilities
- reports/ — aggregate audits, modeling and evaluation evidence
- images/ — aggregate visualizations
- app/ — local demo and pinned app dependencies
- docs/ — methodology, model card, limitations and reproducibility
- data/ and models/ — intentionally ignored local artifacts

## Documentation
- [Executive summary](docs/executive_summary.md)
- [Model card](docs/model_card.md)
- [Reproducibility](docs/reproducibility.md)
- [Application guide](docs/day9_application_guide.md)
- [Completion report](docs/project_completion.md)
- [Release notes](docs/release_notes.md)
- [Day 1–9 original README archive](docs/day9_readme_archive.md)
- [Final metrics CSV](reports/207_day10_final_model_performance.csv)
- [Final validation summary](reports/222_day10_summary.json)

## Limitations
- **Historical anonymized benchmark:** No prospective or external-market validation
- **Class imbalance:** Accuracy alone obscures fraud misses; use AP, precision and recall
- **Recall target:** Independent recall 75.68%; illustrative validation target 80%; met: False
- **Duplicate-vector exclusion:** Can exclude genuine repeated transactions; original policy and class impact documented
- **PCA predictors:** Opaque transformations limit interpretability; real serving feature availability not established
- **Alert burden:** 57 false alerts and 18 missed fraud cases on the historical test
- **Operational readiness:** No regulatory, fairness, latency or live monitoring validation
- **Release authorization:** Local-only; no public model redistribution or external hosting permission established

## Author
Sanketh — [GitHub portfolio](https://github.com/Sankethks27)

Dataset credited to its original providers. No redistribution of the dataset or model is assumed. A public clone is a source and documentation portfolio, not a self-contained deployed fraud system.
