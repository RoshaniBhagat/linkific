# ETL Pipeline Documentation

## 1. ETL Overview

The ETL process consists of three major stages:

Extract
Transform
Load

---

# 2. Extract

The extraction stage reads source datasets.

Typical source files include:

- customers.csv
- products.csv
- sales.csv
- orders.csv

Python/Pandas is used to read the source data.

Example:

```python
import pandas as pd

customers = pd.read_csv("data/customers.csv")
products = pd.read_csv("data/products.csv")
sales = pd.read_csv("data/sales.csv")