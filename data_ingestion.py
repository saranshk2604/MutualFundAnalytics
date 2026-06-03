import pandas as pd
from pathlib import Path

raw_path = Path("data/raw")

for file in raw_path.glob("*.csv"):

    print("\n" + "="*60)
    print("FILE:", file.name)

    df = pd.read_csv(file)

    print("Shape:", df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nFirst 5 Rows:")
    print(df.head())