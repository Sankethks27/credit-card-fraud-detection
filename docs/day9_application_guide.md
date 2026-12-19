# Day 9 — Local Streamlit application

The app uses the original hist_leaves_15 model, score method sigmoid_logit
and locked threshold 0.169576756251. It has five pages: Overview,
Single Prediction, Batch Prediction, Model Performance and Model Card.

## Run locally

Activate the original project virtual environment. Install Streamlit with
python -m pip install -c requirements.txt streamlit, using the recorded app
dependencies in app/requirements.txt for subsequent reproducibility.
Run python -m streamlit run app/app.py --server.address 127.0.0.1 --server.port 8501
from the repository root. Open http://127.0.0.1:8501/.

The local locked artifact is intentionally excluded from Git. A fresh public
clone cannot score without the authorized original artifact and compatible runtime.
Never load an untrusted joblib file. Verify all five pages, the synthetic single
prediction, synthetic batch prediction and downloads. Stop Streamlit, then run
python scripts/record_local_verification.py. Type YES only after actually completing
those checks.

## Historical independent test (Day 8)

| Metric | Result |
|---|---:|
| Average precision | 0.725848 |
| ROC AUC | 0.978935 |
| Precision | 0.495575 |
| Recall | 0.756757 |
| F1 | 0.598930 |
| Brier score | 0.00061351 |
| True negatives | 54,330 |
| False positives | 57 |
| False negatives | 18 |
| True positives | 56 |

Illustrative recall target: 80%.
Historical independent test recall met that target: False.
The model and threshold remain unchanged.

## Privacy and scope

Use only fabricated or appropriately authorized non-sensitive numerical examples.
The CSV schema contains V1 through V28 followed by Amount, exactly in that order.
No names, account IDs, time, target labels, raw transaction records or other extra
fields are accepted. Scored results contain only row order, score, class and flag.
No input or output files are automatically written by the app. The historical
dataset is not opened by the app or this notebook. This is not a reliable system
for operational fraud decisions. See docs/model_card.md and docs/dataset_attribution.md.

## Release decision

Local only. External hosting, public model redistribution and privacy/terms review
are unapproved. Do not deploy to Streamlit Community Cloud, force-add ignored
files, or create a restricted external bundle until specifically authorized.
