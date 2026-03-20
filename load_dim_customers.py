import pandas as pd
from sqlalchemy import create_engine

# ===== 1. Read CSV =====
df = pd.read_csv("F:\Olist E-Commerce ETL Pipeline/olist_customers_dataset.csv")

# ===== 2. Select needed columns =====
df = df[["customer_id", "customer_city", "customer_state"]]

# ===== 3. Remove duplicates =====
df = df.drop_duplicates(subset=["customer_id"])

# ===== 4. Create SQL Server connection =====
engine = create_engine(
    "mssql+pyodbc://localhost/OlistDW?driver=ODBC+Driver+17+for+SQL+Server"
)

# ===== 5. Load into SQL Server =====
df.to_sql(name="Dim_Customers", con=engine, if_exists="append", index=False)
print("Rows before load:", len(df))
print("Dim_Customers loaded successfully!")
