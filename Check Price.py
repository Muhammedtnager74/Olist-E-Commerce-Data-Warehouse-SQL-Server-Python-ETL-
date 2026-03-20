import pandas as pd
from sqlalchemy import create_engine

# =========================================
# 1️⃣ Load Source CSV Files
# =========================================

order_items = pd.read_csv(
    "F:\Olist E-Commerce ETL Pipeline/olist_order_items_dataset.csv"
)
orders = pd.read_csv("F:\Olist E-Commerce ETL Pipeline/olist_orders_dataset.csv")
payments = pd.read_csv(
    "F:\Olist E-Commerce ETL Pipeline/olist_order_payments_dataset.csv"
)

# =========================================
# 2️⃣ Aggregate Payments (Important!)
# =========================================

payments_agg = payments.groupby("order_id", as_index=False)["payment_value"].sum()

# =========================================
# 3️⃣ Merge order_items + orders
# =========================================

merged_df = order_items.merge(
    orders[["order_id", "customer_id", "order_purchase_timestamp"]],
    on="order_id",
    how="left",
)

# =========================================
# 4️⃣ Merge with aggregated payments
# =========================================

merged_df = merged_df.merge(payments_agg, on="order_id", how="left")

# =========================================
# 5️⃣ Convert Date
# =========================================

merged_df["order_purchase_timestamp"] = pd.to_datetime(
    merged_df["order_purchase_timestamp"]
)

merged_df["date_key"] = (
    merged_df["order_purchase_timestamp"].dt.strftime("%Y%m%d").astype(int)
)

# =========================================
# 6️⃣ Connect to SQL Server
# =========================================

engine = create_engine(
    "mssql+pyodbc://localhost/OlistDW?driver=ODBC+Driver+17+for+SQL+Server"
)

# =========================================
# 7️⃣ Load Dimensions from DB
# =========================================

dim_customers = pd.read_sql(
    "SELECT customer_key, customer_id FROM Dim_Customers", engine
)
dim_products = pd.read_sql("SELECT product_key, product_id FROM Dim_Products", engine)
dim_sellers = pd.read_sql("SELECT seller_key, seller_id FROM Dim_Sellers", engine)

# =========================================
# 8️⃣ Merge with Dimensions to get Surrogate Keys
# =========================================

merged_df = merged_df.merge(dim_customers, on="customer_id", how="left")
merged_df = merged_df.merge(dim_products, on="product_id", how="left")
merged_df = merged_df.merge(dim_sellers, on="seller_id", how="left")

# =========================================
# 9️⃣ Select Final Fact Columns
# =========================================

fact_df = merged_df[
    [
        "order_id",
        "customer_key",
        "product_key",
        "seller_key",
        "date_key",
        "price",
        "freight_value",
        "payment_value",
    ]
]

print("Rows before load:", len(fact_df))

# # =========================================
# # 🔟 Load into Fact Table
# # =========================================

# fact_df.to_sql(
#     name="Fact_Order_Items",
#     con=engine,
#     if_exists="append",
#     index=False
# )

print("Fact_Order_Items loaded successfully!")


print(order_items["price"].sum())
