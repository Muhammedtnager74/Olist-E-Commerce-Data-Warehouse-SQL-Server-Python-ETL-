import pandas as pd
from sqlalchemy import create_engine, text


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


#  Load Dimension Keys


dim_customers = pd.read_sql(
    "SELECT customer_key, customer_id FROM Dim_Customers", engine
)
dim_products = pd.read_sql("SELECT product_key, product_id FROM Dim_Products", engine)
dim_sellers = pd.read_sql("SELECT seller_key, seller_id FROM Dim_Sellers", engine)

merged_df = merged_df.merge(dim_customers, on="customer_id", how="left")
merged_df = merged_df.merge(dim_products, on="product_id", how="left")
merged_df = merged_df.merge(dim_sellers, on="seller_id", how="left")


#  Select Final Fact Columns


fact_df = merged_df[
    [
        "order_id",
        "order_item_id",
        "customer_key",
        "product_key",
        "seller_key",
        "date_key",
        "price",
        "freight_value",
        "payment_value",
    ]
]

print("Rows prepared for UPSERT:", len(fact_df))

#  Load into Staging Table

fact_df.to_sql(
    name="Staging_Fact_Order_Items", con=engine, if_exists="replace", index=False
)

print("Data loaded into staging.")


#  Execute MERGE (UPSERT)

merge_sql = """
MERGE Fact_Order_Items AS target
USING Staging_Fact_Order_Items AS source
ON target.order_id = source.order_id
   AND target.order_item_id = source.order_item_id

WHEN MATCHED THEN
    UPDATE SET
        target.customer_key = source.customer_key,
        target.product_key = source.product_key,
        target.seller_key = source.seller_key,
        target.date_key = source.date_key,
        target.price = source.price,
        target.freight_value = source.freight_value,
        target.payment_value = source.payment_value

WHEN NOT MATCHED THEN
    INSERT (
        order_id,
        order_item_id,
        customer_key,
        product_key,
        seller_key,
        date_key,
        price,
        freight_value,
        payment_value
    )
    VALUES (
        source.order_id,
        source.order_item_id,
        source.customer_key,
        source.product_key,
        source.seller_key,
        source.date_key,
        source.price,
        source.freight_value,
        source.payment_value
    );
"""

with engine.begin() as conn:
    conn.execute(text(merge_sql))

print("UPSERT completed successfully!")

#  Clean Staging

with engine.begin() as conn:
    conn.execute(text("TRUNCATE TABLE Staging_Fact_Order_Items"))

print("Staging table cleaned.")
