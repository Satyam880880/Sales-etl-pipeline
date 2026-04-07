import pandas as pd
from db.db import get_connection
import logging

logging.basicConfig(filename='etl.log', level=logging.INFO)

def run_etl():
    try:
        # -----------------------------
        # Step 1: Extract
        # -----------------------------
        df = pd.read_csv("data/sales.csv")

        # -----------------------------
        # Step 2: Transform
        # -----------------------------
        df.dropna(inplace=True)           # Remove nulls
        df.drop_duplicates(inplace=True)  # Remove duplicates
        # Convert date to string format for SQLite
        df['date'] = pd.to_datetime(df['date']).dt.strftime('%Y-%m-%d')
        df['amount'] = df['amount'].astype(float)

        # -----------------------------
        # Step 3: Load
        # -----------------------------
        conn = get_connection()
        cur = conn.cursor()

        # Create table if it doesn't exist
        cur.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            product TEXT,
            category TEXT,
            amount REAL,
            customer_id INTEGER
        )
        """)
        conn.commit()

        # Incremental load: get last date in DB
        cur.execute("SELECT MAX(date) FROM sales")
        last_date = cur.fetchone()[0]

        if last_date:
            df = df[df['date'] > last_date]

        # Insert rows safely
        for _, row in df.iterrows():
            cur.execute(
                """INSERT INTO sales (date, product, category, amount, customer_id)
                   VALUES (?, ?, ?, ?, ?)""",
                (row['date'], row['product'], row['category'], row['amount'], row['customer_id'])
            )

        conn.commit()
        cur.close()
        conn.close()

        logging.info(f"ETL completed, {len(df)} records loaded")
        print(f"ETL completed, {len(df)} records loaded ✅")

    except Exception as e:
        logging.error(f"Error: {e}")
        print("Error:", e)

if __name__ == "__main__":
    run_etl()