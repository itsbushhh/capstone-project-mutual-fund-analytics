import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load SIP dataset
base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"

file = next(data_folder.glob("*monthly*sip*inflows*.csv"))
df = pd.read_csv(file)

# Prepare date column
df["month"] = pd.to_datetime(df["month"])

print("=" * 50)
print("MONTHLY SIP INFLOWS - EDA")
print("=" * 50)

print("\nDataset Shape:", df.shape)
print("\nSIP Statistical Summary:")
print(df.describe())

print("\nMonthly SIP Inflows:")
print(df[["month", "sip_inflow_crore"]].to_string(index=False))

# Highest and lowest SIP inflows
highest = df.loc[df["sip_inflow_crore"].idxmax()]
lowest = df.loc[df["sip_inflow_crore"].idxmin()]

print("\nHighest SIP Inflow:")
print(highest)

print("\nLowest SIP Inflow:")
print(lowest)

# SIP inflow trend chart
plt.figure(figsize=(12, 6))

plt.plot(
    df["month"],
    df["sip_inflow_crore"],
    marker="o"
)

plt.title("Monthly Mutual Fund SIP Inflow Trend")
plt.xlabel("Month")
plt.ylabel("SIP Inflow (₹ Crore)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

# Save chart
chart_folder = base_folder / "charts"
chart_folder.mkdir(exist_ok=True)

plt.savefig(
    chart_folder / "monthly_sip_inflow_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nSIP INFLOWS EDA COMPLETED!")