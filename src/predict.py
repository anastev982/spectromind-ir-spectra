# src/predict.py
from __future__ import annotations
import argparse, json
from pathlib import Path
import numpy as np, pandas as pd, joblib

def pick(cols, opts):
    for c in opts:
        if c in cols: return c

def build_peak_features(df: pd.DataFrame, top_n: int) -> pd.DataFrame:
    # column sniffing
    cols = set(df.columns)
    fid = pick(cols, ["file_id","filename","file","name"])
    wn  = pick(cols, ["wavenumber","wn","x","x_cm-1","x_cm1"])
    I   = pick(cols, ["intensity","abs_smooth","absorbance","y","height","amp","value"])
    assert fid and wn and I, f"Need id/wavenumber/intensity; got {sorted(df.columns)}"

    # normalize names
    df = df.rename(columns={fid:"file_id", wn:"wavenumber", I:"intensity"}).copy()

    # ALWAYS recompute rank by intensity per file (makes (file_id, rank) unique)
    df = df[["file_id","wavenumber","intensity"]].copy()
    df["intensity"] = pd.to_numeric(df["intensity"], errors="coerce").fillna(0.0)

    df = df.sort_values(["file_id","intensity"], ascending=[True, False]).copy()
    df["rank"] = df.groupby("file_id").cumcount() + 1

    # keep top-N per file and ensure uniqueness
    df = df[df["rank"] <= top_n]
    df = df.drop_duplicates(subset=["file_id","rank"], keep="first")

    # wide features
    wn_wide = df.pivot(index="file_id", columns="rank", values="wavenumber")
    I_wide  = df.pivot(index="file_id", columns="rank", values="intensity")
    wn_wide.columns = [f"wn_{int(r)}" for r in wn_wide.columns]
    I_wide.columns  = [f"I_{int(r)}"  for r in I_wide.columns]
    return wn_wide.join(I_wide, how="outer").reset_index()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--peaks", required=True, help="CSV with file_id,wavenumber,intensity[,rank]")
    ap.add_argument("--model", required=True, help="joblib classifier")
    ap.add_argument("--scaler", required=True, help="joblib scaler")
    ap.add_argument("--features", required=True, help="JSON with {'feature_cols': [...]} or list")
    ap.add_argument("--out", default="outputs/predictions.csv")
    ap.add_argument("--top-n", type=int, default=5)
    args = ap.parse_args()

    peaks = pd.read_csv(args.peaks)
    Xp = build_peak_features(peaks, args.top_n)

    # load artifacts
    clf = joblib.load(args.model)
    scaler = joblib.load(args.scaler)
    feats_json = json.load(open(args.features))
    feature_cols = feats_json["feature_cols"] if isinstance(feats_json, dict) else feats_json

    # align columns
    Xf = pd.DataFrame(0.0, index=Xp.index, columns=feature_cols)
    for c in feature_cols:
        if c in Xp.columns:
            Xf[c] = Xp[c].astype(float).fillna(0.0)

    Xs = scaler.transform(Xf.to_numpy(dtype=np.float32))
    pred = clf.predict(Xs)
    conf = clf.predict_proba(Xs).max(axis=1) if hasattr(clf,"predict_proba") else None

    out = Xp[["file_id"]].copy()
    out["cluster_pred"] = pred
    if conf is not None:
        out["confidence"] = conf
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(args.out, index=False)
    print(f"Saved {args.out}  rows={len(out)}")

if __name__ == "__main__":
    main()
