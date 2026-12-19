import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"
charts_folder = base_folder / "charts"

charts_folder.mkdir(exist_ok=True)

file = next(data_folder.glob("*investor*transactions*.csv"))
df = pd.read_csv(file)

df["transaction_date"] = pd.to_datetime(df["transaction_date"])

print("=" * 55)
print("INVESTOR TRANSACTIONS - EDA")
print("=" * 55)

# Basic information
print("\nDataset Shape:", df.shape)
print("Unique Investors:", df["investor_id"].nunique())
print("Date Range:", df["transaction_date"].min(),
      "to", df["transaction_date"].max())

print("\nTotal Transaction Amount (INR):",
      df["amount_inr"].sum())

print("\nAverage Transaction Amount (INR):",
      round(df["amount_inr"].mean(), 2))

# Transaction type analysis
print("\nTRANSACTION TYPE ANALYSIS:")
print(
    df.groupby("transaction_type")["amount_inr"]
    .agg(["count", "sum", "mean"])
    .round(2)
)

# Age group analysis
print("\nAGE GROUP DISTRIBUTION:")
print(df["age_group"].value_counts())

# Gender analysis
print("\nGENDER DISTRIBUTION:")
print(df["gender"].value_counts())

# City tier analysis
print("\nCITY TIER DISTRIBUTION:")
print(df["city_tier"].value_counts())

# Payment mode analysis
print("\nPAYMENT MODE DISTRIBUTION:")
print(df["payment_mode"].value_counts())

# KYC status analysis
print("\nKYC STATUS DISTRIBUTION:")
print(df["kyc_status"].value_counts())

# Top 10 states by transaction amount
print("\nTOP 10 STATES BY TRANSACTION AMOUNT:")
print(
    df.groupby("state")["amount_inr"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Monthly transaction trend
df["month"] = df["transaction_date"].dt.to_period("M")

monthly = df.groupby("month")["amount_inr"].sum()

print("\nMONTHLY TRANSACTION AMOUNT:")
print(monthly)

# Chart 1: Transaction type count
plt.figure(figsize=(9, 5))
df["transaction_type"].value_counts().plot(kind="bar")
plt.title("Transactions by Type")
plt.xlabel("Transaction Type")
plt.ylabel("Number of Transactions")
plt.tight_layout()
plt.savefig(charts_folder / "transaction_type_analysis.png")
plt.show()

# Chart 2: Age group distribution
plt.figure(figsize=(9, 5))
df["age_group"].value_counts().plot(kind="bar")
plt.title("Investor Age Group Distribution")
plt.xlabel("Age Group")
plt.ylabel("Number of Transactions")
plt.tight_layout()
plt.savefig(charts_folder / "investor_age_distribution.png")
plt.show()

# Chart 3: Monthly transaction trend
plt.figure(figsize=(12, 6))
monthly.plot(marker="o")
plt.title("Monthly Transaction Amount Trend")
plt.xlabel("Month")
plt.ylabel("Transaction Amount (INR)")
plt.grid(True)
plt.tight_layout()
plt.savefig(charts_folder / "monthly_transaction_trend.png")
plt.show()

print("\nCharts saved successfully!")
print("\nINVESTOR TRANSACTIONS EDA COMPLETED!")