# Day 24 - Data Warehouse Implementation

## Overview

This project demonstrates the implementation of a Data Warehouse using the Star Schema approach. The objective is to build a centralized analytical database by creating dimension tables, fact tables, loading data through ETL processes, and validating the loaded data.

The project follows a standard Data Engineering workflow consisting of schema creation, dimension loading, fact loading, and data validation.

---


# Technologies Used

- Python 3.x
- PostgreSQL
- pgAdmin
- SQL
- VS Code
- psycopg2
- pandas

---

# Data Warehouse Design

The warehouse is designed using the **Star Schema**, where multiple dimension tables surround a central fact table.

### Dimension Tables

- Date Dimension
- Customer Dimension
- Product Dimension
- Store Dimension

### Fact Table

- Sales Fact

The fact table stores measurable business data, while the dimension tables provide descriptive information.

---

# Project Workflow

## Step 1 - Create Warehouse Schema

Create a dedicated schema for the data warehouse.

Tasks:

- Create warehouse schema
- Organize warehouse objects
- Prepare database for analytical storage

---

## Step 2 - Create Dimension Tables

Dimension tables store descriptive business information.

Examples include:

- Date
- Customer
- Product
- Store

Each table contains its own primary key and descriptive attributes.

---

## Step 3 - Create Fact Table

The fact table stores transactional or measurable data.

Typical measures include:

- Quantity Sold
- Sales Amount
- Profit
- Discount

Foreign keys reference the dimension tables.

---

## Step 4 - Define Relationships

Relationships are established between:

- Fact → Date
- Fact → Customer
- Fact → Product
- Fact → Store

This ensures referential integrity throughout the warehouse.

---

## Step 5 - Create Constraints and Indexes

Constraints improve data consistency.

Implemented constraints include:

- Primary Keys
- Foreign Keys
- NOT NULL Constraints

Indexes improve query performance for analytical workloads.

---

# Date Dimension

A Date Dimension is generated programmatically to provide a calendar reference.

Each record contains:

- Date Key
- Full Date
- Day
- Month
- Month Name
- Quarter
- Year
- Week Number
- Day Name
- Weekend Flag
- Holiday Flag
- Current Month Flag
- Current Year Flag

The Date Dimension supports efficient time-based reporting and analysis.

---

# Dimension Loading

Dimension loading follows the ETL process.

### Extract

Read data from source systems.

### Transform

- Remove duplicates
- Handle missing values
- Standardize formats
- Clean inconsistent data

### Load

Insert cleaned data into the corresponding dimension tables.

---

# Slowly Changing Dimensions (SCD)

The project supports Slowly Changing Dimensions to preserve historical information.

Typical handling includes:

- Detect changed records
- Update existing records when required
- Insert new versions if historical tracking is needed

---

# Fact Loading

Fact loading also follows ETL.

### Extract

Retrieve transactional data.

### Lookup

Find corresponding surrogate keys from dimension tables.

### Transform

Calculate business measures such as:

- Sales Amount
- Quantity
- Revenue

### Load

Insert records into the fact table using surrogate keys.

---

# Data Validation

Validation ensures warehouse accuracy.

The following checks are performed:

## Count Validation

Compare source record counts with warehouse record counts.

---

## Referential Integrity

Ensure every foreign key in the fact table exists in the corresponding dimension table.

---

## Data Quality Checks

Validate:

- Duplicate records
- NULL values
- Invalid keys
- Missing dimension references
- Incorrect measures

---

# How to Run the Project

### 1. Create the Warehouse Schema

Execute SQL scripts in the following order:

1. create_schema.sql
2. create_dimensions.sql
3. create_facts.sql
4. create_indexes.sql

---

### 2. Load Date Dimension

Run:

```bash
python etl/load_date_dimension.py
```

---

### 3. Load Other Dimensions

Run:

```bash
python etl/load_dimensions.py
```

---

### 4. Load Fact Table

Run:

```bash
python etl/load_facts.py
```

---

### 5. Perform Validation

Execute:

- validate_counts.sql
- validate_integrity.sql
- validate_quality.sql

Verify that all validation checks pass successfully.

---

# Expected Output

After successful execution:

- Warehouse schema created
- Dimension tables populated
- Date Dimension generated
- Fact table loaded
- Relationships established
- Constraints applied
- Indexes created
- Validation completed successfully

---

