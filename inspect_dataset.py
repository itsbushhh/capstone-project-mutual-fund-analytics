
import pandas as pd
import os

folder = "data/processed"

print("=" * 70)
print("BLUESTOCK MUTUAL FUND - DATABASE SCHEMA INSPECTION")
print("=" * 70)

for file in sorted(os.listdir(folder)):
    if file.endswith(".csv"):
        path = os.path.join(folder, file)
        df = pd.read_csv(path)

        print("\n" + "=" * 70)
        print("FILE:", file)
        print("Rows:", len(df))
        print("Columns:", len(df.columns))
        print("\nCOLUMN NAMES AND DATA TYPES:")

        for column, dtype in df.dtypes.items():
            print(f"{column}: {dtype}")

        print("\nSAMPLE DATA:")
        print(df.head(2).to_string(index=False))

print("\n" + "=" * 70)
print("INSPECTION COMPLETED")
print("=" * 70)
