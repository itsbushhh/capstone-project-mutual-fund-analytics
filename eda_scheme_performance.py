import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"
charts_folder = base_folder / "charts"

charts_folder.mkdir(exist_ok=True)

file = next(data_folder.glob("*scheme*performance*.csv"))
df = pd.read_csv(file)

print("=" * 55)
print("SCHEME PERFORMANCE - EDA")
print("=" * 55)

print("\nDataset Shape:", df.shape)

# Return analysis
print("\nAVERAGE SCHEME RETURNS:")
print(df[["return_1yr_pct", "return_3yr_pct", "return_5yr_pct"]].mean().round(2))

# Top 5 schemes by 1-year return
print("\nTOP 5 SCHEMES - 1 YEAR RETURNS:")
print(
    df.nlargest(5, "return_1yr_pct")[
        ["scheme_name", "return_1yr_pct"]
    ].to_string(index=False)
)

# Lowest 5 schemes by 1-year return
print("\nLOWEST 5 SCHEMES - 1 YEAR RETURNS:")
print(
    df.nsmallest(5, "return_1yr_pct")[
        ["scheme_name", "return_1yr_pct"]
    ].to_string(index=False)
)

# Category-wise returns
print("\nCATEGORY-WISE AVERAGE RETURNS:")
print(
    df.groupby("category")[
        ["return_1yr_pct", "return_3yr_pct", "return_5yr_pct"]
    ].mean().round(2)
)

# Risk analysis
print("\nRISK GRADE DISTRIBUTION:")
print(df["risk_grade"].value_counts())

print("\nAVERAGE RISK METRICS:")
print(
    df[["beta", "sharpe_ratio", "sortino_ratio",
        "std_dev_ann_pct", "max_drawdown_pct"]].mean().round(2)
)

# Fund house analysis
print("\nFUND HOUSE AVERAGE 3-YEAR RETURNS:")
print(
    df.groupby("fund_house")["return_3yr_pct"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)

# Expense ratio analysis
print("\nEXPENSE RATIO SUMMARY:")
print(df["expense_ratio_pct"].describe().round(2))

# Chart 1: Top 10 schemes by 1-year returns
top10 = df.nlargest(10, "return_1yr_pct").sort_values("return_1yr_pct")

plt.figure(figsize=(12, 7))
plt.barh(top10["scheme_name"], top10["return_1yr_pct"])
plt.title("Top 10 Mutual Fund Schemes - 1 Year Returns")
plt.xlabel("Return (%)")
plt.tight_layout()
plt.savefig(charts_folder / "scheme_performance_top10.png")
plt.show()

# Chart 2: Risk grade distribution
plt.figure(figsize=(9, 5))
df["risk_grade"].value_counts().plot(kind="bar")
plt.title("Mutual Fund Scheme Risk Grade Distribution")
plt.xlabel("Risk Grade")
plt.ylabel("Number of Schemes")
plt.tight_layout()
plt.savefig(charts_folder / "scheme_risk_distribution.png")
plt.show()

print("\nCharts saved successfully!")
print("\nSCHEME PERFORMANCE EDA COMPLETED!")