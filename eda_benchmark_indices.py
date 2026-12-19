import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"
charts_folder = base_folder / "charts"
charts_folder.mkdir(exist_ok=True)

file = next(data_folder.glob("*benchmark*indices*.csv"))
df = pd.read_csv(file)

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["index_name", "date"])

print("=" * 55)
print("BENCHMARK INDICES - EDA")
print("=" * 55)

print("\nDataset Shape:", df.shape)
print("Unique Indices:", df["index_name"].nunique())
print("Date Range:", df["date"].min(), "to", df["date"].max())

print("\nINDEX-WISE STATISTICAL SUMMARY:")
print(
    df.groupby("index_name")["close_value"]
    .describe()
)

print("\nLATEST CLOSING VALUE:")
latest = df.sort_values("date").groupby("index_name").tail(1)
print(latest[["index_name", "date", "close_value"]].to_string(index=False))

print("\nFIRST CLOSING VALUE:")
first = df.groupby("index_name").first()
print(first[["close_value"]])

print("\nINDEX RETURN ANALYSIS:")
returns = df.groupby("index_name").agg(
    first_value=("close_value", "first"),
    latest_value=("close_value", "last")
)

returns["total_return_pct"] = (
    (returns["latest_value"] - returns["first_value"])
    / returns["first_value"]
) * 100

print(returns.sort_values("total_return_pct", ascending=False))

print("\nDAILY PERCENTAGE CHANGE:")
df["daily_return_pct"] = (
    df.groupby("index_name")["close_value"].pct_change() * 100
)

print(
    df.groupby("index_name")["daily_return_pct"]
    .agg(["mean", "std", "min", "max"])
)

# Chart 1: Index closing value trends
plt.figure(figsize=(12, 6))

for index_name, group in df.groupby("index_name"):
    plt.plot(
        group["date"],
        group["close_value"],
        label=index_name
    )

plt.title("Benchmark Indices Closing Value Trends")
plt.xlabel("Date")
plt.ylabel("Closing Value")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(charts_folder / "benchmark_index_trends.png")
plt.close()

# Chart 2: Normalized index performance
plt.figure(figsize=(12, 6))

for index_name, group in df.groupby("index_name"):
    group = group.sort_values("date")
    normalized = (
        group["close_value"] / group["close_value"].iloc[0]
    ) * 100

    plt.plot(
        group["date"],
        normalized,
        label=index_name
    )

plt.title("Normalized Benchmark Index Performance")
plt.xlabel("Date")
plt.ylabel("Performance (Base = 100)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(charts_folder / "benchmark_normalized_performance.png")
plt.close()

# Chart 3: Total return comparison
plt.figure(figsize=(10, 6))

returns["total_return_pct"].sort_values().plot(kind="barh")

plt.title("Total Return Comparison of Benchmark Indices")
plt.xlabel("Total Return (%)")
plt.ylabel("Index")
plt.tight_layout()
plt.savefig(charts_folder / "benchmark_return_comparison.png")
plt.close()

print("\nCharts saved successfully!")
print("\nBENCHMARK INDICES EDA COMPLETED!")