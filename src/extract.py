import pandas as pd
from pathlib import Path

#project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

def extract_data(filename):
    file_path = BASE_DIR / 'data' / filename
    print(f"Reading data from: {filename}")
    df = pd.read_csv(file_path)
    print(f"Successfully extracted {len(df)} records.")
    return df

if __name__ == "__main__":
    data = extract_data("customers.csv")
    print(data.head())