# SpectroMind — Interpreting IR Spectra with PCA + KMeans

This project parses IR spectra from JCAMP-DX (`.jdx`) files, extracts top peaks, and performs unsupervised analysis (PCA + KMeans) to explore similarities between spectra.

## TL;DR

- **Raw files available:** 22 `.jdx` (located under `data/raw/`).
- **Usable for analysis:** 11 files (contain valid XYDATA and detectable peaks).
- **Reason:** The other 11 lack a usable `##XYDATA` block or yielded no peaks with the current minimal parser/thresholds.
- **Decision:** Proceeded with the 11 valid spectra; the rest are explicitly logged in `outputs/skipped_files.csv` for transparency.

> If you later switch to a more capable JCAMP-DX parser or a different peak-extraction method, you may recover more files without changing the downstream notebooks.

---

## Repo Structure (suggested)

```
SpectroMind/
├─ data/
│  └─ raw/                  # 22 .jdx input files (not committed by default)
├─ notebooks/
│  ├─ 01_parse_and_peaks.ipynb
│  └─ 02_pca_kmeans_and_plots.ipynb
├─ outputs/
│  ├─ top_peaks.csv         # peak table used by downstream steps
│  ├─ skipped_files.csv     # filenames + reasons for exclusion
│  ├─ spectra_with_clusters.csv
│  ├─ ml_featured_with_clusters.(csv|parquet)
│  ├─ ml_enriched_with_clusters.(csv|parquet)
│  └─ plots/                # generated figures
├─ src/
│  └─ spectra_parser.py     # (optional) parser/plot utilities
├─ README.md
└─ requirements.txt
```

> **Note:** If you cannot commit raw `.jdx` files, consider providing a small sample or a Kaggle Dataset link and keep the project reproducible via `outputs/` artifacts.

---

## How it works (high-level)

1. **Parse spectra** from `.jdx` → extract XY data (minimal parser supports common `##XYDATA` layout).
2. **Normalize** signal to [0,1] and **find peaks** (SciPy `find_peaks` with distance filtering).
3. **Keep top-N peaks** per file (`N=5` by default) and write `outputs/top_peaks.csv`.
4. **Pivot to ML table** (one row per file, columns are peak positions & intensities).
5. **Scale → PCA (2D) → KMeans** for visualization and clustering.
6. **Plot results**: PCA scatter with labels; representative spectra per cluster; overlaid spectra per cluster.

---

## Data decisions & transparency

- The notebook logs which files were **skipped** with a reason:
  - `No XYDATA`: file lacks a supported `##XYDATA` section for the minimal parser.
  - `No peaks detected`: after normalization, no peaks passed the current criteria.
- These are saved to `outputs/skipped_files.csv`.
- Downstream analysis **only** uses the files with valid peak data (11 in the current run).

---

## Reproducibility

- To regenerate `top_peaks.csv`, ensure your _notebook working directory_ is `notebooks/` and the raw data path resolves to `../data/raw`.
- The code prints both the detected `RAW_JDX_DIR` and `OUTPUTS_DIR`, so paths are explicit in the logs.
- Randomness in sampling is not used (KMeans sets `random_state=42` for consistency).

---

## Quickstart

```bash
# 0) (Optional) create env
python -m venv .venv && . .venv/Scripts/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1

# 1) install dependencies
pip install -r requirements.txt

# 2) open notebooks and run end-to-end
# Make sure your CWD is .../SpectroMind/notebooks
# The notebooks will:
#   - parse .jdx files under ../data/raw
#   - write outputs to ../outputs
#   - produce plots in ../outputs/plots
```

Minimal `requirements.txt` (example):

```
numpy
pandas
matplotlib
scipy
scikit-learn
adjustText
pyarrow  # if you use parquet
```

---

## Kaggle

- Create a **Kaggle Dataset** with either:
  - The 22 raw `.jdx` files (preferred), or
  - The `outputs/` artifacts (peak tables + plots) for lightweight reproduction.
- Link the Dataset in this README for convenience.
- If storage is limited, push a **sample** of 3–5 `.jdx` plus all the `outputs/` so the notebooks are still executable.

---

## Git basics (for this repo)

```bash
git init
git add README.md notebooks outputs src requirements.txt
# if data/raw is small and allowed:
# git add data/raw/*.jdx
git commit -m "SpectroMind: initial commit with PCA+KMeans IR analysis"

# rename main branch if needed
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```

Suggested `.gitignore` hints:

```
# Python / env
.venv/
__pycache__/

# Jupyter
.ipynb_checkpoints/

# Data
data/raw/*
!data/raw/README.md

# OS
.DS_Store
Thumbs.db
```

---

## Results (current run)

- **Usable spectra:** 11/22
- **Clusters:** K=3 (configurable)
- **Artifacts:** `outputs/*.csv`, `outputs/*.parquet`, `outputs/plots/*`

Interpretation: clusters group spectra with similar peak patterns in the fingerprint region. With more data (or a richer parser), separation may improve.

---

## Limitations & future work

- The minimal parser supports a common `##XYDATA` variant; other JCAMP-DX flavors (e.g., `##PEAK TABLE`) aren’t parsed yet.
- Peak detection is simple (height + distance). Could be improved with baseline correction, smoothing, and adaptive thresholds.
- Feature set currently uses **top-N peak positions & heights**; consider richer descriptors (peak widths, areas, binned spectra, learned embeddings).
- Try robust clustering (HDBSCAN), or supervised models if you add labels (e.g., compound classes).

---

## License

Choose a license that fits your goals (e.g., MIT). Add `LICENSE` to the repo root.
