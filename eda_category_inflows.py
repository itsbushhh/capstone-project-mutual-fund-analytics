import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folders
base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"
charts_folder = base_folder / "charts"

charts_folder.mkdir(exist_ok=True)

# Load dataset
file = next(data_folder.glob("*category*inflows*.csv"))
df = pd.read_csv(file)

# Convert month into date format
df["month"] = pd.to_datetime(df["month"])

print("=" * 50)
print("MUTUAL FUND CATEGORY INFLOWS - EDA")
print("=" * 50)

# Basic information
print("\nDataset Shape:", df.shape)
print("\nDate Range:")
print(df["month"].min(), "to", df["month"].max())

print("\nNumber of Categories:")
print(df["category"].nunique())

# Category-wise analysis
category_summary = df.groupby("category")["net_inflow_crore"].agg(
    ["sum", "mean", "min", "max"]
).sort_values("sum", ascending=False)

print("\nCATEGORY-WISE INFLOW SUMMARY:")
print(category_summary.round(2))

# Highest and lowest categories
highest_category = category_summary["sum"].idxmax()
lowest_category = category_summary["sum"].idxmin()

print("\nHighest Net Inflow Category:", highest_category)
print("Highest Total Inflow (₹ crore):",
      round(category_summary.loc[highest_category, "sum"], 2))

print("\nLowest Net Inflow Category:", lowest_category)
print("Lowest Total Inflow (₹ crore):",
      round(category_summary.loc[lowest_category, "sum"], 2))

# Monthly category-wise totals
monthly_summary = df.groupby("month")["net_inflow_crore"].sum()

print("\nMONTHLY TOTAL INFLOWS:")
print(monthly_summary.round(2))

print("\nHighest Inflow Month:",
      monthly_summary.idxmax().strftime("%Y-%m"))
print("Highest Monthly Inflow (₹ crore):",
      round(monthly_summary.max(), 2))

# Chart 1: Total inflows by category
plt.figure(figsize=(12, 7))

category_summary["sum"].sort_values().plot(
    kind="barh",
    title="Total Net Inflows by Mutual Fund Category"
)

plt.xlabel("Total Net Inflow (₹ crore)")
plt.ylabel("Mutual Fund Category")
plt.tight_layout()

plt.savefig(charts_folder / "category_wise_inflows.png")
plt.show()

# Chart 2: Monthly total inflow trend
plt.figure(figsize=(12, 6))

monthly_summary.plot(
    marker="o",
    title="Monthly Mutual Fund Category Net Inflows"
)

plt.xlabel("Month")
plt.ylabel("Net Inflow (₹ crore)")
plt.grid(True)
plt.tight_layout()

plt.savefig(charts_folder / "monthly_category_inflows.png")
plt.show()

print("\nCharts saved successfully!")
print("\nCATEGORY INFLOWS EDA COMPLETED!")