"""Deterministic chronological partition and repeated-vector policy."""
import numpy as np
import pandas as pd
SOURCE_COLUMNS=["Time",*[f"V{i}" for i in range(1,29)],"Amount","Class"]
MODEL_FEATURES=[f"V{i}" for i in range(1,29)]+["Amount"]
METADATA=["source_row_id","Time","partition"]
PARTITIONS=("train","validation","test")
PROCESSED_COLUMNS=["source_row_id",*SOURCE_COLUMNS,"partition"]

def raw_time_cutoffs(raw,ratios=(0.60,0.20,0.20)):
    """Raw timestamps only; ties go to the later partition."""
    if list(ratios)!=[0.60,0.20,0.20]:raise ValueError("Day 1 locked ratios differ")
    t=np.sort(raw.Time.to_numpy(dtype=np.float64))
    if not len(t) or not np.isfinite(t).all() or (t<0).any():raise ValueError("Invalid elapsed time")
    pos=[int(np.floor(len(t)*.60)),int(np.floor(len(t)*.80))]
    a,b=map(float,t[pos])
    if not t[0]<a<b<=t[-1]:raise ValueError("Invalid cutoffs; never move boundaries based on labels")
    return {"train_end_exclusive":a,"validation_end_exclusive":b,"raw_sorted_positions_zero_based":pos,
            "tie_policy":"boundary timestamp belongs to later partition","ratios":list(ratios)}

def partition_labels(times,cut):
    return np.where(times<cut["train_end_exclusive"],"train",np.where(times<cut["validation_end_exclusive"],"validation","test"))

def prepare_transactions(raw,cut):
    """Earliest per exact proposed serving vector, independent of Class."""
    if list(raw.columns)!=SOURCE_COLUMNS:raise ValueError("Source schema differs")
    if not raw.notna().all().all() or not np.isfinite(raw.to_numpy(dtype=np.float64)).all():raise ValueError("Non-finite values; audit first")
    if not raw.Class.isin([0,1]).all() or (raw.Time<0).any() or (raw.Amount<0).any():raise ValueError("Invalid source")
    ordered=raw.copy()
    ordered.insert(0,"source_row_id",np.arange(len(raw),dtype=np.int64))
    ordered=ordered.astype({**{c:"float64" for c in SOURCE_COLUMNS if c!="Class"},"Class":"int8"})
    ordered["partition"]=partition_labels(ordered.Time.to_numpy(),cut)
    ordered=ordered.sort_values(["Time","source_row_id"],kind="stable").reset_index(drop=True)
    repeat=ordered.duplicated(subset=MODEL_FEATURES,keep="first")
    audit=ordered[["source_row_id","Time","partition"]].copy()
    audit["retained"]=~repeat
    audit["decision"]=np.where(repeat,"repeated_serving_vector","retained_earliest")
    cleaned=ordered.loc[~repeat,PROCESSED_COLUMNS].reset_index(drop=True)
    return cleaned,audit,cleaned[["source_row_id","Time","partition"]].copy()
