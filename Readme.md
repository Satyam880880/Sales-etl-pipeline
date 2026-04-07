# 🚀 Sales Data ETL Pipeline with FastAPI (SQLite)

## 📌 Overview

This project demonstrates a complete **ETL (Extract, Transform, Load) pipeline** built using Python and SQLite, along with a REST API using FastAPI.

The pipeline processes raw sales data from a CSV file, cleans and transforms it, and loads it into a SQLite database with support for **incremental data loading**.

---

## 🛠️ Tech Stack

* Python 🐍
* Pandas
* SQLite (built-in)
* FastAPI
* Uvicorn

---

## 📂 Project Structure

```
project/
│── data/
│   └── sales.csv
│
│── db/
│   └── db.py
│
│── etl/
│   └── etl.py
│
│── api/
│   └── main.py
│
│── requirements.txt
│── README.md
│── sales.db (auto-created)
│── etl.log
```

---

## ⚙️ Features

* ✅ Data Extraction from CSV
* ✅ Data Cleaning (null + duplicates removed)
* ✅ Data Transformation (date formatting, type casting)
* ✅ SQLite Database Integration
* ✅ Automatic Table Creation
* ✅ Incremental Load (only new data inserted)
* ✅ Logging for ETL process
* ✅ REST API for data access

---

## 🔄 ETL Workflow

### 1. Extract

* Reads data from `sales.csv` using Pandas

### 2. Transform

* Removes null values and duplicates
* Converts `date` to `YYYY-MM-DD` format
* Ensures correct data types

### 3. Load

* Loads cleaned data into SQLite database
* Creates table if not exists
* Performs **incremental load** using max date

---

## 🚀 How to Run

### 1. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run ETL Pipeline

```bash
python -m etl.etl
```

### 4. Start API Server

```bash
uvicorn api.main:app --reload
```

### 5. Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## 📊 API Endpoints

### 🔹 Get All Sales Data

```
GET /sales
```

### 🔹 Get Top 5 Products by Revenue

```
GET /top-products
```

---

## 📌 Sample Output

### `/top-products`

```json
{
  "top_products": [
    ["Laptop", 50000],
    ["Phone", 30000]
  ]
}
```

---

## 🧠 Key Learnings

* Built end-to-end ETL pipeline
* Implemented incremental data loading
* Worked with SQLite database operations
* Developed REST APIs using FastAPI
* Applied data cleaning & transformation techniques

---

## 📈 Future Improvements

* Add Docker support
* Deploy API on cloud (AWS / Render)
* Add authentication
* Add data visualization dashboard

---

## 👨‍💻 Author

Satyam Maurya
(Data Engineering Enthusiast 🚀)
