import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load scheme returns
base_folder = Path(__file__).resolve().parent
data_folder = base_folder / "data" / "cleaned"

file = data_folder / "scheme_returns_analysis.csv"
df = pd.read_csv(file)

# Top 10 schemes by 1-year return
top_10 = df.nlargest(10, "1_year_return_pct")

plt.figure(figsize=(12, 7))

plt.barh(
    top_10["scheme_name"],
    top_10["1_year_return_pct"]
)

plt.xlabel("1-Year Return (%)")
plt.ylabel("Mutual Fund Scheme")
plt.title("Top 10 Mutual Fund Schemes - 1-Year Returns")
plt.gca().invert_yaxis()

plt.tight_layout()

# Save chart
output_folder = base_folder / "charts"
output_folder.mkdir(exist_ok=True)

plt.savefig(
    output_folder / "top_10_scheme_returns.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Compare 3-year returns
top_10_3yr = df.nlargest(10, "3_year_return_pct")

plt.figure(figsize=(12, 7))

plt.barh(
    top_10_3yr["scheme_name"],
    top_10_3yr["3_year_return_pct"]
)

plt.xlabel("3-Year Point-to-Point Return (%)")
plt.ylabel("Mutual Fund Scheme")
plt.title("Top 10 Mutual Fund Schemes - 3-Year Returns")
plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    output_folder / "top_10_scheme_3year_returns.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("RETURN VISUALIZATION COMPLETED!")
print("Charts saved in:", output_folder)