import pandas as pd
from pathlib import Path

# Location of datasets
data_folder = Path("data/raw")

# Find all CSV files
csv_files = list(data_folder.glob("*.csv"))

print("================================")
print("MUTUAL FUND DATA INGESTION")
print("================================")

print("Total CSV files found:", len(csv_files))

for file in csv_files:

    print("\nDataset Name:", file.name)

    try:
        df = pd.read_csv(file)

        print("Shape:", df.shape)

        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:")
        print(df.duplicated().sum())

    except Exception as e:
        print("Error:", e)

print("\nDATASET INSPECTION COMPLETED!")