# Strict scoring helpers for the frozen educational fraud classifier.
from pathlib import Path
import hashlib
import joblib
import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

def sha256_file(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def load_locked_bundle(path, expected_sha256):
    # Only deserialize your own trusted artifact after checking the committed digest.
    if sha256_file(path) != expected_sha256:
        raise ValueError("Locked artifact checksum mismatch")
    bundle = joblib.load(path)
    if bundle.get("schema_version") != "1.0" or bundle.get("positive_class") != 1:
        raise ValueError("Unsupported locked artifact")
    return bundle

def predict_scores(bundle, X):
    features = list(bundle["model_features"])
    if not isinstance(X, pd.DataFrame) or list(X.columns) != features:
        raise ValueError("Input requires exactly the 29 ordered model features")
    if not all(pd.api.types.is_numeric_dtype(X[c]) for c in features):
        raise ValueError("All features must be numeric")
    arr = X.to_numpy(dtype=float)
    if not np.isfinite(arr).all() or (X["Amount"] < 0).any():
        raise ValueError("Features must be finite and Amount must be nonnegative")
    base = bundle["base_model"]
    if list(base.feature_names_in_) != features or list(base.classes_) != [0,1]:
        raise ValueError("Base model feature/class contract mismatch")
    with threadpool_limits(limits=2):
        score = base.predict_proba(X)[:,1]
        if bundle["calibration_method"] == "sigmoid_logit":
            eps = float(bundle["epsilon"])
            p = np.clip(score, eps, 1-eps)
            logit = (np.log(p)-np.log1p(-p)).reshape(-1,1)
            cal = bundle["calibrator"]
            if list(cal.classes_) != [0,1] or cal.n_features_in_ != 1:
                raise ValueError("Calibrator contract mismatch")
            score = cal.predict_proba(logit)[:,1]
        elif bundle["calibration_method"] != "raw":
            raise ValueError("Unsupported scoring method")
    if score.shape != (len(X),) or not np.isfinite(score).all() or (score<0).any() or (score>1).any():
        raise ValueError("Invalid model scores")
    return score

def predict_classes(bundle, X):
    threshold=float(bundle["threshold"])
    if not 0 <= threshold <= 1:
        raise ValueError("Invalid locked threshold")
    return (predict_scores(bundle, X) >= threshold).astype(int)
