import sys
import os
print("Before:", os.getcwd())
from typing import Optional

def fetch_or_load_spectrum(url: Optional[str], local_path: str) -> str:
    if url:
        try:
            import requests
            r = requests.get(url, timeout=8)
            r.raise_for_status()
            text = r.text
            if "##JCAMP-DX" in text:
                with open(local_path, "w", encoding="latin-1") as f:
                    f.write(text)
                return text
        except Exception as e:
            print("Fetch failed:", e)
    # fallback to local
    with open(local_path, "r", encoding="latin-1") as f:
        return f.read()

