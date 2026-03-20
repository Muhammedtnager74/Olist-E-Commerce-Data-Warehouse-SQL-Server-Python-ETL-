import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "mssql+pyodbc://localhost/OlistDW?driver=ODBC+Driver+17+for+SQL+Server"
)


# Get Last Loaded Date from Fact


query = "SELECT MAX(date_key) AS max_date FROM Fact_Order_Items"
last_loaded_date = pd.read_sql(query, engine)["max_date"][0]

print("Last loaded date:", last_loaded_date)


# Reload Source Data (same as before)


order_items = pd.read_csv("F:\Olist E-Commerce ETL Pipeline/olist_order_items_dataset.csv")
orders = pd.read_csv("F:\Olist E-Commerce ETL Pipeline/olist_orders_dataset.csv")

orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])

orders["date_key"] = (
    orders["order_purchase_timestamp"].dt.strftime("%Y%m%d").astype(int)
)

# Merge
merged_df = order_items.merge(
    orders[["order_id", "customer_id", "date_key"]], on="order_id", how="left"
)


# Filter New Records Only


incremental_df = merged_df[merged_df["date_key"] > last_loaded_date]

print("New rows to insert:", len(incremental_df))


# Load Only New Rows


incremental_df.to_sql(
    name="Fact_Order_Items", con=engine, if_exists="append", index=False
)

print("Incremental Load Completed!")
