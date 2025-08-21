# src/make_report.py
from pathlib import Path
from collections import Counter
import pandas as pd

OUT = Path("outputs")

def df_block(df):
    """Render a DataFrame as a plain-text code block (no extra deps)."""
    if df is None or getattr(df, "empty", True):
        return "_(empty)_"
    return "```\n" + df.to_string(index=False) + "\n```"

def main():
    OUT.mkdir(parents=True, exist_ok=True)

    # ---- Load predictions (labeled preferred, fallback to basic) ----
    pred_path_labeled = OUT / "predictions_labeled.csv"
    pred_path_basic   = OUT / "predictions_report.csv"
    if pred_path_labeled.exists():
        pred = pd.read_csv(pred_path_labeled)
    elif pred_path_basic.exists():
        pred = pd.read_csv(pred_path_basic)
    else:
        raise FileNotFoundError(
            "Expected outputs/predictions_labeled.csv or outputs/predictions_report.csv"
        )

    # ---- Load prototypes if present (generated in notebook) ----
    proto_path = OUT / "cluster_prototypes.csv"
    prototypes = pd.read_csv(proto_path) if proto_path.exists() else None

    # ---- Counts per cluster (stdlib Counter to avoid pandas/type-cast fuss) ----
    clusters = pred["cluster_pred"].astype(int).tolist()
    counts_dict = Counter(clusters)  # {cluster_id: count}
    counts_df = pd.DataFrame(sorted(counts_dict.items()), columns=["cluster", "count"])

    # ---- Low-confidence subset if column exists ----
    if "low_confidence" in pred.columns:
        low = pred.loc[pred["low_confidence"].astype(bool)].copy()
    else:
        low = pd.DataFrame(columns=pred.columns)

    # ---- Build markdown report ----
    md = []
    md += ["# SpectroMind — Prediction Report", ""]
    md += [f"- Total files: **{len(pred)}**"]
    md += [f"- Clusters: {sorted(set(clusters))}"]

    md += ["", "## Counts per cluster", ""]
    md += [df_block(counts_df)]

    if prototypes is not None and not prototypes.empty:
        md += ["", "## Cluster prototypes (medians of features)", ""]
        md += ["(See `outputs/cluster_prototypes.csv` for the full table.)"]
    else:
        md += ["", "_No prototypes found — generate `outputs/cluster_prototypes.csv` in the notebook._"]

    if not low.empty:
        md += ["", "## Low-confidence predictions", ""]
        md += [df_block(low.sort_values("confidence"))]

    md += ["", "## Sample predictions", ""]
    md += [df_block(pred.head(10))]

    # ---- Write file ----
    md_path = OUT / "report.md"
    md_path.write_text("\n".join(md), encoding="utf-8")
    print(f"Wrote {md_path}")

if __name__ == "__main__":
    main()
