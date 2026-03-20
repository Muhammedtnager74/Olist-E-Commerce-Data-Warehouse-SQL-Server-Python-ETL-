CREATE DATABASE OlistDW;
GO

USE OlistDW;
GO
---------------------------------
CREATE TABLE Dim_Customers (
    customer_key INT IDENTITY(1,1) PRIMARY KEY,
    customer_id NVARCHAR(50) UNIQUE,
    customer_city NVARCHAR(100),
    customer_state NVARCHAR(50)
);
---------------------------------
CREATE TABLE Dim_Products (
    product_key INT IDENTITY(1,1) PRIMARY KEY,
    product_id NVARCHAR(50) UNIQUE,
    product_category_name NVARCHAR(100),
    product_weight_g FLOAT,
    product_length_cm FLOAT,
    product_height_cm FLOAT,
    product_width_cm FLOAT
);
--------------------------------
CREATE TABLE Dim_Sellers (
    seller_key INT IDENTITY(1,1) PRIMARY KEY,
    seller_id NVARCHAR(50) UNIQUE,
    seller_city NVARCHAR(100),
    seller_state NVARCHAR(50)
);
--------------------------------
CREATE TABLE Dim_Date (
    date_key INT PRIMARY KEY,
    full_date DATE,
    year INT,
    month INT,
    day INT,
    quarter INT
);
--------------------------------
CREATE TABLE Fact_Order_Items (
    fact_id INT IDENTITY(1,1) PRIMARY KEY,
    order_id NVARCHAR(50),

    product_key INT,
    seller_key INT,
    customer_key INT,
    date_key INT,

    price FLOAT,
    freight_value FLOAT,
    payment_value FLOAT,

    FOREIGN KEY (product_key) REFERENCES Dim_Products(product_key),
    FOREIGN KEY (seller_key) REFERENCES Dim_Sellers(seller_key),
    FOREIGN KEY (customer_key) REFERENCES Dim_Customers(customer_key),
    FOREIGN KEY (date_key) REFERENCES Dim_Date(date_key)
);

--===========================================================================
-- 1.
CREATE TABLE Staging_Fact_Order_Items (
    order_id NVARCHAR(50),
    order_item_id INT,
    customer_key INT,
    product_key INT,
    seller_key INT,
    date_key INT,
    price FLOAT,
    freight_value FLOAT,
    payment_value FLOAT
);
-- 2.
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

-- 3.
TRUNCATE TABLE Staging_Fact_Order_Items;
--====================================================

-- Foreign Keys Indexes
CREATE INDEX idx_fact_customer ON dbo.Fact_Order_Items(customer_key);
CREATE INDEX idx_fact_product  ON dbo.Fact_Order_Items(product_key);
CREATE INDEX idx_fact_seller   ON dbo.Fact_Order_Items(seller_key);
CREATE INDEX idx_fact_date     ON dbo.Fact_Order_Items(date_key);

-- Business Key Index
CREATE UNIQUE INDEX idx_fact_order_item 
ON dbo.Fact_Order_Items(order_id, order_item_id);