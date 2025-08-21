# --- Makefile (WSL) ---
ENV        = spectromind
PY         = python
RUN        = $(PY) src/utils/config.py

# Paths/artifacts
RAW_DIR    = data/raw
OUT_DIR    = outputs
PEAKS_CSV  = $(OUT_DIR)/top_peaks.csv
NEW        ?= data/new_top_peaks.csv
MODEL_DIR  = $(OUT_DIR)/models
CLF        = $(MODEL_DIR)/classifiers/rf.joblib
SCALER     = $(MODEL_DIR)/preprocessors/standard_scaler.joblib
FEATS      = $(MODEL_DIR)/classifiers/feature_manifest.json
REPORT_MD  = $(OUT_DIR)/report.md

.PHONY: help env kernel jupyter run clean peaks infer report copy_peaks all

help:
	@echo "make env          - create/update conda env"
	@echo "make kernel       - register Jupyter kernel"
	@echo "make jupyter      - launch Jupyter Lab in env"
	@echo "make run          - run src/utils/config.py"
	@echo "make peaks        - parse .jdx -> $(PEAKS_CSV)"
	@echo "make copy_peaks   - copy top_peaks -> $(NEW)"
	@echo "make infer NEW=...- predict clusters from peaks CSV"
	@echo "make report       - build $(REPORT_MD)"
	@echo "make all          - peaks + infer + report"
	@echo "make clean        - remove __pycache__"

# ---- your original targets ----
env:
	conda env create -f environment.yml || conda env update -f environment.yml

kernel:
	conda run -n $(ENV) $(PY) -m ipykernel install --user --name $(ENV) --display-name "Python (WSL $(ENV))"

jupyter:
	conda run -n $(ENV) jupyter lab

run:
	conda run -n $(ENV) $(RUN)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +

# ---- new targets for the pipeline ----
peaks:
	conda run -n $(ENV) $(PY) -m src.jdx_to_peaks --raw $(RAW_DIR) --out $(PEAKS_CSV) --top-n 5

copy_peaks:
	cp -f $(PEAKS_CSV) $(NEW)

infer:
	conda run -n $(ENV) $(PY) -m src.predict --peaks $(NEW) \
	  --model $(CLF) \
	  --scaler $(SCALER) \
	  --features $(FEATS) \
	  --out $(OUT_DIR)/predictions.csv

report:
	conda run -n $(ENV) $(PY) -m src.make_report

all: peaks copy_peaks infer report
# --- end ---

