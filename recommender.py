
import pandas as pd
import os

project_path = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(project_path, "data", "processed")

fund_df = pd.read_csv(
    os.path.join(data_path, "1788499983024-b042c300-01_fund_master.csv")
)

scorecard = pd.read_csv(
    os.path.join(data_path, "fund_scorecard.csv")
)

data = fund_df.merge(
    scorecard[["amfi_code", "Sharpe_Ratio"]],
    on="amfi_code",
    how="inner"
)

risk_mapping = {
    "Low": ["Low"],
    "Moderate": ["Moderate"],
    "High": ["High", "Moderately High", "Very High"]
}

risk = input("Enter risk appetite (Low / Moderate / High): ").strip().title()

if risk not in risk_mapping:
    print("Invalid risk appetite.")
else:
    result = data[
        data["risk_category"].isin(risk_mapping[risk])
    ].sort_values("Sharpe_Ratio", ascending=False).head(3)

    print("\\nTop 3 recommendations for", risk, "risk appetite:")
    print(result[["scheme_name", "risk_category", "Sharpe_Ratio"]].to_string(index=False))
