
import sqlite3
import os

DB_PATH = "database/bluestock_mf.db"
OUTPUT_PATH = "reports/data_dictionary.md"

conn = sqlite3.connect(DB_PATH)

tables = conn.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
      AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""").fetchall()

descriptions = {
    "fund_master": "Master information about mutual fund schemes.",
    "nav_history": "Historical Net Asset Value records for schemes.",
    "investor_transactions": "Investor SIP, lump sum and redemption transactions.",
    "portfolio_holdings": "Stocks and sector allocations held by schemes.",
    "benchmark_indices": "Historical benchmark index closing values.",
    "aum_by_fund_house": "Assets Under Management by fund house.",
    "monthly_sip_inflows": "Monthly SIP inflows and account statistics.",
    "category_inflows": "Category-wise monthly net mutual fund inflows.",
    "industry_folio_count": "Mutual fund industry folio statistics.",
    "scheme_performance": "Returns, risk indicators and ratings of schemes."
}

lines = [
    "# Bluestock Mutual Fund Analytics",
    "",
    "## Data Dictionary",
    "",
    "This document describes the 10 SQLite database tables, "
    "their columns, data types and purposes.",
    ""
]

for (table,) in tables:
    columns = conn.execute(
        f'PRAGMA table_info("{table}")'
    ).fetchall()

    count = conn.execute(
        f'SELECT COUNT(*) FROM "{table}"'
    ).fetchone()[0]

    lines.append(f"## {table}")
    lines.append("")
    lines.append(descriptions.get(table, "Database table."))
    lines.append("")
    lines.append(f"**Total records:** {count}")
    lines.append("")
    lines.append("| Column | Data Type | Primary Key |")
    lines.append("|---|---|---|")

    for col in columns:
        name = col[1]
        dtype = col[2]
        primary_key = "Yes" if col[5] else "No"

        lines.append(
            f"| {name} | {dtype} | {primary_key} |"
        )

    lines.append("")

os.makedirs("reports", exist_ok=True)

with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    file.write("\n".join(lines))

conn.close()

print("Data dictionary created successfully!")
print("Location:", OUTPUT_PATH)
