from fastapi import FastAPI
from db.db import get_connection

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API Running"}

@app.get("/sales")
def get_sales():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM sales")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return {"data": data}

@app.get("/top-products")
def top_products():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT product, SUM(amount) as total
        FROM sales
        GROUP BY product
        ORDER BY total DESC
        LIMIT 5
    """)
    data = cur.fetchall()
    cur.close()
    conn.close()
    return {"top_products": data}