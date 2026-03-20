import pandas as pd
from sqlalchemy import create_engine

# ===== 1. Read CSV =====
df = pd.read_csv("F:\Olist E-Commerce ETL Pipeline/olist_products_dataset.csv")

# ===== 2. Select needed columns =====
df = df[
    [
        "product_id",
        "product_category_name",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm",
    ]
]

# ===== 3. Remove duplicates =====
df = df.drop_duplicates(subset=["product_id"])

# ===== 4. Handle missing category =====
df["product_category_name"] = df["product_category_name"].fillna("Unknown")

# ===== 5. Connect to SQL Server =====
engine = create_engine(
    "mssql+pyodbc://localhost/OlistDW?driver=ODBC+Driver+17+for+SQL+Server"
)

# ===== 6. Load =====
print("Rows before load:", len(df))

df.to_sql(name="Dim_Products", con=engine, if_exists="append", index=False)
print("Dim_Products loaded successfully!")
