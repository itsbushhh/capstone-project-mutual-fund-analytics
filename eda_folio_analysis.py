import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folders
base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"
charts_folder = base_folder / "charts"

charts_folder.mkdir(exist_ok=True)

# Load dataset
file = next(data_folder.glob("*industry*folio*.csv"))
df = pd.read_csv(file)

df["month"] = pd.to_datetime(df["month"])

print("=" * 50)
print("INDUSTRY FOLIO COUNT - EDA")
print("=" * 50)

# Basic information
print("\nDataset Shape:", df.shape)
print("\nDate Range:")
print(df["month"].min(), "to", df["month"].max())

# Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe().round(2))

# Category-wise latest folio count
categories = [
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

latest = df.iloc[-1]

print("\nLATEST FOLIO COUNT:")
print("Month:", latest["month"].strftime("%Y-%m"))

for category in categories:
    print(category, ":", latest[category], "crore")

print("\nTotal Folios:", latest["total_folios_crore"], "crore")

# Folio growth from first to last record
first = df.iloc[0]
last = df.iloc[-1]

print("\nFOLIO GROWTH ANALYSIS:")

for category in ["total_folios_crore"] + categories:
    growth = last[category] - first[category]
    growth_pct = (growth / first[category]) * 100

    print(
        category,
        "- Increase:", round(growth, 2), "crore",
        "| Growth:", round(growth_pct, 2), "%"
    )

# Chart 1: Total folio trend
plt.figure(figsize=(12, 6))

plt.plot(
    df["month"],
    df["total_folios_crore"],
    marker="o"
)

plt.title("Total Mutual Fund Folio Growth")
plt.xlabel("Month")
plt.ylabel("Total Folios (Crore)")
plt.grid(True)
plt.tight_layout()

plt.savefig(charts_folder / "total_folio_trend.png")
plt.show()

# Chart 2: Category-wise folio distribution
plt.figure(figsize=(12, 6))

for category in categories:
    plt.plot(
        df["month"],
        df[category],
        marker="o",
        label=category.replace("_folios_crore", "").title()
    )

plt.title("Category-wise Mutual Fund Folio Trends")
plt.xlabel("Month")
plt.ylabel("Folios (Crore)")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(charts_folder / "category_folio_trend.png")
plt.show()

print("\nCharts saved successfully!")
print("\nINDUSTRY FOLIO COUNT EDA COMPLETED!")