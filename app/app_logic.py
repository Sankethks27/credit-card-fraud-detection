"""Local educational scoring; no dataset access, training or input logging."""
import csv
import hashlib
import importlib.util
import importlib.metadata as im
import io
import json
import math
from pathlib import Path
import platform
import numpy as np
import pandas as pd

FEATURES = [f"V{i}" for i in range(1, 29)] + ["Amount"]
MAX_ROWS = 1000
MAX_BYTES = 262144
MODEL = "models/final/day7_locked_fraud_model.joblib"
SOURCE = "src/fraud_inference.py"
LOCK = "reports/152_day7_locked_configuration.json"
SUMMARY = "reports/178_day8_summary.json"
ASSET = "app/assets/dashboard.json"
OUTPUT_COLUMNS = ["row_number", "model_score", "class_prediction", "model_flag"]

def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def load_context(root):
    root = Path(root)
    asset = read_json(root / ASSET)
    lock = read_json(root / LOCK)
    day8 = read_json(root / SUMMARY)
    require(asset["release_route"] == "local", "Only local release is allowed")
    require(asset["day8_sha256"] == sha(root / SUMMARY), "Day 8 summary has changed")
    require(asset["lock_sha256"] == sha(root / LOCK) == day8["model"]["lock_sha256"], "Lock mismatch")
    require(asset["features"] == lock["model_features"] == FEATURES, "Feature mismatch")
    require(asset["candidate"] == lock["candidate"] == day8["model"]["candidate"], "Candidate mismatch")
    require(asset["score_method"] == lock["score_method"] == day8["model"]["score_method"], "Scoring method mismatch")
    require(asset["threshold"] == lock["threshold"] == day8["model"]["locked_threshold"], "Threshold mismatch")
    require(asset["test_metrics"] == day8["evaluation"]["independent_test_metrics"], "Historical metrics mismatch")
    require(asset["validation_metrics"] == day8["evaluation"]["development_validation_metrics"], "Validation metrics mismatch")
    require(lock["artifact"]["file"] == MODEL and lock["inference_source"]["file"] == SOURCE, "Unexpected artifact path")
    require(asset["model_sha256"] == lock["artifact"]["sha256"] == sha(root / MODEL), "Model checksum mismatch")
    require(asset["source_sha256"] == lock["inference_source"]["sha256"] == sha(root / SOURCE), "Inference source checksum mismatch")
    require(platform.python_version() == asset["python_version"], "Use the original Python environment")
    for package, version in asset["package_versions"].items():
        require(im.version(package) == version, f"Incompatible installed version: {package}")
    return asset

def load_engine(root):
    root = Path(root)
    asset = load_context(root)
    # Load only the local source and artifact after the exact digests match.
    spec = importlib.util.spec_from_file_location("day9_verified_inference", root / SOURCE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    bundle = module.load_locked_bundle(root / MODEL, asset["model_sha256"])
    require(list(bundle["model_features"]) == FEATURES, "Bundle feature mismatch")
    require(float(bundle["threshold"]) == asset["threshold"], "Bundle threshold mismatch")
    require(bundle["calibration_method"] == asset["score_method"], "Bundle calibration mismatch")
    return asset, module, bundle

def synthetic_frame():
    # Entirely fabricated examples; no relationship to real fraud labels.
    return pd.DataFrame([[0.0]*28+[25.0], [0.2 if i%2==0 else -0.2 for i in range(28)]+[50.0]], columns=FEATURES)

def validate_frame(frame):
    require(isinstance(frame, pd.DataFrame) and list(frame.columns) == FEATURES, "Expected exactly V1–V28, Amount in that order")
    require(1 <= len(frame) <= MAX_ROWS, "Expected 1–1000 rows")
    require(all(pd.api.types.is_numeric_dtype(frame[c]) and not pd.api.types.is_bool_dtype(frame[c]) and not pd.api.types.is_complex_dtype(frame[c]) for c in FEATURES), "All features must be real numeric values")
    values = frame.to_numpy(dtype=float)
    require(np.isfinite(values).all(), "All values must be finite")
    require((frame["Amount"] >= 0).all(), "Amount must be nonnegative")
    return frame.astype(float)

def parse_csv(raw):
    require(isinstance(raw, bytes) and 0 < len(raw) <= MAX_BYTES, "CSV must be at most 256 KiB and nonempty")
    try:
        rows = list(csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True))
        require(bool(rows) and rows[0] == FEATURES, "CSV must contain exactly V1–V28, Amount in order")
        require(1 <= len(rows)-1 <= MAX_ROWS, "Expected 1–1000 rows")
        require(all(len(row) == len(FEATURES) for row in rows[1:]), "Every row must have exactly 29 fields")
        values = [[float(cell) for cell in row] for row in rows[1:]]
    except (UnicodeError, csv.Error, ValueError, OverflowError) as exc:
        raise ValueError("Invalid CSV: check UTF-8, schema, row lengths and numeric values") from exc
    return validate_frame(pd.DataFrame(values, columns=FEATURES))

def score_frame(engine, frame):
    asset, module, bundle = engine
    frame = validate_frame(frame)
    scores = np.asarray(module.predict_scores(bundle, frame), dtype=float)
    require(scores.shape == (len(frame),) and np.isfinite(scores).all() and ((scores>=0)&(scores<=1)).all(), "Invalid scores")
    classes = (scores >= asset["threshold"]).astype(int)
    return pd.DataFrame({"row_number": np.arange(1, len(frame)+1), "model_score": scores, "class_prediction": classes, "model_flag": np.where(classes == 1, "Flagged by model", "Not flagged by model")})

def output_csv(result):
    require(list(result.columns) == OUTPUT_COLUMNS, "Unexpected output schema")
    return result.to_csv(index=False).encode("utf-8")
