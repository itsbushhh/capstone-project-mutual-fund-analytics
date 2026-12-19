import requests
import pandas as pd
from pathlib import Path

# Folder to save downloaded NAV data
output_folder = Path("dataa/raw")
output_folder.mkdir(parents=True, exist_ok=True)

# Mutual fund scheme codes
schemes = {
    "HDFC_Top_100_Direct": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

print("================================")
print("MUTUAL FUND NAV DATA FETCHING")
print("================================")

for fund_name, scheme_code in schemes.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        # Extract NAV history
        nav_data = result["data"]

        df = pd.DataFrame(nav_data)

        # Save NAV data
        file_path = output_folder / f"{fund_name}_NAV.csv"
        df.to_csv(file_path, index=False)

        print("\nFund:", fund_name)
        print("Scheme Code:", scheme_code)
        print("Records:", len(df))
        print("Saved:", file_path)

    except Exception as e:
        print("\nError fetching", fund_name, ":", e)

print("\n================================")
print("NAV DATA FETCHING COMPLETED")
print("================================")