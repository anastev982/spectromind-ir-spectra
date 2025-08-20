ENV = spectromind
PY = python
RUN = $(PY) src/utils/config.py

.PHONY: env kernel jupyter run clean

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
