import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned Fund Master dataset
base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"

file = next(data_folder.glob("*fund_master*.csv"))
df = pd.read_csv(file)

print("=" * 50)
print("FUND MASTER - EXPLORATORY DATA ANALYSIS")
print("=" * 50)

# Basic information
print("\nDataset Shape:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())

# Fund house analysis
print("\nFunds by Fund House:")
print(df["fund_house"].value_counts())

# Category analysis
print("\nFunds by Category:")
print(df["category"].value_counts())

# Risk analysis
print("\nFunds by Risk Category:")
print(df["risk_category"].value_counts())

# Expense ratio analysis
print("\nExpense Ratio Summary:")
print(df["expense_ratio_pct"].describe())

# Visualizations
df["category"].value_counts().plot(
    kind="bar",
    title="Number of Mutual Funds by Category"
)
plt.xlabel("Category")
plt.ylabel("Number of Funds")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

df["risk_category"].value_counts().plot(
    kind="bar",
    title="Mutual Funds by Risk Category"
)
plt.xlabel("Risk Category")
plt.ylabel("Number of Funds")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("\nFUND MASTER EDA COMPLETED!")