# src/jdx_to_peaks.py
from __future__ import annotations
from pathlib import Path
import argparse, re
import numpy as np
import pandas as pd
from scipy.signal import find_peaks

def parse_jdx_xy(path: Path):
    """
    Minimal JCAMP-DX parser for common ##XYDATA blocks.
    Handles either 'x,y' pairs or Y-only rows with FIRSTX/LASTX.
    Returns (x, y) as float arrays or (None, None) if not parsed.
    """
    text = Path(path).read_text(errors="ignore")
    lines = text.splitlines()

    # grab FIRSTX/LASTX if present (used for Y-only blocks)
    fx = lx = None
    for ln in lines:
        if ln.upper().startswith("##FIRSTX"):
            fx = float(re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", ln)[-1])
        elif ln.upper().startswith("##LASTX"):
            lx = float(re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", ln)[-1])

    # find XYDATA block boundaries
    i0 = None
    for i, ln in enumerate(lines):
        if ln.upper().startswith("##XYDATA"):
            i0 = i + 1
            break
    if i0 is None:
        return None, None

    xs, ys = [], []
    for ln in lines[i0:]:
        if ln.startswith("##"):  # next header or end
            break
        ln = ln.strip()
        if not ln:
            continue
        # tokens can be "x,y" or just "y"
        tokens = re.split(r"[\s]+", ln)
        for tok in tokens:
            if not tok:
                continue
            if "," in tok:
                try:
                    x_str, y_str = tok.split(",", 1)
                    xs.append(float(x_str)); ys.append(float(y_str))
                except Exception:
                    pass
            else:
                # Y-only
                try:
                    ys.append(float(tok))
                except Exception:
                    pass

    if not ys:
        return None, None

    y = np.asarray(ys, dtype=float)
    if xs:
        x = np.asarray(xs, dtype=float)
    else:
        # synthesize X from FIRSTX/LASTX (best-effort)
        if fx is not None and lx is not None:
            x = np.linspace(fx, lx, num=len(y))
        else:
            # fallback: simple index as x
            x = np.arange(len(y), dtype=float)

    return x, y

def peaks_from_xy(x, y, top_n=5):
    # normalize y to [0,1]
    y = np.asarray(y, float)
    y_norm = (y - y.min()) / (y.max() - y.min() + 1e-12)
    # pick a gentle threshold and spaced peaks
    distance = max(1, len(y) // 200)
    idx, props = find_peaks(y_norm, height=0.05, distance=distance)
    if idx.size == 0:
        return []
    # rank by height
    order = np.argsort(props["peak_heights"])[::-1][:top_n]
    idx = idx[order]
    rows = []
    for r, i in enumerate(idx, start=1):
        rows.append({
            "wavenumber": float(x[i]),
            "intensity": float(y_norm[i]),
            "rank": r
        })
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True, help="Folder with .jdx files")
    ap.add_argument("--out", default="outputs/top_peaks.csv")
    ap.add_argument("--top-n", type=int, default=5)
    args = ap.parse_args()

    raw_dir = Path(args.raw)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    all_rows = []
    for p in sorted(raw_dir.rglob("*.jdx")):
        x, y = parse_jdx_xy(p)
        if x is None or y is None or len(x) != len(y):
            continue
        rows = peaks_from_xy(x, y, top_n=args.top_n)
        for row in rows:
            row["file_id"] = p.name
            all_rows.append(row)

    if not all_rows:
        raise SystemExit(f"No peaks found in {raw_dir} (parsed 0 files).")
    df = pd.DataFrame(all_rows)[["file_id","wavenumber","intensity","rank"]]
    df.to_csv(out, index=False)
    print(f"Wrote {out} with {df['file_id'].nunique()} files and {len(df)} rows")

if __name__ == "__main__":
    main()
