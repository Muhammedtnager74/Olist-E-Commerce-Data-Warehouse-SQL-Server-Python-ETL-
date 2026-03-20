import pandas as pd
from sqlalchemy import create_engine

# 1.Read CSV
df = pd.read_csv("F:\Olist E-Commerce ETL Pipeline/olist_sellers_dataset.csv")

# 2.Select needed columns
df = df[["seller_id", "seller_city", "seller_state"]]

# 3.Remove duplicates
df = df.drop_duplicates(subset=["seller_id"])

# 4.Connect to SQL Server
engine = create_engine(
    "mssql+pyodbc://localhost/OlistDW?driver=ODBC+Driver+17+for+SQL+Server"
)

print("Rows before load:", len(df))

# 5.Load
df.to_sql(name="Dim_Sellers", con=engine, if_exists="append", index=False)

print("Dim_Sellers loaded successfully!")
