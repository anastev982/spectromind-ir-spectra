from pathlib import Path
import sys

ROOT = Path.cwd().parent   # adjust if needed
SRC = ROOT / "src"
DATA = ROOT / "data"
RAW = DATA / "raw"
PROCESSED = DATA / "processed"
OUTPUTS = ROOT / "outputs"
PLOTS = ROOT / "plots"

for d in [PROCESSED, OUTPUTS, PLOTS]:
    d.mkdir(parents=True, exist_ok=True)

sys.path.append(str(SRC))


