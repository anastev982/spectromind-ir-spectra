# pyright: reportMissingImports=false
from pathlib import Path
from copy import deepcopy
from typing import Optional
import yaml


def _deep_update(dst: dict, src: dict) -> dict:
    """Recursively merge src into dst (src overrides)."""
    for k, v in (src or {}).items():
        if isinstance(v, dict) and isinstance(dst.get(k), dict):
            _deep_update(dst[k], v)
        else:
            dst[k] = deepcopy(v)
    return dst

def _find_configs_dir() -> Path:
    here = Path(__file__).resolve()
    roots = []

    # search upward from the module location
    roots += [here.parent, *here.parents]
    # search upward from the current working dir (notebook / VS Code may differ)
    cwd = Path.cwd().resolve()
    roots += [cwd, *cwd.parents]

    seen = set()
    for base in roots:
        if base in seen:
            continue
        seen.add(base)
        cand = base / "configs"
        if cand.is_dir() and (cand / "base.yaml").exists():
            return cand

    raise FileNotFoundError(
        f"Could not locate a configs/ folder with base.yaml starting from {here} or {cwd}."
    )

def load_config(override_name: Optional[str] = None, base_name: str = "base") -> dict:
    """
    Load a base config (base.yaml) and optionally merge with an override
    (e.g., spectra.yaml, rf.yaml, mlp.yaml).
    """
    cfg_dir = _find_configs_dir()
    base = yaml.safe_load((cfg_dir / f"{base_name}.yaml").read_text()) or {}

    if override_name:
        over_path = cfg_dir / f"{override_name}.yaml"
        if over_path.exists():
            over = yaml.safe_load(over_path.read_text()) or {}
            base = _deep_update(base, over)

    return base
