# Developing

## Environment (WSL + conda)

```bash
cd ~/projects/spectromind
conda env create -f environment.yml || conda env update -f environment.yml
conda activate spectromind
python -m pip install -U pip
