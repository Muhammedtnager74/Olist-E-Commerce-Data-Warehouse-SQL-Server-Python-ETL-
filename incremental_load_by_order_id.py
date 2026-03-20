import pandas as pd
from sqlalchemy import create_engine


#  Connect to SQL Server


engine = create_engine(
    "mssql+pyodbc://localhost/OlistDW?driver=ODBC+Driver+17+for+SQL+Server"
)


#  Load Source CSV Files


order_items = pd.read_csv(
    "F:\Olist E-Commerce ETL Pipeline/olist_order_items_dataset.csv"
)
orders = pd.read_csv("F:\Olist E-Commerce ETL Pipeline/olist_orders_dataset.csv")
payments = pd.read_csv(
    "F:\Olist E-Commerce ETL Pipeline/olist_order_payments_dataset.csv"
)

#  Aggregate Payments


payments_agg = payments.groupby("order_id", as_index=False)["payment_value"].sum()

#  Merge Source Tables


merged_df = order_items.merge(
    orders[["order_id", "customer_id", "order_purchase_timestamp"]],
    on="order_id",
    how="left",
)

merged_df = merged_df.merge(payments_agg, on="order_id", how="left")

merged_df["order_purchase_timestamp"] = pd.to_datetime(
    merged_df["order_purchase_timestamp"]
)

merged_df["date_key"] = (
    merged_df["order_purchase_timestamp"].dt.strftime("%Y%m%d").astype(int)
)


#  Get Existing order_ids from Fact


existing_orders = pd.read_sql("SELECT DISTINCT order_id FROM Fact_Order_Items", engine)

existing_ids = set(existing_orders["order_id"])

#  Filter New Records

incremental_df = merged_df[~merged_df["order_id"].isin(existing_ids)]

print("New rows to insert:", len(incremental_df))

#  Load if Exists

if len(incremental_df) > 0:
    incremental_df.to_sql(
        name="Fact_Order_Items", con=engine, if_exists="append", index=False
    )
    print("Incremental Load Completed!")
else:
    print("No new records found.")
