"""Local-only educational demonstration. Never upload actual financial records."""
from pathlib import Path
import sys
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app"))
from app_logic import FEATURES, load_engine, synthetic_frame, parse_csv, score_frame, output_csv

st.set_page_config(page_title="Credit Card Fraud Detection", page_icon="🔍", layout="wide")
st.title("Credit Card Fraud Detection")
st.caption("Historical machine learning benchmark · local educational demonstration")
st.warning("Use fabricated or authorized non-sensitive examples only. Not a live fraud prevention, payment approval or financial decision system.")
pages = ["Overview", "Single Prediction", "Batch Prediction", "Model Performance", "Model Card"]
page = st.sidebar.radio("Navigation", pages)
st.sidebar.info("Local only • threshold locked • no training")
try:
    engine = load_engine(ROOT)
    meta = engine[0]
except Exception:
    st.error("The verified local model or environment is unavailable. Check Day 9 setup and the original locked artifact. No predictions are available.")
    st.stop()

test = meta["test_metrics"]
st.sidebar.write("Model:", meta["candidate"])
st.sidebar.write("Score method:", meta["score_method"])
st.sidebar.write("Locked threshold:", f'{meta["threshold"]:.9f}')
st.header(page)

def prediction_display(result):
    row = result.iloc[0]
    a, b = st.columns(2)
    a.metric("Model score", f'{row.model_score:.6f}')
    b.metric("Model classification", str(row.model_flag))
    st.caption("A score is not a guarantee or a decision about a real transaction. A non-flag does not establish that a transaction is safe.")

if page == "Overview":
    st.markdown("This application uses the frozen Day 7 classifier and the independent Day 8 evaluation. It never retrains or changes the decision threshold.")
    a, b, c, d = st.columns(4)
    a.metric("Test average precision", f'{test["average_precision"]:.4f}')
    b.metric("Test ROC AUC", f'{test["roc_auc"]:.4f}')
    c.metric("Test recall", f'{test["recall"]:.2%}')
    d.metric("Test precision", f'{test["precision"]:.2%}')
    st.subheader("Independent test outcomes")
    st.dataframe(pd.DataFrame({"Outcome": ["True negatives", "False positives", "False negatives", "True positives"], "Count": [test["true_negative"], test["false_positive"], test["false_negative"], test["true_positive"]]}), hide_index=True, width="stretch")
    st.write(f'Evaluated transactions: {test["rows"]:,}. Positive class means historical fraud label.')
    st.caption("Precision and recall are historical test metrics. Future results may differ.")
elif page == "Single Prediction":
    st.write("Enter 28 PCA-transformed numeric features and Amount. Default values are synthetic and not a real transaction. Time, Class, card number and identifiers are not accepted.")
    with st.form("single"):
        cols = st.columns(4)
        values = {}
        for i, feature in enumerate(FEATURES[:-1]):
            values[feature] = cols[i%4].number_input(feature, value=0.0, format="%.6f")
        values["Amount"] = st.number_input("Amount", min_value=0.0, value=25.0, format="%.2f")
        submitted = st.form_submit_button("Score example")
    if submitted:
        try:
            prediction_display(score_frame(engine, pd.DataFrame([values], columns=FEATURES)))
        except (ValueError, OverflowError):
            st.error("Input rejected. Use finite numeric values and a nonnegative Amount.")
elif page == "Batch Prediction":
    st.write("Use exactly the 29 ordered columns. UTF-8 CSV only; maximum 1,000 rows and 256 KiB. No card numbers, names, account IDs, timestamps or labels.")
    examples = synthetic_frame()
    st.download_button("Download synthetic CSV template", examples.to_csv(index=False).encode("utf-8"), "synthetic_fraud_examples.csv", "text/csv")
    upload = st.file_uploader("Optional synthetic CSV", type=["csv"])
    result = None
    if st.button("Score synthetic examples"):
        result = score_frame(engine, examples)
    if st.button("Score uploaded CSV", disabled=upload is None):
        try:
            result = score_frame(engine, parse_csv(upload.getvalue()))
        except (ValueError, OverflowError):
            st.error("CSV rejected: check header, numeric values, size, row count and Amount.")
    if result is not None:
        st.metric("Rows scored", len(result))
        st.dataframe(result, hide_index=True, width="stretch")
        st.download_button("Download model outputs", output_csv(result), "synthetic_model_outputs.csv", "text/csv")
        st.caption("Input feature values are not included in the output. Nothing is automatically saved to disk.")
elif page == "Model Performance":
    st.write("These are the already-recorded aggregate metrics, not a new evaluation.")
    metrics = ["average_precision", "roc_auc", "brier_score", "accuracy", "balanced_accuracy", "precision", "recall", "f1", "specificity", "mcc"]
    comparison = pd.DataFrame({"Metric": metrics, "Development validation": [meta["validation_metrics"].get(m, None) for m in metrics], "Independent test": [test[m] for m in metrics]})
    st.dataframe(comparison, hide_index=True, width="stretch")
    st.caption("Blank metric values were not recorded in the original evaluation.")
    st.bar_chart(comparison[comparison.Metric.isin(["average_precision", "roc_auc", "precision", "recall", "f1"])].set_index("Metric"))
    st.subheader("Confusion matrix")
    matrix = pd.DataFrame([[test["true_negative"],test["false_positive"]],[test["false_negative"],test["true_positive"]]], index=["Actual nonfraud","Actual fraud"], columns=["Predicted 0","Predicted 1"])
    st.dataframe(matrix, width="stretch")
    target = meta["illustrative_recall_target"]
    if test["recall"] < target:
        st.warning(f'Test recall {test["recall"]:.2%} did not meet the illustrative validation target {target:.0%}. The threshold remains unchanged.')
    else:
        st.info("The historical test recall met the illustrative validation target; this is not a guarantee.")
    st.caption("Class imbalance makes accuracy alone misleading. AP, alert errors, and recall/precision are important.")
else:
    st.markdown("**Intended use:** educational demonstration of a historical anonymized benchmark.\n\n**Not intended for:** live fraud decisions, payment approvals, automated blocking or customer risk judgments.")
    st.markdown("**Limitations:** historical data, rare positives, potential distribution shift, opaque PCA features, no external prospective validation, false alerts and missed fraud. No operational fairness or regulatory validation.")
    st.write("Application route: local. External hosting and model redistribution have not been authorized.")
    st.markdown((ROOT / "docs/model_card.md").read_text(encoding="utf-8-sig"))
    st.download_button("Download model card", (ROOT / "docs/model_card.md").read_bytes(), "model_card.md", "text/markdown")
