import pandas as pd
from pathlib import Path

data_folder = Path(__file__).resolve().parent / "data" / "raw"

fund_file = next(data_folder.glob("*fund_master*.csv"))
nav_file = next(data_folder.glob("*nav*history*.csv"))

fund_df = pd.read_csv(fund_file)
nav_df = pd.read_csv(nav_file)

# Convert AMFI codes to consistent format
fund_codes = set(fund_df["amfi_code"].dropna().astype(str).str.strip())
nav_codes = set(nav_df["amfi_code"].dropna().astype(str).str.strip())

# Compare codes
matched_codes = fund_codes.intersection(nav_codes)
missing_codes = fund_codes - nav_codes
extra_codes = nav_codes - fund_codes

print("=" * 50)
print("AMFI CODE VALIDATION REPORT")
print("=" * 50)

print("Total Fund Master Codes:", len(fund_codes))
print("Total NAV History Codes:", len(nav_codes))
print("Matched Codes:", len(matched_codes))
print("Missing NAV Codes:", len(missing_codes))
print("Extra NAV Codes:", len(extra_codes))

print("\nMissing Codes:", missing_codes)
print("\nExtra Codes:", extra_codes)

print("\nAMFI CODE VALIDATION COMPLETED!")