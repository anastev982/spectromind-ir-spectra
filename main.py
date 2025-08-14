from src.spectra_parser import parse_spectrum_file

if __name__ == "__main__":
    path = "data/raw/example.dx"
    x, y = parse_spectrum_file(path)
    print(f"Parsed spectrum with {len(x)} points.")
    print(f"First 5 x: {x[:5]}")
    print(f"First 5 y: {y[:5]}")

