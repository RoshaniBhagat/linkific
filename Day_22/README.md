# E-Commerce Analytics Platform

## Overview

The E-Commerce Analytics Platform is an end-to-end Data Engineering project that demonstrates how to build a complete analytics pipeline. The project extracts product and sales data from public APIs, transforms and validates the data, loads it into a PostgreSQL data warehouse, orchestrates the ETL workflow using Apache Airflow, and visualizes business insights using Power BI.

This project was developed as part of **Day 22 – Data Engineering Tasks**.

---

# Project Objectives

* Collect product and sales data from APIs
* Build an ETL pipeline using Python
* Store cleaned data in PostgreSQL
* Design a Star Schema data warehouse
* Perform automated data quality checks
* Orchestrate the ETL pipeline with Apache Airflow
* Build an interactive Power BI dashboard
* Document the complete architecture and workflow

---


# Data Sources

### Product Data

* Source: FakeStore API
* Data: Product information, category, price, ratings

### Sales Data

* Source: DummyJSON API
* Data: Sales transactions, customers, totals, quantities

---

# ETL Workflow

## Extract

* Fetch product data from API
* Fetch sales data from API
* Store raw data as CSV

## Transform

* Remove duplicate records
* Handle missing values
* Convert data types
* Generate cleaned datasets

## Load

* Load transformed data into PostgreSQL
* Populate dimension tables
* Populate fact table

---

# Data Warehouse Design

## Dimension Tables

### dim_products

* product_id
* product_name
* category
* price

### dim_customers

* customer_id
* customer_name

## Fact Table

### fact_sales

* sale_id
* customer_id
* total
* discounted_total
* total_products
* total_quantity

---

# Data Quality Checks

The pipeline performs the following validations:

* Duplicate record detection
* Missing value detection
* Negative price validation
* Negative sales validation
* Quality report generation
* Log file creation

---

# Apache Airflow Pipeline

The Airflow DAG executes the following tasks:

1. Extract Products
2. Extract Sales
3. Transform Data
4. Load into PostgreSQL
5. Run Data Quality Checks

---

# Power BI Dashboard

The dashboard includes:

### Executive Dashboard

* Total Sales
* Total Customers
* Total Orders
* Total Quantity Sold

### Sales Analysis

* Customer-wise Sales
* Discount Analysis
* Order Summary

### Product Analysis

* Product Categories
* Product Pricing
* Product Listing

---

# How to Run the Project

## 1. Clone the Repository

```bash
git clone <repository-url>
cd Day_22
```

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

Windows:

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create PostgreSQL Database

Create a database named:

```
ecommerce_dw
```

Run:

```
sql/create_tables.sql
```

---

## 5. Execute the ETL Pipeline

Run the scripts in the following order:

```bash
python scripts/extract_products.py
```

```bash
python scripts/extract_sales.py
```

```bash
python scripts/transform.py
```

```bash
python scripts/load.py
```

```bash
python scripts/quality_checks.py
```

---

## 6. Run Apache Airflow

Start Airflow and trigger the DAG:

```
ecommerce_etl_pipeline
```

---

## 7. Open Power BI

Connect Power BI to:

```
Database:
ecommerce_dw
```

Create the dashboard using the loaded warehouse tables.

---

# Project Deliverables

* End-to-End ETL Pipeline
* PostgreSQL Data Warehouse
* Star Schema
* Apache Airflow DAG
* Data Quality Validation
* Power BI Dashboard
* Project Documentation
* GitHub Repository


