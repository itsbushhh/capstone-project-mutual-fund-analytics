import pandas as pd
from pathlib import Path

# Project folders
base_folder = Path(__file__).resolve().parent
raw_folder = base_folder / "data" / "raw"
clean_folder = base_folder / "data" / "cleaned"

# Create cleaned folder
clean_folder.mkdir(parents=True, exist_ok=True)

print("=" * 50)
print("MUTUAL FUND DATA CLEANING")
print("=" * 50)

# Read and clean all CSV files
for file in raw_folder.glob("*.csv"):

    print(f"\nProcessing: {file.name}")

    try:
        df = pd.read_csv(file)

        # Remove duplicate records
        before = len(df)
        df = df.drop_duplicates()
        duplicates_removed = before - len(df)

        # Remove completely empty rows
        df = df.dropna(how="all")

        # Remove extra spaces from column names
        df.columns = df.columns.str.strip()

        # Save cleaned dataset
        output_file = clean_folder / file.name
        df.to_csv(output_file, index=False)

        print("Records:", len(df))
        print("Duplicates removed:", duplicates_removed)
        print("Saved:", output_file.name)

    except Exception as e:
        print("Error:", e)

print("\nDATA CLEANING COMPLETED!")