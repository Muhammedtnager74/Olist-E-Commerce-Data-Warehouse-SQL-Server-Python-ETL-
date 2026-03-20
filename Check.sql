SELECT TOP 10 * FROM Dim_Customers;

SELECT COUNT(*) FROM Dim_Customers;

SELECT TOP 5 customer_key, customer_id
FROM Dim_Customers;

SELECT customer_id, COUNT(*)
FROM Dim_Customers
GROUP BY customer_id
HAVING COUNT(*) > 1;
-----------------------------------------------
SELECT TOP 10 * FROM Dim_Products;

SELECT COUNT(*) FROM Dim_Products;
-----------------------------------------------
SELECT COUNT(*) FROM Dim_Sellers;
-----------------------------------------------
SELECT COUNT(*) FROM Dim_Date;
-----------------------------------------------
SELECT COUNT(*) FROM Fact_Order_Items;
-----------------------------------------------
--=============================================
-- Null Foreign Keys (Check) --> Should Be Zero
--=============================================
SELECT COUNT(*) 
FROM Fact_Order_Items
WHERE customer_key IS NULL
   OR product_key IS NULL
   OR seller_key IS NULL
   OR date_key IS NULL;


--=============================================
-- Check Price --> should be near result (Pricein python)
--=============================================
SELECT SUM(price) FROM Fact_Order_Items;

--=============================================
-- Duplicate Check --> Should Be Zero
--=============================================
SELECT order_id, order_item_id, COUNT(*)
FROM Fact_Order_Items
GROUP BY order_id, order_item_id
HAVING COUNT(*) > 1;

ALTER TABLE Fact_Order_Items
ADD order_item_id INT;
--=============================================
-- Date Integrity --> Range
--=============================================
SELECT MIN(date_key), MAX(date_key)
FROM Fact_Order_Items;

--============================================
SELECT MAX(date_key) FROM Fact_Order_Items;
--============================================
-- 1.Change Top 1 Manualy
-- 2.run (upsert_fact_order_items.py)

-- 3.
SELECT TOP 1 price
FROM dbo.Fact_Order_Items;
--> هيرجع السعر الأصلي من المصدر
--===========================================
-- Performance Test
SELECT d.year, d.month, SUM(f.price) AS total_revenue
FROM dbo.Fact_Order_Items f
JOIN dbo.Dim_Date d
    ON f.date_key = d.date_key
GROUP BY d.year, d.month
ORDER BY d.year, d.month;

-- Final Health Check
SELECT COUNT(*) FROM dbo.Fact_Order_Items;

-- Duplicate Protection Test
SELECT TOP 1 order_id, order_item_id
FROM dbo.Fact_Order_Items;

INSERT INTO dbo.Fact_Order_Items
(order_id, order_item_id)
VALUES ('00010242fe8c5a6d1ba2dd792cb16214', 1);


