# 🛒 Olist E-Commerce Data Warehouse

## 📌 Overview

This project implements an **end-to-end Data Warehouse solution** using Python and SQL Server.

It simulates a real-world Data Engineering workflow including:

* Data Cleaning
* Data Modeling (Star Schema)
* ETL Pipeline Development
* Incremental Loading
* UPSERT Logic
* Performance Optimization

Dataset used:
Olist Brazilian E-Commerce Dataset

---

## 🏗️ Data Architecture

### 🔹 Data Sources (CSV Files)

* Orders
* Order Items
* Payments
* Customers
* Products
* Sellers

---

### 🔹 Data Warehouse Design (Star Schema)

#### Dimensions

* Dim_Customers
* Dim_Products
* Dim_Sellers
* Dim_Date

#### Fact Table

* Fact_Order_Items

**Grain:**

> One row per order item

---

## 🔄 ETL Pipeline

### 1️⃣ Data Cleaning (Python)

* Removed duplicates
* Handled missing values
* Converted date formats
* Aggregated payments

---

### 2️⃣ Full Load

* Initial loading of all dimension and fact tables

---

### 3️⃣ Incremental Load (Date-Based)

* Loads new records using `MAX(date_key)`

---

### 4️⃣ Incremental Load (Business Key-Based)

* Loads only new `order_id` values
* Prevents duplication

---

### 5️⃣ UPSERT (MERGE)

* Insert new records
* Update existing records when data changes

---

## 🔐 Data Validation

* Duplicate checks (order_id + order_item_id)
* Null foreign key validation
* Row count comparison
* Revenue consistency checks

---

## ⚡ Performance Optimization

Indexes were created on:

* customer_key
* product_key
* seller_key
* date_key
* (order_id, order_item_id) → UNIQUE

---

## 📊 Sample Query

```sql
SELECT d.year, d.month, SUM(f.price) AS total_revenue
FROM Fact_Order_Items f
JOIN Dim_Date d
    ON f.date_key = d.date_key
GROUP BY d.year, d.month
ORDER BY d.year, d.month;
```

---

## 🛠️ Technologies Used

* Python (Pandas)
* SQL Server
* ETL Pipelines
* Data Modeling (Star Schema)
* Incremental Loading
* MERGE (UPSERT)
* Indexing

---

## 🎯 Key Skills Demonstrated

* Data Warehouse Design
* ETL Development
* Incremental Data Processing
* Data Validation
* Performance Optimization
* Production-Level Data Pipelines

---

## 🚀 Project Status

✅ Completed
✅ Fully Validated
✅ Production-Ready

---

## 📎 Future Improvements

* Add Power BI Dashboard
* Migrate to Cloud (Azure / AWS)
* Implement PySpark for Big Data

---

## 👨‍💻 Author

**[Your Name]**
Data Engineering Enthusiast
