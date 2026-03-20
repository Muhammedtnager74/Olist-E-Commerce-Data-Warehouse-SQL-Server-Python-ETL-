import pandas as pd
from sqlalchemy import create_engine

# 1️⃣ Read orders to get date range
orders = pd.read_csv("F:\Olist E-Commerce ETL Pipeline/olist_orders_dataset.csv")

# إزالة المسافات من أسماء الأعمدة
orders.columns = orders.columns.str.strip()

orders['order_purchase_timestamp'] = pd.to_datetime(
    orders['order_purchase_timestamp']
)

min_date = orders["order_purchase_timestamp"].min().date()
max_date = orders["order_purchase_timestamp"].max().date()

# 2️⃣ Generate date range
date_range = pd.date_range(start=min_date, end=max_date)

df = pd.DataFrame()
df["full_date"] = date_range
df["date_key"] = df["full_date"].dt.strftime("%Y%m%d").astype(int)
df["year"] = df["full_date"].dt.year
df["month"] = df["full_date"].dt.month
df["day"] = df["full_date"].dt.day
df["quarter"] = df["full_date"].dt.quarter

df = df[["date_key", "full_date", "year", "month", "day", "quarter"]]

# 3️⃣ Connect to SQL Server
engine = create_engine(
    "mssql+pyodbc://localhost/OlistDW?driver=ODBC+Driver+17+for+SQL+Server"
)

print("Rows before load:", len(df))

# 4️⃣ Load
df.to_sql(name="Dim_Date", con=engine, if_exists="append", index=False)

print("Dim_Date loaded successfully!")
