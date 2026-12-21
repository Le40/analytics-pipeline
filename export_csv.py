
from pathlib import Path

import pandas as pd
import pyodbc

from src.config import CONNECTION_STRING


OUTPUT_DIR = Path("exports")
OUTPUT_DIR.mkdir(exist_ok=True)

with pyodbc.connect(CONNECTION_STRING) as conn:
    cursor = conn.cursor()

    # Discover all tables in the DWH schema
    cursor.execute("""
        SELECT TABLE_NAME
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_SCHEMA = 'dw'
          AND TABLE_TYPE = 'BASE TABLE'
        ORDER BY TABLE_NAME
    """)

    tables = [row[0] for row in cursor.fetchall()]

    for table in tables:
        cursor.execute(f"SELECT * FROM dw.[{table}]")

        columns = [column[0] for column in cursor.description]
        rows = cursor.fetchall()

        df = pd.DataFrame.from_records(
            rows,
            columns=columns
        )

        output_file = OUTPUT_DIR / f"{table}.tsv"
        df.to_csv(output_file, sep="\t", index=False, encoding="utf-8")

        print(f"{table}: {len(df):,} rows exported")

print(f"\nCompleted. Files saved to: {OUTPUT_DIR.resolve()}")
