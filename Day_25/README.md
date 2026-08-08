# Day 25 – Transformation, Data Quality & Incremental ETL Pipeline

## Overview

Day 25 focuses on building a robust ETL pipeline with a dedicated transformation layer, data quality framework, incremental loading, change data capture (CDC), error handling, retry logic, and automated testing.

## Technologies Used

* Python
* Pandas
* PostgreSQL
* psycopg2
* Pytest
* SQL
* VS Code
* Git & GitHub

---

## Dataset

The project uses three CSV files.

### Customers

Contains customer information:

* Customer ID
* Name
* Email
* City
* Age

### Products

Contains product information:

* Product ID
* Product Name
* Category
* Price

### Orders

Contains transaction information:

* Order ID
* Customer ID
* Product ID
* Quantity
* Order Date
* Status

---

## ETL Pipeline

The complete pipeline follows this process:

```text
Raw CSV Data
     ↓
Data Extraction
     ↓
Data Transformation
     ↓
Data Cleaning
     ↓
Data Type Conversion
     ↓
Business Logic
     ↓
Data Quality Checks
     ↓
Change Data Capture
     ↓
New / Changed / Deleted Records
     ↓
Upsert / Delete Operations
     ↓
PostgreSQL
     ↓
Testing & Validation
```

---

## Transformation Layer

The transformation layer is implemented using Python and Pandas.

### Data Cleaning

The pipeline performs:

* Column name standardization
* String trimming
* Case standardization
* Duplicate removal
* Invalid record removal
* Missing mandatory field handling

### Type Conversion

The pipeline converts:

* IDs to integers
* Age to numeric
* Price to numeric
* Quantity to integer
* Order date to datetime

### Business Logic

Order revenue is calculated using:

```text
Revenue = Quantity × Product Price
```

### Joining Multiple Sources

Orders are joined with product data using:

```text
product_id
```

This allows the pipeline to obtain product prices and calculate revenue.

---

## Data Quality Framework

The project implements multiple data quality checks.

### 1. Null Value Checks

Checks mandatory fields for missing values.

Examples:

* Customer ID
* Customer name
* Customer email

### 2. Duplicate Detection

Detects duplicate:

* Customer IDs
* Product IDs
* Order IDs

### 3. Range Validation

Validates acceptable numeric ranges.

Examples:

```text
Age: 18–100
Price: >= 0
Quantity: >= 1
```

### 4. Format Validation

Customer email addresses are checked using a regular expression.

### 5. Referential Integrity

Orders are validated against:

* Customers
* Products

This ensures that every order references an existing customer and product.

---

## Incremental Loading

The pipeline supports incremental data processing instead of blindly inserting all records every time.

The process identifies:

```text
New Records
Changed Records
Deleted Records
```

These records are then processed appropriately.

---

## Change Data Capture

The CDC component compares source data with existing target data.

The comparison identifies:

### New Records

Records present in the source but not in the target.

### Changed Records

Records that exist in both source and target but contain different values.

### Deleted Records

Records present in the target but no longer present in the source.

This allows the ETL pipeline to process only the required changes.

---

## Upsert Logic

The project uses PostgreSQL upsert logic.

The operation follows:

```text
Record does not exist
        ↓
INSERT

Record already exists
        ↓
UPDATE
```

PostgreSQL's `ON CONFLICT` mechanism is used to prevent duplicate primary-key records.

---

## Delete Handling

Deleted records can be identified through CDC and removed from the target database using the delete handler.

This demonstrates how the pipeline can synchronize source and target datasets.

---

## Error Handling

The pipeline uses `try-except` blocks to safely handle failures.

Errors are:

* Captured
* Logged
* Reported in the terminal
* Prevented from silently failing

The main pipeline records failures in the log file.

---

## Logging

Python's `logging` module is used to maintain pipeline logs.

The log records events such as:

* Pipeline start
* Transformation completion
* Data loading
* Successful completion
* Pipeline failures

The log file is:

```text
logs/day25.log
```

---

## Retry Logic

A reusable retry decorator is implemented.

If an operation fails temporarily, the system retries the operation up to a configured number of attempts before finally raising the error.


---

## Email Alert Framework

An email alert module is included for notifying administrators when critical pipeline errors occur.

Email credentials are not hard-coded into the source code.

The system is designed to use environment variables such as:

```text
ALERT_EMAIL
ALERT_PASSWORD
ALERT_RECEIVER
```

Email alerts can be enabled when required.

---

## PostgreSQL Database

A new PostgreSQL database is created for this project:

```text
day25_etl
```

The project uses the following schema:

```text
day25
```

The main tables are:

```text
customers
products
orders
etl_audit
```

The `etl_audit` table is intended to maintain ETL execution information such as:

* Pipeline name
* Start time
* End time
* Records processed
* Records failed
* Status
* Error message

---

## Testing

Pytest is used for automated testing.

### Unit Tests

Unit tests verify individual components such as:

* Transformation logic
* Data quality checks
* Duplicate detection
* Range validation
* Email validation

### CDC Tests

CDC tests verify that the system correctly identifies new and deleted records.

### Integration Tests

Integration tests verify that multiple transformation components work together correctly.

The tests also verify that calculated revenue is produced correctly.

---

## Running the Project

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure PostgreSQL

Create the database:

```sql
CREATE DATABASE day25_etl;
```

Connect to the database and execute the table creation SQL script.

### 3. Configure the database connection

Update the PostgreSQL password in:

```text
database/connection.py
```

### 4. Run all tests

```bash
python -m pytest -v
```

### 5. Run the ETL pipeline

```bash
python main.py
```

### 6. Verify the PostgreSQL data

Example:

```sql
SELECT *
FROM day25.customers;
```

```sql
SELECT *
FROM day25.products;
```

```sql
SELECT *
FROM day25.orders;
```

### 7. Run validation queries

Execute the SQL validation script to verify:

* Record counts
* Revenue
* Duplicate records
* Invalid quantities
* Invalid prices
* Referential integrity

---

## Incremental Loading Demonstration

To test incremental processing:

1. Modify an existing customer in `customers.csv`.
2. Save the file.
3. Run the pipeline again.
4. Verify that the existing record is updated instead of creating a duplicate.

For example:

```text
Before:

1,Rahul Sharma,rahul@gmail.com,Bangalore,25

After:

1,Rahul Sharma,rahul@gmail.com,Mysore,26
```

Run:

```bash
python main.py
```

Then verify:

```sql
SELECT *
FROM day25.customers
WHERE customer_id = 1;
```

---

## Data Quality Demonstration

The data quality framework can also be tested using invalid data.

For example, change a product price to:

```text
-55000
```

Run:

```bash
python main.py
```

The range validation should identify the invalid price.

The original valid value should then be restored.

---

## Validation

The project validates the final database using SQL queries.

Important validation checks include:

```text
Customer record count
Product record count
Order record count
Total revenue
Revenue by product
Duplicate orders
Invalid quantities
Invalid prices
Customer referential integrity
Product referential integrity
```

A successful validation should show zero invalid references and zero duplicate primary-key records.

---

## Expected Outcome

After successful execution:

* Raw CSV data is transformed and cleaned.
* Data types are standardized.
* Order revenue is calculated.
* Multiple datasets are joined.
* Data quality checks are performed.
* New and changed records can be identified.
* Records can be inserted or updated incrementally.
* Deleted records can be handled.
* Errors are logged.
* Retry logic is available.
* Automated tests validate the implementation.
* Transformed data is loaded into PostgreSQL.
* SQL validation confirms the loaded data.

---


---

