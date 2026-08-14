# User Guide

## 1. PostgreSQL

Start PostgreSQL before using the analytical system.

Verify that the database is available.

Database:

day28_analytics

---

## 2. Verify Tables

The analytical schema should contain:

- analytics.dim_customer
- analytics.dim_product
- analytics.dim_date
- analytics.fact_sales

---

## 3. Power BI

Open Power BI Desktop.

Select:

Home
→ Get Data
→ PostgreSQL database

Use:

Server:
localhost

Database:
day28_analytics

Select Import mode.

Load the analytics tables.

---

## 4. Dashboard Usage

The dashboard provides interactive business analysis.

Users can:

- View total sales
- View total quantity
- Analyze sales by category
- Analyze sales by customer
- Analyze sales over time
- Apply filters
- Compare different segments

---

## 5. Dashboard Navigation

Use the page navigation buttons to move between dashboard pages.

Use slicers to filter:

- Date
- Category
- Customer
- Product

---

## 6. Refreshing Data

After updating PostgreSQL data:

1. Open Power BI.
2. Select Refresh.
3. Wait for data refresh.
4. Verify KPI values.
5. Verify visualizations.

---

## 7. Troubleshooting

### Database connection failure

Verify that PostgreSQL is running.

### Power BI cannot connect

Check:

- Server name
- Database name
- PostgreSQL service
- Credentials

### Incorrect dashboard values

Verify:

- SQL queries
- Relationships
- DAX measures
- Source data

### Slow dashboard

Check:

- Number of visuals
- Complex DAX measures
- Data model relationships
- PostgreSQL query performance