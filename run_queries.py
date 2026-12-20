
import sqlite3
import pandas as pd
import os

DB_PATH = "database/bluestock_mf.db"
SQL_PATH = "database/queries.sql"

conn = sqlite3.connect(DB_PATH)

with open(SQL_PATH, "r", encoding="utf-8") as file:
    sql_content = file.read()

queries = [
    q.strip()
    for q in sql_content.split(";")
    if q.strip()
]

print("=" * 75)
print("BLUESTOCK MUTUAL FUND - SQL ANALYTICS REPORT")
print("=" * 75)

for i, query in enumerate(queries, start=1):
    print(f"\nQUERY {i}")
    print("-" * 75)

    try:
        result = pd.read_sql_query(query, conn)

        print("Rows returned:", len(result))
        print(result.to_string(index=False))

    except Exception as e:
        print("ERROR:", e)

conn.close()

print("\n" + "=" * 75)
print("SQL ANALYSIS COMPLETED")
print("=" * 75)
