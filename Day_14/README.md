# Day 14 - Big Data & Apache Spark (PySpark)

## Overview

This project introduces the basics of Big Data and Apache Spark using PySpark. It demonstrates how to read CSV files, perform DataFrame operations, apply transformations, validate data quality, and process large datasets efficiently.

---

## Learning Objectives

- Understand Big Data concepts
- Learn Apache Spark fundamentals
- Create and use a SparkSession
- Read CSV files into Spark DataFrames
- Perform DataFrame operations
- Apply GroupBy and aggregations
- Perform DataFrame joins
- Use Window Functions
- Create User Defined Functions (UDFs)
- Implement basic data quality checks
- Build a simple validation framework
- Process large datasets with Spark

---

## Prerequisites

- Python 3.x
- Java (JDK 17 or later)
- Apache Spark (via PySpark)

Install the required packages:

```bash
pip install -r requirements.txt
```

or

```bash
pip install pyspark pandas great_expectations
```

---

## Scripts

| Script | Description |
|--------|-------------|
| `01_spark_setup.py` | Create and verify SparkSession |
| `02_read_csv.py` | Read CSV files and display schema/data |
| `03_dataframe_operations.py` | Perform select, filter, and sort operations |
| `04_groupby.py` | Perform GroupBy and aggregation functions |
| `05_joins.py` | Join employee and sales datasets |
| `06_window_functions.py` | Apply ranking using window functions |
| `07_udf.py` | Create and use a User Defined Function (UDF) |
| `08_data_quality.py` | Check for missing values, duplicates, and invalid data |
| `09_validation_framework.py` | Validate data using assertion checks |
| `10_large_dataset_processing.py` | Process and analyze a large dataset |

---

## Datasets

- **employees.csv** – Employee information
- **sales.csv** – Sales transactions
- **large_sales.csv** – Large dataset for Spark processing

---

## Concepts Covered

- Big Data Basics
- Apache Spark
- Spark DataFrames
- DataFrame Transformations
- Aggregations
- Joins
- Window Functions
- User Defined Functions (UDFs)
- Data Quality Validation
- Large Dataset Processing


## Technologies Used

- Python
- PySpark
- Pandas
- Great Expectations
- VS Code
- Git & GitHub

---

