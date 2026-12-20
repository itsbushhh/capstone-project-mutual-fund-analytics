
import sqlite3
import pandas as pd
import os

# Project paths
DATA_FOLDER = "data/processed"
DB_FOLDER = "database"
DB_PATH = os.path.join(DB_FOLDER, "bluestock_mf.db")
SCHEMA_PATH = os.path.join(DB_FOLDER, "schema.sql")

# CSV filenames and corresponding SQL tables
datasets = {
    "fund_master": "1788499983024-b042c300-01_fund_master.csv",
    "nav_history": "1788499983331-4389156d-02_nav_history.csv",
    "investor_transactions": "1788499980509-304c1255-08_investor_transactions.csv",
    "portfolio_holdings": "1788499982117-e3d6ab98-09_portfolio_holdings.csv",
    "benchmark_indices": "1788499982615-f9647ab2-10_benchmark_indices.csv",
    "aum_by_fund_house": "1788499984134-b0cbf625-03_aum_by_fund_house.csv",
    "monthly_sip_inflows": "1788499984405-d702a6c6-04_monthly_sip_inflows.csv",
    "category_inflows": "1788499984721-4b860901-05_category_inflows.csv",
    "industry_folio_count": "1788499985036-da4a0c4a-06_industry_folio_count.csv",
    "scheme_performance": "1788499985420-bb134abf-07_scheme_performance.csv"
}

os.makedirs(DB_FOLDER, exist_ok=True)

print("=" * 65)
print("BLUESTOCK MUTUAL FUND DATABASE CREATION")
print("=" * 65)

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")

try:
    # Create database tables
    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        schema = file.read()

    conn.executescript(schema)

    print("\nDatabase schema created successfully!")

    total_rows = 0

    # Load all CSV datasets
    for table_name, filename in datasets.items():

        file_path = os.path.join(DATA_FOLDER, filename)

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Missing dataset: {filename}")

        df = pd.read_csv(file_path)

        df.to_sql(
            table_name,
            conn,
            if_exists="append",
            index=False
        )

        row_count = conn.execute(
            f"SELECT COUNT(*) FROM {table_name}"
        ).fetchone()[0]

        total_rows += row_count

        print(f"\nLoaded: {table_name}")
        print(f"Rows: {row_count}")

    # Database validation
    print("\n" + "=" * 65)
    print("DATABASE VALIDATION")
    print("=" * 65)

    tables = conn.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
        ORDER BY name
    """).fetchall()

    print("\nTotal Tables:", len(tables))

    for (table,) in tables:
        count = conn.execute(
            f'SELECT COUNT(*) FROM "{table}"'
        ).fetchone()[0]

        print(f"{table}: {count} records")

    # Check foreign key violations
    violations = conn.execute(
        "PRAGMA foreign_key_check"
    ).fetchall()

    print("\nForeign Key Violations:", len(violations))
    print("Total Records Loaded:", total_rows)

    if violations:
        print("WARNING: Foreign key violations detected.")
    else:
        print("Foreign key validation successful!")

    print("\nDatabase created at:", DB_PATH)

except Exception as e:
    conn.rollback()
    print("\nERROR:", e)
    raise

finally:
    conn.close()

print("\nDATABASE CREATION COMPLETED!")
