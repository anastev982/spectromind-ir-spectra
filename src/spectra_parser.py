import os, sys
import re
import pandas as pd

sys.path.append(os.path.abspath("../src"))

def parse_jdx_file(filepath):
    """Parses a JCAMP-DX file and extracts the spectrum data."""
    with open(filepath, 'r') as file:
        lines = file.readlines()

    x_values = []
    y_values = []
    data_started = False
    x_start = None

    for line in lines:
        line = line.strip()

        if "XYDATA" in line:
            data_started = True
            continue

        if data_started:
            if line.startswith("##END"):
              break
        if not line or line.startswith("##") or line.startswith("#"):
              continue

        parts = re.split(r'\s+', line)
        try:
            x = float(parts[0])
            y_list = [float(val) for val in parts[1:]]
            for i, y in enumerate(y_list):
                x_values.append(x-1)  #reverse order
                y_values.append(y)
        except (ValueError, IndexError):
            continue
        
    if not x_values:
        print(f"No valid data found in: {filepath}")
        return None, None
    
    return x_values, y_values
def process_all_jdx_files(folder_path):
    """Loop though all .jdp files in the given folder and parses them."""
    parsed_data = {}
    for filename in os.listdir(folder_path):
        if filename.endswith(".jdx"):
            filepath = os.path.join(folder_path, filename)
            print(f"Parsing: {filename}")
            x, y = parse_jdx_file(filepath)
            if x is not None and y is not None:
                parsed_data[filename] = (x, y)
            else:
                print(f"Skipping: {filename}")
    return parsed_data

def parse_spectrum_file(filepath):
    """
    Parse a JCAMP-DX .jdx file and return x and y values.
    """
    x_values = []
    y_values = []
    with open(filepath, "r", encoding="latin-1", errors="ignore") as file:
        lines = file.readlines()
        data_started = False
        for line in lines:
            line = line.strip()
            if line.startswith("##XYDATA="):
                data_started = True
                continue
            if data_started:
                if line.startswith("##END="):
                    break
                parts = line.split()
                if len(parts) >= 2:
                    try:
                        x_values.append(float(parts[0]))
                        y_values.append(float(parts[1]))
                    except ValueError:
                        pass
    return x_values, y_values

