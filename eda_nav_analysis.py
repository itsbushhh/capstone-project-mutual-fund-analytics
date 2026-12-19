import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load datasets
base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"

nav_file = next(data_folder.glob("*nav*history*.csv"))
fund_file = next(data_folder.glob("*fund_master*.csv"))

nav_df = pd.read_csv(nav_file)
fund_df = pd.read_csv(fund_file)

# Convert date column
nav_df["date"] = pd.to_datetime(nav_df["date"])

# Merge NAV with fund names
df = nav_df.merge(
    fund_df[["amfi_code", "scheme_name"]],
    on="amfi_code",
    how="left"
)

print("=" * 50)
print("NAV HISTORY - EXPLORATORY DATA ANALYSIS")
print("=" * 50)

print("\nTotal NAV Records:", len(df))
print("Total Schemes:", df["amfi_code"].nunique())
print("Date Range:", df["date"].min(), "to", df["date"].max())

# NAV summary
print("\nNAV Statistical Summary:")
print(df["nav"].describe())

# Latest NAV for each scheme
latest_nav = (
    df.sort_values("date")
    .groupby("scheme_name")
    .tail(1)
)

print("\nLatest NAV of Each Scheme:")
print(latest_nav[["scheme_name", "date", "nav"]].to_string(index=False))

# Plot NAV trends for first 5 schemes
top_schemes = fund_df["amfi_code"].head(5)

plt.figure(figsize=(12, 6))

for code in top_schemes:
    scheme_data = df[df["amfi_code"] == code].sort_values("date")
    scheme_name = scheme_data["scheme_name"].iloc[0]
    plt.plot(scheme_data["date"], scheme_data["nav"], label=scheme_name)

plt.title("NAV Trends - First 5 Mutual Fund Schemes")
plt.xlabel("Date")
plt.ylabel("Net Asset Value (NAV)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("\nNAV HISTORY EDA COMPLETED!")