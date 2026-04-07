import sqlite3

conn = sqlite3.connect("sales.db")
cur = conn.cursor()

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
conn.close()

print("Table created successfully ✅")