import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent / "data" / "cleaned"

file = next(folder.glob("*monthly*sip*inflows*.csv"))
df = pd.read_csv(file)

print("COLUMN-WISE MISSING VALUES:")
print(df.isnull().sum())

print("\nROWS CONTAINING MISSING VALUES:")
print(df[df.isnull().any(axis=1)].to_string(index=False))

print("\nDATA TYPES:")
print(df.dtypes)