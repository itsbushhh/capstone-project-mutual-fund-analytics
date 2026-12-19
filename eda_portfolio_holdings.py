import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"
charts_folder = base_folder / "charts"
charts_folder.mkdir(exist_ok=True)

file = next(data_folder.glob("*portfolio*holdings*.csv"))
df = pd.read_csv(file)

df["portfolio_date"] = pd.to_datetime(df["portfolio_date"])

print("=" * 55)
print("PORTFOLIO HOLDINGS - EDA")
print("=" * 55)

print("\nDataset Shape:", df.shape)
print("Unique Schemes:", df["amfi_code"].nunique())
print("Unique Stocks:", df["stock_symbol"].nunique())
print("Unique Sectors:", df["sector"].nunique())
print("Portfolio Date Range:",
      df["portfolio_date"].min(), "to", df["portfolio_date"].max())

print("\nSECTOR-WISE ANALYSIS:")
print(
    df.groupby("sector").agg(
        stock_count=("stock_symbol", "count"),
        average_weight=("weight_pct", "mean"),
        total_market_value=("market_value_cr", "sum")
    ).sort_values("total_market_value", ascending=False)
)

print("\nTOP 10 STOCKS BY AVERAGE PORTFOLIO WEIGHT:")
print(
    df.groupby("stock_name")["weight_pct"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTOP 10 STOCKS BY TOTAL MARKET VALUE:")
print(
    df.groupby("stock_name")["market_value_cr"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nHOLDINGS COUNT BY SCHEME:")
print(df.groupby("amfi_code")["stock_symbol"].count())

print("\nTOTAL PORTFOLIO WEIGHT BY SCHEME:")
print(df.groupby("amfi_code")["weight_pct"].sum())

print("\nCURRENT PRICE STATISTICS:")
print(df["current_price_inr"].describe())

# Chart 1: Sector-wise stock count
plt.figure(figsize=(10, 6))
df["sector"].value_counts().plot(kind="bar")
plt.title("Number of Holdings by Sector")
plt.xlabel("Sector")
plt.ylabel("Number of Holdings")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(charts_folder / "portfolio_sector_distribution.png")
plt.close()

# Chart 2: Average weight by sector
sector_weight = df.groupby("sector")["weight_pct"].mean().sort_values()

plt.figure(figsize=(10, 6))
sector_weight.plot(kind="barh")
plt.title("Average Portfolio Weight by Sector")
plt.xlabel("Average Weight (%)")
plt.ylabel("Sector")
plt.tight_layout()
plt.savefig(charts_folder / "portfolio_sector_weight.png")
plt.close()

# Chart 3: Top 10 stocks by average weight
top_stocks = (
    df.groupby("stock_name")["weight_pct"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))
top_stocks.sort_values().plot(kind="barh")
plt.title("Top 10 Stocks by Average Portfolio Weight")
plt.xlabel("Average Weight (%)")
plt.ylabel("Stock")
plt.tight_layout()
plt.savefig(charts_folder / "top_10_portfolio_stocks.png")
plt.close()

print("\nCharts saved successfully!")
print("\nPORTFOLIO HOLDINGS EDA COMPLETED!")