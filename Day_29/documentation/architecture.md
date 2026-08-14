# System Architecture Documentation

## 1. Project Overview

This project implements an end-to-end data engineering and analytics system.

The system collects sales-related data, processes and transforms the data, stores it in a PostgreSQL analytical warehouse, and provides business insights through SQL analysis, Python analysis, and Power BI dashboards.

---

## 2. Architecture Flow

The overall architecture is:

Source Data
    ↓
Data Extraction
    ↓
Data Transformation
    ↓
Data Loading
    ↓
PostgreSQL Data Warehouse
    ↓
Analytical SQL Queries
    ↓
Power BI
    ↓
Business Insights

---

## 3. Main Components

### Data Source

The project uses structured sales-related datasets containing information about:

- Customers
- Products
- Sales/Orders
- Dates
- Transactions

### Data Processing

Python is used for:

- Data loading
- Data cleaning
- Data transformation
- Data validation
- Data analysis

### Database

PostgreSQL is used as the central analytical database.

The analytical schema contains:

- dim_customer
- dim_product
- dim_date
- fact_sales

### Analytics

SQL is used for:

- Aggregations
- Business metrics
- Trend analysis
- Category analysis
- Customer analysis
- Comparative analysis

### Visualization

Power BI is used to create:

- KPI cards
- Sales analysis
- Category analysis
- Trend analysis
- Customer analysis
- Interactive filters

---

## 4. Data Warehouse Model

The project follows a dimensional modeling approach.

### Fact Table

fact_sales stores transactional business measurements.

### Dimension Tables

dim_customer stores customer information.

dim_product stores product information.

dim_date stores date-related information.

---

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation |
| PostgreSQL | Data warehouse |
| SQL | Data analysis |
| Power BI | Dashboard and visualization |
| Git/GitHub | Version control |
| VS Code | Development environment |

---

## 6. Data Flow

1. Source data is collected.
2. Data is loaded into the processing environment.
3. Data is cleaned and validated.
4. Data is transformed into analytical structures.
5. Data is loaded into PostgreSQL.
6. Analytical SQL queries are executed.
7. Power BI connects to the PostgreSQL warehouse.
8. Dashboards visualize business metrics.
9. Final insights are generated.

---

## 7. Final Output

The final system provides:

- Reliable analytical data
- Validated warehouse tables
- Optimized SQL queries
- Interactive Power BI dashboards
- Business insights
- Documented data pipeline