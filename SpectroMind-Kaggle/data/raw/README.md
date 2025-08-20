# SpectroMind — Interpreting IR Spectra with PCA + KMeans

This project parses IR spectra from JCAMP-DX (`.jdx`) files, extracts top peaks, and performs unsupervised analysis (PCA + KMeans) to explore similarities between spectra.

## Quick Start (WSL + conda)

```bash
# 1) Open WSL and go to the project
cd ~/projects/spectromind

# 2) Create or update the env
conda env create -f environment.yml || conda env update -f environment.yml
conda activate spectromind

# 3) (one-time) register the Jupyter kernel
make kernel

# 4) Run
make run       # example entry point (edit in Makefile)
make jupyter   # launches Jupyter Lab → Kernel: "Python (WSL spectromind)"
