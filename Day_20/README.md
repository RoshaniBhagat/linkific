# Day 20 - Synthetic Data Generation using Faker

## Objective
Generate realistic synthetic datasets using the Faker library and load them into PostgreSQL.

---

## Technologies Used

- Python 3
- Faker
- Pandas
- SQLAlchemy
- PostgreSQL

---

## Install Required Packages

```bash
pip install faker pandas sqlalchemy psycopg2-binary
```
## Steps to Run

### 1. Install Packages

```bash
pip install faker pandas sqlalchemy psycopg2-binary
```

### 2. Generate Sample Faker Data

```bash
python scripts/faker_examples.py
```

### 3. Generate E-commerce Dataset

```bash
python scripts/ecommerce_generator.py
```

### 4. Generate HR Dataset

```bash
python scripts/hr_generator.py
```

### 5. Generate Finance Dataset

```bash
python scripts/finance_generator.py
```

### 6. Create PostgreSQL Database

```sql
CREATE DATABASE day14_synthetic_data;
```

### 7. Run SQL Schema Files

```sql
\i sql/ecommerce_schema.sql
\i sql/hr_schema.sql
\i sql/finance_schema.sql
\i sql/indexes.sql
```

### 8. Load Data into PostgreSQL

```bash
python scripts/database_loader.py
```

### 9. Validate Data

```bash
python scripts/validate_data.py
```

---

## Generated Datasets

### E-commerce
- Customers
- Products
- Orders

### HR
- Departments
- Employees

### Finance
- Accounts
- Transactions
- Loans

---

## Features

- Generate realistic fake data
- Faker library providers
- Customer records
- Employee records
- Financial records
- Foreign key relationships
- Random dates
- CSV generation
- PostgreSQL loading
- Data validation
- Index creation

---

## Deliverables

- Synthetic data scripts
- Three sample databases
- CSV datasets
- SQL schema files
- Validation script
- Database loader
- README documentation

---

