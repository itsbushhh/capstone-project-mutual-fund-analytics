import pandas as pd
from pathlib import Path

# Load datasets
base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"

nav_file = next(data_folder.glob("*nav*history*.csv"))
fund_file = next(data_folder.glob("*fund_master*.csv"))

nav_df = pd.read_csv(nav_file)
fund_df = pd.read_csv(fund_file)

# Prepare data
nav_df["date"] = pd.to_datetime(nav_df["date"])
nav_df = nav_df.sort_values(["amfi_code", "date"])

# Calculate returns for available periods
results = []

for code, group in nav_df.groupby("amfi_code"):

    group = group.sort_values("date")
    latest = group.iloc[-1]

    def calculate_return(years):
        target_date = latest["date"] - pd.DateOffset(years=years)

        previous = group[group["date"] <= target_date]

        if previous.empty:
            return None

        old_nav = previous.iloc[-1]["nav"]
        return round(
            ((latest["nav"] - old_nav) / old_nav) * 100, 2
        )

    results.append({
        "amfi_code": code,
        "latest_nav": latest["nav"],
        "latest_date": latest["date"],
        "1_year_return_pct": calculate_return(1),
        "3_year_return_pct": calculate_return(3),
        "5_year_return_pct": calculate_return(5)
    })

returns_df = pd.DataFrame(results)

# Add scheme names
returns_df = returns_df.merge(
    fund_df[["amfi_code", "scheme_name", "category"]],
    on="amfi_code",
    how="left"
)

# Arrange columns
returns_df = returns_df[
    [
        "amfi_code",
        "scheme_name",
        "category",
        "latest_nav",
        "latest_date",
        "1_year_return_pct",
        "3_year_return_pct",
        "5_year_return_pct"
    ]
]

print("=" * 60)
print("MUTUAL FUND SCHEME RETURN ANALYSIS")
print("=" * 60)

print("\nTotal Schemes:", len(returns_df))

print("\nScheme-wise Returns:")
print(returns_df.to_string(index=False))

print("\nTop 5 Schemes - 1 Year Returns:")
print(
    returns_df.nlargest(5, "1_year_return_pct")[
        ["scheme_name", "1_year_return_pct"]
    ].to_string(index=False)
)

print("\nLowest 5 Schemes - 1 Year Returns:")
print(
    returns_df.nsmallest(5, "1_year_return_pct")[
        ["scheme_name", "1_year_return_pct"]
    ].to_string(index=False)
)

# Save results
output_file = data_folder / "scheme_returns_analysis.csv"
returns_df.to_csv(output_file, index=False)

print("\nResults saved to:", output_file)
print("\nSCHEME RETURN ANALYSIS COMPLETED!")