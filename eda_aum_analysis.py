import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"
charts_folder = base_folder / "charts"

charts_folder.mkdir(exist_ok=True)

file = next(data_folder.glob("*aum*fund*house*.csv"))
df = pd.read_csv(file)

df["date"] = pd.to_datetime(df["date"])

print("=" * 50)
print("AUM BY FUND HOUSE - EDA")
print("=" * 50)

print("\nDataset Shape:", df.shape)

print("\nDate Range:")
print(df["date"].min(), "to", df["date"].max())

# Latest AUM by fund house
latest_date = df["date"].max()
latest = df[df["date"] == latest_date].copy()

latest = latest.sort_values("aum_lakh_crore", ascending=False)

print("\nLATEST AUM BY FUND HOUSE:")
print(
    latest[["fund_house", "aum_lakh_crore", "num_schemes"]]
    .to_string(index=False)
)

print("\nTotal AUM:", round(latest["aum_lakh_crore"].sum(), 2),
      "lakh crore")

print("\nLargest Fund House by AUM:")
print(latest.iloc[0]["fund_house"])

# Fund house AUM growth
first_date = df["date"].min()
first = df[df["date"] == first_date]

comparison = first.merge(
    latest,
    on="fund_house",
    suffixes=("_initial", "_latest")
)

comparison["aum_growth_pct"] = (
    (comparison["aum_lakh_crore_latest"] -
     comparison["aum_lakh_crore_initial"])
    / comparison["aum_lakh_crore_initial"]
) * 100

print("\nAUM GROWTH BY FUND HOUSE:")
print(
    comparison[
        ["fund_house", "aum_lakh_crore_initial",
         "aum_lakh_crore_latest", "aum_growth_pct"]
    ].sort_values("aum_growth_pct", ascending=False)
    .round(2).to_string(index=False)
)

# Chart 1: Latest AUM comparison
plt.figure(figsize=(12, 7))

plt.barh(
    latest["fund_house"],
    latest["aum_lakh_crore"]
)

plt.title("Latest AUM by Mutual Fund House")
plt.xlabel("AUM (Lakh Crore)")
plt.ylabel("Fund House")
plt.tight_layout()

plt.savefig(charts_folder / "aum_by_fund_house.png")
plt.show()

# Chart 2: AUM trend over time
plt.figure(figsize=(12, 7))

for fund_house in df["fund_house"].unique():
    temp = df[df["fund_house"] == fund_house]

    plt.plot(
        temp["date"],
        temp["aum_lakh_crore"],
        marker="o",
        label=fund_house
    )

plt.title("AUM Growth Trend by Fund House")
plt.xlabel("Date")
plt.ylabel("AUM (Lakh Crore)")
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.tight_layout()

plt.savefig(charts_folder / "aum_growth_trend.png")
plt.show()

print("\nCharts saved successfully!")
print("\nAUM ANALYSIS COMPLETED!")